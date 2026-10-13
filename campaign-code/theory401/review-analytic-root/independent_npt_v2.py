"""Full 54-coordinate rebuild of the reported changed states and quotient."""
from sage.all import QQ,AA,matrix,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(190)
pin=json.load(open('campaign-code/theory401/analytic/coupled-npt-output-v1.json'))
t=QQ(pin['actual_base_parameter']);q=QQ(2)/5;lam=QQ(17)/10
p=[QQ(3)/10,QQ(2)/5,QQ(1)/2];etas=[QQ(3)/5,QQ(7)/10,QQ(4)/5]
pairs=[(0,1),(0,2),(1,2)]; direction=pin['changed_valid'][0]['signed_nine_direction']
def build(step):
    step=QQ(step)
    rho=matrix(AA,54)
    for r in range(2):
        pp=p if r==0 else [1-x for x in p]
        for k in range(27):
            rho[27*r+k,27*r+k]=(pp[k%3]+(-1)**r*(t*[-1,1,0][k%3]+step*direction[k%3]))/27
        for n,(i,j) in enumerate(pairs):
            a,b=27*r+9*i+j,27*r+9*j+i
            rho[a,b]=rho[b,a]=-etas[n]*AA(pp[i]*pp[j]).sqrt()/27-(-1)**r*t/27+step*direction[3+3*r+n]/27
    assert rho.trace()==1
    return rho
def log_of_block(A):
    if A.nrows()==1:return matrix(R,[[R(A[0,0]).log()]])
    tr=A.trace();gap=AA((A[0,0]-A[1,1])**2+4*A[0,1]**2).sqrt()
    hi=(tr+gap)/2;lo=(tr-gap)/2;assert lo>0
    alpha=(R(hi).log()-R(lo).log())/R(gap)
    beta=(R(hi)*R(lo).log()-R(lo)*R(hi).log())/R(gap)
    return alpha*A.change_ring(R)+beta*matrix.identity(R,2)
def measure(rho):
    sig=[q/27]*27+[(1-q)/27]*27
    reset=matrix(AA,54)
    for i in range(27):
        for j in range(27):
            s=rho[i,j]+rho[i+27,j+27]
            reset[i,j]=q*s;reset[i+27,j+27]=(1-q)*s
    G=lam*(rho-matrix.diagonal(rho.diagonal()))+rho-reset
    entropy=R(0);production=R(0);floor=AA(1)
    for rr in range(2):
        unused=set(range(27))
        groups=[]
        for i,j in pairs:
            ids=[9*i+j,9*j+i];unused.difference_update(ids);groups.append(ids)
        groups += [[k] for k in sorted(unused)]
        for ids in groups:
            ids=[27*rr+k for k in ids];A=rho.matrix_from_rows_and_columns(ids,ids)
            floor=min(floor,min(A.eigenvalues()))
            log=log_of_block(A)-R(sig[ids[0]]).log()*matrix.identity(R,len(ids))
            entropy+=(A.change_ring(R)*log).trace()
            production+=(G.matrix_from_rows_and_columns(ids,ids).change_ring(R)*log).trace()
    # Explicit partial transpose on the first 3-dimensional factor in each 3x9 block.
    pt=matrix(AA,54)
    for rr in range(2):
        for i in range(27):
            for j in range(27):
                a,b=divmod(i,9);c,d=divmod(j,9)
                pt[27*rr+9*c+b,27*rr+9*a+d]=rho[27*rr+i,27*rr+j]
    minima=[]
    for rr in range(2):
        ids=[27*rr+i for i in [0,10,20]]
        minima.append(min(pt.matrix_from_rows_and_columns(ids,ids).eigenvalues()))
    return production/entropy,floor,minima
def enc(x):
    x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
base=measure(build(0));results=[]
for step in [QQ(1)/100000,QQ(1)/10000,QQ(1)/1000]:
    v=measure(build(step));assert v[0].upper()<base[0].lower() and v[1]>0 and all(x<0 for x in v[2])
    results.append(dict(step=str(step),quotient=enc(v[0]),positive_floor=enc(v[1]),both_NPT_minima=[enc(x) for x in v[2]]))
(D/'independent-npt-output-v2.json').write_text(json.dumps(dict(schema='Theory401IndependentFullNPT-v1',base_quotient=enc(base[0]),changed_states=results,independent_full_coordinate_rebuild=True,input_direction_from_report=True,gradient_reconstruction_claimed=False,automatic_promotions=0),indent=2)+'\n')
print('PASS independent full 54-coordinate positive NPT and quotient comparisons')
