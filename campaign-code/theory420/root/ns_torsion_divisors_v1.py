"""Actual degree-zero divisor representatives for the two etale kernels."""
from sage.all import QQ,PolynomialRing
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent;ROOT=next(p for p in D.parents if (p/'AGENTS.md').is_file())
R=PolynomialRing(QQ,['t','z']);t,z=R.gens()
# Clear the unit denominator (1+t^3)^2 at a=1, s=t.
def qnumer(y):return (1+t**3)**2*y**4+6*t**6*(1+t**3)*y**2+16*t**6*(1+t**3)*y-3*t**12
low=qnumer(t**2*z).quo_rem(t**8);high=qnumer(t**6*z).quo_rem(t**12)
assert low[1]==high[1]==0
assert low[0](t=0)==z**4+16*z
assert high[0](t=0)==16*z-3
# Nonzero low roots are simple; the high branch is simple as well.
Z=PolynomialRing(QQ,'z');zz=Z.gen()
assert (zz**3+16).gcd(3*zz**2)==1
# At a=0 set r^2=a and z=r*y. This polynomial has four simple unit roots.
P=z**4+6*(1-t**2)**2*z**2+16*t*(1-t**2)**2*z-3*(1-t**2)**4
P0=Z(P(t=0));assert P0.gcd(P0.derivative())==1 and P0(0)!=0

a_rows=[dict(place='a=0',base_points=9,points_per_base=2,order_a=2,coefficient_D=1),
        dict(place='infinity',base_points=3,points_per_base=2,order_a=-6,coefficient_D=-3)]
h_rows=[dict(place='a=0',base_points=9,points_per_base=4,order_r_over_y=2,coefficient_D=1),
        dict(place='a=1, low y=t^2 z',base_points=3,points_per_base=6,order_r_over_y=-2,coefficient_D=-1),
        dict(place='a=1, high y=t^6 z',base_points=3,points_per_base=2,order_r_over_y=-6,coefficient_D=-3)]
assert sum(r['base_points']*r['points_per_base']*r['coefficient_D'] for r in a_rows)==0
assert sum(r['base_points']*r['points_per_base']*r['coefficient_D'] for r in h_rows)==0
assert sum(r['base_points']*r['points_per_base'] for r in h_rows if r['coefficient_D']>0)==36
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory420NSActualEtaleKernelDivisors-v1',status='EXACT-BOUNDARY-DIVISOR-CONSTRUCTION-WITH-WRITTEN-NONTRIVIALITY',automatic_promotions=0,
 inputs=[pin(p) for p in [Path(__file__),D/'ns-radical-marking-output-v1.json',D/'ns-radical-tower-output-v1.json',D/'source-read-v1.json',
 'campaign-code/theory418/root/marking/ns-kummer-tower-proof-v1.md',
 'campaign-code/theory419/root/marking/ns-prym-tower-output-v1.json',
 ROOT.parent/'poly-assist/sources/arxiv/2609.17703v1/source/PrymTautological.tex']],
 genus13_kernel=dict(divisor='D_a=sum_(P over a0)P-3 sum_(P over infinity)P',rows=a_rows,degree=0,
                     principal_double='div(a)=2D_a',pullback_trivialization='r on genus25: div(r)=pi^*D_a',
                     nontriviality='a is independent of u0,u1 modulo squares by the actual rank3 valuation matrix.'),
 genus25_kernel=dict(divisor='D_h=sum_(P over a0)P-sum_(low P over a1)P-3sum_(high P over a1)P',rows=h_rows,degree=0,
                     principal_double='div(r/y)=2D_h',pullback_trivialization='h on genus49: div(h)=pi^*D_h',
                     nontriviality='The inherited actual central double cover is connected; a principal D_h would split it over C.'),
 actual_embedded_kernel='For each etale double map, ker(pi*:Jac(base)->Jac(cover))={O,O(D)}. The unique nonzero element equals the419 retained cochain character because the actual maps and subgroup labels are matched.',
 source_execution='Source17703 norm/pullback kernel mechanism now receives explicit Cartier divisors and trivializing functions on the actual normalized curves, rather than only abstract F2 coordinates.',
 exact_branch_roots={'low':'z^3=-16','high':'z=3/16','a0':'z^4+6z^2-3=0'},
 remaining=['Projective torsion point ideals on the Prym/Jacobian embeddings.','Explicit full product-addition kernel equations and period matrices.','Original Work2/K3/octic comparison and Chow descent.'],
 guards=['All points mean points on the smooth normalizations, with actual branches retained.','Even divisors alone do not imply nontriviality or triviality; separate connectedness/Kummer arguments are used.','No identification of genus25 kernel with octic rank24 follows from dimensions.'])
(D/'ns-torsion-divisors-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=out['status'],kernel_divisor_degrees=[0,0],top_positive_degree=36)))
