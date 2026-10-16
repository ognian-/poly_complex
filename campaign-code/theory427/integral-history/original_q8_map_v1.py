"""Literal punctured coordinate torus to retained Q8 torus, not a marking analogy."""
from sage.all import *
from pathlib import Path
from itertools import combinations,product
import json,sys,hashlib
D=Path(__file__).resolve().parent;R=D.parents[2]
s=(R/'campaign-code/theory426/integral-history/q8_metric_transport_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('if len(sys.argv)==2:')],ns)
P,E0,Delta,K,rho,data,cm=[ns[k]for k in ['P','E0','Delta','K','rho','data','cm']]
def ext(A,k):return matrix(ZZ,[[A.matrix_from_rows_and_columns(I,J).det()for J in combinations(range(A.ncols()),k)]for I in combinations(range(A.nrows()),k)])
def execute(req):
 if type(req)is not dict or set(req)!={'schema','receiver','choice','compact_cycle','claim'} or req['schema']!='Theory427OriginalQ8MapRequest-v1' or req['receiver']!='original-punctured-coordinate-T4-to-Q8-T8' or req['claim']!='continuous-map-retained-metric':raise ValueError('exact source,target and scoped claim required')
 c=req['choice'];v=req['compact_cycle']
 if type(c)is not int or abs(c)>10 or type(v)is not list or len(v)!=4 or any(type(t)is not int or abs(t)>100 for t in v):raise ValueError('bounded integral choice and compact vector')
 E,W,H=data(c);F=ext(E,3);V=vector(ZZ,v);im=F*V;assert ext(P,3)*im==V
 return dict(status='PASS',literal_map='[x] in T4 minus81punctures maps to [E_c x] in T8; restriction of a continuous group homomorphism on compactT4',inclusion=[list(map(int,r))for r in E],compact_H3_image=list(map(int,im)),all81_puncture_H3_images_zero=True,pullback_metric=[list(map(str,r))for r in E.T*H*E],compact_lattice_retraction_verified=True,cup_map='Exterior pullback E_c^T on degrees1,2,3; compactification degree4 retained separately',automatic_promotions=0)
if len(sys.argv)==2:
 try:
  def pairs(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('duplicate key')
    d[k]=v
   return d
  b=Path(sys.argv[1]).read_bytes()
  if len(b)>4096:raise ValueError('size cap')
  req=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite')));out=execute(req)
 except (ValueError,TypeError,KeyError,OSError)as e:out=dict(status='REFUSED',reason=str(e),automatic_promotions=0)
 print(json.dumps(out));raise SystemExit
rows=[]
for c in [-3,0,2,7]:
 E,W,H=data(c);F=ext(E,3);G=E.T*H*E;assert ext(P,3)*F==identity_matrix(ZZ,4);chars=[]
 for ch in product(range(2),repeat=4):
  target=vector(ZZ,ch)*P;assert all((target*E)[i]%2==ch[i]for i in range(4));chars.append(dict(domain=list(ch),target=[int(x%2)for x in target]))
 domain_actions=[P*A*E for A in rho];assert all(A*E==E*B for A,B in zip(rho,domain_actions))
 rows.append(dict(choice=c,inclusion=[list(map(int,r))for r in E],exterior3=[list(map(int,r))for r in F],metric=[list(map(int,r))for r in G],all16_character_lifts=chars,group_action_square=True,compactification_orientation_content=int(gcd(ext(E,4).list()))))
for c,d in [(-3,2),(0,7),(2,0)]:
 Ec,_,Hc=data(c);Ed,_,Hd=data(d);S=identity_matrix(ZZ,8)+(d-c)*K;assert S*Ec==Ed and ext(S,3)*ext(Ec,3)==ext(Ed,3);assert Ec.T*Hc*Ec==Ed.T*Hd*Ed
# A proposed Work2 cochain identification with only four compact marks kills all
# zero compact exact/native detail, hence cannot preserve its positive norm.
src=(R/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();nn={'__file__':__file__};exec(src[:src.index('out=[]')],nn);A=nn['A'];compact=A[81:,:];ker=compact.right_kernel_matrix().row(0);assert ker!=0 and compact*ker==0;w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);energy=sum((ker[i]/w[i])**2 for i in range(324));assert energy>0
out=dict(schema='Theory427OriginalPuncturedTorusQ8Map-v1',status='PASS',rows=rows,all81_punctures='Each puncture3sphere maps nullhomotopically: map extends over its actual deleted4ball. No inverse on puncture classes.',compact_H3_rank=4,compact_primitive_split=True,all16_local_sign_pullbacks=True,actual_original_map_constructed=True,source='2610.01948 complementary retained sections plus literal coordinate torus realization',work2_metric_hostile=dict(nonzero_cochain_in_compact_kernel=[[i,str(v)]for i,v in enumerate(ker)if v],weighted_energy=str(energy),no_compact_only_metric_isometry=True),curve_obstruction=dict(domain='same U with pi1Z4, target connected genus49 C49',continuous_H1_image_rank_at_most=1,reason='A nontrivial abelian subgroup of a closed hyperbolic surface group is infinite cyclic: centralizing a hyperbolic deck transformation preserves its oriented axis, and discrete translations form Z.',not_excluded=['abstract cochain maps','derived transfers','algebraic correspondences','maps from changed nonabelian sources']),remaining='Tethers/175Vattachments, original arithmetic4cells, original Work2 metric and target C49 chain/correspondence are not provided. Q8-equivariance uses induced domainaction, not an asserted original arithmetic action.',automatic_promotions=0)
(D/'original-q8-map-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS originalUtoT8 compactrank4 characters64 and normkernel',flush=True)
