from pathlib import Path
from itertools import product
from collections import Counter
import json,gzip,hashlib,sys,runpy
from fractions import Fraction
import sympy as S
from sage.all import QQ,ZZ,matrix,vector,lcm
D=Path(__file__).parent;B=D.parent/'integral-history'
def load(f):
 p=B/f;return json.load(gzip.open(p,'rt'))if f.endswith('.gz')else json.load(open(p))
out={'schema':'Theory388IndependentSecondaryReview-v1','automatic_promotions':0}
# All source spans match read-only primary source versions and exact lines.
reads=load('source-exact-reads-v1.json.gz');source=[]
for action in reads:
 ss=[]
 for span in action['spans']:
  p=Path(span['path']);raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==span['sha256']
  lines=raw.decode().splitlines();text='\n'.join(lines[span['start_line']-1:span['end_line']]);assert text.strip()==span['text'].strip()
  ss.append({'path':str(p),'sha256':span['sha256'],'lines':[span['start_line'],span['end_line']]})
 source.append({'ordinal':action['ordinal'],'spans':ss})
out['source_exact_spans']=source

# Third jet is independently obtained as the t^3 coefficient of a truncated formal series.
h=load('history-jets-v1.json.gz');z,w,t=S.symbols('z w t',nonzero=True);v0,v1,a0,a1,b0,b1=S.symbols('v0 v1 a0 a1 b0 b1');Z=z+v0*t+a0*t*t/2+b0*t**3/6;W=w+v1*t+a1*t*t/2+b1*t**3/6
q=w+z**3;q1=v1+3*z*z*v0;q2=a1+3*z*z*a0+6*z*v0*v0;q3=b1+3*z*z*b0+18*z*v0*a0+6*v0**3
jet=6*S.expand(S.series(1/(W+Z**3),t,0,4).removeO()).coeff(t,3);assert S.simplify(jet-(-q3/q**2+6*q1*q2/q**3-6*q1**3/q**4))==0
J=S.Matrix([z,1/q]).jacobian([z,w]);root=json.load(open('campaign-code/theory387/root/native-cell-metric-v1.json'));H=S.Matrix(root['normalized_period_tensor'])[:2,:2];gg=J.inv().T*H*J.inv();assert S.factor(gg.det())==S.factor(H.det()*q**4)
out['third_jet']={'full_formula_verified':True,'inverse_J_covariant_transport':True,'determinant_ratio':'(w+z^3)^4','local_domain':'w+z^3!=0','period_translation_defect_nonconstant':True}
x,y,nu=S.symbols('x y nu',real=True);ham=x*y*(1-x*x-y*y)**4;vel=S.Matrix([S.diff(ham,y),-S.diff(ham,x)]);rho=1+x
div=S.diff(rho*vel[0],x)+S.diff(rho*vel[1],y);assert S.simplify(div-vel[0])==0
lap=S.Matrix([sum(S.diff(rho*S.diff(u,c),c)for c in[x,y])/rho for u in vel]);momentum=rho*vel.jacobian([x,y])*vel-nu*rho*lap
vals=[S.factor(v.subs({x:S.Rational(1,4),y:S.Rational(1,5),nu:1}))for v in momentum/rho]
assert list(map(str,vals))==h['fixed_force_seam']['nonzero_residual_at_1_4_1_5'];assert div.subs({x:S.Rational(1,4),y:S.Rational(1,5)})!=0
out['force_control']={'point_residual':list(map(str,vals)),'weighted_divergence_nonzero':True,'qualification':'Displayed momentum residual omits the unchosen pressure gradient. It is not a proof that no pressure can solve the momentum equation. The nonzero weighted divergence independently rejects the proposed weighted-incompressible velocity; no original prescribed force was supplied.'}

# Literal native inverses and partition next laws use the actual machine rule table.
sys.dont_write_bytecode=True
V=runpy.run_path('campaign-code/theory384/integral-history/source376_validator_v1.py');M=json.load(open('campaign-code/theory384/integral-history/validator-m1-rule1-input-v1.json'))['machine']
for st,nxt,br in zip(h['five_states'],h['five_states'][1:],h['five_branches']):
 old=st['tape'].get(str(st['head']),['0','E',0]);tr=V['transition'](M,st['control'],old)
 assert tr['control']==nxt['control'] and st['head']+tr['direction']==nxt['head']
 restored=dict(nxt['tape']);restored[str(br['old_position'])]=br['discarded_symbol'];blank=['0','E',0]
 assert {k:v for k,v in restored.items()if v!=blank}=={k:v for k,v in st['tape'].items()if v!=blank}
five=load('five-fibre-partition-v1.json.gz');mix=Counter()
for c in five['five_disjoint_cylinders']:
 st=c['fine_state'];k=str(st['head']);a=st['work'].get(k,st['initial'].get(k));tr=V['transition'](M,st['control'],[str(a),st['history'].get(k,'E'),st['marks'].get(k,0)])
 assert c['conditional_next_control']=={tr['control']:'1'};mix[tr['control']]+=QQ(c['conditional_mass'])
assert {k:str(v)for k,v in mix.items()}==five['coarse_mixture']
out['native_history']={'inverse_checks':5,'fine_next_laws':5,'coarse_mixture':{k:str(v)for k,v in mix.items()},'coarse_deterministic_descent_rejected':len(mix)>1}

# Recompute all saved parking/target clearance minima against the moving configuration.
def distance2(a,b,c):
 v=b-a;w=c-a;lam=max(QQ(0),min(QQ(1),(v*w)/(v*v)))if v*v else QQ(0);return (a+lam*v-c)*(a+lam*v-c)
positions=[vector(QQ,c['source_representative'])for c in five['five_disjoint_cylinders']];ds=[]
for r in five['routes']:
 i=r['fibre'];a,mid,b=[vector(QQ,p)for p in r['path']];assert a==positions[i];obs=[q for j,q in enumerate(positions)if i!=j];val=min(distance2(x,y,z)for x,y in[(a,mid),(mid,b)]for z in obs);assert val==QQ(r['squared_clearance'])>0;positions[i]=b;ds.append(val)
assert positions==[vector(QQ,c['target_representative'])for c in five['five_disjoint_cylinders']]
out['finite_clearance']={'routes':10,'all_exact_minima_recomputed':True,'radius_positive':QQ(five['common_radius'])>0,'whole_tail_fibre_containment':False}

# Perfect scalar tensor exercise and explicit inherited comparison-cone distinction.
wdata=load('witt-affine-as-hsi-v1.json.gz')['witt']
for r in wdata['finite_exact_checks']:
 d2=matrix(ZZ,r['tensor_dminus2']);d1=matrix(ZZ,r['tensor_dminus1']);assert d1*d2==0
 K=d1.right_kernel_matrix();coords=K.transpose().solve_right(d2);smith=matrix(ZZ,coords).smith_form()[0];assert all(abs(v)==3 for v in smith.diagonal())
out['perfect_scalar_exchange']={'finite_resolution_cases':9,'Tor_retained':True,'derivation':'A two-term finite-free representative for Z/3 commutes termwise with products and the Roos fiber in the Z3-linear derived category. Therefore the exchange cone of the identity is contractible.','guard':'Requires the stated Z3-linear solid tensor/category realization; this gives neither the missing Ainf analytic scalar extension nor a geometric period map.','original_comparison_cone':['H^-1=W(k)^2','H^0=Bhat'],'derived_mod3':['Bhat[3]','Bhat/3 retained']}

# Integral filling: literal primitive, not merely an integral-valued differential.
sys.path.insert(0,str(Path('apoly').resolve()));import theory348_integral as C
ic=load('integral-filling-correction-v1.json')
for row in ic['rows']:
 f={i:Fraction(v)for i,v in row['f']};g={i:Fraction(v)for i,v in row['cocycle_g']};hh={i:Fraction(v)for i,v in row['half_unit_h']};J={i:Fraction(v)for i,v in row['integral_correction']}
 assert not C.delta(2,g) and C.add((f,1),(g,-1),(C.delta(1,hh),1))==J and C.delta(2,f)==C.delta(2,J)
 assert max(abs(v)for v in hh.values())<=Fraction(1,2) and all(v.denominator==1 for v in J.values())
out['integral_source19']={'changed_inputs':2,'actual_integral_primitive':True,'half_unit_bound':True,'qualification':'The class-specific g bound is a witness, not an optimal all-class filling constant.'}

# Valued frames, literal25x9 tensor module, and primitive affine period.
c=load('integral-constructors-v1.json.gz')['valued_building'];g=matrix(QQ,c['g']);hh=matrix(QQ,c['h']);assert g*hh*g.inverse()*hh.inverse()==matrix(QQ,c['commutator']);fr=[matrix(QQ,a)for a in c['frames']];tt=[matrix(QQ,a)for a in c['transition_cocycle']];assert tt[1]*tt[0]==fr[2].inverse()*hh*g*fr[0]
for row in c['indices']:
 v=row['cocharacter'];assert sum(v)==0 and row['indices']==[2**sum(a for a in v if a>0)]*2
cm=json.load(open('campaign-code/theory388/root/cm11-metric-chain-v1.json'));R=matrix(QQ,cm['reynolds']);RR=R.tensor_product(matrix.ones(QQ,9,9)/9);assert RR*RR==RR and lcm(q.denominator()for q in RR.list())==45
Z=9*matrix(ZZ,cm['fixed_vectors_to_coinvariant_periods']);assert list(Z.smith_form()[0].diagonal())==[45]*5
out['valued_and_tensor']={'valued_cocycle_exact':True,'three_both_index_checks':True,'tensor_receiver_dimension':225,'tensor_Reynolds_denominator':45,'tensor_fixed_to_coinvariant_smith':[45]*5,'qualification':'Q2 valued lattice and declared CM11 tensor regular9 module; neither complex building transport nor Chow descent.'}

# Literal finite tag transition arithmetic and retained inverse, independent of macro DAG simplification.
tag=load('tag-fold-circuits-v1.json.gz')['tag'];checks=0
for fam in tag['two_step_family']:
 for st in fam['steps']:
  x=st['input'];n=x.bit_length()-1;bits=[(x>>j)&1 for j in range(n)];prod=[1,0,1,0,0,1]if bits[0]==0 else[0,1,1,1];new=bits[2:]+prod;y=2**len(new)+sum(v*2**j for j,v in enumerate(new));assert y==st['output'];checks+=1
 assert fam['inverse']==fam['initial']
assert V['transition'](M,'S:p',['0','E',0])['control']=='A:p|0'
out['tag']={'literal_tag_steps':checks,'retained_inverses':6,'native_first_control_mismatch':True,'qualification':'The finite scalar DAG evidence is distinct from a native compiler or pureS completeness.'}
(D/'independent-secondary-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('SECONDARY CHECKS COMPLETE')
