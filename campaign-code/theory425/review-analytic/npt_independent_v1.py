"""Actual-state input reconstruction, independent BKM gradient and descent."""
from sage.all import *
from pathlib import Path
import json,hashlib,os
D=Path(__file__).parent;A=D.parent/'analytic';RB=RealBallField(240)
os.chdir(D.parents[2])
# Reconstruction is necessary frozen input, not a rerun of old searches.
path=Path('campaign-code/theory424/analytic/npt_full_population_v1.py')
prefix=path.read_text().split('for ix,target in enumerate')[0]
ns={'__file__':str(D/'npt_independent_v1.py')};exec(compile(prefix,str(path),'exec'),ns)
initial=ns['initial'];blocks=ns['blocks'];old=json.loads(Path('campaign-code/theory424/analytic/npt-full-population-output-v1.json').read_text())['best']
state=[[matrix(AA,M) for M in row] for row in initial]
r,k,j=old['target'];state[r][k][j,j]+=QQ(old['h'])
r,k,j=old['reference'];state[r][k][j,j]-=QQ(old['h'])
mass=sum(M.trace() for row in state for M in row);assert mass==QQ(7200061)/7200000
state=[[M/mass for M in row] for row in state]
q=QQ(2)/5;lam=QQ(17)/10;weights=[q,1-q]

# Spectral projectors in algebraic numbers, then rigorous logarithmic divided differences.
def log_and_bkm(M,V):
 size=M.nrows();Id=identity_matrix(AA,size)
 if size==1:return matrix(RB,[[RB(M[0,0]).log()]]),matrix(RB,[[RB(V[0,0]/M[0,0])]])
 tr=M.trace();delta=((M[0,0]-M[1,1])**2+4*M[0,1]**2).sqrt()
 assert delta>0
 vals=[(tr+delta)/2,(tr-delta)/2];assert vals[1]>0
 projs=[(M-vals[1]*Id)/delta,(vals[0]*Id-M)/delta]
 L=sum((RB(z).log()*P.change_ring(RB) for z,P in zip(vals,projs)),matrix(RB,size))
 B=matrix(RB,size)
 for i in range(2):
  for j in range(2):
   c=1/RB(vals[i]) if i==j else (RB(vals[i]).log()-RB(vals[j]).log())/RB(vals[i]-vals[j])
   B+=c*(projs[i]*V*projs[j]).change_ring(RB)
 return L,B

def evaluate_and_gradient(arr):
 S=[X+Y for X,Y in zip(*arr)];logs=[[],[]];Gs=[[],[]];bkms=[[],[]]
 ent=RB(0);prodv=RB(0)
 for r in range(2):
  for k,M in enumerate(arr[r]):
   gen=lam*(M-diagonal_matrix(AA,M.diagonal()))+M-weights[r]*S[k]
   L,B=log_and_bkm(M,gen);logs[r].append(L);Gs[r].append(gen);bkms[r].append(B)
   condlog=L-diagonal_matrix(RB,[RB(weights[r]*z).log() for z in S[k].diagonal()])
   fixedlog=L+RB(QQ(27)/weights[r]).log()*identity_matrix(RB,M.nrows())
   ent+=(M.change_ring(RB)*condlog).trace();prodv+=(gen.change_ring(RB)*fixedlog).trace()
 grad=[[],[]]
 for r in range(2):
  for k,M in enumerate(arr[r]):
   L=logs[r][k];other=logs[1-r][k]
   fixedL=L+RB(QQ(27)/weights[r]).log()*identity_matrix(RB,M.nrows())
   fixedOther=other+RB(QQ(27)/weights[1-r]).log()*identity_matrix(RB,M.nrows())
   gp=lam*(fixedL-diagonal_matrix(RB,fixedL.diagonal()))+(1-weights[r])*(fixedL-fixedOther)+bkms[r][k]
   ge=L-diagonal_matrix(RB,[RB(weights[r]*z).log() for z in S[k].diagonal()])
   grad[r].append((ent*gp-prodv*ge)/(ent*ent))
 mean=sum(M.trace() for row in grad for M in row)/54
 grad=[[M-mean*identity_matrix(RB,M.nrows()) for M in row] for row in grad]
 return ent,prodv,grad

record=json.loads((A/'npt-full-gradient-output-v1.json').read_text())
def retained_ball(s):return RB(RealIntervalField(240)(s))
directions=[[matrix(AA,[[QQ(z) for z in row]for row in M])for M in r]for r in record['rational_direction']]
assert sum(M.trace()for row in directions for M in row)==0
E,P,gradient=evaluate_and_gradient(state)
derivative=sum((G*V.change_ring(RB)).trace()for gr,dr in zip(gradient,directions)for G,V in zip(gr,dr))
assert derivative.upper()<0 and (derivative-retained_ball(record['step']['derivative'])).contains_zero()
h=QQ(record['step']['step']);changed=[[M+h*V for M,V in zip(row,drow)]for row,drow in zip(state,directions)]
assert all(M.trace()>0 and M.det()>0 for row in changed for M in row)
assert sum(M.trace()for row in changed for M in row)==1
Enew,Pnew,_=evaluate_and_gradient(changed);gain=P/E-Pnew/Enew
assert gain.lower()>0 and (Pnew/Enew-retained_ball(record['step']['quotient'])).contains_zero()
minors=[]
for r in range(2):
 T=matrix(AA,3)
 for i in range(3):
  ix=10*i;k=next(j for j,(ids,_)in enumerate(blocks[r])if ix in ids);pos=blocks[r][k][0].index(ix);T[i,i]=changed[r][k][pos,pos]
 for k,(i,j)in enumerate([(0,1),(0,2),(1,2)]):T[i,j]=T[j,i]=changed[r][k][0,1]
 minors.append(T.det())
assert min(minors)<0
# Different tiny steps corroborate derivative and show an open descent interval.
controls=[]
for step in [QQ(1)/10**9,QQ(1)/10**10]:
 ee,pp,_=evaluate_and_gradient([[M+step*V for M,V in zip(row,drow)]for row,drow in zip(state,directions)])
 em,pm,_=evaluate_and_gradient([[M-step*V for M,V in zip(row,drow)]for row,drow in zip(state,directions)])
 fd=(pp/ee-pm/em)/(2*step)
 assert (fd-derivative).abs().upper()<QQ(1)/1000
 controls.append({'step':str(step),'central_difference':str(fd),'difference_from_derivative':str(fd-derivative)})
out={'schema':'Theory425IndependentNPTBKMReview-v1','mass':str(mass),'normalized_trace':'1','entropy':str(E),'production':str(P),'quotient':str(P/E),'new_quotient':str(Pnew/Enew),'gain':str(gain),'derivative':str(derivative),'NPT_minors':list(map(lambda z:str(RB(z)),minors)),'changed_step_controls':controls,'tangent_dimension':2*27**2-1,'all_offblock_and_imaginary_derivatives':'zero because full BKM gradient is real symmetric in retained block decomposition','source_scope':'EP/(2D_E) is MLSI upper bound, not EP/D_E','independent_spectral_BKM_implementation':True,'input_reconstruction_only_no_old_search':True,'automatic_promotions':0}
(D/'npt-independent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('NPT INDEPENDENT PASS',out['gain'],flush=True)
