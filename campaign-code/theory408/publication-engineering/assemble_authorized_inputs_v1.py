"""Theory408 adapter of exact flattened predecessor logic."""
from pathlib import Path as _Path
from hashlib import sha256 as _sha256
import importlib.util as _util
_loader=_Path(__file__).resolve().parents[3]/'campaign-code/theory408/publication-engineering/inherited_logic_v1.py'
_raw=_loader.read_bytes()
if _sha256(_raw).hexdigest()!='e2cfcad0e016e1a43604ad01a0a5bf338c25136349ce5f88aa69ab4d8254509f':raise ValueError('Theory408 implementation adapter changed')
_spec=_util.spec_from_file_location('_theory408_inherited_logic',_loader)
_module=_util.module_from_spec(_spec)
exec(compile(_raw,str(_loader),'exec'),_module.__dict__)
_module.execute('publication-engineering/assemble_authorized_inputs_v1.py',globals())
