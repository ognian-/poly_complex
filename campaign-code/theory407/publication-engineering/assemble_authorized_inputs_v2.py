"""Theory407 adapter of exact flattened predecessor logic."""
from pathlib import Path as _Path
from hashlib import sha256 as _sha256
import importlib.util as _util
_loader=_Path(__file__).resolve().parents[3]/'campaign-code/theory407/publication-engineering/inherited_logic_v1.py'
_raw=_loader.read_bytes()
if _sha256(_raw).hexdigest()!='a7e1752bf7dc69df22578b2a05df82186d51ae1fbca987e53d285aea1cb7f579':raise ValueError('Theory407 implementation adapter changed')
_spec=_util.spec_from_file_location('_theory407_inherited_logic',_loader)
_module=_util.module_from_spec(_spec)
exec(compile(_raw,str(_loader),'exec'),_module.__dict__)
_module.execute('publication-engineering/assemble_authorized_inputs_v2.py',globals())
