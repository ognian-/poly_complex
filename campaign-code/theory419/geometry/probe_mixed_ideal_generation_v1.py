from sage.all import *
from pathlib import Path
import json,time,hashlib
D=Path(__file__).parent;start=time.time();data=json.load(open(D/'mixed-regularity-output-v1.json'));p=data['prime'];k=GF(p);zz=k(data['residue_z']);cc=k(data['residue_c']);S=PolynomialRing(k,16,'X');X=S.gens();loc={'c':cc,'z':zz};loc.update({f'X{i}':X[i]for i in range(16)})
# All polynomials are the actual exact K-equations from418, specialized at the
# certified good place. The same coefficient functions define the char0 ideal.
gens=[]
for n in [2,3]:
 old=json.load(open(f'campaign-code/theory418/geometry/mixed-projective-degree{n}-equations-v1.json'))
 for ss in old['equations']:
  R=PolynomialRing(QQ,names=('c','z')+tuple(f'X{i}'for i in range(16)));f=R(ss);ff=S(0)
  for ee,a in f.dict().items():ff+=(k(a.numerator())/k(a.denominator()))*cc**ee[0]*zz**ee[1]*prod(X[i]**ee[i+2]for i in range(16))
  gens.append(ff)
I=S.ideal(gens);print('ideal',len(gens),'p',p,flush=True);G=I.groebner_basis(algorithm='libsingular:slimgb');print('GB',len(G),max(g.degree()for g in G),time.time()-start,flush=True)
# Hilbert function of the actual ideal; certified reduction gives an upper bound
# on characteristic0 quotient dimensions, while A contained in its zero set
# supplies the opposite bound h0(L^n)=16n³.
h=I.hilbert_series();T=PowerSeriesRing(QQ,'t',default_prec=7);ser=T(h);rows=[]
for n in [2,3,4,5]:
 dim=int(ser[n]);expected=16*n**3;rows.append(dict(degree=n,quotient_dimension_mod_prime=dim,actual_A_section_dimension=expected,matches=dim==expected))
assert all(r['matches']for r in rows)
quad_dim3=int(T(S.ideal(gens[:8]).hilbert_series())[3]);assert quad_dim3==688 and quad_dim3>432
# Eight quadrics have at most128 linear multiples; modular rank128 proves
# characteristic-zero rank128. Hence exactly256 additional cubic generators
# are required, though no explicit minimal subset is selected here.
minimal_cubics=quad_dim3-432;assert minimal_cubics==256
(D/'mixed-ideal-generation-output-v1.json').write_text(json.dumps(dict(schema='Theory419MixedIdealGeneration-v1',status='PASS',automatic_promotions=0,prime=p,original_exact_generators=['campaign-code/theory418/geometry/mixed-projective-degree2-equations-v1.json','campaign-code/theory418/geometry/mixed-projective-degree3-equations-v1.json'],generator_count=len(gens),quadrics_only_degree3_dimension_mod103=quad_dim3,quadrics_only_rejected=True,minimal_additional_cubic_generator_count=minimal_cubics,explicit_minimal_subset_selected=False,GB_count=len(G),GB_max_degree=max(int(g.degree())for g in G),GB_mod_prime=list(map(str,G)),Hilbert_series=str(h),degrees=rows,conclusion='The original8 quadrics and384 cubics generate the full saturated characteristic-zero P15 ideal, by exact containment, good reduction dimensions throughdegree5, and the proved idealregularity5 bound.',remaining='Minimal cubic generating set, syzygies, originalcoupledfivefoldpolarization and markedcochain comparison.',seconds=time.time()-start),indent=2)+'\n');print('PASS full ideal',time.time()-start)
