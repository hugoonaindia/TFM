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
        self.load_allowed = False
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
        self.simulate = self.button(row, "Ejecutar mitigaciones e impacto", self.simulate_impact)
        self.normalize = self.button(row, "Ejecutar normalización", self.run_normalization)
        self.load_base = self.button(row, "Cargar a DuckDB", self.run_load)
        self.sentiment_base = self.button(row, "Aplicar sentimiento (FinBERT)", self.run_sentiment)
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
        self.load_base.configure(state=state if self.normalizacion_dir and self.load_allowed else "disabled")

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
            if kind == "sentiment":
                self.show_sentiment(payload)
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
        self.load_allowed = False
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

    def run_load(self):
        if not self.normalizacion_dir or not self.load_allowed or self.finished:
            return
        manifest = self.report_ref.path.parent.parent / "manifest.json"
        target = self.normalizacion_dir
        ctx = self.context()
        self.start("Cargando la revisión en DuckDB…",
                   lambda: backend.cargar_datos_validados(manifest, target, ctx),
                   self.show_load, cancellable=True, with_bar=True)

    def show_load(self, result):
        if result.status != backend.Status.SUCCEEDED:
            message = "\n".join(result.blockers) or f"Carga {result.status}."
            self.status.set(message)
            self.log_operation(message)
            messagebox.showinfo("Carga no completada", message, parent=self)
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
        messagebox.showinfo("Carga a DuckDB terminada", message, parent=self)

    def run_sentiment(self):
        if self.finished:
            return
        path = filedialog.askopenfilename(title="Seleccionar base DuckDB (datos.duckdb)",
                                          filetypes=[("DuckDB", "*.duckdb"), ("Todos", "*.*")])
        if not path:
            return
        db_path = Path(path)
        label = "Aplicando FinBERT sobre " + db_path.name + "…"

        def worker():
            try:
                result = backend.aplicar_sentimiento_finbert(db_path, ctx=self.context())
                self.events.put(("sentiment", result))
            except Exception as error:
                self.events.put(("error", f"{type(error).__name__}: {error}"))

        self.finished = "sentiment"
        self.refresh_controls()
        self.status.set(label)
        self.log_operation(label)
        Thread(target=worker).start()

    def show_sentiment(self, result):
        message = ("Sentimiento aplicado. " + str(result.get("news", 0)) + " noticias. "
                   + str(result.get("assignments", 0)) + " asignaciones. modelo " + str(result.get("model"))
                   + " . dispositivo " + str(result.get("device")) + ". measurement_id: "
                   + str(result.get("measurement_id")))
        self.log_operation(message)
        self.status.set(message.splitlines()[0])
        self.finished = None
        self.refresh_controls()
        messagebox.showinfo("Sentimiento aplicado", message, parent=self)

    def show_impact(self, result, path):
        self.impact_path = path
        self.refresh_controls()
        gate = result["quality_gate"]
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
                             after=lambda *args: scheduled.append(args))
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
    print("Comprobaciones de callbacks de interfaz superadas.")


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--verificar-ui"]:
        verificar_interfaz()
    else:
        create_window().mainloop()

        self.status.set(message.splitlines()[0])
        messagebox.showinfo("Sentimiento aplicado", message, parent=self)

    def show_impact(self, result, path):
        self.impact_path = path
        self.refresh_controls()
        gate = result["quality_gate"]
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
                             after=lambda *args: scheduled.append(args))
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
    print("Comprobaciones de callbacks de interfaz superadas.")


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--verificar-ui"]:
        verificar_interfaz()
    else:
        create_window().mainloop()
