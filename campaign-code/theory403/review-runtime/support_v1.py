from pathlib import Path
from hashlib import sha256
from collections import Counter
import copy, gzip, importlib.util, json, subprocess, sys, time
sys.dont_write_bytecode = True
R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
sys.path.insert(0, str(R / 'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
CFG = 'theory402-search-current-v1.json'
MANUAL = 'theory402-search-manual-v1.md'

def need(ok, message):
    if not ok:
        raise ValueError(message)

def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else R / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def rawsave(name, raw):
    path = D / name
    path.parent.mkdir(parents=True, exist_ok=True)
    need(not path.exists() or path.read_bytes() == raw, 'Immutable ' + str(path))
    path.write_bytes(raw)
    return pin(path)

def save(name, value):
    return rawsave(name, (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + '\n').encode())

def read(name):
    path = D / name
    raw = path.read_bytes()
    return json.loads(gzip.decompress(raw) if str(path).endswith('.gz') else raw)

def runcli(command, timeout=120):
    start = time.monotonic()
    p = subprocess.run(command, cwd=R, capture_output=True, text=True, timeout=timeout)
    try:
        stdout = json.loads(p.stdout) if p.stdout else None
    except ValueError:
        stdout = p.stdout
    return dict(command=command, exit_code=p.returncode, stdout=stdout,
                stderr=p.stderr, seconds=time.monotonic()-start)

def loadmodule(path, name):
    spec = importlib.util.spec_from_file_location(name, R / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
