"""Theory406 adapter of exact flattened predecessor logic."""
from pathlib import Path as _Path
from hashlib import sha256 as _sha256
import importlib.util as _util
_loader=_Path(__file__).resolve().parents[3]/'campaign-code/theory406/publication-engineering/inherited_logic_v1.py'
_raw=_loader.read_bytes()
if _sha256(_raw).hexdigest()!='9585bdd171b55aed48370fc8e50e826d8db45e8a97e111dc206074fecc69282e':raise ValueError('Theory406 implementation adapter changed')
_spec=_util.spec_from_file_location('_theory406_inherited_logic',_loader)
_module=_util.module_from_spec(_spec)
exec(compile(_raw,str(_loader),'exec'),_module.__dict__)
_module.execute('publication-engineering/assemble_authorized_inputs_v1.py',globals())
