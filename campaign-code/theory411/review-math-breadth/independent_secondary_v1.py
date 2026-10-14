"""Further independently adjudicated changed witnesses and late lattice input."""
from sage.all import *
from pathlib import Path
from itertools import product
import os,json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];os.chdir(ROOT)
out={'schema':'Theory411BreadthSecondaryChecks-v1','automatic_promotions':0};pins={}
def read(p):
 raw=Path(p).read_bytes();pins[p]=hashlib.sha256(raw).hexdigest();return json.loads(raw)
def done(k,v):
 out[k]=v;(D/'independent-secondary-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(k,'PASS',flush=True)
for lane in ['root/marking','integral-history']:
 s=read('campaign-code/theory411/'+lane+'/seal-v2.json')
 for row in s['files']:
  raw=Path(row['path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==row['sha256']
 done(lane+'_append_seal',len(s['files']))
T=matrix(ZZ,read('campaign-code/theory409/analytic/period-transport-output-v1.json')['deck_matrix']);I=identity_matrix(ZZ,20)
Ko=(T**3+I).right_kernel();K2=(T+I).right_kernel();K6=(T*T-T+I).right_kernel()
assert [K.rank() for K in [Ko,K2,K6]]==[12,4,8]
# Concatenate the actual saturated sublattice bases rather than asking for a
# rational vector-space sum; this tests the integral gluing directly.
coord=matrix(ZZ,[Ko.coordinate_vector(v) for v in list(K2.basis())+list(K6.basis())])
sf=list(coord.smith_form()[0].diagonal());assert sf==[1]*8+[3]*4 and abs(coord.det())==81
Q2=matrix(QQ,[Ko.coordinate_vector((T*T-T+I)*v/3) for v in Ko.basis()])
Q6=identity_matrix(QQ,12)-Q2
assert Q2*Q2==Q2 and Q6*Q6==Q6 and Q2*Q6==0
assert Q2.denominator()==3 and Q6.denominator()==3
assert 2*10-2==6*(-2)+6*5 and 2*4-2==3*(-2)+6*2
done('odd_character',{'ranks':[12,4,8],'Smith':sf,'index':81,'projector_denominators':[3,3],
 'Prym_dimensions':{'degree3_genus2_quotient':8,'degree2_genus4_quotient':6},'primitive6_dimension':4,
 'qualification':'Integral character gluing index81 is distinct from the four-map target image index9.'})

ns={'__file__':str(D/'source_prefix_math_input.py')}
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text()
exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k] for k in ['A','Ar','rows']]
p=read('campaign-code/theory411/integral-history/work2-next-transverse-v1.json')
old=read('campaign-code/theory410/integral-history/work2-transverse-successor-v1.json')
first=read('campaign-code/theory410/integral-history/work2-transverse-v1.json')
R=PolynomialRing(QQ,'s');s=R.gen();u=vector(R,p['scaled324']);lm=vector(R,p['multipliers']);w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)])
per=vector(R,p['full85_periods']);n=vector(ZZ,p['integer_periods']);rad=R(p['radius']);lo,hi=map(QQ,p['globally_certified_interval'])
assert [lo,hi]==list(map(QQ,p['KKT_interval']))
assert A*vector(R,[u[i]*w[i] for i in range(324)])==per-n
assert all(u[i](lo)==R(old['scaled324'][i])(lo) for i in range(324))
act=dict(p['active_bounds']);grad=2*u+(Ar*diagonal_matrix(w)).T*lm
for i in range(324):
 assert all(abs(u[i](t))<=rad(t) for t in [lo,hi])
 if i in act:
  assert u[i]==act[i]*rad and all(act[i]*grad[i](t)<=0 for t in [lo,hi])
 else:assert grad[i]==0
norms=[sum(abs(A[i,j])*w[j] for j in range(324)) for i in range(85)]
boxes=[range(ceil(min((per[i]-norms[i]*rad)(lo),(per[i]-norms[i]*rad)(hi))),floor(max((per[i]+norms[i]*rad)(lo),(per[i]+norms[i]*rad)(hi)))+1) for i in range(85)]
sectors={tuple(z) for z in product(*boxes) if sum(z[:81])==0}
assert sectors=={tuple(r['integer_periods']) for r in p['all_sector_duals']}
for row in p['all_sector_duals']:
 y=vector(QQ,row['dual']);nn=vector(ZZ,row['integer_periods']);gap=y*(per-nn)-rad
 assert gap==R(row['gap']) and min(gap(lo),gap(hi))>=0
 assert sum(abs(v)*w[i] for i,v in enumerate(A.T*y))<=1
E=u*u;assert E==R(p['energy'])
for row,previous in zip(p['all80_secondary_gaps'],old['all80_secondary_gaps']):
 g=R(previous['gap'])+R(first['energy'])-E
 assert g==R(row['gap']) and g.degree()<=2 and g[2]<=0 and min(g(lo),g(hi))>0
assert all(grad[i](hi)==0 for i,sg in p['zero_active_multipliers'])
done('work2',{'all_original_equations':85,'coordinates':324,'sectors':len(sectors),'corrected_secondary_gaps':len(p['all80_secondary_gaps']),
 'interval':[str(lo),str(hi)],'endpoint_zero_multipliers':p['zero_active_multipliers'],
 'depth':'Independent exact saved-witness KKT, entire box enumeration, supports and corrected concave gaps. Does not rerun PPL maximality optimization.'})

# Exact combinatorial positivity for the changed 162-state coupled graph.
head=matrix(ZZ,81,81,lambda i,j:int(i!=j and ((i<40)==(j<40) or i%3==j%3)))
assert all(x>0 for x in (head*head).list())
adj=matrix(ZZ,162,162,lambda i,j:int((i%2==j%2 and head[i//2,j//2]) or (i//2==j//2 and i%2!=j%2)))
assert all(x>0 for x in (adj**3).list())
assert head[0,42]>0 and (2 if 0<40 else 1)!=(2 if 42<40 else 1)
done('coupled_entropy_graph',{'head_q2_positive':True,'coupled_q3_positive':True,'actual_noncommuting_transition':[0,42],
 'authority':'Exact support plus reviewed Dyson/Kraus proof; no numerical eigenvalue promoted.'})

(D/'secondary-input-pins-v1.json').write_text(json.dumps({'files':[{'path':p,'sha256':v} for p,v in pins.items()]},indent=2)+'\n')
