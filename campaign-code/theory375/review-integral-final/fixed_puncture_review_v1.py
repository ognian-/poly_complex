from pathlib import Path
from itertools import product,combinations
import datetime,hashlib,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
V=tuple(product(range(3),repeat=4));VI={v:i for i,v in enumerate(V)}
axes=tuple(combinations(range(4),3))
def signature(v,I):
 m=next(i for i in range(4) if i not in I);sgn=(-1)**m
 previous=tuple((v[i]-int(i==m))%3 for i in range(4))
 return {v:-sgn,previous:sgn}
def shifted(v,g):return tuple((x+y)%3 for x,y in zip(v,g))
checks=0
for v in V:
 for I in axes:
  s=signature(v,I);assert sum(s.values())==0
  for g in V:
   assert {shifted(p,g):a for p,a in s.items()}==signature(shifted(v,g),I)
   checks+=1
assert {shifted(V[0],g) for g in V}==set(V)
hostile=signature(V[0],axes[0]);varying={tuple(sorted(signature(g,axes[0]).items())) for g in V}
assert len(varying)==81 and len(hostile)==2 and sum(hostile.values())==0
pins=[]
for name in ['fixed-puncture-invariant-law-proof-v1.md','fixed-puncture-invariant-law-after-feedback-search-v1.json']:
 p=ROOT/'campaign-code/theory375/root'/name;b=p.read_bytes()
 pins.append(dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
out=dict(schema='Theory375FreshIntegralFixedPunctureLawReview-v1',status='PASS',
 utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),inputs=pins,
 actual_signature_translation_squares=checks,transitive_cube_orbit=81,
 each_signed_signature_total=0,
 invariant_fixed_charge_argument='Both fixed-b and translated fixed-gb fibres have probability one; hence gb=b. Transitivity makes b=a*1; integer signed incidence gives81a=0, so a=0.',
 varying_profile_hostile='Uniform law on the81 translations of one integer face atom is invariant; its nonzero puncture charges vary through81 profiles and it is outside the fixed-profile theorem.',
 varying_profile_distinct_charges=len(varying),scope='Integer coefficients, fullG81 invariant law, atomwise one fixed81charge profile; no coefficient/probability search cutoff',
 unresolved='Minimum law and equality on arbitrary four compact periods with zero charges; subgroup and torsion receivers require separate tests',
 broader_parents_closed=0,automatic_promotions=0,native_ports=0)
(OUT/'fixed-puncture-invariant-law-review-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',translation_squares=checks,varying_charge_profiles=len(varying))))
