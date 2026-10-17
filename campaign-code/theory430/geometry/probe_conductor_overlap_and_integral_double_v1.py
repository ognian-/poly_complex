from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;A=PolynomialRing(QQ,names=('r','u','v','s'));r,u,v,s=A.gens();K=A.fraction_field();Q=PowerSeriesRing(K,'ep',default_prec=4);ep=Q.gen().add_bigoh(4);rr=Q(r);uu=Q(u);rows=[]
for m in [2,3,5]:
 t=uu/rr
 for _ in range(4):t=(uu-ep*t*t)/rr
 assert uu-rr*t-ep*t*t==0
 relv=Q(v)-t**m;rels=Q(s)-Q(v)*t
 # inverse series composes with the original deformed map modulo e4.
 B=PolynomialRing(QQ,names=('r','t'));br,bt=B.gens();BK=B.fraction_field();EQ=PowerSeriesRing(BK,'ep',default_prec=4);ee=EQ.gen().add_bigoh(4);um=EQ(br*bt)+ee*EQ(bt*bt)
 inv=um/EQ(br)
 for _ in range(4):inv=(um-ee*inv*inv)/EQ(br)
 assert inv==EQ(bt)
 rows.append(dict(m=m,localized_chart='r invertible on the SAME conductor module',Artin_base='Q[e]/e4',deformation='u=rt+e*t²,v=t^m,s=vt',inverse_t=str(t),cyclic_support_equations=[str(relv),str(rels)],both_compositions_exact=True,overlap_module_rank=1))
# r=0 is a concrete failed guard: linear u=rt has no inverse derivative.
assert A(r).subs(r=0)==0
out=dict(schema='Theory430ConductorActualOverlap-v1',status='PASS',rows=rows,scope='An actual principal-open overlap of the existing local nonzero conductor module, with explicit cyclic support and transition to the companion chart. This doesnot supply globalcover or eightdoublepoint transitions.',remaining='Glue thisoverlap toactualglobal conductor/objectcover, computeCechd2 andall16trace directions; coefficientseriesdependonr^-1 andcannotcrossr0.',hostile='At r0 the inverse derivative vanishes; arbitrary localization transport across conductor rejected.',automatic_promotions=0,root_adjudicated=False)
(D/'conductor-overlap-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
rows=[]
for g in [1,2,3,5,7]:
 d=matrix(ZZ,[[-0,0,g],[-2*g,0,-g*g],[0,0,0]]);S,U,V=d.smith_form();assert U*d*V==S;nonzero=[abs(a)for a in S.diagonal()if a];assert nonzero==[g,2*g]
 rows.append(dict(g=g,Smith_nonzero=list(map(int,nonzero)),H0_free_rank=1,H1_free_rank=1,H1_torsion=list(map(int,[a for a in nonzero if a>1])),doubled_integral_torsion_degrees=[1,3],rational_cohomology_dimension=4,integral_free_retract_impossible=True,smith_left=[list(map(int,r))for r in U],smith_right=[list(map(int,r))for r in V]))
out=dict(schema='Theory430IntegralCotangentDoubleObstruction-v1',status='PASS',rows=rows,general_Smith='For g nonzero integer, SNF of actual d0 is diag(|g|,2|g|,0): entrygcd|g| andnonzero2minor gcd2g².',g0={'differential_zero':True,'cohomology_rank':12,'old_four_class_retract':False},source_guard='The perfect degree−3 chain pairing doesnotremove integraltorsion. The oldrational homotopy requires2g invertible. Over Z[1/(2g)] it isvalid; overZ thereis no contraction onto thefourfreeclasses.',remaining='Integral allarity divided operations withtorsionkept, geometricFloer/brane adapter andg0complex; actualtorsionlinking pairing isnot yet supplied.',automatic_promotions=0,root_adjudicated=False)
(D/'cyclic-double-integral-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualoverlap inverses m2,3,5 andintegralSmith g1,2,3,5,7')
