"""A genuine nonproduct finite-scale coupling of the actual81 head."""
from pathlib import Path
import json,numpy as np
from scipy.linalg import expm
D=Path(__file__).resolve().parent
r=np.sqrt(1609.);Q=np.array([[8/15,4/15],[6/25,9/25]])
la=(67+r)/150;other=(67-r)/150;h=(Q-other*np.eye(2))@np.ones(2)/(la-other)
pi=np.array([9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);pi/=pi.sum()
def expect(labels):
 return np.array([[pi[j]/sum(pi[k]for k in range(81)if labels[k]==labels[i])if labels[j]==labels[i]else 0 for j in range(81)]for i in range(81)])
G=2.5*np.eye(81)-expect([i>=40 for i in range(81)])-1.5*expect([i%3 for i in range(81)])
flip=np.array([[1.,-1.],[-1.,1.]])
rate=np.diag([2. if i<40 else 1. for i in range(81)])
base=np.kron(G,np.eye(2)); interaction=np.kron(rate,flip);H=base+interaction
mu=np.repeat(pi/2,2);assert np.max(np.abs(mu@H))<1e-13
assert np.max(np.abs(base@interaction-interaction@base))>1e-3
q=-H.copy();np.fill_diagonal(q,0);q3=q@q@q;assert q3.min()>0
dmax=np.diag(H).max();eta=np.min(q3/mu[None,:]);rows=[]
for t in [.2,.6]:
 c=t**3*np.exp(-dmax*t)*eta/6
 vec=np.arange(1,163,dtype=float);vec/=np.linalg.norm(vec);rho=np.outer(vec,vec)
 out=rho*np.exp(-t*(np.diag(H)[:,None]+np.diag(H)[None,:])/2)
 np.fill_diagonal(out,expm(-t*H).T@np.diag(rho))
 margin=np.linalg.eigvalsh(out-c*np.diag(mu)).min();assert margin>0
 rows.append(dict(t=t,CP_Doeblin_c=float(c),coherent_pure_input=True,numeric_minimum_margin=float(margin)))
result=dict(schema='Theory411NonproductScaleEntropy-v1',status='PASS',automatic_promotions=0,
 receiver='Actual G0 head coupled to first binary tail bit by rates r_i=2 for i<40 and1 otherwise; higher actual Gamma tail remains independent of this enlarged162head.',
 invariant_state='diag(pi) tensor I2/2; exact detailed balance pi_i q_ij=pi_j q_ji and symmetric bit flip.',
 genuine_coupling='[G0 tensor I2,diag(r_i) tensor(I-flip)] is nonzero, so this is not a product semigroup.',
 new_proof='Every ordered pair has a positive3-jump route: for different bits use two head jumps and one flip; for equal bits use three head jumps. The old head q^2 is entrywise positive and q has no zero column. Hence q^3>0, giving T_t >=CP t^3 exp(-dmax*t) min_ij(q^3)_ij/mu_j /6 times the faithful replacer.',
 positive_time_bound='For any finite ancilla and finite initial entropy, enlarged-head production <=2dmax log((162/minmu)/c_t); independent remaining tail contributes <=Ent_initial/t. Coherent initial supports are included.',
 numerical_checks=rows,noncommutator_norm=float(np.linalg.norm(base@interaction-interaction@base,2)),eta=float(eta),dmax=float(dmax),
 authority='Written exact graph/Kraus argument; displayed eigenvalue margins are floating consistency checks, not the theorem authority.',
 guards=['Changed explicit coupling, not the original unaltered generator.','One finite-scale coupling does not settle arbitrary nonproduct all-scale interactions or infinite-core differentiability.','Initial infinite production, free-group LF570 constants and the physical clock remain separate.'],native_composable=False)
(D/'coupled-entropy-output-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS genuine noncommuting162head coupling and3jump CP bound')
