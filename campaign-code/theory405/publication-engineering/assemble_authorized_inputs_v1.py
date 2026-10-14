"""Theory405 adapter of exact flattened predecessor logic."""
from pathlib import Path as _Path
from hashlib import sha256 as _sha256
import importlib.util as _util
_loader=_Path(__file__).resolve().parents[3]/'campaign-code/theory405/publication-engineering/inherited_logic_v2.py'
_raw=_loader.read_bytes()
if _sha256(_raw).hexdigest()!='d7d92fcfd7db4f9158db17f6da9d960415f0dbaa0ba5ecd8af3f384061c445c2':raise ValueError('Theory405 implementation adapter changed')
_spec=_util.spec_from_file_location('_theory405_inherited_logic',_loader)
_module=_util.module_from_spec(_spec)
exec(compile(_raw,str(_loader),'exec'),_module.__dict__)
_module.execute('publication-engineering/assemble_authorized_inputs_v1.py',globals())
