"""Root selection draft; no admission before fresh mathematical review."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory380/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=str(Path(p).relative_to(R)) if Path(p).is_absolute() else p
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def norm(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):
   p=pin(x['path']);assert p['bytes']==x['bytes'] and p['sha256']==x['sha256'];return dict(x,**p)
  return {k:norm(v) for k,v in x.items()}
 if isinstance(x,list):return [norm(v) for v in x]
 return x
rs=[]
for lane,key in [('geometry','scoped'),('integral-history',None),('analytic',None),('root','records')]:
 p=D+lane+'/candidate-records-v1.json';doc=read(p)
 for old in doc[key] if key else doc:
  r=norm(copy.deepcopy(old));r['id']=r.get('id',r.get('record_id'));r['parents']=r.get('parents',r.get('parent_ids'));r['watched_facets']=r.get('watched_facets',r.get('facet_ids',[]));r['integration_lane']=lane
  if isinstance(r.get('proof'),dict):r['evidence'].append(r['proof'])
  r['evidence'].append(pin(p))
  if isinstance(r['remaining_operand'],list):r['remaining_operand']=' '.join(r['remaining_operand'])
  rs.append(r)
geom=[['369-frontier-CM11-good-prime-saturated-stabilizer','370-geometry-CM11-special-target-correspondence','t370-CM11-all-power-Hodge-divisor-generation'],['369-frontier-CM11-physical-marking-and-target-bridge','t370-CM11-physical-integral-marking-and-four-kernel-support','t369-nonsplit-finite-filtered-minor-specialization'],['t367-native-moment-receiver-composition','t365-closed-periodic-moment-Floer-question','actual-contact-algebraic-compact-moment-carrier'],['t365-standing-target-literal-operand-question','t368-geometry-affine-V-positive-Chow-vanishing-residual','t367-Hermitian-full-numerical-saturation'],['t376-CM19-one-nontautological-proper-seed-question','t375-CM19-proper-elliptic-cross-cycle-producer-question','t376-CM19-isogeny-spin-metric-separation-remaining-operand'],['370-geometry-CM15-nonproduct-surface-rational-maps','370-geometry-CM15-explicit-exceptional-rational-cycle','t372-frontier-CM15-product-dominated-surface-separator'],['t369-actual-ruled-surface-full-weight5-jet-and-ramification','t368-later-actual-ruled-surface-nonlinear-third-jet-quotient','t374-ruled-relative-spin-versus-closed-spin-source-guard-remaining-operand'],['t374-genus2-actual-node-rigidified-sheaf-family-remaining-operand','t366-genus2-universal-boundary-monodromy','t367-genus2-three-CH2-closure-maps']]
for r,fs in zip(rs,geom):r['watched_facets']=fs;r['evidence'].append(pin(D+'geometry/receiver-qualification-v1.md'))
for r in rs:
 r.update(schema='ReviewedTypedMathematics-v1',campaign='Theory380',record_kind='scoped-result',authority_class='root-review-pending',status='candidate-awaiting-root-admission',root_adjudication_required=True,root_adjudicated=False,semantic_executable=False,native_ports=0,native_input_inferred=False,receiver_scope_binding=False,full_parent_closed=False,original_completion_tests_pending=True,automatic_promotions=0)
 r['guards'].append('Only the stated receiver-local clause may be completed; every broader original completion test and historical guard remains operative.')
assert len(rs)==len({r['id'] for r in rs})==25
inv=read(D+'continuity-prep/generated/operative-inventory-v1.json')['incidences'];pairs={(r['commitment_id'],r['facet_id']) for r in inv if r['operative_assignment_required']}
for r in rs:assert any(c in r['parents'] and f in r['watched_facets'] for c,f in pairs),r['id']
(R/(D+'root/selected-records-draft-v1.json')).write_text(json.dumps(dict(records=rs,root_adjudicated=False,automatic_promotions=0),ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='ROOT-SELECTION-DRAFT',records=len(rs))))
