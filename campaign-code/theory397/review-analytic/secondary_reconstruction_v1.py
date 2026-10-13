"""Changed exact tests for the adapted-noise producer and positive returns."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import json, math
D=Path(__file__).parent

# A changed three-coordinate example, and the full matrix covariance recursion.
d=3;N=2**d
states={(0,tuple(map(Q,[0,1,-2,1,0,0,0,0]))):Q(1)}
rows=[]
for t in range(11):
    axis=t%d;mask=1<<axis;cov=[[Q(0) for _ in range(N)]for _ in range(N)]
    a=w=Q(0)
    for (blocker,f),prob in states.items():
        assert sum(f)==0 and f[blocker]==0
        a+=prob*sum(x*x for x in f);w+=prob*f[blocker^mask]**2
        for i in range(N):
            for j in range(N): cov[i][j]+=prob*f[i]*f[j]
    if t>=d: assert a==sum(Q(rows[t-j]['w'])/2**j for j in range(1,d+1))
    nxt=defaultdict(Q);prediction=[[Q(0)for _ in range(N)]for _ in range(N)]
    for (blocker,f),prob in states.items():
        pf=[(f[x]+f[x^mask])/2 for x in range(N)]
        for i in range(N):
            for j in range(N): prediction[i][j]+=prob*pf[i]*pf[j]
        amp=prob*f[blocker^mask]**2/4
        for i,sgni in [(blocker,1),(blocker^mask,-1)]:
            for j,sgnj in [(blocker,1),(blocker^mask,-1)]:prediction[i][j]+=amp*sgni*sgnj
        for coin in (0,1):
            b=blocker^(mask*coin);g=list(pf);g[b]=0;g[b^mask]=f[blocker^mask]
            nxt[(b,tuple(g))]+=prob/2
    nextcov=[[Q(0)for _ in range(N)]for _ in range(N)]
    for (b,g),prob in nxt.items():
        for i in range(N):
            for j in range(N):nextcov[i][j]+=prob*g[i]*g[j]
    assert prediction==nextcov
    rows.append(dict(t=t,a=str(a),w=str(w),states=len(states),full_covariance=True,finite_memory=t>=d))
    states=dict(nxt)

# Exact moments of hat kernels at changed mesh sizes, including boundary weights.
returns=[]
for N in (2,5,11):
    weights=[Q(1,2*N)]+[Q(1,N)]*(N-1)+[Q(1,2*N)]
    P=[[Q(0)for _ in range(N+1)]for _ in range(N+1)]
    for i in range(N+1):
        P[i][i]=Q(2,3)
        if i:P[i][i-1]=Q(1,3) if i==N else Q(1,6)
        if i<N:P[i][i+1]=Q(1,3) if i==0 else Q(1,6)
    assert all(sum(row)==1 for row in P)
    assert all(sum(weights[i]*P[i][j] for i in range(N+1))==weights[j] for j in range(N+1))
    # Exact first absolute moment gives the stated 1/(3N) return estimate.
    assert all(sum(P[i][j]*Q(abs(i-j),N) for j in range(N+1))==Q(1,3*N) for i in range(N+1))
    uniform=Q(1,N+1);assert any(sum(uniform*P[i][j] for i in range(N+1))!=uniform for j in range(N+1))
    returns.append(dict(N=N,stationarity=True,exact_return_constant=str(Q(1,3*N)),uniform_weight_hostile=True))

out=dict(schema='Theory397AnalyticSecondaryReconstruction-v1',automatic_promotions=0,status='PASS',changed_noise_dimension=d,
    noise_rows=rows,noise_scope='Signed vector with one random blocker; full exact covariance and finite-memory identities. Multiplication by actual base matrix-unit PF norm scales all terms equally. This does not identify deterministic noncommuting AF dynamics.',
    positive_hat_returns=returns,noise_authority='Independent exact finite computation plus literal-source all-dimensional proof; no native stochastic/physical implementation.')
(D/'secondary-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: changed d3 source noise, 11 full covariance steps, three new exact hat meshes and uniform-state hostiles')
