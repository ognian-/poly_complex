"""Reviewer-authored repairs, NOT independently certified by the same reviewer."""
from pathlib import Path
import json,hashlib,runpy,gzip,datetime
from sage.all import GF,PolynomialRing,matrix,binomial
P=Path('campaign-code/theory378/review-geometry')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
flags=json.load(open(P/'coverage-qualifications-v1.json'))['qualifications']
geo=[x for x in flags if x['ordinal'] not in [59,156,157,158,185,191,192,195,196,197,198,199,200]]
config=json.load(open('campaign-code/theory377/search-current-v1.json')) if Path('campaign-code/theory377/search-current-v1.json').exists() else json.load(open('search-current.json'))
plans=[]
for x in geo:
 plans.append(dict(facet_id=x['facet_id'],parents=x['parents'],literal_operands=x['literal_operands'],receiver_query=x['facet_id']+' '+str(x['literal_operands'][0])[:1900],proposal='Test the literal residual against source-compatible completed operands and a changed actual arithmetic/coefficient/CM-type receiver. Require named source/target, variance, field and marking; no broad completion inferred.'))
(P/'repair-prospective-freeze-v1.json').write_text(json.dumps(dict(time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),plans=plans,independent_review=False,automatic_promotions=0),indent=2)+'\n')
# Genuine new literal CM11 good-prime calculation, with changed prime and bad-prime controls.
prime_rows=[]
for p in [23,67,2,11]:
 k=GF(p);R=PolynomialRing(k,'x');x=R.gen();f=x**11-1;gcd=f.gcd(f.derivative())
 if p==2 or gcd.degree()>0:
  prime_rows.append(dict(p=p,odd_hyperelliptic_good_reduction=False,gcd=str(gcd),ordinary_claimed=False));continue
 F=f**((p-1)//2);H=matrix(k,5,5,lambda i,j:F[p*(i+1)-(j+1)]);count=p+1+sum(0 if f(t)==0 else 1 if f(t).is_square()else -1 for t in k)
 prime_rows.append(dict(p=p,odd_hyperelliptic_good_reduction=True,Cartier_Manin=[[int(z)for z in row]for row in H.rows()],rank=H.rank(),determinant=int(H.det()),Fp_curve_points=int(count),ordinary=H.is_invertible(),geometric_endomorphism_surjectivity_verified=False,fat_prime_claimed=False))
assert prime_rows[0]['ordinary'] and prime_rows[1]['ordinary']
# Literal coefficient-specific formal inverse: no divided derivative denominators in char2.
k=GF(4,'a');a=k.gen();R=PolynomialRing(k,'t');t=R.gen();inverse_rows=[]
for f in [t+a*t**2,t+t**3]:
 g=t
 for n in range(2,17):g-=f(g)[n]*t**n
 assert (f(g)-t).truncate(17)==0 and (g(f)-t).truncate(17)==0
 inverse_rows.append(dict(f=str(f),inverse_mod_t17=str(g),both_compositions_mod_t17='t',linear_coefficient=1,global_inverse_claimed=False))
assert (t*t).derivative()==0
# New literal CM19 physical map boundary is exact on the whole changed family.
cm19=json.load(open('campaign-code/theory378/geometry/CM19-all-symmetric-special-fibres-v1.json'))
assert not cm19['hits']
res=dict(schema='Theory378ReviewerGeometryRepairs-v1',new_authority='Advisory reviewer-authored arithmetic and written deductions, root adjudication required',CM11_good_reduction=prime_rows,GF4_formal_inverse=inverse_rows,Frobenius_hostile=dict(map='t^2',derivative='0',formal_linear_inverse_exists=False),CM19=dict(source='Actual 306 symmetric curve quotient/Prym factors',target='Primitive simple nine-dimensional prescribed CM19 B',type_orbit_matches=0,rational_H1_isogeny_targets=0,assumption='Simple target with End0=Q(zeta19), as previously proved; any nonzero map between dimension9 factors and this simple target would be an isogeny and identify CM types up to Galois.',does_not_exclude_higher_cycles=True),completed_inputs_reused=[pin('campaign-code/theory370/geometry/CM11-Hodge-marking-target-proof-v1.md'),pin('campaign-code/theory372/geometry/CM11-full-ambient-NS-graph-saturation-v1.json'),pin('campaign-code/theory377/geometry/cm15-global-proof-v1.md')],automatic_promotions=0)
(P/'repair-exact-probes-v1.json').write_text(json.dumps(res,indent=2,default=int)+'\n')
# Literal prospective reviewed search; retrieval is evidence about available records,
# never proof or an executable registration claim.
mod=runpy.run_path('apoly/reviewed_frontier_search.py');owner=mod['ReviewedFrontier'](config);search=[]
for x in plans:search.append(dict(facet_id=x['facet_id'],question=x['receiver_query'],response=owner.query(x['receiver_query'],limit=2)))
(P/'repair-prospective-search-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(queries=search,native_executions=0,automatic_promotions=0),indent=2).encode(),mtime=0))
print('PASS repairs',len(prime_rows),len(inverse_rows),len(search))
