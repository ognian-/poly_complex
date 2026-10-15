"""Exact source33491 read-only Plan.pin admission; no external fallback."""
from pathlib import Path
from hashlib import sha256
from unittest.mock import patch
import importlib.util,json,sys
D=Path(__file__).resolve().parent
R=next(p for p in D.parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir())
spec=importlib.util.spec_from_file_location('proposed_assembly_source_pin',D/'assemble_authorized_inputs_v5.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
p=m.Plan();source='/home/ogi-agent/github/poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex'
expected=dict(path=source,bytes=9875,sha256='663d7618adb54810cc6f7d960c4d461db27976be36cea5d2e1b515bf05d634b8')
checks={}
def reject(name,fn):
 try:fn()
 except (ValueError,FileNotFoundError):checks[name]=True;return
 raise AssertionError('Hostile accepted: '+name)
assert p.pin(source)==expected;p.check(expected);checks['exact_frozen_source_pin_and_check']=True
from trajectory_schema_v1 import pin_tree
pin_tree(dict(source=expected),p.pin);checks['actual_pin_tree_exact_source']=True
for i,s in enumerate([source.replace('/monodromy.tex','/normalization.tex'),source.replace('/sections/','/sections/./'),source.replace('/sections/','/sections/../sections/'),source+'/',source.replace('/poly-assist/','/poly_complex/../poly-assist/'),'../poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex','/etc/passwd']):reject('unsafe_or_unadmitted_spelling_'+str(i),lambda s=s:p.pin(s))
reject('changed_claimed_digest',lambda:p.check(dict(expected,sha256='0'*64)))
real_read=Path.read_bytes
with patch.object(Path,'read_bytes',lambda self:real_read(self)+b'changed'if str(self)==source else real_read(self)):
 reject('changed_frozen_source_bytes',lambda:p.pin(source))
real_resolve=Path.resolve
with patch.object(Path,'resolve',lambda self,*a,**kw:Path('/tmp/unreviewed-source')if str(self)==source else real_resolve(self,*a,**kw)):
 reject('symlink_or_resolved_alias',lambda:p.pin(source))
reject('raw_absolute_read_still_forbidden',lambda:p.raw(source))
reject('external_write_still_forbidden',lambda:p.write(source,{}))
from publication_evidence_v2 import load_adoption,service_contract_bridge,trajectory_publication_view
a=load_adoption(p.read,p.pin)
checks['actual_adopted_service_bridge']=service_contract_bridge(p.read,p.pin,a,p.read(a['roles']['runtime']['path']),a['roles']['root_contracts'])
checks['actual_adopted_trajectory_bridge']=trajectory_publication_view(p.read,p.pin,a)
def pin(path):
 b=path.read_bytes();return dict(path=str(path.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
r=dict(schema='Theory419ExactExternalPinBoundary-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,implementation=pin(D/'assemble_authorized_inputs_v5.py'),tests=checks,source=expected,limits='Exact Plan.pin path only; full assembly preview and final public admission remain root obligations. Source is read-only and matched to its sealed bytes.')
raw=(json.dumps(r,sort_keys=True,indent=2)+'\n').encode();out=D/'boundary-validation-v1.json'
assert not out.exists()or out.read_bytes()==raw;out.write_bytes(raw)
print(json.dumps(r,indent=2))
