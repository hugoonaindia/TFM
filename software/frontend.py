# /// script
# requires-python = "==3.14.7"
# dependencies = ["customtkinter==5.2.2", "duckdb==2.0.0", "pytz==2026.6"]
# ///
"""Interfaz local de la aplicación del TFM."""

import json
from datetime import datetime
from pathlib import Path
from queue import Empty, Queue
from threading import Event, Thread
from tkinter import filedialog, messagebox, ttk
from uuid import uuid4

import customtkinter as ctk

import backend


RUNS = backend.PROJECT_ROOT / "output" / "runs"
FNSPID_HASH = "5d4c018036bd82ca821da71b7a9c0c7db3289642e0fc6f897ea69f4a0c5135c3"
CSV_DATA_DIR = backend.DATA_DIR
FNSPID_CSV = CSV_DATA_DIR / "All_external.csv"
ACTIONS = {
    "keep_and_flag": "Conservar y marcar",
    "pending_review": "Dejar pendiente de revisión",
    "exclude_scope": "Excluir del alcance indicado",
    "deduplicate_exact": "Borrar duplicados",
    "normalize_text_copy": "Normalizar una copia",
    "verify_publication_time": "Verificar hora en la fuente",
    "use_documented_day_end": "Asignar tras el fin del día",
    "keep_sentiment_pending_time": "Conservar para sentimiento",
    "resolve_company_from_title": "Proponer empresa desde el titular",
    "disambiguate_company_llama": "Identificar empresa y ticker automáticamente",
    "manual_company_assignment": "Asignar empresa con evidencia",
}

ISSUE_ACTION_NAMES = {
    "TICKER_MISSING": {
        "resolve_company_from_title": "Proponer empresa desde el titular · validar catálogo",
        "manual_company_assignment": "Asignar empresa con evidencia verificable",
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
    return ISSUE_ACTION_NAMES.get(code, {}).get(action, ACTIONS[action])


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
        self.selected_code = None
        self.normalizacion_dir = None
        self.controls = []
        self.action_values = {}
        self.detail_window = None
        self.detail_page = None
        self.detail_filters = None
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

    def build(self):
        ctk.CTkLabel(self, text="TFM · Noticias y mercado", font=ctk.CTkFont(size=24, weight="bold")).pack(
            anchor="w", padx=22, pady=(12, 0),
        )
        self.modules = ctk.CTkTabview(self, anchor="nw")
        self.modules.pack(fill="both", expand=True, padx=16, pady=(0, 10))
        audit = self.modules.add("Auditoría")
        for title, description in (
            ("Noticias y tickers", "Vincular noticias con empresas y preparar su cruce con sesiones y precios."),
            ("Modelos", "Puntuar sentimiento y evaluar modelos. Entrenar solo en las etapas que lo contemplen."),
            ("Asociaciones", "Analizar la relación entre las noticias, el sentimiento y los rendimientos."),
            ("Resultados", "Consultar los resultados de los análisis del TFM."),
        ):
            page = self.modules.add(title)
            ctk.CTkLabel(page, text=title, font=ctk.CTkFont(size=22, weight="bold")).pack(anchor="w", padx=20, pady=(22, 4))
            ctk.CTkLabel(page, text=description, wraplength=670, justify="left").pack(anchor="w", padx=20)
            ctk.CTkLabel(page, text="Pendiente de implementación").pack(anchor="w", padx=20, pady=12)
        self.modules.set("Auditoría")
        self.build_audit(audit)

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
        self.simulate = self.button(row, "Simular impacto", self.simulate_impact)
        self.normalize = self.button(row, "Ejecutar normalización", self.run_normalization)
        self.load_base = self.button(row, "Cargar a DuckDB", self.run_load)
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
        self.button(row, "Revisar impacto", self.open_impact)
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
        self.normalize.configure(state=state if self.impact_path and self.report["audit_complete"] else "disabled")
        self.load_base.configure(state=state if self.normalizacion_dir else "disabled")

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
        if known:
            scope, name = known
        else:
            name = path.name
        self.scope.set("Muestra")
        self.scope_changed(None)
        for field, value in (
            (self.parent_hash, FNSPID_HASH if known and scope == "Muestra" else ""),
            (self.sample_method, f"Primeros {name} del original; muestra técnica no aleatoria"
             if known and scope == "Muestra" else ""),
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
            if kind == "error":
                self.status.set(payload)
                self.log_operation(f"Operación interrumpida: {payload}")
                messagebox.showerror("Operación interrumpida", payload, parent=self)
            else:
                done(payload)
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
        path = filedialog.askopenfilename(initialdir=RUNS, filetypes=[("Manifiesto JSON", "*.json")])
        if path:
            self.open_audit(Path(path))

    def open_audit(self, path):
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
        if code == "TICKER_MISSING":
            options.pop("disambiguate_company_llama", None)
        rule = self.rules.get(code)
        self.action_values = {}
        labels = []
        for action in [recommended, *(item for item in options if item != recommended)]:
            label = action_name(code, action) + (" · recomendada" if action == recommended else "")
            self.action_values[label] = action
            labels.append(label)
        labels.append("Sin decisión")
        self.action.configure(values=labels)
        selected = next((label for label, action in self.action_values.items()
                         if rule and action == rule["action"]), None)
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
        self.detail_previous = ctk.CTkButton(row, text="Anterior", width=110,
                                             command=lambda: self.load_detail_page(self.detail_page.offset - self.detail_page.limit))
        self.detail_previous.pack(side="left", padx=4)
        self.detail_next = ctk.CTkButton(row, text="Siguiente", width=110,
                                         command=lambda: self.load_detail_page(self.detail_page.offset + self.detail_page.limit))
        self.detail_next.pack(side="left", padx=4)
        self.detail_previous.configure(state="disabled")
        self.detail_next.configure(state="disabled")
        self.detail_status = ctk.CTkLabel(row, text="Cargando…", anchor="w")
        self.detail_status.pack(side="left", padx=8)
        self.detail_evidence = ctk.CTkTextbox(window, wrap="word", height=140, state="disabled")
        self.detail_evidence.pack(fill="x", padx=10, pady=(0, 10))
        self.load_detail_page(0)

    def load_detail_page(self, offset):
        index, filters = self.index, self.detail_filters
        self.start("Consultando las filas de esta incidencia…",
                   lambda: backend.consultar_incidencias(index, filters, offset, 50),
                   self.show_detail_page)

    def show_detail_page(self, page):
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
        self.normalizacion_dir = None
        self.normalize.configure(state="disabled")
        self.show_text(self.impact, "Guarda tus decisiones y pulsa Simular impacto para revisar el borrador vigente.")

    def simulate_impact(self):
        index, ref, report, ctx = self.index, self.report_ref, self.report, self.context()
        rules = self.rules
        self.reset_impact()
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
        message = (f"Normalización terminada. {counts['rows']:,} filas · "
                   f"{counts['consolidated']:,} duplicados separados · "
                   f"{counts['pending_rows']:,} con revisión pendiente.\n{path.parent}")
        self.log_operation(message)
        self.status.set(message.splitlines()[0])
        self.refresh_controls()
        messagebox.showinfo("Normalización terminada", message, parent=self)

    def run_load(self):
        if not self.normalizacion_dir or self.finished:
            return
        manifest = self.report_ref.path.parent.parent / "manifest.json"
        target = self.normalizacion_dir
        ctx = self.context()
        self.start("Cargando la revisión en DuckDB…",
                   lambda: backend.cargar_datos_validados(manifest, target, ctx),
                   self.show_load, cancellable=True, with_bar=True)

    def show_load(self, result):
        revision = json.loads(result.artifacts[1].path.read_bytes())
        counts = revision["counts"]
        message = (f"Revisión {revision['revision_id'][:12]} publicada. "
                   f"{counts['source_rows']:,} filas fuente · {counts['news']:,} noticias · "
                   f"{counts['assignments']:,} asignaciones · {counts['companies']:,} empresas.\n"
                   f"{result.artifacts[0].path}")
        self.log_operation(message)
        self.status.set(message.splitlines()[0])
        messagebox.showinfo("Carga a DuckDB terminada", message, parent=self)

    def show_impact(self, result, path):
        self.impact_path = path
        self.refresh_controls()
        labels = {"sentiment": "Sentimiento", "temporal": "Asignación temporal", "assignment": "Panel por empresa"}
        assessment = result["impact_assessment"]
        impact_lines = ["\nImpacto y riesgo de sesgo de selección"]
        names = {"plan": "Borrador completo", "consolidation": "Consolidación exacta", **labels}
        for key, metric in assessment["metrics"].items():
            level = metric["level"]
            name = names.get(key, key)
            if level is None:
                impact_lines.append(f"{name} · Sin datos para evaluar")
                continue
            detail = f"{name} · {level.upper()} · {metric['rate']:.1%} de filas afectadas"
            if group := metric["group"]:
                dimension = {"ticker": "ticker", "source": "fuente", "year": "año"}[group["dimension"]]
                detail += (f" · Mayor diferencia: {metric['largest_gap'] * 100:.1f} puntos en "
                           f"{dimension} {group['value'] if group['value'] is not None else '(desconocido)'} "
                           f"({group['affected']:,}/{group['size']:,} filas)")
            if not metric["eligible_groups"]:
                detail += " · Sin grupos con tamaño suficiente para comparar"
            if metric["fully_affected_small_groups"]:
                detail += f" · {metric['fully_affected_small_groups']:,} grupos pequeños con todas sus filas afectadas"
            impact_lines.append(detail)
        thresholds = " / ".join(f"{value:.0%}" for value in assessment["thresholds"])
        impact_lines += [
            f"Umbrales orientativos: {thresholds}. Se usa el mayor valor entre proporción afectada y diferencia con un grupo.",
            f"Comparación por grupos desde {assessment['min_group_rows']} filas. La escala no estima cuánto se sesgará el resultado.",
            "La eliminación de columnas no forma parte del tratamiento actual. Las marcas por sí solas no quitan filas.",
        ]
        if assessment["coverage_uncertain"]:
            impact_lines.append("El efecto de los intervalos de cobertura queda sin clasificar por filas.")
        lines = [f"Ejecución {result['audit_id']}", f"Borrador {result['plan_draft_sha256'][:12]}",
                 "Alcance: auditoría completa del archivo" if result["audit_complete"] else
                 "Alcance: auditoría parcial o muestral; cifras limitadas a los registros auditados.",
                 *impact_lines,
                 "\nFilas interpretadas y efecto incremental del borrador",
                 f"{result['baseline_count']:,} filas interpretadas",
                 f"{result['kept_count']:,} sin exclusión ni revisión añadida por el borrador",
                 f"{result['excluded_count']:,} con exclusión en algún alcance o consolidación",
                 f"{result['pending_count']:,} pendientes sin exclusión",
                 f"{result['marked_kept_count']:,} conservadas con marca del borrador",
                 f"{result['overlap_count']:,} alcanzadas por varias reglas",
                 f"{result['consolidated_count']:,} copias exactas a consolidar",
                 f"{result['normalization_pending_count']:,} con normalización pendiente de revalidación",
                 "\nExclusiones por alcance, descontadas las copias consolidadas"]
        if company := result.get("company_disambiguation"):
            candidates = company["candidate_counts"]
            lines[:0] = [
                "Propuestas de vínculo empresarial",
                f"{candidates['none']:,} sin candidata · {candidates['one']:,} con una · "
                f"{candidates['multiple']:,} con varias",
                f"{company['examined']:,} filas revisadas · {company['queried']:,} consultadas con Qwen3",
                f"{result.get('company_assigned_count', 0):,} resueltas por catálogo sin revisión",
                f"{company['proposed']:,} propuestas de ticker · {company['pending']:,} pendientes",
                f"{company['proposed_by_model']:,} propuestas de ticker tras consultar el modelo",
                f"Catálogo {company['catalog_version']} · {company['artifact']}",
                *(f"Fila {item['ordinal']} · {item['company_id']} · "
                  f"{item['ticker'] or 'ticker histórico pendiente'}"
                  + (f" (símbolos de referencia: {', '.join(item.get('reference_tickers', []))})"
                     if not item["ticker"] and item.get("reference_tickers") else "")
                  + f" · {item['evidence']}"
                  for item in company["examples"]),
                "",
            ]
        lines.extend(f"{labels[scope]} · {count:,}" for scope, count in result["per_scope_counts"].items())
        if result["temporal_review_count"]:
            lines.append(f"{result['temporal_review_count']:,} filas con mitigación temporal pendiente. "
                         "La simulación aún no asigna sesiones.")
        if any(rule["action"] == "use_documented_day_end" for rule in result["per_rule_counts"].values()):
            lines.append(f"{result['day_end_calendar_candidates']:,} candidatas con día calendario interpretable. "
                         "La fecha fiable, la zona de referencia y el calendario requieren confirmación.")
        lines.extend(["Una exclusión por alcance puede conservar la fila para otros usos. La aptitud previa no se evalúa aquí.",
                      "\nFilas distintas alcanzadas por cada regla"])
        for code, detail in result["per_rule_counts"].items():
            rejected = detail["already_rejected_count"]
            suffix = f" · {rejected:,} rechazos previos fuera de la simulación" if rejected else ""
            lines.append(f"{code} · {detail['matched_count']:,} · {action_name(code, detail['action'])}{suffix}")
        if coverage := result["coverage"]:
            lines.append(f"\nCobertura · {coverage['intervals']:,} intervalos alcanzados · {ACTIONS[coverage['action']]}. "
                         "Impacto en sesiones y filas pendiente.")
        lines.append("\nEstratos afectados · ticker / etiqueta de origen / año")
        for item in result["by_company_source_period"]:
            name = " / ".join(str(item[dim] or "desconocido") for dim in ("ticker", "source", "year"))
            lines.append(f"{name} · {item['excluded_count']:,} con exclusión o consolidación · "
                         f"{item['pending_count']:,} pendientes / {item['baseline_count']:,} filas")
        if result["strata_truncated"]:
            lines.append("Vista limitada a los 50 estratos con mayor impacto.")
        if result["examples"]:
            lines.append("\nEjemplos · ordinales " + ", ".join(str(item["ordinal"]) for item in result["examples"]))
        self.show_text(self.impact, "\n".join(lines))
        self.tabs.set("Impacto")
        self.status.set("Simulación completada sobre el borrador guardado.")


def create_window():
    return TfmWindow()


if __name__ == "__main__":
    create_window().mainloop()
