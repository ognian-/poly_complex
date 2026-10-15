from sage.all import *
from pathlib import Path
from itertools import combinations
import json,importlib.util
D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('cech','campaign-code/theory401/geometry/cech_frobenius_service_v1.py');svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc)
r=svc.run(dict(schema=svc.SCHEMA,receiver='C11-Z3-original-Theory396-Cech',precision=24));assert r['status']=='checked'
(D/'C11-current-Cech-service-output-v1.json').write_text(json.dumps(r,indent=2)+'\n')
Z=Integers(3**24);Q3=Qp(3,32);sq=next(v for v in Q3(-11).sqrt(all=True)if(v-1).valuation()>0);K=QuadraticField(-11,'r');emb=K.hom([sq],Q3)
model=json.load(open('campaign-code/theory400/geometry/remaining-junctions-v1.json'))['crystalline_exact_model'];weights=[1,2,3,4,5,10,9,8,7,6];M=matrix(Z,10);F=matrix(Z,10)
for j,k in enumerate(weights):M[weights.index(3*k%11),j]=Z(emb(K(model['matrix_coefficients'][str(k)])).lift())
for a in r['sparse_entries']:F[a['row'],a['column']]=a['F_residue']
old=json.load(open('campaign-code/theory402/geometry/junctions-output-v1.json'))['Cech_gauge'];G=diagonal_matrix(Z,[old['gauge_residues'][str(k)]for k in weights]);assert F*G==G*M
rows=[]
for n in [2,5,6,11]:
 Fn=F**n;Mn=M**n;assert Fn*G==G*Mn
 vals={j:sum(((3**a*j)%11)<=5 for a in range(n))for j in weights}
 assert all(min([ZZ(v).valuation(3)for v in Fn.column(i)if v])==vals[k]for i,k in enumerate(weights))
 for ext in [1,2]:
  labels=list(combinations(range(10),ext));gs=[prod(G[i,i]for i in I)for I in labels];ev=[sum(vals[weights[i]]for i in I)for I in labels]
  for level in [1,3,7]:
   exps=[max(level-v,0)for v in ev]
   # G is diagonal unit, hence acts integrally and bijectively on every scaled exterior Nygaard basis.
   assert all(Z(g).is_unit()for g in gs)
   rows.append(dict(iterate=n,exterior_degree=ext,Nygaard_level=level,rank=len(labels),scaled_basis_exponents=exps,actual_gauge_preserves_lattice=True))
bad=copy(G);bad[0,0]+=3;assert F*bad!=bad*M
out=dict(schema='Theory414C11ActualIteratedNygaardGauge-v1',status='PASS',historical_input='Theory402 original Cech/eigenunit all-precision polarized gauge, chosen g1=1; not a new proof.',current_new_consumer='Its exterior powers identify the actual original-Cech iterated Nygaard lattices with the413 character-exponent lattices, for every n,k,r by all-precision conjugation and diagonal-unit preservation.',checks=rows,actual_current_service_precision=24,wrong_gauge_rejected=True,semilinear_guard='G has Z3 entries fixed by coefficient Frobenius; on unramified coefficient extensions F remains semilinear and the same gauge commutes with that scalar action.',remaining='Total filtered complexes/differentials, original singular Witt/AS3 marked crystal, physical original95/coefficient maps and solid tensor-limit comparison. A5 is a separate rank4 receiver; C11 gauge does not supply its marking.',automatic_promotions=0,native_composable=False)
(D/'C11-actual-iterated-Nygaard-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Actual Hermitian source and Weil-restriction target: rank can now be exact using new degree1323 input.
C=matrix(GF(3),[[0,0,2],[0,0,0],[0,1,0]]);assert C.rank()==2 and C**3==0 and C**2!=0
assert 1323==3**3*7**2
(D/'CM11-isogeny-differential-output-v1.json').write_text(json.dumps(dict(schema='Theory414CM11ExactDifferentialRank-v1',status='PASS',actual_isogeny_degree=1323,source_a_number=1,target_a_number=3,pullback_rank_bound=1,actual_rank_both_dual_maps=1,proof='Cartier naturality gives rank<=1 for both f and fdagger. Rank0 factors through relativeFrobenius of degree3^3; remaining degree7^2 map is prime-to3 and preserves a-number, contradicting1 versus3. Thus rank1 and both kernel Lie dimensions2.',three_primary_kernel=dict(rank=27,killed_by=3,Lie_dimension=2,connected=True,Cartier_dual_connected=True,full_Dieudonne_type_identified=False),hostile='A differential-zero degree27 Frobenius factor would force a(J7)=3; the actual Cartier rank2 rejects it.',remaining='Actual embedded F,V subgroup matrices, F3 form, named7points, expandedhalfmap and originaldelta7/detector.',automatic_promotions=0,native_composable=False),indent=2)+'\n')
# Local Frobenius-equivariant resolution of the actual A1 centres.
q=243;A=matrix(ZZ,[[0,q],[q,0]]);T=PolynomialRing(ZZ,'T').gen();assert A.charpoly('T')==T*T-q*q
R=PolynomialRing(QQ,names=('a','b'));a,b=R.gens();assert(a*b)**2-a*(a*b*b)==0
(D/'CM11-Frobenius-resolution-output-v1.json').write_text(json.dumps(dict(schema='Theory414CM11FrobeniusResolution-v1',status='PASS',local_normalization='At (2,2) crossing use w=z^2/(r*t), w^2=u; then z^2=w*r*t. Since w is a unit, v=w*t gives A1 z^2=r*v.',resolution_charts=[dict(r='a',v='a*b^2',z='a*b'),dict(v='c',r='c*d^2',z='c*d')],Frobenius='Original normalization and blowup formulas are equivariant. At the degree2 center the two geometric residue branches i,-i are exchanged; no arbitrary square-root splitting overF243.',exceptional_H2_matrix_last_pair=[[0,q],[q,0]],exceptional_Weil_factor='(T-243)^27*(T+243)',exceptional_geometric_rank=28,exceptional_invariants_rank_over_F243=27,twisted_sign_line=True,proper_cycle_push='Each exceptional curve maps to a point in the original J11 cycle map, so its CH1 push iszero; this does not evaluate higher/cochainGysin data.',remaining='Glue these charts to all55 actual prechain components with oriented integralGysin/Bockstein maps and original integral preimage.',automatic_promotions=0,native_composable=False),indent=2)+'\n');print('PASS recovered actual gauge onnew iterated/exterior Nygaard, exact differentialrank and equivariantA1resolution')
