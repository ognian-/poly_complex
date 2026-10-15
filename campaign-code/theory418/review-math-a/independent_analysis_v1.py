"""Independent full-matrix differential and positive-integral diagnostics.

Numerical diagnostics supplement written proof; they are not interval proofs.
No producer implementation is executed.
"""
from pathlib import Path
from fractions import Fraction
import json,time
import numpy as np
import mpmath as mp
P=Path(__file__).parent;started=time.time()
def read(p):return json.loads(Path(p).read_text())
def num(x):return float(Fraction(x.rstrip('?')))
def blocks(raw):return [[np.array([[num(x)for x in row]for row in A])for A in rr]for rr in raw]
def matrix(row):
    ans=np.zeros((27,27));j=0
    for A in row:
        n=len(A);ans[j:j+n,j:j+n]=A;j+=n
    assert j==27
    return ans
npt=read('campaign-code/theory418/analytic/normalized-npt-gradient-output-v1.json')
state=np.array([matrix(rr)for rr in blocks(npt['final_state'])])
directions=[np.array([matrix(rr)for rr in blocks(step['rational_direction'])])for step in npt['steps']]
for step,H in zip(npt['steps'],directions):state-=num(step['step'])*H
p=[.4,.6];lam=1.7
def log_and_frechet(A):
    vals,U=np.linalg.eigh(A);assert min(vals)>0
    logs=np.log(vals)
    dd=np.empty((27,27))
    for i in range(27):
        for j in range(27):
            dd[i,j]=1/vals[i] if abs(vals[i]-vals[j])<1e-13 else (logs[i]-logs[j])/(vals[i]-vals[j])
    return (U*logs)@U.conj().T,lambda H:U@(dd*(U.conj().T@H@U))@U.conj().T
def eval_full(A):
    logs=[];frechets=[]
    for r in range(2):
        log,fr=log_and_frechet(A[r]);logs.append(log+np.log(27/p[r])*np.eye(27));frechets.append(fr)
    G=np.array([lam*(A[r]-np.diag(np.diag(A[r])))+A[r]-p[r]*(A[0]+A[1])for r in range(2)])
    ent=sum(np.trace(A[r]@logs[r]).real for r in range(2))
    prod=sum(np.trace(G[r]@logs[r]).real for r in range(2))
    grad=[]
    for r in range(2):
        adj=lam*(logs[r]-np.diag(np.diag(logs[r])))+logs[r]-sum(p[j]*logs[j]for j in range(2))
        grad.append((ent*(adj+frechets[r](G[r]))-prod*(logs[r]+np.eye(27)))/ent**2)
    return prod/ent,np.array(grad)
npt_rows=[]
for step,H in zip(npt['steps'],directions):
    q,g=eval_full(state)
    expected=np.array([matrix(rr)for rr in blocks(step['gradient_blocks'])])
    gradient_error=np.max(np.abs(g-expected));assert gradient_error<2e-9
    deriv=sum(np.trace(g[r]@H[r]).real for r in range(2))
    h=1e-8
    finite=(eval_full(state+h*H)[0]-eval_full(state-h*H)[0])/(2*h)
    assert abs(deriv-finite)<2e-5 and deriv<0
    assert abs(np.trace(state[0])+np.trace(state[1])-1)<1e-14
    changed=state+num(step['step'])*H
    assert eval_full(changed)[0]<q and min(np.linalg.eigvalsh(changed).flatten())>0
    npt_rows.append({'quotient':q,'full_gradient_max_error':gradient_error,'directional_derivative':deriv,'finite_difference':finite,'minimum_eigenvalue':float(min(np.linalg.eigvalsh(changed).flatten()))})
    state=changed
# Complex off-block directions must give zero derivative. Dropping cross-reset
# terms changes the actual gradient and is rejected by the complete formula.
q,g=eval_full(state)
checks=[]
for r,i,j,imag in [(0,0,6,False),(1,2,10,True),(0,0,1,True)]:
    H=np.zeros((2,27,27),dtype=complex);H[r,i,j]=1j if imag else 1;H[r,j,i]=H[r,i,j].conjugate()
    checks.append(float(sum(np.trace(g[k]@H[k]).real for k in range(2))))
assert max(abs(v)for v in checks)<1e-10

mp.mp.dps=45
def rat(s):
    q=Fraction(s);return mp.mpf(q.numerator)/q.denominator
def psi(r):
    z=mp.sqrt(mp.mpf(3)*r/4)
    return mp.log(z)+mp.euler-mp.cos(z)*mp.ci(z)-mp.sin(z)*(mp.si(z)-mp.pi/2)
mellin=read('campaign-code/theory418/analytic/noninteger-mellin-output-v1.json')
melrows=[]
for case in [mellin['cases'][2],mellin['cases'][1],mellin['cases'][3]]:
    u,a,b=map(rat,[case['u'],case['shape'],case['offset']]);q=a+b
    Lap=lambda r:mp.exp(-u*psi(r))
    # Independent incomplete-beta expression, with exact integer-shape
    # normalizer from derivatives of the actual Laplace transform at 1.
    normal=1-sum((-1)**j*mp.diff(Lap,1,j)/mp.factorial(j)for j in range(int(a)))
    def integrand(t):
        r=mp.exp(t)
        kernel=r**(q-1)*mp.betainc(a,b,0,min(mp.mpf(1),1/r))/(mp.gamma(a)*mp.gamma(b))
        return r*Lap(r)*kernel
    val=mp.quad(integrand,[-50,-10,0,2,5,10,20,40])/normal
    lo,hi=map(rat,case['value_interval'])
    print('Mellin diagnostic',str(u),str(a),str(b),str(val),str(lo),str(hi),flush=True)
    inside=lo<val<hi
    melrows.append({'u':str(u),'a':str(a),'b':str(b),'independent_value':str(val),'inside_producer_interval':bool(inside),'method':'positive incomplete-beta kernel; independent Laplace-derivative normalizer; numerical diagnostic, not new enclosure'})

# GEM fractional moment constant derived from geometric sum of beta moments.
alpha=mp.mpf('1.5');p0=mp.mpf('.25')
EVp=mp.gamma(1+p0)*mp.gamma(1+alpha)/mp.gamma(1+alpha+p0)
ERp=alpha/(alpha+p0)
summed=EVp/(1-ERp)
constant=summed*(mp.mpf(3)/4)**p0*mp.gamma(1-2*p0)
closed=mp.gamma(alpha+1)*mp.gamma(p0)/mp.gamma(alpha+p0)*(mp.mpf(3)/4)**p0*mp.gamma(1-2*p0)
assert abs(constant-closed)<mp.mpf('1e-40')

out={'schema':'Theory418IndependentMathematicsAAnalysis-v1','status':'FAIL_MELLIN_V1' if not all(z['inside_producer_interval']for z in melrows) else 'PASS','automatic_promotions':0,'NPT':{'rows':npt_rows,'complex_offblock_first_derivatives':checks,'real_trace_constrained_dimension':2*27**2-1,'authority':'full matrix spectral reconstruction numerical; exact differential argument in written review'},'Mellin':melrows,'GEM':{'moment_constant':str(constant),'derivation':'E sum_i W_i^p=E V^p/(1-E(1-V)^p), V~Beta(1,alpha); finite value for0<p<1/2 after mark moment'},'elapsed_seconds':time.time()-started}
(P/'independent-analysis-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
