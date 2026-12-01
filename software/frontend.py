# /// script
# requires-python = "==3.14.7"
# dependencies = ["customtkinter==5.2.2", "duckdb==2.0.0", "pytz==2026.6", "torch==2.11.0+cu128; sys_platform == 'win32'", "torch==2.11.0; sys_platform != 'win32'", "transformers==4.57.6", "exchange-calendars==4.11.3", "numpy==2.5.5", "pypdf==7.1.0", "cryptography==50.0.2"]
# [tool.uv.sources]
# torch = { index = "pytorch-cu128", marker = "sys_platform == 'win32'" }
# [[tool.uv.index]]
# name = "pytorch-cu128"
# url = "https://download.pytorch.org/whl/cu128"
# explicit = true
# ///
"""Interfaz local de la aplicación del TFM."""

import json
from datetime import datetime
from pathlib import Path
from queue import Empty, Queue
from threading import Event, Thread
from tkinter import filedialog, messagebox, simpledialog, ttk
from uuid import uuid4

import customtkinter as ctk

import backend


RUNS = backend.PROJECT_ROOT / "output" / "runs"
BASES = backend.DEFAULT_WORK_ROOT / "bases"
FNSPID_HASH = "5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3"
FINBERT_STUDY_REVISION = "0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031"
CSV_DATA_DIR = backend.DATA_DIR
FNSPID_CSV = CSV_DATA_DIR / "All_external.csv"
ACTIONS = {
    "keep_and_flag": "Conservar y marcar",
    "pending_review": "Excluir hasta disponer de evidencia",
    "exclude_scope": "Excluir del alcance indicado",
    "deduplicate_exact": "Borrar duplicados",
    "normalize_text_copy": "Normalizar una copia",
    "verify_publication_time": "Verificar hora en la fuente",
    "use_documented_day_end": "Asignar tras el fin del día",
    "keep_sentiment_pending_time": "Conservar para sentimiento",
    "resolve_company_from_title": "Resolver empresa y ticker",
    "disambiguate_company_llama": "Identificar empresa y ticker automáticamente",
    "manual_company_assignment": "Asignar empresa con evidencia",
}

def initial_db_dir():
    """Abre los diálogos de base en la carpeta de revisiones publicadas."""
    return BASES if BASES.is_dir() else backend.DEFAULT_WORK_ROOT


ISSUE_ACTION_NAMES = {
    "TICKER_MISSING": {
        "resolve_company_from_title": "Resolver empresa y ticker con catálogo y Qwen",
        "manual_company_assignment": "Excluir hasta aportar evidencia verificable",
        "keep_and_flag": "Conservar para titulares, sin vínculo empresarial",
        "exclude_scope": "Excluir del panel de empresa y precios",
    },
}


ISSUE_NAMES = {
    "TIME_MIDNIGHT": "Medianoche con zona reconocida",
    "TIME_MIDNIGHT_ZONE_UNKNOWN": "Medianoche sin zona reconocida",
    "TIME_ZONE_UNKNOWN": "Zona horaria desconocida",
    "TIME_CLOCK_MISSING": "Falta la hora",
    "ROW_EXACT_DUPLICATE": "Duplicado exacto",
    "TITLE_MISSING": "Falta el titular",
    "BODY_MISSING": "Falta el cuerpo",
    "TICKER_MISSING": "Falta el ticker",
    "COMPANY_ROLE_UNVERIFIED": "Identificar empresa del titular",
    "TICKER_UNVERIFIED": "Ticker sin verificar",
    "TEXT_LENGTH_EXTREME": "Longitud de texto extrema",
    "VOLUME_SPIKE": "Pico de volumen",
    "TIME_DAY_UNKNOWN": "Día desconocido",
    "TIME_AMBIGUOUS": "Hora ambigua",
    "DATE_INVALID": "Fecha inválida",
    "COVERAGE_UNKNOWN": "Cobertura desconocida",
    "TEXT_HTML": "Texto con HTML",
    "TEXT_ENCODING_SUSPECT": "Posible problema de codificación",
}
LEVEL_NAMES = {"error": "Error", "warning": "Advertencia", "info": "Información"}


def issue_name(code):
    return ISSUE_NAMES.get(code, code.replace("_", " ").capitalize())


def action_name(code, action):
    return ISSUE_ACTION_NAMES.get(code, {}).get(action) or ACTIONS.get(action, action)


class TfmWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("TFM · Noticias y mercado")
        self.geometry("1160x820")
        self.minsize(960, 700)
        self.events = Queue()
        self.cancel_event = Event()
        self.company_runtime = backend.CompanyModelRuntime()
        self.finished = None
        self.closing = False
        self.report = self.index = self.report_ref = None
        self.rules = {}
        self.impact_gate = None
        self.issue_levels = {}
        self.selected_code = None
        self.normalizacion_dir = None
        self.load_allowed = False
        self.controls = []
        self.action_values = {}
        self.detail_window = None
        self.detail_page = None
        self.detail_filters = None
        self.detail_token = 0
        self.protocol("WM_DELETE_WINDOW", self.request_close)
        self.build()
        self.after(100, self.poll)

    def button(self, parent, label, callback):
        button = ctk.CTkButton(parent, text=label, command=callback, width=110)
        button.pack(side="left", padx=4)
        self.controls.append(button)
        return button

    def entry(self, parent, label, initial="", width=140):
        group = ctk.CTkFrame(parent, fg_color="transparent")
        group.pack(side="left", padx=5, fill="x", expand=width is None)
        ctk.CTkLabel(group, text=label).pack(anchor="w")
        box = ctk.CTkEntry(group, width=width or 180)
        box.insert(0, initial)
        box.pack(fill="x")
        self.controls.append(box)
        return box

    def line(self, parent):
        row = ctk.CTkFrame(parent, fg_color="transparent")
        row.pack(fill="x", pady=5)
        return row

    def existing_file(self, title, initialdir=None, filetypes=None):
        selected = filedialog.askopenfilename(
            parent=self, title=title, initialdir=initialdir or backend.PROJECT_ROOT,
            filetypes=filetypes or [("Todos los archivos", "*.*")])
        if not selected:
            return None
        path = Path(selected)
        if not path.is_file():
            message = f"La ruta seleccionada no es un archivo: {path}"
            self.status.set(message)
            self.log_operation(message)
            messagebox.showerror("Archivo no disponible", message, parent=self)
            return None
        return path

    def build(self):
        ctk.CTkLabel(self, text="TFM · Noticias y mercado", font=ctk.CTkFont(size=24, weight="bold")).pack(
            anchor="w", padx=22, pady=(12, 0),
        )
        self.modules = ctk.CTkTabview(self, anchor="nw")
        self.modules.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        audit = self.modules.add("Auditoría")
        self.module_rows = {}
        for title, description in (
            ("Noticias y tickers", "Vincular noticias con empresas y preparar su cruce con sesiones y precios."),
            ("Modelos", "Puntuar sentimiento con FinBERT y con el diccionario financiero."),
            ("Asociaciones", "Analizar la relación entre el sentimiento y los rendimientos a 1 y 20 sesiones."),
            ("Resultados", "Consultar mediciones guardadas y exportarlas a CSV."),
        ):
            page = self.modules.add(title)
            ctk.CTkLabel(page, text=title, font=ctk.CTkFont(size=22, weight="bold")).pack(anchor="w", padx=20, pady=(22, 4))
            ctk.CTkLabel(page, text=description, wraplength=670, justify="left").pack(anchor="w", padx=20)
            row = self.line(page)
            self.module_rows[title] = row
            ctk.CTkLabel(page, text="Los resultados y el detalle se muestran en Auditoría · Impacto.",
                         anchor="w", text_color="gray").pack(anchor="w", padx=20, pady=(10, 0))
        self.modules.set("Auditoría")
        self.build_audit(audit)
        news_row = self.module_rows["Noticias y tickers"]
        self.button(news_row, "Crear copia de trabajo", self.run_working_copy)
        self.button(news_row, "Asignar sesiones", self.run_sessions)
        self.button(news_row, "Cargar sesiones en base", self.run_load_sessions)
        self.button(news_row, "Importar precios", self.run_import_prices)
        news_science_row = self.line(news_row.master)
        self.button(news_science_row, "Construir panel", self.run_panel)
        self.button(news_science_row, "Importar cobertura", self.run_coverage)
        self.button(self.module_rows["Modelos"], "Aplicar sentimiento (FinBERT)", self.run_sentiment)
        self.button(self.module_rows["Modelos"], "Sentimiento diccionario", self.run_dict)
        self.button(self.module_rows["Modelos"], "Evaluar mediciones", self.run_measurement_quality)
        reference_row = self.line(self.module_rows["Modelos"].master)
        self.button(reference_row, "Preparar referencia (opcional)", self.run_reference_batch)
        self.button(reference_row, "Importar referencia", self.run_reference_import)
        self.button(reference_row, "Evaluar referencia", self.run_reference_evaluation)
        self.button(self.module_rows["Asociaciones"], "Analizar asociaciones", self.run_analysis)
        self.button(self.module_rows["Asociaciones"], "Ridge (condicional)", self.run_ridge)
        self.button(self.module_rows["Asociaciones"], "Registrar anotación", self.run_annotate)
        self.button(self.module_rows["Asociaciones"], "Adjudicar desacuerdo", self.run_adjudicate)
        self.button(self.module_rows["Resultados"], "Ver resultados", self.open_sentiment)
        self.button(self.module_rows["Resultados"], "Exportar CSV", self.export_sentiment)
        self.button(self.module_rows["Resultados"], "Publicar revisión", self.run_publish_stage)
        self.button(self.module_rows["Resultados"], "Verificar aceptación", self.run_acceptance)

    def build_audit(self, parent):
        header = ctk.CTkFrame(parent, fg_color="transparent")
        header.pack(fill="x", padx=8, pady=(2, 4))
        self.status = ctk.StringVar(value="Selecciona un CSV o abre una auditoría existente.")
        ctk.CTkLabel(header, textvariable=self.status, anchor="w", wraplength=850).pack(side="left", fill="x", expand=True)
        self.cancel = ctk.CTkButton(header, text="Cancelar", command=self.request_cancel, state="disabled", width=110)
        self.cancel.pack(side="right")
        self.audit_bar = ctk.CTkProgressBar(parent, mode="indeterminate")
        self.tabs = ctk.CTkTabview(parent, anchor="nw")
        self.tabs.pack(fill="both", expand=True)
        source = self.tabs.add("Archivo")
        issues = self.tabs.add("Decisiones")
        impact = self.tabs.add("Impacto")
        self.tabs.set("Archivo")
        row = self.line(impact)
        self.simulate = self.button(row, "Ejecutar mitigaciones e impacto", self.simulate_impact)
        self.normalize = self.button(row, "Ejecutar normalización", self.run_normalization)
        self.load_base = self.button(row, "Cargar a DuckDB", self.run_load)
        self.prepare_base = self.button(row, "Preparar datos", self.run_prepare)
        self.impact = ctk.CTkTextbox(impact, wrap="word", state="disabled")
        self.impact.pack(fill="both", expand=True, padx=5, pady=8)
        self.reset_impact()

        row = self.line(source)
        self.csv = self.entry(row, "Archivo CSV", width=None)
        self.button(row, "Seleccionar CSV…", self.choose_csv)
        self.button(row, "Formato y mapeo", self.toggle_format_panel)
        self.format_panel = ctk.CTkFrame(source, fg_color="transparent")
        row = self.line(self.format_panel)
        self.encoding = self.entry(row, "Codificación", "utf-8")
        self.delimiter = self.entry(row, "Separador", ",", 72)
        self.quote = self.entry(row, "Comillas", '"', 72)
        self.escape = self.entry(row, "Escape opcional", "", 95)
        self.seed = self.entry(row, "Semilla", "42", 72)
        self.scope = ctk.CTkOptionMenu(row, values=["Archivo completo", "Muestra"], command=self.scope_changed)
        self.scope.pack(side="left", padx=6)
        self.controls.append(self.scope)
        row = self.line(self.format_panel)
        self.parent_hash = self.entry(row, "SHA-256 del original (muestra)", width=None)
        self.sample_method = self.entry(row, "Método de selección (muestra)", width=None)
        row = self.line(self.format_panel)
        self.parent_path = self.entry(row, "Ruta del archivo original (muestra)", width=None)
        row = self.line(self.format_panel)
        self.mapping = self.entry(row, "Mapeo JSON · columna original → campo (title, ticker, date, source, body)", "{}", width=None)
        self.date_formats = self.entry(row, "Formatos de fecha (separados por |)", width=None)
        row = self.line(self.format_panel)
        self.header = ctk.CTkCheckBox(row, text="CSV con cabecera")
        self.header.select()
        self.header.pack(side="left", padx=5)
        self.doublequote = ctk.CTkCheckBox(row, text="Comillas duplicadas")
        self.doublequote.select()
        self.doublequote.pack(side="left", padx=5)
        row = self.line(source)
        self.confirm_row = row
        self.confirm = ctk.CTkCheckBox(row, text="Confirmo el formato, el mapeo y el alcance (D02)")
        self.confirm.pack(side="left", padx=5)
        self.controls.extend((self.header, self.doublequote, self.confirm))
        for box in (self.csv, self.encoding, self.delimiter, self.quote, self.escape, self.mapping,
                    self.date_formats, self.parent_hash, self.sample_method, self.parent_path):
            box.bind("<KeyRelease>", lambda event: self.confirm.deselect(), add="+")
        self.header.configure(command=self.confirm.deselect)
        self.doublequote.configure(command=self.confirm.deselect)
        row = self.line(source)
        self.button(row, "Inspeccionar CSV", self.inspect)
        self.button(row, "Ejecutar auditoría", self.run_audit)
        self.button(row, "Abrir manifiesto", self.choose_manifest)
        ctk.CTkLabel(source, text="Registro de operaciones", anchor="w").pack(fill="x", padx=8)
        self.operation_log = ctk.CTkTextbox(source, wrap="word", state="disabled")
        self.operation_log.pack(fill="both", expand=True, padx=5, pady=(2, 8))
        ctk.CTkLabel(issues, text="Decisiones para el conjunto auditado",
                     font=ctk.CTkFont(size=19, weight="bold")).pack(anchor="w", padx=8, pady=(8, 2))
        self.decision_summary = ctk.CTkLabel(issues, text="Abre una auditoría para ver sus incidencias.", anchor="w")
        self.decision_summary.pack(fill="x", padx=8, pady=(0, 8))
        table = ctk.CTkFrame(issues, fg_color="transparent")
        table.pack(fill="both", expand=True, padx=5)
        self.issue_overview = ttk.Treeview(
            table, columns=("code", "affected", "percent", "severity", "choice"),
            show="headings", selectmode="browse", height=10,
        )
        for column, heading, width in (
            ("code", "Incidencia", 240), ("affected", "Filas afectadas", 112),
            ("percent", "% del archivo", 100), ("severity", "Gravedad", 100),
            ("choice", "Decisión guardada", 210),
        ):
            self.issue_overview.heading(column, text=heading)
            self.issue_overview.column(column, width=width, stretch=column in {"code", "choice"},
                                       anchor="e" if column in {"affected", "percent"} else "w")
        overview_scroll = ttk.Scrollbar(table, orient="vertical", command=self.issue_overview.yview)
        self.issue_overview.configure(yscrollcommand=overview_scroll.set)
        self.issue_overview.pack(side="left", fill="both", expand=True)
        overview_scroll.pack(side="right", fill="y")
        self.issue_overview.bind("<<TreeviewSelect>>", self.select_overview_issue)
        detail = ctk.CTkFrame(issues, fg_color="transparent")
        detail.pack(fill="x", padx=8, pady=(8, 4))
        self.issue_title = ctk.CTkLabel(detail, text="Selecciona una incidencia", anchor="w",
                                        font=ctk.CTkFont(weight="bold"))
        self.issue_title.pack(fill="x", pady=(0, 4))
        self.issue_facts = ctk.CTkLabel(detail, text="", anchor="w", justify="left")
        self.issue_facts.pack(fill="x", pady=2)
        ctk.CTkLabel(detail, text="Solución para todas las filas afectadas").pack(anchor="w", pady=(5, 0))
        self.action = ctk.CTkOptionMenu(detail, values=["Sin decisión"], command=self.update_strategy,
                                        width=360)
        self.action.pack(anchor="w", pady=4)
        self.controls.append(self.action)
        self.strategy = ctk.CTkLabel(detail, text="", anchor="w", justify="left", wraplength=850)
        self.strategy.pack(fill="x", pady=2)
        row = self.line(issues)
        self.save = self.button(row, "Guardar decisión", self.save_decision)
        self.button(row, "Consultar filas afectadas", self.open_issue_detail)
        self.review_impact = self.button(row, "Revisar impacto", self.open_impact)
        self.decision_feedback = ctk.CTkLabel(row, text="", anchor="w")
        self.decision_feedback.pack(side="left", padx=8, fill="x", expand=True)
        self.refresh_controls()

    @staticmethod
    def show_text(box, text):
        box.configure(state="normal")
        box.delete("1.0", "end")
        box.insert("1.0", text)
        box.configure(state="disabled")

    @staticmethod
    def set_entry(box, text):
        box.delete(0, "end")
        box.insert(0, text)

    def refresh_controls(self):
        state = "disabled" if self.finished else "normal"
        for widget in self.controls:
            widget.configure(state=state)
        if not self.finished and self.scope.get() != "Muestra":
            self.parent_hash.configure(state="disabled")
            self.parent_path.configure(state="disabled")
            self.sample_method.configure(state="disabled")
        self.save.configure(state=state if self.report and self.selected_code in self.decision_codes else "disabled")
        self.action.configure(state=state if self.selected_code else "disabled")
        self.simulate.configure(state=state if self.rules else "disabled")
        self.review_impact.configure(state=state if self.report and self.rules else "disabled")
        self.normalize.configure(state=state if self.impact_path and self.report["audit_complete"] else "disabled")
        self.load_base.configure(state=state if self.normalizacion_dir and self.load_allowed else "disabled")
        self.prepare_base.configure(state=state if self.rules and self.report and
                                    self.report["audit_complete"] and self.impact_gate is not None
                                    and not self.impact_gate.get("blocked") else "disabled")

    @property
    def decision_codes(self):
        if not self.report:
            return []
        codes = [code for code, data in self.report["issues"].items() if data["numerator"]]
        if self.report.get("coverage", {}).get("intervals"):
            codes.append("COVERAGE_UNKNOWN")
        return sorted(codes)

    def scope_changed(self, _):
        self.confirm.deselect()
        self.refresh_controls()

    def toggle_format_panel(self):
        if self.format_panel.winfo_manager():
            self.format_panel.pack_forget()
        else:
            self.format_panel.pack(fill="x", before=self.confirm_row)

    def known_records(self):
        return {
            FNSPID_CSV: ("Archivo completo", "All_external.csv · FNSPID"),
            backend.PROJECT_ROOT / "20000.csv": ("Archivo completo", "20000.csv · muestra FNSPID (primeros 20000)"),
        }

    def choose_csv(self):
        initialdir = CSV_DATA_DIR if CSV_DATA_DIR.is_dir() else backend.PROJECT_ROOT
        selected = filedialog.askopenfilename(
            parent=self, title="Seleccionar archivo CSV", initialdir=initialdir,
            filetypes=[("Archivos CSV", "*.csv")],
        )
        if not selected:
            return
        path = Path(selected).resolve()
        known = next((record for candidate, record in self.known_records().items()
                      if candidate.resolve() == path), None)
        scope = known[0] if known else "Muestra"
        self.load_record(path, scope)

    def load_record(self, path, scope):
        if self.detail_window is not None and self.detail_window.winfo_exists():
            self.detail_window.destroy()
        self.detail_token += 1
        self.detail_window = self.detail_page = self.detail_filters = None
        self.report = self.index = self.report_ref = None
        self.rules = {}
        self.selected_code = None
        self.action_values = {}
        self.issue_overview.delete(*self.issue_overview.get_children())
        self.decision_summary.configure(text="Ejecuta o abre una auditoría para revisar sus decisiones.")
        self.issue_title.configure(text="Sin auditoría abierta")
        self.issue_facts.configure(text="")
        self.action.configure(values=["Sin decisión"])
        self.action.set("Sin decisión")
        self.strategy.configure(text="")
        self.decision_feedback.configure(text="")
        self.reset_impact()
        self.tabs.set("Archivo")
        self.show_text(self.operation_log, "")
        self.log_operation(f"Archivo seleccionado: {path.name}")
        known = self.known_records().get(path.resolve())
        name = known[1] if known else path.name
        if known:
            scope = known[0]
        self.scope.set("Muestra")
        self.scope_changed(None)
        digits = "".join(character for character in path.stem if character.isdigit())
        sample_method = (f"Primeros {int(digits):,} del original; muestra técnica no aleatoria"
                         if digits else "Muestra técnica no aleatoria del original")
        for field, value in (
            (self.parent_hash, FNSPID_HASH if known and scope == "Muestra" else ""),
            (self.sample_method, sample_method if known and scope == "Muestra" else ""),
            (self.parent_path, str(FNSPID_CSV) if known and scope == "Muestra" else ""),
        ):
            self.set_entry(field, value)
        self.scope.set(scope)
        self.scope_changed(None)
        if known:
            self.fill_fnspid_fields(path)
        else:
            for field, value in ((self.csv, str(path)), (self.encoding, "utf-8"), (self.delimiter, ","),
                                 (self.quote, '"'), (self.escape, ""), (self.mapping, "{}"),
                                 (self.date_formats, ""), (self.seed, "42")):
                self.set_entry(field, value)
            self.header.select()
            self.doublequote.select()
        status = f"{name} · {scope}. Revisa y confirma el formato, el mapeo y el alcance."
        ctx = self.context()

        def prepare_model():
            try:
                self.company_runtime.start(ctx)
                return "Qwen3 listo."
            except (OSError, ValueError) as error:
                return str(error)

        self.start("Preparando Qwen3 para este CSV…", prepare_model,
                   lambda model_status: self.status.set(f"{status} {model_status}"), cancellable=True)

    def fill_fnspid_fields(self, path):
        for field, value in ((self.csv, str(path)), (self.encoding, "utf-8"), (self.delimiter, ","),
                             (self.quote, '"'), (self.escape, ""), (self.date_formats, "%Y-%m-%d %H:%M:%S %Z"),
                             (self.mapping, json.dumps({"Date": "date", "Article_title": "title", "Stock_symbol": "ticker",
                                                       "Publisher": "source", "Article": "body"}))):
            self.set_entry(field, value)
        self.header.select()
        self.doublequote.select()
        self.set_entry(self.seed, "42")

    def context(self):
        run_id = uuid4().hex
        return backend.ExecutionContext(run_id, RUNS / run_id, self.cancel_event,
                                        lambda text: self.events.put(("progress", text)),
                                        lambda read, total, rows: self.events.put(("audit_bytes", (read, total, rows))),
                                        lambda done, total, text: self.events.put(("bar", (done, total, text))))

    def log_operation(self, message):
        self.operation_log.configure(state="normal")
        self.operation_log.insert("end", f"[{datetime.now():%H:%M:%S}] {message}\n")
        self.operation_log.see("end")
        self.operation_log.configure(state="disabled")

    def start(self, label, work, done, cancellable=False, audit_progress=False, with_bar=False):
        if self.finished:
            return
        self.finished = done
        self.cancel_event.clear()
        self.refresh_controls()
        self.cancel.configure(state="normal" if cancellable else "disabled")
        self.status.set(label)
        self.log_operation(label)
        if audit_progress or with_bar:
            self.audit_bar.pack(fill="x", padx=8, pady=(0, 5), before=self.tabs)
            self.audit_bar.configure(mode="indeterminate")
            self.audit_bar.start()

        def worker():
            try:
                self.events.put(("done", work()))
            except Exception as error:
                if isinstance(error, backend.StageError) and error.status == backend.Status.CANCELLED:
                    self.events.put(("cancelled", str(error)))
                else:
                    self.events.put(("error", f"{type(error).__name__}: {error}"))

        Thread(target=worker).start()

    def poll(self):
        while True:
            try:
                kind, payload = self.events.get_nowait()
            except Empty:
                break
            if kind == "progress":
                if not self.cancel_event.is_set():
                    self.status.set(payload)
                    self.log_operation(payload)
                continue
            if kind == "audit_bytes":
                if not self.cancel_event.is_set():
                    read, total, rows = payload
                    self.audit_bar.stop()
                    if total:
                        if not read:
                            self.log_operation("Leyendo el CSV y registrando incidencias.")
                        fraction = min(read / total, 0.99)
                        self.audit_bar.configure(mode="determinate")
                        self.audit_bar.set(fraction)
                        self.status.set(f"Leyendo CSV · {fraction:.0%} aproximado · {rows:,} registros procesados")
                    else:
                        self.audit_bar.configure(mode="indeterminate")
                        self.audit_bar.start()
                continue
            if kind == "bar":
                if not self.cancel_event.is_set():
                    done, total, text = payload
                    self.audit_bar.stop()
                    if total:
                        self.audit_bar.configure(mode="determinate")
                        self.audit_bar.set(min(done / total, 1.0))
                    else:
                        self.audit_bar.configure(mode="indeterminate")
                        self.audit_bar.start()
                    self.status.set(text)
                    self.log_operation(text)
                continue
            done, self.finished = self.finished, None
            self.audit_bar.stop()
            self.audit_bar.pack_forget()
            self.cancel.configure(state="disabled")
            if self.closing:
                self.company_runtime.close()
                self.destroy()
                return
            self.refresh_controls()
            if kind == "cancelled":
                self.status.set(payload)
                self.log_operation(f"Operación cancelada: {payload}")
            elif kind == "error":
                self.status.set(payload)
                self.log_operation(f"Operación interrumpida: {payload}")
                messagebox.showerror("Operación interrumpida", payload, parent=self)
            else:
                try:
                    done(payload)
                except Exception as error:
                    message = f"No se pudo mostrar el resultado: {type(error).__name__}: {error}"
                    self.status.set(message)
                    self.log_operation(message)
                    messagebox.showerror("Error al mostrar el resultado", message, parent=self)
        self.after(100, self.poll)

    def request_cancel(self):
        self.cancel_event.set()
        self.cancel.configure(state="disabled")
        self.status.set("Cancelación solicitada. Esperando a que la operación cierre sus recursos.")
        self.log_operation("Cancelación solicitada.")

    def request_close(self):
        if not self.finished:
            self.company_runtime.close()
            self.destroy()
        elif messagebox.askyesno("Trabajo en curso", "¿Solicitar cancelación y cerrar al terminar la operación?", parent=self):
            self.closing = True
            self.request_cancel()

    def csv_spec(self):
        if not self.csv.get().strip():
            raise ValueError("Selecciona un archivo CSV.")
        mapping = json.loads(self.mapping.get())
        if not isinstance(mapping, dict) or not all(isinstance(value, str) for value in mapping.values()):
            raise ValueError("El mapeo debe ser un objeto JSON con nombres de campos canónicos como valores.")
        return backend.CsvSpec(self.encoding.get(), self.delimiter.get(), self.quote.get(), self.escape.get() or None,
                               bool(self.doublequote.get()), bool(self.header.get()), mapping)

    def inspect(self):
        try:
            spec = self.csv_spec()
        except ValueError as error:
            self.status.set(str(error))
            return
        path, ctx = Path(self.csv.get().strip()), self.context()
        if not path.is_file():
            self.status.set(f"No existe el archivo CSV: {path}")
            return
        config = backend.InspectionConfig(spec.encoding or None, spec.delimiter or None, spec.quotechar, spec.escapechar,
                                          spec.doublequote, spec.header, spec.column_map)

        def work():
            result = backend.inspeccionar_csv(path, config, ctx)
            if result.status != backend.Status.SUCCEEDED:
                return "\n".join(result.blockers) or str(result.status)
            report = json.loads(result.artifacts[0].path.read_bytes())
            delimiter = report["delimiter_proposed"]
            summary = [f"Inspección terminada. Codificación: {report['encoding']}."]
            if delimiter is None:
                summary.append("Separador ambiguo. Revísalo en Formato y mapeo.")
            else:
                candidate = next(item for item in report["candidates"] if item["delimiter"] == delimiter)
                summary.append(f"Separador {delimiter!r}, {len(candidate['columns'])} columnas y "
                               f"{candidate['matching_rows']}/{len(candidate['records'])} registros con anchura esperada.")
            summary.append(f"Detalle guardado en {result.artifacts[0].path.name}, ejecución {ctx.run_id}.")
            return "\n".join(summary)

        self.start("Inspeccionando el CSV…", work, self.show_preview, cancellable=True)

    def show_preview(self, text):
        self.log_operation(text)
        self.status.set(text.splitlines()[0])

    def run_audit(self):
        try:
            if not self.confirm.get():
                raise ValueError("Confirma el formato, el mapeo y el alcance antes de ejecutar.")
            spec = self.csv_spec()
            seed = int(self.seed.get())
            sample = self.scope.get() == "Muestra"
            config = backend.AuditConfig(spec, seed=seed, csv_confirmed=True,
                                         date_formats=tuple(part.strip() for part in self.date_formats.get().split("|") if part.strip()),
                                         input_scope="sample" if sample else "full",
                                         parent_source_sha256=self.parent_hash.get().strip() if sample else None,
                                         sample_method=self.sample_method.get().strip() if sample else None,
                                         parent_source_path=self.parent_path.get().strip() or None if sample else None)
            path = Path(self.csv.get().strip())
            if not path.is_file():
                raise ValueError(f"No existe el archivo CSV: {path}")
        except ValueError as error:
            self.status.set(str(error))
            return
        ctx = self.context()

        def work():
            result = backend.auditar_noticias(path, ctx.output_dir, seed, config=config, ctx=ctx)
            manifest = ctx.output_dir / "manifest.json"
            return manifest if result.artifacts else "\n".join(result.blockers) or str(result.status)

        self.start("Auditando · verificando el archivo de origen…", work, self.audit_finished,
                   cancellable=True, audit_progress=True)

    def audit_finished(self, result):
        if isinstance(result, Path):
            self.log_operation(f"Productos de auditoría disponibles en la ejecución {result.parent.name}.")
            self.open_audit(result)
        else:
            self.status.set(result)
            self.log_operation(result)

    def choose_manifest(self):
        path = self.existing_file("Manifiesto de auditoría", RUNS, [("Manifiesto JSON", "*.json")])
        if path is not None:
            self.open_audit(path)

    def open_audit(self, path):
        path = Path(path)
        if not path.is_file():
            self.status.set(f"No existe el manifiesto: {path}")
            self.log_operation(f"No existe el manifiesto: {path}")
            return

        def work():
            index, ref, report = backend.abrir_auditoria(path)
            levels = backend.gravedad_por_incidencia(index)
            try:
                rules = backend.borrador_auditoria(ref, report)
            except (OSError, ValueError, KeyError, TypeError) as error:
                return index, ref, report, {}, f"Borrador no cargado: {error}", levels
            return index, ref, report, rules, "", levels

        self.start("Abriendo el informe de auditoría…", work, self.display_audit)

    def display_audit(self, result):
        if self.detail_window is not None and self.detail_window.winfo_exists():
            self.detail_window.destroy()
        self.detail_token += 1
        self.detail_window = self.detail_page = self.detail_filters = None
        self.index, self.report_ref, self.report, self.rules, warning, self.issue_levels = result
        self.reset_impact()
        report = self.report
        scope = "Muestra" if report["scope"] == "sample" else "Archivo completo"
        state = "Recorrido completo" if report["audit_complete"] else "Auditoría no exhaustiva"
        counts = report["counts"]
        completeness = "completa" if report["audit_complete"] else "parcial; limita las conclusiones"
        self.decision_summary.configure(
            text=f"{scope} · {counts['records_parsed']:,} filas interpretadas · "
                 f"{counts['records_rejected']:,} rechazadas · auditoría {completeness} · {report['audit_id']}"
        )
        self.populate_issue_overview()
        self.selected_code = None
        self.issue_title.configure(text="Selecciona una incidencia" if self.decision_codes else "Sin incidencias")
        self.issue_facts.configure(text="")
        self.action_values = {}
        self.action.configure(values=["Sin decisión"])
        self.action.set("Sin decisión")
        self.strategy.configure(text="")
        self.status.set(warning or f"{scope} · {state} · {report['audit_id']}")
        self.log_operation(f"{state}: {counts['records_parsed']:,} filas interpretadas y "
                           f"{counts['records_rejected']:,} rechazadas. Ejecución {report['audit_id']}.")
        self.tabs.set("Decisiones")
        self.refresh_controls()

    def select_overview_issue(self, _):
        selected = self.issue_overview.selection()
        if not selected:
            return
        if self.finished:
            if self.selected_code and selected != (self.selected_code,):
                self.issue_overview.selection_set(self.selected_code)
            elif not self.selected_code:
                self.issue_overview.selection_remove(*selected)
            return
        code = selected[0]
        if code == self.selected_code:
            return
        self.selected_code = code
        self.issue_title.configure(text=issue_name(code))
        if code == "COVERAGE_UNKNOWN":
            intervals = self.report.get("coverage", {}).get("intervals", 0)
            self.issue_facts.configure(text=f"{intervals:,} intervalos con cobertura desconocida; valora el conjunto auditado.")
        elif code == "COMPANY_ROLE_UNVERIFIED":
            self.issue_facts.configure(text="Impacto contará titulares con cero, una o varias empresas reconocidas. "
                                            "Qwen solo revisa casos con varias candidatas.")
        else:
            issue = self.report["issues"][code]
            affected, denominator = issue["numerator"], issue["denominator"]
            share = f" ({affected / denominator:.2%} de las filas interpretadas)" if denominator else ""
            self.issue_facts.configure(
                text=f"{affected:,} de {denominator:,} filas afectadas{share}. "
                     "La elección se guarda para todas las filas de esta incidencia en esta auditoría."
            )
        self.choose_strategy(code)

    def choose_strategy(self, code):
        self.decision_feedback.configure(text="")
        recommended, options = backend.estrategias_incidencia(code)
        # Opciones antiguas siguen legibles en borradores, pero no se ofrecen como soluciones nuevas.
        options.pop("manual_company_assignment", None)
        options.pop("resolve_company_from_title", None)
        rule = self.rules.get(code)
        self.action_values = {}
        labels = []
        for action in [recommended, *(item for item in options if item != recommended)]:
            label = action_name(code, action) + (" · recomendada" if action == recommended else "")
            self.action_values[label] = action
            labels.append(label)
        labels.append("Sin decisión")
        self.action.configure(values=labels)
        saved_action = rule["action"] if rule else None
        if saved_action == "resolve_company_from_title":
            saved_action = "disambiguate_company_llama"
        selected = next((label for label, action in self.action_values.items()
                         if action == saved_action), None)
        self.action.set(selected or (labels[0] if code in self.decision_codes else "Sin decisión"))
        self.update_strategy(self.action.get())
        self.refresh_controls()

    def update_strategy(self, label):
        code = self.selected_code
        _, options = backend.estrategias_incidencia(code)
        action = self.action_values.get(label)
        detail = (f"{options[action][1]} Alcance: {options[action][0]}."
                  if action in options else "No se guardará una decisión para esta incidencia.")
        self.strategy.configure(text=detail)

    def save_decision(self):
        code = self.selected_code
        action = self.action_values.get(self.action.get())
        rules = self.rules.copy()
        if action:
            rules[code] = {"action": action,
                           "reason": "Decisión global para las filas afectadas por esta incidencia."}
        else:
            rules.pop(code, None)
        ref, report = self.report_ref, self.report
        previous = self.rules
        self.start("Guardando el borrador…",
                   lambda: backend.borrador_auditoria(ref, report, rules, expected_rules=previous), self.saved)

    def saved(self, rules):
        if rules != self.rules:
            self.reset_impact()
        self.rules = rules
        self.populate_issue_overview()
        self.choose_strategy(self.selected_code)
        self.decision_feedback.configure(text="Borrador guardado. Puedes simular su impacto.")
        self.status.set("Borrador guardado para esta auditoría.")

    def populate_issue_overview(self):
        self.issue_overview.delete(*self.issue_overview.get_children())
        if not self.report:
            return
        total = self.report["counts"]["records_parsed"]
        levels = self.issue_levels or {}
        for code, data in sorted(self.report["issues"].items(), key=lambda item: -item[1]["numerator"]):
            affected = data["numerator"]
            if not affected:
                continue
            saved = self.rules.get(code)
            choice = action_name(code, saved["action"]) if saved else "Pendiente"
            self.issue_overview.insert(
                "", "end", iid=code,
                values=(issue_name(code), f"{affected:,}",
                        f"{affected / total:.2%}" if total and code != "COMPANY_ROLE_UNVERIFIED" else "—",
                        levels.get(code, "Sin gravedad"), choice),
            )
        intervals = self.report.get("coverage", {}).get("intervals", 0)
        if intervals:
            self.issue_overview.insert(
                "", "end", iid="COVERAGE_UNKNOWN",
                values=(issue_name("COVERAGE_UNKNOWN"), f"{intervals:,} intervalos", "—", "Desconocida",
                        ACTIONS[self.rules["COVERAGE_UNKNOWN"]["action"]]
                        if "COVERAGE_UNKNOWN" in self.rules else "Pendiente"),
            )

    def open_issue_detail(self):
        code = self.selected_code
        if not code or not self.report:
            return
        if self.detail_window is not None and self.detail_window.winfo_exists():
            self.detail_window.destroy()
        self.detail_token += 1
        token = self.detail_token
        window = ctk.CTkToplevel(self)
        window.title(f"Filas afectadas · {issue_name(code)}")
        window.geometry("900x620")
        window.transient(self)
        self.detail_window = window
        granularity = "coverage" if code == "COVERAGE_UNKNOWN" else "row"
        self.detail_filters = backend.Filters(granularity, code)
        ctk.CTkLabel(
            window,
            text="Consulta informativa. La decisión guardada se aplica al conjunto de esta incidencia.",
            anchor="w", wraplength=850,
        ).pack(fill="x", padx=12, pady=(10, 4))
        table = ctk.CTkFrame(window, fg_color="transparent")
        table.pack(fill="both", expand=True, padx=10, pady=6)
        self.detail_tree = ttk.Treeview(table, columns=("location", "ticker", "level", "field"),
                                        show="headings", selectmode="browse", height=12)
        for name, label, width in zip(self.detail_tree["columns"],
                                      ("Fila / intervalo", "Ticker", "Gravedad / estado", "Campo"),
                                      (170, 100, 150, 150)):
            self.detail_tree.heading(name, text=label)
            self.detail_tree.column(name, width=width)
        scrollbar = ttk.Scrollbar(table, orient="vertical", command=self.detail_tree.yview)
        self.detail_tree.configure(yscrollcommand=scrollbar.set)
        self.detail_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.detail_tree.bind("<<TreeviewSelect>>", self.select_detail_row)
        row = self.line(window)
        self.detail_previous = ctk.CTkButton(
            row, text="Anterior", width=110,
            command=lambda: self.detail_page and self.load_detail_page(
                self.detail_page.offset - self.detail_page.limit))
        self.detail_previous.pack(side="left", padx=4)
        self.detail_next = ctk.CTkButton(
            row, text="Siguiente", width=110,
            command=lambda: self.detail_page and self.load_detail_page(
                self.detail_page.offset + self.detail_page.limit))
        self.detail_next.pack(side="left", padx=4)
        self.detail_previous.configure(state="disabled")
        self.detail_next.configure(state="disabled")
        self.detail_status = ctk.CTkLabel(row, text="Cargando…", anchor="w")
        self.detail_status.pack(side="left", padx=8)
        self.detail_evidence = ctk.CTkTextbox(window, wrap="word", height=140, state="disabled")
        self.detail_evidence.pack(fill="x", padx=10, pady=(0, 10))
        self.load_detail_page(0, token)

    def load_detail_page(self, offset, token=None):
        if self.detail_filters is None or self.finished:
            return
        if token is None:
            self.detail_token += 1
            token = self.detail_token
        index, filters = self.index, self.detail_filters
        self.start("Consultando las filas de esta incidencia…",
                   lambda: backend.consultar_incidencias(index, filters, offset, 50),
                   lambda page: self.show_detail_page(page, token))

    def show_detail_page(self, page, token=None):
        # Una consulta en vuelo no debe pintar los widgets de una ventana nueva.
        if token is not None and token != self.detail_token:
            return
        if self.detail_window is None or not self.detail_window.winfo_exists():
            return
        self.detail_page = page
        self.detail_tree.delete(*self.detail_tree.get_children())
        self.show_text(self.detail_evidence, "")
        for i, item in enumerate(page.items):
            location = item["ordinal"] if "ordinal" in item else f"{item['interval_start']} → {item['interval_end']}"
            self.detail_tree.insert("", "end", iid=str(i),
                                    values=(location, item.get("ticker") or item.get("entity_id") or "",
                                            LEVEL_NAMES.get(item.get("severity"), item.get("status")),
                                            item.get("field") or ""))
        label = (f"{page.offset + 1:,}–{page.offset + len(page.items):,} de {page.total:,}"
                 if page.items else "Sin filas")
        self.detail_status.configure(text=label)
        self.detail_previous.configure(state="normal" if page.offset else "disabled")
        self.detail_next.configure(state="normal" if page.offset + page.limit < page.total else "disabled")

    def select_detail_row(self, _):
        selection = self.detail_tree.selection()
        if not selection or not self.detail_page:
            return
        item = self.detail_page.items[int(selection[0])]
        labels = {
            "ordinal": "Fila", "field": "Campo", "ticker": "Ticker", "source": "Origen",
            "year": "Año", "evidence": "Evidencia", "entity_id": "Entidad",
            "source_key": "Origen", "interval_start": "Desde", "interval_end": "Hasta",
            "status": "Estado", "reason": "Motivo", "source_row_id": "ID de origen",
        }
        lines = [f"{label} · {item[key]}" for key, label in labels.items()
                 if item.get(key) not in (None, "")]
        if item.get("fields"):
            fields = json.loads(item["fields"])
            columns = self.report["columns"]
            lines.extend(("", "Registro original"))
            lines.extend(f"{columns[i] if i < len(columns) else f'Columna adicional {i + 1}'} · {value}"
                         for i, value in enumerate(fields) if value not in (None, ""))
        rendered = "\n".join(lines)
        self.show_text(self.detail_evidence, rendered[:24000] + ("\nVista recortada." if len(rendered) > 24000 else ""))

    def open_impact(self):
        self.tabs.set("Impacto")
        self.simulate_impact()

    def reset_impact(self):
        self.impact_path = None
        self.impact_gate = None
        self.normalizacion_dir = None
        self.load_allowed = False
        self.normalize.configure(state="disabled")
        self.show_text(self.impact, "Guarda tus decisiones y pulsa Simular impacto para revisar el borrador vigente.")

    def simulate_impact(self):
        index, ref, report = self.index, self.report_ref, self.report
        rules = self.rules
        if not (index and ref and report and rules):
            message = "Abre una auditoría y guarda al menos una decisión antes de simular el impacto."
            self.status.set(message)
            self.log_operation(message)
            messagebox.showinfo("Impacto", message, parent=self)
            return
        ctx = self.context()
        self.start("Simulando el borrador guardado…",
                   lambda: backend.simular_impacto(index, ref, report, ctx, expected_rules=rules,
                                                   company_runtime=self.company_runtime),
                   lambda result: self.show_impact(result, ctx.output_dir / "impacto_tratamientos.json"),
                   cancellable=True, with_bar=True)

    def run_normalization(self):
        if not self.impact_path or self.finished:
            return
        manifest = self.report_ref.path.parent.parent / "manifest.json"
        impact_path, ctx = self.impact_path, self.context()
        self.start("Ejecutando normalización…",
                   lambda: backend.normalizar_auditoria(manifest, impact_path, ctx),
                   self.show_normalization, cancellable=True, with_bar=True)

    def show_normalization(self, path):
        report = json.loads(path.read_bytes())
        counts = report["counts"]
        self.normalizacion_dir = path.parent
        self.load_allowed = not report["quality_gate"]["blocked"]
        message = (f"Normalización terminada. {counts['written']:,} noticias admitidas · "
                   f"{counts['consolidated']:,} duplicados separados · "
                   f"{counts['excluded']:,} excluidas por calidad · cero pendientes.\n"
                   + ("Carga bloqueada: pérdida superior al 10 % o población vacía.\n" if not self.load_allowed else "")
                   + str(path.parent))
        self.log_operation(message)
        self.status.set(message.splitlines()[0])
        self.refresh_controls()
        messagebox.showinfo("Normalización terminada", message, parent=self)

    def run_prepare(self):
        if (self.finished or not self.rules or not self.report or not self.report["audit_complete"]
                or not self.impact_gate or self.impact_gate.get("blocked")):
            return
        index, ref, report, rules = self.index, self.report_ref, self.report, dict(self.rules)
        ctx = self.context()

        def prepared(result):
            if result.status == backend.Status.SUCCEEDED:
                self.reset_impact()
            self.show_load(result, "Preparación terminada", "Preparación no completada")
            self.refresh_controls()

        self.start("Preparando datos para FinBERT…",
                   lambda: backend.preparar_datos(index, ref, report, rules, ctx,
                                                  company_runtime=self.company_runtime),
                   prepared, cancellable=True, with_bar=True)

    def run_load(self):
        if not self.normalizacion_dir or not self.load_allowed or self.finished:
            return
        manifest = self.report_ref.path.parent.parent / "manifest.json"
        target = self.normalizacion_dir
        ctx = self.context()
        self.start("Cargando la revisión en DuckDB…",
                   lambda: backend.cargar_datos_validados(manifest, target, ctx),
                   self.show_load, cancellable=True, with_bar=True)

    def show_load(self, result, titulo="Carga a DuckDB terminada", fallo="Carga no completada"):
        if result.status != backend.Status.SUCCEEDED:
            message = "\n".join(result.blockers) or f"Operación {result.status}."
            self.status.set(message)
            self.log_operation(message)
            messagebox.showinfo(fallo, message, parent=self)
            return
        if len(result.artifacts) != 2:
            raise ValueError("La carga no devolvió sus dos productos verificados.")
        revision = json.loads(result.artifacts[1].path.read_bytes())
        counts = revision["counts"]
        message = (f"Revisión {revision['revision_id'][:12]} publicada. "
                   f"{counts['source_rows']:,} filas fuente · {counts['news']:,} noticias · "
                   f"{counts['assignments']:,} asignaciones · {counts['companies']:,} empresas.\n"
                   f"{result.artifacts[0].path}")
        self.log_operation(message)
        self.status.set(message.splitlines()[0])
        messagebox.showinfo(titulo, message, parent=self)

    def run_working_copy(self):
        ctx = self.context()

        def work():
            source = backend.base_duckdb_activa(ctx=ctx)
            path = backend._copiar_base_trabajo(source, ctx, "trabajo")
            return {"status": "complete", "parent_revision_id": source.parent.name,
                    "database_path": str(path)}

        def done(result):
            self.show_evaluation(result)
            messagebox.showinfo("Copia de trabajo", f"{result['database_path']}\n"
                                f"Revisión de origen: {result['parent_revision_id']}", parent=self)

        self.start("Comprobando y copiando la revisión activa…", work, done,
                   cancellable=True, with_bar=True)

    def run_load_sessions(self):
        db = self.existing_file("Copia de trabajo para cargar sesiones", RUNS, [("DuckDB", "*.duckdb")])
        if db is None:
            return
        csvp = self.existing_file("CSV de sesiones", filetypes=[("CSV", "*.csv")])
        if csvp is None:
            return
        ctx = self.context()
        self.start("Cargando sesiones…",
                   lambda: backend.poblar_news_sessions(db, csvp, ctx),
                   lambda r: messagebox.showinfo("Sesiones", f"{r['rows']:,} filas cargadas.", parent=self),
                   cancellable=True, with_bar=True)

    def run_import_prices(self):
        db = self.existing_file("Copia de trabajo para importar precios", RUNS, [("DuckDB", "*.duckdb")])
        if db is None:
            return
        csvp = self.existing_file("CSV de precios", filetypes=[("CSV", "*.csv")])
        if csvp is None:
            return
        revision = simpledialog.askstring("Importar precios", "Revisión de precios (price_revision del panel):",
                                          parent=self)
        if revision is None or not (revision := revision.strip()):
            return
        ctx = self.context()
        self.start("Importando precios…",
                   lambda: backend.importar_precios(db, csvp, ctx, price_revision=revision),
                   lambda r: messagebox.showinfo("Precios", f"{r['rows']:,} filas en la revisión {r['price_revision']}.", parent=self),
                   cancellable=True, with_bar=True)

    def run_sessions(self):
        path = self.existing_file("Base DuckDB para calendario", initial_db_dir(), [("DuckDB", "*.duckdb")])
        if path is None:
            return
        ctx = self.context()
        self.start("Asignando sesiones NYSE…",
                   lambda: backend.asignar_sesiones(path, ctx),
                   lambda result: messagebox.showinfo("Sesiones asignadas",
                       f"{result['rows']:,} noticias.\n{result['output']['path']}", parent=self),
                   cancellable=True, with_bar=True)

    def run_panel(self):
        path = self.existing_file("Base DuckDB para panel", initial_db_dir(), [("DuckDB", "*.duckdb")])
        if path is None:
            return
        mid = self.choose_measurement(path)
        if mid is None:
            return
        config_path = self.scientific_config("Decisiones de población, precios y agregación (D04/D06/D08)")
        if config_path is None:
            return
        ctx = self.context()
        self.start("Construyendo panel…",
                   lambda: backend.construir_panel(path, mid, ctx, config=backend.leer_config_cientifica(config_path)),
                   lambda r: messagebox.showinfo("Panel", f"{r['rows']:,} filas construidas.", parent=self),
                   cancellable=True, with_bar=True)

    def scientific_config(self, title):
        return self.existing_file(title, backend.PROJECT_ROOT, [("Configuración científica", "*.json")])

    def run_coverage(self):
        db = self.base_trabajo("Copia de trabajo para incorporar evidencia de cobertura")
        if db is None:
            return
        csv_path = self.existing_file("Cobertura por empresa y sesión con evidencia",
                                      filetypes=[("CSV", "*.csv")])
        if csv_path is None:
            return
        revision = simpledialog.askstring("Cobertura", "Revisión de la evidencia de cobertura:", parent=self)
        if not revision:
            return
        ctx = self.context()
        self.start("Importando evidencia de cobertura…", lambda: backend.importar_cobertura(db, Path(csv_path), revision, ctx),
                   self.show_evaluation, cancellable=True, with_bar=True)

    def run_dict(self):
        source = self.existing_file("Base DuckDB para diccionario", initial_db_dir(), [("DuckDB", "*.duckdb")])
        if source is None:
            return
        dpath = self.existing_file("Diccionario Loughran-McDonald (CSV)", filetypes=[("CSV", "*.csv")])
        if dpath is None:
            return
        ctx = self.context()
        self.start("Aplicando diccionario…",
                   lambda: backend.aplicar_sentimiento_diccionario(source, dpath, ctx),
                   self.show_dictionary,
                   cancellable=True, with_bar=True)

    def show_dictionary(self, result):
        message = (f"Diccionario aplicado. {result['assignments']:,} asignaciones. "
                   f"Palabras pos/neg: {result['positive_words']}/{result['negative_words']}.\n"
                   f"measurement_id: {result['measurement_id']}\n{result['database_path']}")
        self.show_text(self.impact, message)
        self.modules.set("Auditoría")
        self.tabs.set("Impacto")
        self.status.set(message.splitlines()[0])
        self.log_operation(message)
        messagebox.showinfo("Diccionario", message, parent=self)

    def show_evaluation(self, result):
        text = json.dumps(result, ensure_ascii=False, indent=2)
        self.show_text(self.impact, text)
        self.modules.set("Auditoría")
        self.tabs.set("Impacto")
        message = ("Evaluación bloqueada: consulta los motivos." if result.get("status") == "blocked" else
                   "Verificación incompleta: consulta los pendientes." if result.get("status") == "incomplete" else "Informe de evaluación guardado.")
        self.status.set(message)
        self.log_operation(message + " " + result.get("report_path", ""))

    def run_publish_stage(self):
        db = self.base_trabajo("Copia de trabajo que se publicará como revisión hija")
        if db is None:
            return
        fields = self.pedir_campos("Publicar revisión científica", [
            ("parent", "Identificador de la revisión padre activa"),
            ("stage", "Etapa: calendar, measurement o panel")])
        if not fields:
            return
        ctx = self.context()
        self.start("Verificando y publicando revisión hija…",
                   lambda: backend.publicar_revision_cientifica(db, fields["parent"], fields["stage"], ctx),
                   self.show_evaluation, cancellable=True, with_bar=True)

    def run_acceptance(self):
        ctx = self.context()
        self.start("Verificando casos de aceptación…", lambda: backend.ejecutar_aceptacion(ctx),
                   self.show_evaluation, cancellable=True, with_bar=True)

    def run_measurement_quality(self):
        db = self.base_trabajo("Base con las mediciones que se van a evaluar")
        if db is None:
            return
        ctx = self.context()
        self.start("Comprobando cobertura y calidad…", lambda: backend.evaluar_mediciones(db, None, ctx),
                   self.show_evaluation, cancellable=True, with_bar=True)

    def run_reference_batch(self):
        db = self.base_trabajo("Base para preparar una referencia opcional")
        if db is None:
            return
        fields = self.pedir_campos("Referencia opcional · sin predicciones ni precios", [
            ("protocol", "Revisión del protocolo"), ("phase", "Fase: pilot o evaluation"),
            ("limit", "Máximo de ítems"), ("seed", "Semilla entera")])
        if not fields:
            return
        ctx = self.context()
        self.start("Preparando tanda de referencia…",
                   lambda: backend.preparar_anotacion(db, fields["protocol"], fields["phase"],
                                                      int(fields["limit"]), int(fields["seed"]), ctx),
                   lambda ref: messagebox.showinfo("Referencia opcional", f"Plantilla y manifiesto en:\n{ref.path.parent}", parent=self),
                   cancellable=True, with_bar=True)

    def reference_inputs(self, title):
        db = self.base_trabajo(title)
        if db is None:
            return None
        manifest = filedialog.askopenfilename(parent=self, title="Manifiesto de la tanda de referencia",
                                              initialdir=RUNS, filetypes=[("JSON", "*.json")])
        return (db, Path(manifest)) if manifest else None

    def run_reference_import(self):
        inputs = self.reference_inputs("Copia de trabajo para importar referencias")
        if not inputs:
            return
        csv_path = filedialog.askopenfilename(parent=self, title="Plantilla CSV cumplimentada", filetypes=[("CSV", "*.csv")])
        if not csv_path:
            return
        evaluator = simpledialog.askstring("Referencia opcional", "Identificador del evaluador:", parent=self)
        if not evaluator:
            return
        db, manifest = inputs
        ctx = self.context()
        self.start("Validando e importando referencias…",
                   lambda: backend.importar_anotaciones(db, backend.abrir_tanda(manifest), Path(csv_path), evaluator, ctx),
                   lambda r: messagebox.showinfo("Referencias", f"{r['imported']} importadas; {r['omitted']} omitidas.", parent=self),
                   cancellable=True, with_bar=True)

    def run_reference_evaluation(self):
        inputs = self.reference_inputs("Base con referencias y mediciones")
        if not inputs:
            return
        fields = self.pedir_campos("Evaluación contra referencia opcional", [
            ("a", "Primer evaluador"), ("b", "Segundo evaluador"),
            ("ids", "Identificadores de medición, separados por comas")])
        if not fields:
            return
        db, manifest = inputs
        ctx = self.context()
        self.start("Evaluando referencias…",
                   lambda: backend.evaluar_anotaciones(db, backend.abrir_tanda(manifest),
                       (fields["a"], fields["b"]), [v.strip() for v in fields["ids"].split(",")], ctx),
                   self.show_evaluation, cancellable=True, with_bar=True)

    def run_analysis(self):
        path = self.existing_file("Base DuckDB para análisis", initial_db_dir(), [("DuckDB", "*.duckdb")])
        if path is None:
            return
        mid = self.choose_measurement(path)
        if mid is None:
            return
        config_path = self.scientific_config("Decisiones de estimación, controles y contraste (D10)")
        if config_path is None:
            return
        ctx = self.context()
        self.start("Analizando asociaciones…",
                   lambda: backend.analizar_asociaciones(path, mid, ctx, config=backend.leer_config_cientifica(config_path)),
                   self.show_evaluation, cancellable=True, with_bar=True)

    def run_ridge(self):
        path = self.existing_file("Base DuckDB para Ridge", initial_db_dir(), [("DuckDB", "*.duckdb")])
        if path is None:
            return
        mid = self.choose_measurement(path)
        if mid is None:
            return
        config_path = self.scientific_config("Activación, cortes temporales y selección de lambda (D11)")
        if config_path is None:
            return
        ctx = self.context()
        self.start("Entrenando Ridge…",
                   lambda: backend.entrenar_ridge(path, mid, ctx, config=backend.leer_config_cientifica(config_path)),
                   self.show_evaluation, cancellable=True, with_bar=True)

    def base_trabajo(self, titulo):
        seleccion = filedialog.askopenfilename(parent=self, title=titulo, initialdir=initial_db_dir(),
                                               filetypes=[("DuckDB", "*.duckdb")])
        if not seleccion:
            return None
        ruta = Path(seleccion)
        if not ruta.is_file():
            self.status.set(f"No existe la base de trabajo: {ruta}")
            return None
        return ruta

    def pedir_campos(self, titulo, campos):
        """Formulario modal mínimo para los metadatos de validación humana."""
        if self.finished:
            return None
        dialog = ctk.CTkToplevel(self)
        dialog.title(titulo)
        dialog.transient(self)
        dialog.grab_set()
        entries = {}
        for key, label in campos:
            ctk.CTkLabel(dialog, text=label, anchor="w").pack(fill="x", padx=12, pady=(10, 0))
            entry = ctk.CTkEntry(dialog, width=420)
            entry.pack(fill="x", padx=12)
            entries[key] = entry
        resultado = {}

        def aceptar():
            resultado.update({key: entry.get().strip() for key, entry in entries.items()})
            dialog.destroy()

        row = self.line(dialog)
        ctk.CTkButton(row, text="Aceptar", command=aceptar).pack(side="left", padx=6, pady=12)
        ctk.CTkButton(row, text="Cancelar", command=dialog.destroy).pack(side="left", padx=6)
        self.wait_window(dialog)
        return resultado if resultado and all(resultado.values()) else None

    def run_annotate(self):
        db = self.base_trabajo("Base de trabajo para anotar")
        if db is None:
            return
        campos = self.pedir_campos("Registrar anotación", [
            ("protocol_revision", "Revisión del protocolo"), ("round_id", "Ronda"),
            ("news_id", "news_id"), ("company_id", "company_id"),
            ("evaluator_id", "Evaluador"), ("label", "Etiqueta final"),
        ])
        if not campos:
            return
        ctx = self.context()

        def done(_):
            message = "Anotación registrada en la copia de trabajo."
            self.log_operation(message)
            self.status.set(message)
            messagebox.showinfo("Anotación", message, parent=self)

        self.start("Registrando anotación…",
                   lambda: backend.registrar_anotacion(
                       db, campos["protocol_revision"], campos["round_id"], campos["news_id"],
                       campos["company_id"], campos["evaluator_id"], campos["label"], ctx),
                   done)

    def run_adjudicate(self):
        db = self.base_trabajo("Base de trabajo para adjudicar")
        if db is None:
            return
        campos = self.pedir_campos("Adjudicar desacuerdo", [
            ("protocol_revision", "Revisión del protocolo"), ("round_id", "Ronda"),
            ("news_id", "news_id"), ("company_id", "company_id"),
            ("final_label", "Etiqueta adjudicada"), ("reason", "Motivo"),
        ])
        if not campos:
            return
        ctx = self.context()

        def done(_):
            message = "Desacuerdo adjudicado en la copia de trabajo."
            self.log_operation(message)
            self.status.set(message)
            messagebox.showinfo("Adjudicación", message, parent=self)

        self.start("Adjudicando desacuerdo…",
                   lambda: backend.adjudicar(
                       db, campos["protocol_revision"], campos["round_id"], campos["news_id"],
                       campos["company_id"], campos["final_label"], campos["reason"], ctx),
                   done)

    def choose_measurement(self, path):
        try:
            measurements = backend.listar_mediciones(Path(path))
        except Exception as error:
            message = f"No se pudieron leer las mediciones de la base: {type(error).__name__}: {error}"
            self.status.set(message)
            self.log_operation(message)
            messagebox.showerror("Mediciones", message, parent=self)
            return None
        if not measurements:
            messagebox.showinfo("Mediciones", "La base no contiene mediciones.", parent=self)
            return None
        if len(measurements) == 1:
            return measurements[0][0]
        value = simpledialog.askstring("Seleccionar medición", "Identificador de la medición:\n" +
                                       "\n".join(f"{mid} ({system})" for mid, system in measurements), parent=self)
        if value and value.strip() in {mid for mid, _ in measurements}:
            return value.strip()
        if value:
            messagebox.showerror("Mediciones", "Identificador de medición desconocido.", parent=self)
        return None

    def export_sentiment(self):
        source = self.existing_file("Base con resultados de sentimiento para exportar", initial_db_dir(), [("DuckDB", "*.duckdb")])
        if source is None:
            return
        mid = self.choose_measurement(source)
        if mid is None:
            return
        target = filedialog.asksaveasfilename(parent=self, title="Guardar resultados", defaultextension=".csv",
                                             filetypes=[("CSV", "*.csv")])
        if target:
            self.start("Exportando resultados…",
                       lambda: backend.exportar_sentimiento(source, Path(target), measurement_id=mid),
                       lambda result: messagebox.showinfo("Exportación terminada",
                           f"{result['rows']:,} resultados guardados en {result['path']}", parent=self))

    def open_sentiment(self):
        path = self.existing_file("Abrir resultados de sentimiento", initial_db_dir(), [("DuckDB", "*.duckdb")])
        if path is None:
            return
        mid = self.choose_measurement(path)
        if mid is None:
            return
        self.start("Leyendo resultados guardados…",
                   lambda: backend.consultar_sentimiento(path, mid),
                   lambda result: self.show_sentiment(result, leer=True))

    def run_sentiment(self):
        if self.finished:
            return
        use_active = messagebox.askyesnocancel(
            "Base para FinBERT", "¿Usar la revisión activa?\nPulsa No para elegir otra base o una copia de trabajo.",
            default=messagebox.YES, parent=self)
        if use_active is None:
            return
        path = None
        if not use_active:
            path = self.existing_file("Base DuckDB para FinBERT", RUNS, [("DuckDB", "*.duckdb")])
            if path is None:
                return
        revision = simpledialog.askstring("FinBERT", "Revisión de ProsusAI/finbert:",
                                          initialvalue=FINBERT_STUDY_REVISION, parent=self)
        if revision is None or not (revision := revision.strip()):
            return
        ctx = self.context()

        def work():
            db_path = backend.base_duckdb_activa(ctx=ctx) if use_active else path
            return backend.aplicar_sentimiento_finbert(db_path, ctx=ctx, model_revision=revision)

        self.start("Aplicando FinBERT…", work,
                   self.show_sentiment, cancellable=True, with_bar=True)

    def show_sentiment(self, result, leer=False):
        titulo = "Resultados guardados" if leer else "Sentimiento aplicado"
        message = (titulo + ". " + str(result.get("news", 0)) + " noticias. "
                   + str(result.get("assignments", 0)) + " asignaciones. modelo " + str(result.get("model"))
                   + " . dispositivo " + str(result.get("device")) + ". measurement_id: "
                   + str(result.get("measurement_id")) + "\n" + result["database_path"])
        lexical = result.get("system") == "loughran_mcdonald"
        labels = {"positive": "Positivas", "negative": "Negativas", "neutral": "Neutras", None: "Sin puntuar"}
        lines = [message, "", "Resultados por titular" if result.get("by_title")
                 else "Resultados por asignación empresarial"]
        if result.get("unscored_titles"):
            lines[1:1] = [f"Titulares no puntuables: {result['unscored_titles']:,} · sin etiqueta ni probabilidades; motivo conservado en la exportación."]
        if quality := result.get("quality"):
            signals = ", ".join(f"{name.replace('_', ' ')}: {count:,}"
                                for name, count in quality["language_signals"].items())
            lines[1:1] = [f"Titulares truncados: {quality['truncated_titles']:,} · Idioma: {signals}"]
        if coverage := result.get("coverage"):
            lines[1:1] = [
                f"Base: {coverage['news_total']:,} noticias · {coverage['news_eligible']:,} aptas "
                f"· {coverage['news_without_accepted_link']:,} sin vínculo aceptado "
                f"· {coverage['news_without_title']:,} sin titular."
            ]
        total = sum(result.get("distribution", {}).values())
        for label, count in result.get("distribution", {}).items():
            lines.append(f"{labels.get(label, label)} · {count:,} · {count / total:.1%}" if total else label)
        lines.extend(["", "Ejemplos de titulares",
                      "Frecuencias léxicas por término" if lexical else "Probabilidades FinBERT por clase"])
        for title, label, positive, negative, neutral in result.get("examples", []):
            if label is None or any(value is None for value in (positive, negative, neutral)):
                lines.append(f"{title}\nSin puntuar · valores no disponibles")
            elif lexical:
                lines.append(f"{title}\n{label} · términos positivos {positive:.1%} · "
                             f"términos negativos {negative:.1%} · otros términos {neutral:.1%}")
            else:
                lines.append(f"{title}\n{label} · positiva {positive:.1%} · negativa {negative:.1%} · neutra {neutral:.1%}")
        self.show_text(self.impact, "\n".join(lines))
        self.modules.set("Auditoría")
        self.tabs.set("Impacto")
        self.log_operation(message)
        self.status.set(message.splitlines()[0])
        self.refresh_controls()
        messagebox.showinfo(titulo, message, parent=self)

    def show_impact(self, result, path):
        self.reset_impact()
        self.impact_path = path
        gate = result["quality_gate"]
        self.impact_gate = gate
        self.refresh_controls()
        rate = f"{gate['exclusion_rate']:.2%}" if gate["exclusion_rate"] is not None else "sin población"
        lines = ["Mitigaciones ejecutadas en orden · resultado para revisar",
                 "1. Limpieza y revalidación del titular",
                 "2. Separación de duplicados exactos",
                 "3. Identificación empresarial y resolución con Qwen",
                 "4. Validación de ticker histórico, tiempo y decisiones",
                 "5. Control final antes de DuckDB", "",
                 f"{result['baseline_count']:,} filas interpretadas",
                 f"{result['consolidated_count']:,} copias exactas separadas (fuera del porcentaje)",
                 f"{gate['unique_count']:,} noticias únicas",
                 f"{result['kept_count']:,} admitidas · cero pendientes",
                 f"{result['excluded_unique_count']:,} excluidas por calidad · {rate}",
                 f"{result['changed_text']:,} titulares normalizados (incluye copias)", "",
                 ("CARGA BLOQUEADA · pérdida superior al 10 % o población vacía. Revisa las decisiones y las causas."
                  if gate["blocked"] else "Umbral superado correctamente · puedes normalizar y después cargar."),
                 "La normalización conserva las exclusiones fuera de DuckDB, con sus motivos.",
                 "Los rechazos estructurales se contabilizan aparte: " + str(result["structural_rejects_outside_baseline"]),
                 "", "Motivos de exclusión (pueden solaparse)"]
        reason_names = {"title_missing": "Titular vacío", "text_unrecoverable": "Texto irrecuperable",
                        "temporal_unresolved": "Disponibilidad temporal sin resolver",
                        "company_unresolved": "Vínculo empresarial sin resolver", "no_candidate": "Sin empresa candidata",
                        "role_unresolved": "Qwen se abstuvo o no pasó los controles",
                        "catalog_listing_unverified": "Sin ticker histórico verificado",
                        "catalog_listing_ambiguous": "Varias cotizaciones históricas posibles",
                        "date_unresolved": "Fecha sin resolver",
                        "coverage_restriction_unresolved": "Restricción de cobertura sin resolver"}
        lines.extend(f"{reason_names.get(reason, reason)} · {count:,}" for reason, count in result["reasons"].items())
        if company := result.get("company_disambiguation"):
            lines += ["", f"Catálogo {company['catalog_version']} · {company['examined']:,} titulares examinados",
                      f"{company['queried']:,} consultas a Qwen · {company['proposed_by_model']:,} vínculos con ticker resueltos por el modelo",
                      "La resolución automática del modelo supera controles de formato y evidencia; no garantiza acierto semántico."]
        lines += ["", "Pérdida por ticker observado, fuente y año",
                  "El ticker original es una referencia sin verificar; las filas sin ticker forman un grupo desconocido.",
                  "Informativa: una pérdida concentrada no bloquea la carga por sí sola.",
                  "Selecciona las empresas por calidad y cobertura antes de calcular correlaciones."]
        for group in result["by_company_source_period"]:
            label = " / ".join(str(group.get(k) or "desconocido") for k in ("ticker", "source", "year"))
            lines.append(f"{label} · {group['excluded_count']:,}/{group['unique_count']:,} excluidas · {group['exclusion_rate']:.1%}")
        if result["strata_truncated"]:
            lines.append("Se muestran 50 grupos. El desglose completo está en " + result["groups_ref"]["path"])
        self.show_text(self.impact, "\n".join(lines))
        self.modules.set("Auditoría")
        self.tabs.set("Impacto")
        self.status.set("Mitigaciones terminadas. Revisa el impacto antes de normalizar.")


def create_window():
    return TfmWindow()


def verificar_interfaz():
    """Contratos de callbacks sin abrir una ventana ni iniciar llama.cpp."""
    from types import SimpleNamespace
    from unittest.mock import patch

    logs, scheduled = [], []
    widget = SimpleNamespace(stop=lambda: None, pack_forget=lambda: None, configure=lambda **kw: None)
    window = SimpleNamespace(status=SimpleNamespace(set=logs.append), log_operation=logs.append,
                             events=Queue(), cancel_event=Event(), audit_bar=widget, cancel=widget,
                             closing=False, refresh_controls=lambda: None, poll=lambda: None,
                             after=lambda *args: scheduled.append(args), impact_path="impacto-anterior")
    with patch.object(messagebox, "showinfo"), patch.object(messagebox, "showerror"):
        for state in (backend.Status.FAILED, backend.Status.CANCELLED, backend.Status.BLOCKED):
            TfmWindow.show_load(window, backend.StageResult("test", state, blockers=("motivo original",)))
        assert len(logs) == 6 and set(logs) == {"motivo original"}
        def broken_callback(_):
            raise ValueError("fallo de presentación")
        window.finished = broken_callback
        window.events.put(("done", None))
        TfmWindow.poll(window)
        assert scheduled and window.finished is None
        assert "fallo de presentación" in logs[-1]
        window.events.put(("error", "fallo transitorio"))
        TfmWindow.poll(window)
        assert window.impact_path == "impacto-anterior", "Un error no debe descartar el impacto vigente"

        states = {}
        def state_widget(name):
            return SimpleNamespace(configure=lambda **kw: states.setdefault(name, []).append(kw["state"]))
        ui = SimpleNamespace(
            finished=False, controls=[state_widget("control")], scope=SimpleNamespace(get=lambda: "Completo"),
            parent_hash=state_widget("parent_hash"), parent_path=state_widget("parent_path"),
            sample_method=state_widget("sample_method"), save=state_widget("save"), action=state_widget("action"),
            simulate=state_widget("simulate"), review_impact=state_widget("review_impact"),
            normalize=state_widget("normalize"), load_base=state_widget("load_base"),
            prepare_base=state_widget("prepare_base"), report=None, rules={}, impact_path=None,
            normalizacion_dir=None, load_allowed=False, impact_gate=None, selected_code="TITLE_MISSING",
            decision_codes=["TITLE_MISSING"])
        TfmWindow.refresh_controls(ui)
        assert states["review_impact"] == ["disabled"], "Revisar impacto debe estar bloqueado sin auditoría"
        ui.report = {"audit_complete": True}
        ui.rules = {"TITLE_MISSING": {"action": "keep_and_flag"}}
        ui.impact_path, ui.normalizacion_dir, ui.load_allowed = object(), object(), True
        ui.impact_gate = {"blocked": False}
        TfmWindow.refresh_controls(ui)
        assert states["review_impact"][-1] == "normal"
        assert states["load_base"][-1] == "normal" and states["prepare_base"][-1] == "normal"

        def forbidden(*args, **kwargs):
            raise AssertionError("No debe ejecutarse en esta ruta")
        unready = SimpleNamespace(index=None, report_ref=None, report=None, rules={},
                                  status=SimpleNamespace(set=logs.append), log_operation=logs.append,
                                  reset_impact=forbidden, start=forbidden)
        TfmWindow.simulate_impact(unready)
        assert "auditoría" in logs[-1]
        started, callbacks = [], []
        def capture_start(label, work, done, *args, **kwargs):
            started.append(label)
            callbacks.append(done)
        ready = SimpleNamespace(index=object(), report_ref=object(), report={"audit_complete": True},
                                finished=False, rules={"TITLE_MISSING": {}}, impact_gate={"blocked": False},
                                context=lambda: object(), company_runtime=object(), reset_impact=forbidden,
                                start=capture_start)
        TfmWindow.simulate_impact(ready)
        TfmWindow.run_prepare(ready)
        assert started == ["Simulando el borrador guardado…", "Preparando datos para FinBERT…"], \
            "El impacto vigente no debe limpiarse antes de iniciar la operación"
        effects = []
        ready.reset_impact = lambda: effects.append("reset")
        ready.show_load = lambda result, titulo, fallo: effects.append(("load", result.status, titulo))
        ready.refresh_controls = lambda: effects.append("refresh")
        callbacks[-1](backend.StageResult("prep", backend.Status.SUCCEEDED))
        assert effects == ["reset", ("load", backend.Status.SUCCEEDED, "Preparación terminada"), "refresh"], \
            "La preparación exitosa debe limpiar, mostrar y refrescar los controles"
        with patch.object(backend, "listar_mediciones", side_effect=FileNotFoundError("base.duckdb")):
            assert TfmWindow.choose_measurement(window, "base.duckdb") is None
        assert "No se pudieron leer las mediciones" in logs[-1]
        source = Path("publicada.duckdb")
        working = Path("trabajo.duckdb")
        price_file = Path("precios.csv")
        scientific = SimpleNamespace(context=lambda: object(), show_evaluation=lambda result: None,
                                     start=lambda label, work, done, **kwargs: work())
        with (patch.object(backend, "base_duckdb_activa", return_value=source),
              patch.object(backend, "_copiar_base_trabajo", return_value=working) as copy):
            TfmWindow.run_working_copy(scientific)
            assert copy.call_args.args[0] == source
        scientific.existing_file = lambda *args, **kwargs: price_file if "CSV" in args[0] else working
        with (patch.object(simpledialog, "askstring", return_value="  yahoo-T154  "),
              patch.object(backend, "importar_precios") as import_prices):
            TfmWindow.run_import_prices(scientific)
            assert import_prices.call_args.args[:2] == (working, price_file)
            assert import_prices.call_args.kwargs["price_revision"] == "yahoo-T154"
        scientific.finished = None
        scientific.show_sentiment = lambda result: None
        for action in (TfmWindow.open_sentiment, TfmWindow.export_sentiment):
            with patch.object(scientific, "existing_file", return_value=None) as choose_database:
                action(scientific)
                title = choose_database.call_args.args[0]
                assert "sentimiento" in title.lower() and "FinBERT" not in title
        pinned_revision = "0bc2ac10dda6929bcb1f77ccc43c7ec5c424f031"
        with (patch.object(messagebox, "askyesnocancel", return_value=False),
              patch.object(simpledialog, "askstring", return_value=pinned_revision) as revision_dialog,
              patch.object(backend, "base_duckdb_activa", side_effect=AssertionError("Debe usar la base seleccionada")),
              patch.object(backend, "aplicar_sentimiento_finbert") as apply_finbert):
            TfmWindow.run_sentiment(scientific)
            assert revision_dialog.call_args.kwargs["initialvalue"] == pinned_revision
            assert apply_finbert.call_args.args == (working,)
            assert apply_finbert.call_args.kwargs["model_revision"] == pinned_revision
        rendered, selected = [], []
        presentation = SimpleNamespace(
            impact=object(), show_text=lambda _, text: rendered.append(text),
            modules=SimpleNamespace(set=selected.append), tabs=SimpleNamespace(set=selected.append),
            status=SimpleNamespace(set=logs.append), log_operation=logs.append)
        TfmWindow.show_evaluation(presentation, {"status": "blocked", "blockers": ["referencia incompleta"],
                                                 "metrics": None, "report_path": "informe.json"})
        assert selected == ["Auditoría", "Impacto"]
        assert json.loads(rendered[0])["metrics"] is None
        assert "bloqueada" in logs[-2]
        pending = []
        detail = SimpleNamespace(detail_filters=object(), detail_token=1, index=object(), finished=None)
        def begin_page(_, work, done):
            if detail.finished:
                return
            detail.finished = done
            pending.append(done)
        detail.start = begin_page
        detail.show_detail_page = lambda page, token: pending.append((page, token))
        TfmWindow.load_detail_page(detail, 50)
        first_token = detail.detail_token
        TfmWindow.load_detail_page(detail, 50)
        assert detail.detail_token == first_token and len(pending) == 1, "El doble clic invalida la consulta activa"
        pending[0]("pagina")
        assert pending[-1] == ("pagina", first_token)
        dictionary = {"assignments": 4, "positive_words": 2, "negative_words": 3,
                      "measurement_id": "medicion-lm", "database_path": "C:/salida/diccionario.duckdb"}
        with patch.object(messagebox, "showinfo") as info:
            TfmWindow.show_dictionary(presentation, dictionary)
        assert dictionary["measurement_id"] in rendered[-1] and dictionary["database_path"] in rendered[-1]
        assert dictionary["measurement_id"] in info.call_args.args[1]
        assert dictionary["database_path"] in logs[-1]
        sentiment_screen = SimpleNamespace(
            impact=object(), show_text=lambda _, text: rendered.append(text),
            modules=SimpleNamespace(set=selected.append), tabs=SimpleNamespace(set=selected.append),
            status=SimpleNamespace(set=logs.append), log_operation=logs.append,
            refresh_controls=lambda: None)
        lexical = {"system": "loughran_mcdonald", "measurement_id": "lm", "database_path": "lm.duckdb",
                   "by_title": True, "distribution": {"positive": 1},
                   "examples": [("profit and four other words", "positive", 0.2, 0.0, 0.8)]}
        TfmWindow.show_sentiment(sentiment_screen, lexical, leer=True)
        assert "Frecuencias léxicas" in rendered[-1] and "otros términos 80.0%" in rendered[-1]
        assert "neutra 80.0%" not in rendered[-1]
        legacy = {"system": "finbert", "measurement_id": "legacy", "database_path": "legacy.duckdb",
                  "by_title": False, "distribution": {None: 1},
                  "examples": [("No puntuable", None, None, None, None)]}
        TfmWindow.show_sentiment(sentiment_screen, legacy, leer=True)
        assert "Sin puntuar" in rendered[-1] and "None" not in rendered[-1].split("Ejemplos de titulares")[-1]
        assert "neutra 0.0%" not in rendered[-1]

        lifecycle = []
        audit_report = {"scope": "full", "audit_complete": True, "audit_id": "auditoria-b",
                        "counts": {"records_parsed": 1, "records_rejected": 0}}
        audit_rules = {"TITLE_MISSING": {"action": "keep_and_flag"}}
        label = SimpleNamespace(configure=lambda **kw: None)
        audit_screen = SimpleNamespace(
            detail_window=SimpleNamespace(winfo_exists=lambda: True, destroy=lambda: lifecycle.append("closed")),
            detail_token=3, detail_page="filas-a", detail_filters="filtros-a",
            reset_impact=lambda: None, populate_issue_overview=lambda: None,
            decision_summary=label, issue_title=label, issue_facts=label, strategy=label,
            action=SimpleNamespace(configure=lambda **kw: None, set=lambda value: None),
            decision_codes=["TITLE_MISSING"], status=SimpleNamespace(set=logs.append),
            log_operation=logs.append, tabs=SimpleNamespace(set=selected.append))
        audit_screen.refresh_controls = lambda: lifecycle.append((audit_screen.report["audit_id"], bool(audit_screen.rules)))
        TfmWindow.display_audit(audit_screen, ("index-b", "ref-b", audit_report, audit_rules, "", {}))
        assert lifecycle == ["closed", ("auditoria-b", True)]
        assert audit_screen.detail_token == 4 and audit_screen.detail_window is None
        assert audit_screen.detail_page is None and audit_screen.detail_filters is None
    print("Comprobaciones de callbacks de interfaz superadas.")


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--verificar-ui"]:
        verificar_interfaz()
    else:
        create_window().mainloop()
