# /// script
# requires-python = "==3.14.7"
# dependencies = ["duckdb==2.0.0", "pytz==2026.6", "torch==2.11.0+cu128; sys_platform == 'win32'", "torch==2.11.0; sys_platform != 'win32'", "transformers==4.57.6", "exchange-calendars==4.11.3", "numpy==2.5.5", "pypdf==7.1.0", "cryptography==50.0.2"]
# [tool.uv.sources]
# torch = { index = "pytorch-cu128", marker = "sys_platform == 'win32'" }
# [[tool.uv.index]]
# name = "pytorch-cu128"
# url = "https://download.pytorch.org/whl/cu128"
# explicit = true
# ///
"""Ejecuta el protocolo del TFM una vez verificada y congelada la población."""
import argparse
import sys
from pathlib import Path
from threading import Event

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parents[1] / "software"))
import backend
import recursos
import traslado_runtime_T193 as traslado

FREEZE = ROOT.parent / "T177" / "cierre-validado" / "poblacion_congelada.json"

def context(name):
    recursos.update(stage=name)
    return backend.ExecutionContext(f"T185-{name}", ROOT / "estudio" / name,
                                    recursos.cancel, lambda message: print(message, flush=True),
                                    stage_progress=recursos.progress)

def verified_path(item, name):
    path = traslado.local_path(item["path"]).resolve(strict=True)
    if backend._hash_archivo(path) != item["sha256"]:
        raise ValueError(f"{name}: SHA-256 distinto del insumo congelado.")
    return path

def verify_environment():
    import torch
    result = {"torch": torch.__version__, "cuda_runtime": torch.version.cuda,
              "cuda_available": torch.cuda.is_available()}
    if not result["cuda_available"] or result["torch"] != "2.11.0+cu128":
        raise RuntimeError("La ejecución completa requiere el entorno CUDA T179 verificado.")
    result["device"] = torch.cuda.get_device_name(0)
    value = torch.ones(2, device="cuda").sum().item()
    torch.cuda.synchronize()
    if value != 2:
        raise RuntimeError("La comprobación CUDA no coincide.")
    return result


def execute(population=None):
    print(backend.json.dumps(verify_environment()), flush=True)
    population = FREEZE if population is None else population
    frozen = traslado.leer_poblacion(population, backend)
    if frozen["period"] != list(backend.STUDY_PERIOD):
        raise ValueError("El periodo de la población congelada difiere de T144.")
    candidates = frozen["companies"]
    companies = [item["company_id"] for item in candidates]
    if len(companies) != 50 or len(set(companies)) != 50:
        raise ValueError("T144 requiere 50 empresas distintas.")
    if any(company.startswith("orig:") or not item["identity_evidence"] or item["coverage"] < .95
           for company,item in zip(companies,candidates,strict=True)):
        raise ValueError("Hay instrumentos sin identidad histórica o cobertura suficiente.")
    base = verified_path(frozen["database"], "Base con calendario")
    prices = verified_path(frozen["prices"], "Precios")
    dictionary = verified_path(frozen["lm"], "Loughran–McDonald")
    for item in frozen["finbert"]["files"]:
        verified_path(item, "FinBERT")
    model_revision = frozen["finbert"]["revision"]
    freeze_sha = backend.sha256(backend.json_bytes(frozen))
    revision = f"T168-D04-D06-D08-{freeze_sha[:12]}"
    price_revision = frozen["prices"]["revision"]

    config_path = ROOT / "estudio" / "configuraciones"
    templates_dir = config_path / "plantillas"
    required_templates = {"p09_config.json", "p10_config.json", "p10_t_config.json", "p11_config.json"}
    existing_templates = {path.name for path in templates_dir.glob("*.json")} if templates_dir.exists() else set()
    if not existing_templates:
        backend.guardar_plantillas_cientificas(templates_dir)
    elif existing_templates != required_templates:
        raise FileExistsError("Las plantillas existentes están incompletas; no se sobrescriben decisiones.")
    panel = backend.leer_config_cientifica(config_path / "plantillas" / "p09_config.json")
    panel.update(confirmed=True, decision_revision=revision, company_ids=companies, price_revision=price_revision)
    backend.write_json(config_path / "panel.json", panel)
    primary = backend.leer_config_cientifica(config_path / "plantillas" / "p10_config.json")
    primary.update(confirmed=True, decision_revision="T163-T167-D10", panel_decision_revision=revision)
    associations = {
        "principal": primary,
        "recorte": {**primary, "fixed_effects": "company", "covariance_adjustment": "clip_eigenvalues_to_zero"},
        "hac": {**primary, "covariance": "cluster_firm_hac"},
        "t": {**primary, "reference_distribution": "t_clusters"},
    }
    for name, config in associations.items():
        backend.write_json(config_path / f"asociaciones-{name}.json", config)

    saved_base = backend.json.loads((ROOT / "base_reutilizada.json").read_bytes())
    working = verified_path(saved_base, "Base de precios T184 reutilizada")
    finbert_manifest_path = ROOT / "estudio/finbert/sentimiento_manifest.json"
    if finbert_manifest_path.exists():
        saved = backend.json.loads(finbert_manifest_path.read_bytes())
        if (saved.get("status") != "complete" or saved.get("code_sha256") != "1da106cd75820310ddb5ddffd1e672b9726b416ee3da3b59aa031be4289f568f"
                or saved["source"]["sha256"] != saved_base["sha256"]
                or saved["result"]["model_revision"] != model_revision):
            raise ValueError("El FinBERT guardado no coincide con T185; no se recalcula.")
        expected_mid = backend.sha256(backend.json_bytes(["ProsusAI/finbert",model_revision,"title",saved["code_sha256"],"finbert_v3"]))
        if saved["result"]["measurement_id"] != expected_mid:
            raise ValueError("La identidad FinBERT no coincide con su código y modelo originales.")
        finbert_db = verified_path(saved["output"], "FinBERT completo")
        finbert = {**saved["result"], "database_path": str(finbert_db)}
        print("T196: FinBERT completo verificado y reutilizado; sin nueva inferencia.", flush=True)
    else:
        finbert = backend.aplicar_sentimiento_finbert(working, model_revision=model_revision, ctx=context("finbert"))
    lm = backend.aplicar_sentimiento_diccionario(Path(finbert["database_path"]), dictionary, context("lm"))
    study = Path(lm["database_path"])
    methods = {"finbert": finbert["measurement_id"], "lm": lm["measurement_id"]}
    backend.evaluar_mediciones(study, list(methods.values()), context("evaluar-mediciones"))
    blocked = {}
    for method, measurement in methods.items():
        backend.construir_panel(study, measurement, context(f"panel-{method}"), config=panel)
    for method, measurement in methods.items():
        for name, config in associations.items():
            try:
                backend.analizar_asociaciones(study, measurement, context(f"{method}-{name}"), config=config)
            except backend.StageError as error:
                if error.status != backend.Status.BLOCKED:
                    raise
                blocked[f"{method}-{name}"] = str(error)
    ridge = backend.leer_config_cientifica(config_path / "plantillas" / "p11_config.json")
    ridge.update(confirmed=True, decision_revision="T159-D11", panel_decision_revision=revision,
                 dictionary_measurement_id=methods["lm"], finbert_measurement_id=methods["finbert"])
    backend.write_json(config_path / "ridge.json", ridge)
    try:
        backend.entrenar_ridge(study, methods["finbert"], context("ridge"), config=ridge)
    except backend.StageError as error:
        if error.status != backend.Status.BLOCKED:
            raise
        blocked["ridge"] = str(error)
    backend.write_json(ROOT / "estudio" / "resultado.json", {
        "status": "finished_with_blocked_stages" if blocked else "complete",
        "frozen_population_sha256": freeze_sha,
        "database": str(study), "measurements": methods, "blocked": blocked,
    })

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--poblacion", type=Path, default=FREEZE)
    parser.add_argument("--verificar-entorno", action="store_true")
    parser.add_argument("--verificar-traslado", action="store_true")
    args = parser.parse_args()
    if args.verificar_entorno:
        print(backend.json.dumps(verify_environment()), flush=True)
    elif args.verificar_traslado:
        print(backend.json.dumps(verify_environment()), flush=True)
        frozen = traslado.leer_poblacion(args.poblacion, backend)
        for name in ("database", "prices", "lm"):
            verified_path(frozen[name], name)
        for item in frozen["finbert"]["files"]:
            verified_path(item, "FinBERT")
        verified_path(backend.json.loads((ROOT / "base_reutilizada.json").read_bytes()), "Base T184")
        print("T193: población, originales, insumos y CUDA verificados desde SSD.", flush=True)
    else:
        try:
            recursos.start()
            execute(args.poblacion)
            result = backend.json.loads((ROOT / "estudio" / "resultado.json").read_bytes())
            recursos.finish(result["status"], result=result)
        except BaseException as error:
            import traceback
            recursos.finish("failed", error=str(error), traceback=traceback.format_exc())
            raise
