"""Replace implicit QQbar composita by explicit relative Kummer factors.

This is a bounded producer investigation for the three retained fixed pairs.
It writes a receipt even when the first field does not contain all roots.
"""
from sage.all import QQ,QQbar,PolynomialRing,NumberField,ComplexIntervalField
from pathlib import Path
from hashlib import sha256
import json,time
D=Path(__file__).parent;ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
source=ROOT/'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
cat=json.loads(source.read_text())['generators'];data=cat[49]['coefficient_field']
P=PolynomialRing(QQ,'w');w=P.gen();f=P(data['g_polynomial'])
start=time.monotonic();roots=sorted(f.roots(QQbar,multiplicities=False),key=lambda x:(x.real(),x.imag()))
g0=roots[0];K=NumberField(f,'g',embedding=g0);g=K.gen()
T=PolynomialRing(K,'T');Tg=T.gen()
factors=T(f).factor()
linear=[-v[0]/v[1] for v,e in factors if v.degree()==1]
rows=[]
for j in [0,1,2]:
 matches=[str(v) for v in linear if QQbar(K.hom([g0],QQbar)(v))==roots[j]]
 rows.append(dict(catalog_g_root_index=j,expressions_in_first_field=matches))
CI=ComplexIntervalField(256)
ci_g=CI(g0)
def ci_value(v):
 return sum(CI(c)*ci_g**j for j,c in enumerate(v.list()))
relative_factors=[]
for factor,e in factors:
 hits=[]
 for k in [0,1,2]:
  val=sum(ci_value(co)*CI(roots[k])**j for j,co in enumerate(factor.list()))
  if val.contains_zero():hits.append(k)
 relative_factors.append(dict(degree=int(factor.degree()),coefficients=[str(v)for v in factor.list()],retained_roots_not_excluded=hits))
for k in [0,1,2]:assert sum(k in row['retained_roots_not_excluded']for row in relative_factors)==1
quartic=P([f[4*j] for j in range(5)])
assert f==quartic(w**4)
out=dict(schema='Theory420RemainingPencilRelativeFieldProbe-v2',status='EXACT-FACTORIZATION-PROBE',automatic_promotions=0,
 receiver_pairs=[[49,65],[54,72],[69,80]],base_field_degree=16,
 first_embedding='Literal catalog49 g_root_index0; no independent principal-root substitution.',
 relative_factors=relative_factors,
 relative_factor_degrees=[dict(degree=int(v.degree()),multiplicity=int(e))for v,e in factors],
 retained_root_membership=rows,kummer_quartic=str(quartic),
 first_field_linear_roots=list(map(str,linear)),
 result_boundary='This factors the actual coefficient polynomial in one explicit embedded field. It is not an intersection certificate or a generic pencil equation.',
 next_test='Adjoin only missing retained factors, then the exact principal cube roots and zeta3/i; reduce the two conic differences and verify branch identities before asserting I2.',
 elapsed_seconds=time.monotonic()-start,
 source_execution='Actual Kummer factor/retained-embedding investigation using source33491 mechanism; no generic symmetric monodromy transferred.')
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
out['inputs']=[pin(source),pin(Path(__file__)),pin(D/'source-read-v1.json')]
(D/'remaining-pencil-relative-output-v2.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:out[k]for k in ['status','relative_factor_degrees','retained_root_membership','elapsed_seconds']}))
