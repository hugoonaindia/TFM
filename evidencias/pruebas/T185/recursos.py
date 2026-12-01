"""Presupuesto de memoria y seguimiento local, sin cambiar la muestra científica."""
import ctypes
import shutil
import json
import os
import threading
import time
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
cancel = threading.Event()
finished = threading.Event()
lock = threading.RLock()
state = {}
last_attempt = 0.0
last_warning = 0.0

def warn(error):
    global last_warning
    now = time.monotonic()
    if now - last_warning >= 30:
        print(f'Aviso de seguimiento (el cálculo continúa): {error}', file=sys.stderr, flush=True)
        last_warning = now

class Memory(ctypes.Structure):
    _fields_ = [('length', ctypes.c_ulong), ('load', ctypes.c_ulong)] + [
        (name, ctypes.c_ulonglong) for name in ('total', 'available', 'commit_total',
        'commit_available', 'virtual_total', 'virtual_available', 'extended')]

class ProcessMemory(ctypes.Structure):
    _fields_ = [('cb', ctypes.c_ulong), ('faults', ctypes.c_ulong)] + [
        (name, ctypes.c_size_t) for name in ('peak_working_set', 'working_set',
        'peak_paged', 'paged', 'peak_nonpaged', 'nonpaged', 'pagefile', 'peak_pagefile', 'private')]

def memory():
    m = Memory(); m.length = ctypes.sizeof(m)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(m)):
        raise ctypes.WinError()
    p = ProcessMemory(); p.cb = ctypes.sizeof(p)
    handle = ctypes.c_void_p(-1)
    if not ctypes.windll.psapi.GetProcessMemoryInfo(handle, ctypes.byref(p), p.cb):
        raise ctypes.WinError()
    return {'ram_total': m.total, 'ram_available': m.available,
            'process_working_set': p.working_set, 'process_private': p.private,
            'process_peak_working_set': p.peak_working_set}

def update(**values):
    global last_attempt
    with lock:
        state.update(values, updated_at=datetime.now(timezone.utc).isoformat())
        now = time.monotonic()
        if now - last_attempt < 1 and not ({'status', 'stage'} & values.keys()):
            return True
        last_attempt = now
        target = HERE / 'ejecucion.json'
        staging = target.with_suffix('.tmp')
        for attempt in range(4):
            try:
                staging.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding='utf8')
                staging.replace(target)
                return True
            except OSError as error:
                state['telemetry_write_errors'] = state.get('telemetry_write_errors', 0) + 1
                state['last_telemetry_write_error'] = str(error)
                if attempt < 3:
                    time.sleep(.02 * 2**attempt)
                else:
                    warn(error)
        # A snapshot is optional telemetry; calculation and RAM guard continue.
        return False

def install_budget():
    import duckdb
    original = duckdb.connect
    def connect(*args, **kwargs):
        config = dict(kwargs.pop('config', {}) or {})
        config.update(memory_limit='6GiB', threads='2', preserve_insertion_order='true')
        return original(*args, config=config, **kwargs)
    duckdb.connect = connect
    with duckdb.connect(':memory:') as con:
        actual = con.execute("SELECT current_setting('memory_limit'),current_setting('threads')").fetchone()
    assert actual[0] == '6.0 GiB' and actual[1] == 2, actual
    # T188: explicit binary budget; fewer threads reduce concurrent buffers.
    return {'duckdb_memory_limit': actual[0], 'duckdb_threads': actual[1]}

def progress(done, total, text):
    if state.get('stage') == 'lm':
        phase = 'titulares_procesados' if 'titulares' in text.lower() else 'asignaciones_confirmadas'
        snapshot = {'status':'running', 'stage':'lm', 'phase':phase, 'pid':os.getpid(),
                    'sampled_at':datetime.now(timezone.utc).isoformat(), 'completed_min':done,
                    'total':total, 'percent':round(100*done/total,4) if total else None,
                    'precision':'Bloques confirmados; contador exacto de noticias procesadas o asignaciones.',
                    'method':'native_transactional_blocks_T196'}
        update(progress_done=done,progress_total=total,progress_text=text,lm_progress=snapshot)
        try:
            target = HERE/'lm_avance.json'
            temporary = target.with_suffix('.native.tmp')
            temporary.write_text(json.dumps(snapshot,ensure_ascii=False,indent=2),encoding='utf8')
            temporary.replace(target)
        except OSError as error:
            warn(error)
        print(text,flush=True)
    else:
        update(progress_done=done, progress_total=total, progress_text=text)
        if total and (done == total or done % 10000 < 32):
            print(text, flush=True)


def start():
    import backend
    import hashlib
    budget = install_budget()
    current = memory()
    estimate = json.loads((HERE/'estimacion_ram.json').read_bytes())['estimated_full_python_bytes']
    required = 12 * 1024**3  # bounded FinBERT; global low-memory guard remains active
    if current['ram_available'] < required:
        raise RuntimeError(f'Margen insuficiente: disponibles {current["ram_available"]}, presupuesto {required}')
    update(status='running', stage='preflight', pid=os.getpid(),
           started_at=datetime.now(timezone.utc).isoformat(), budget=budget,
           memory_estimate=estimate, required_available=required, memory=current,
           git_commit=backend.git_state()[0], git_dirty=backend.git_state()[1],
           backend_sha256=hashlib.sha256(Path(backend.__file__).read_bytes()).hexdigest(),
           runtime_resources_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
           launcher_sha256=hashlib.sha256((HERE/'ejecutar_estudio.py').read_bytes()).hexdigest(),
           frozen_population_sha256=hashlib.sha256((HERE.parent/'T177/cierre-validado/poblacion_congelada.json').read_bytes()).hexdigest())
    def monitor():
        while not finished.is_set():
            current = memory()
            disk_free = shutil.disk_usage(HERE).free
            if disk_free < 8 * 1024**3:
                cancel.set()
                update(status='cancelling_low_disk', disk_free=disk_free)
            if current['ram_available'] < 1024**3:
                cancel.set()
                update(status='cancelling_low_memory')
            try:
                with lock:
                    with (HERE/'memoria.jsonl').open('a', encoding='utf8') as f:
                        f.write(json.dumps({'at':datetime.now(timezone.utc).isoformat(),
                                            'stage':state.get('stage'), **current})+'\n')
            except OSError as error:
                warn(error)
            try:
                import subprocess
                processes = subprocess.run(['powershell', '-NoProfile', '-Command',
                    'Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 8 Id,ProcessName,WorkingSet64,PrivateMemorySize64 | ConvertTo-Json -Compress'],
                    capture_output=True, text=True, timeout=8, creationflags=0x08000000)
                if processes.returncode == 0:
                    with (HERE/'procesos.jsonl').open('a', encoding='utf8') as stream:
                        stream.write(json.dumps({'at':datetime.now(timezone.utc).isoformat(), 'processes':json.loads(processes.stdout)})+'\n')
            except Exception as error:
                warn(error)
            update(memory=current)
            finished.wait(10)
    threading.Thread(target=monitor, daemon=True).start()
    ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
    return budget

def finish(status, **values):
    finished.set()
    ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)
    update(status=status, **values)

