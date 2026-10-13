"""Literal native seven-edge positive flow phases and a guarded reset occupation law."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ,matrix,vector,PolynomialRing
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 src='campaign-code/theory396/root/adjacent-attachment-transfer-v1.json';j=json.loads((R/src).read_bytes());P=PolynomialRing(QQ,'s');s=P.gen();B=matrix(P,j['boundary']);b=B[1:,:]
 H=matrix(QQ,json.loads((R/'campaign-code/theory397/root/adjacent-hodge-metric-v1.json').read_bytes())['exact_energy_minimal_charge_section']);q=vector(P,[-1,s,0,0,0,1-s]);un=H*q[1:]
 x2=vector(P,[s+(QQ(1)/2-2*s/3),QQ(1)/2-2*s/3,QQ(1)/2-s/3,QQ(1)/2-s/3,QQ(1)/2-s/3,0,QQ(1)/2-2*s/3]);x3=vector(P,[s,0,1-s,1-s,1-s,0,0])
 pot1=vector(P,[0]+list((matrix(QQ,j['boundary'])[1:,:]*matrix(QQ,j['boundary'])[1:,:].transpose()).inverse()*q[1:]));b2=QQ(1)/2-2*s/3;c2=QQ(1)/2-s/3
 pot2=vector(P,[0,s+b2,s+2*b2,c2,2*c2,3*c2]);pot3=vector(P,[0,s,(3-2*s)/2,1-s,2*(1-s),3*(1-s)])
 rows=[]
 for bounds,x,pot in [([0,QQ(1)/2],un,pot1),([QQ(1)/2,QQ(3)/4],x2,pot2),([QQ(3)/4,1],x3,pot3)]:
  assert B*x==q;mu=x-B.transpose()*pot;assert all(x[i]*mu[i]==0 for i in range(7))
  assert all(v(t)>=0 for v in list(x)+list(mu)for t in bounds)
  rows.append(dict(parameter_interval=list(map(str,bounds)),flow=list(map(str,x)),potential=list(map(str,pot)),nonnegative_multiplier=list(map(str,mu)),energy=str(x.dot_product(x)),inactive_edges=[i for i in range(7)if x[i]==0]))
 # Six observed states (x,y); forward x steps, and an explicitly changed stochastic reset.
 states=[(x,y)for x in range(3)for y in range(2)];idx={a:i for i,a in enumerate(states)};Q=matrix(QQ,6,6)
 for i,(x,y)in enumerate(states):
  if x<2:Q[i,idx[x+1,y]]=1
  else:
   for yy,w in [(0,QQ(5)/9),(1,QQ(4)/9)]:Q[i,idx[0,yy]]=w
  Q[i,i]=-1
 pi=vector(QQ,[QQ(5 if y==0 else 4)/27 for x,y in states]);assert pi*Q==0 and sum(pi)==1 and Q.rank()==5
 # Original DAG has no nonzero nonnegative divergence-free edge current.
 height=vector(QQ,[sum(v['address'])for v in j['vertices']]);assert B.transpose()*height==vector(P,[1]*7)
 out=dict(schema='Theory398NativePositiveFlowAndReset-v1',automatic_promotions=0,inputs=[pin(src),pin('campaign-code/theory397/root/adjacent-hodge-metric-v1.json'),pin('campaign-code/theory397/root/native-itinerary-bar-probe-v1.json')],flow_request='Unit current from literal vertex(0,0), with amount s absorbed at(1,0) and1-s at(2,1), 0<=s<=1, fixed unit edge metric and original oriented7edges.',exact_KKT_phases=rows,positive_flow_first_wall='1/2',positive_flow_second_wall='3/4',proof='For any other feasible nonnegative y, ||y||²-||x||²=||y-x||²+2mu·y>=0 using B(y-x)=0 and mu·x=0. Strict convexity gives uniqueness.',original_occupation_obstruction='Every original orientededge raises literal height x+y by1. A nonnegative divergence-free current c satisfies0=height^T Bc=sum c_e, hence c=0; stationary positive occupation with nonzero original forward rates is impossible.',changed_reset_generator=[[str(v)for v in row]for row in Q.rows()],changed_reset_stationary_law=list(map(str,pi)),reset_edges=[[[2,y],[0,yy],str(QQ(5 if yy==0 else 4)/9)]for y in range(2)for yy in range(2)],guards=['Positive flows solve this declared combinatorial transport objective, not original physical Work2 boxes or elapsed clock.','Reset edges and random choice are NEW transitions. The actual input selector law equals this changed stationary law, but no primitive native or physical reset implementation follows.','Adding reset attachments changes the original path complex. Original DGA/bar morphism applies on retained original cells only.'],native_composition=False,whole_parent_closed=False)
 (D/'native-positive-flow-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS three exact positive KKT phases; DAG height obstruction; changed6state reset invariant law')
if __name__=='__main__':main()
