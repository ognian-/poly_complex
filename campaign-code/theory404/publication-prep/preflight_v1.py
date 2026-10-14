"""Theory404 adapter of exact pinned predecessor logic; see inherited_logic_v1.py."""
from pathlib import Path as _Path
from hashlib import sha256 as _sha256
import importlib.util as _util
_loader=_Path(__file__).resolve().parents[3]/'campaign-code/theory404/publication-engineering/inherited_logic_v1.py'
_raw=_loader.read_bytes()
if _sha256(_raw).hexdigest()!='2d7591c15e87c866f1dd65d19f6e54a02e78069efe496e036643f5c21185f732':raise ValueError('Theory404 inherited-logic adapter changed')
_spec=_util.spec_from_file_location('_theory404_inherited_logic',_loader)
_module=_util.module_from_spec(_spec)
exec(compile(_raw,str(_loader),'exec'),_module.__dict__)
_module.execute('publication-prep/preflight_v1.py',globals())

# Theory404 freezes the fresh sentinel packet under blind-halo. Qualify that
# exact role; never relocate/rewrite an already frozen advisory to fit old paths.
def blind_packet_path():
    adjudication=read(D+'root/blind-adjudication-v1.json')
    require(adjudication.get('schema')=='Theory404BlindHaloRootAdjudication-v1' and adjudication.get('adjudicated_by')=='root','Exact root blind halo adjudication required')
    require(type(adjudication.get('automatic_promotions')) is int and adjudication['automatic_promotions']==0,'Blind promotion boundary')
    ref=adjudication['packet']
    require(type(ref)is dict and set(ref)=={'path','bytes','sha256'} and ref['path']==D+'blind-halo/advisory-packet-v1.json','Wrong exact blind role')
    require(pin(ref['path'])==ref,'Root-selected blind packet changed')
    return ref['path']
