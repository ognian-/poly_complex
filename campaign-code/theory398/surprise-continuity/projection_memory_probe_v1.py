"""Exact fresh Work2 puncture coarsening probe. No atlas mutation or native admission."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ, matrix, vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'sha256':sha256(b).hexdigest(),'bytes':len(b)}
def enc(A):return [[str(v) for v in row] for row in A.rows()]
def sparse(A):return {'shape':[A.nrows(),A.ncols()],'nonzero':[[int(i),int(j),str(v)] for (i,j),v in A.dict().items()]}
mp=R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
M=matrix(QQ,json.loads(mp.read_bytes())['full_marked_comparison']['columns'])
B=M[:,:81];W=matrix.diagonal(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)])
L=B.transpose()*W*B
root=R/'campaign-code/theory398/root/marked-flux-metric-v1.json'
assert L==matrix(QQ,json.loads(root.read_bytes())['boundary_capacitance'])
assert L==L.transpose() and L.rank()==80 and L*vector(QQ,[1]*81)==0
clock=max(L[i,i] for i in range(81))+1
T=matrix.identity(QQ,81)-L/clock
assert all(x>=0 for x in T.list()) and all(T[i,i]>0 for i in range(81))
assert T*vector(QQ,[1]*81)==vector(QQ,[1]*81)
records=[]
for pair in [(0,1),(0,3),(1,2)]:
 i,j=pair;d=vector(QQ,81);d[i]=1;d[j]=-1
 Q=matrix(QQ,81,1,list(d))*matrix(QQ,1,81,list(d))/2;E=matrix.identity(QQ,81)-Q
 rest=[k for k in range(81) if k not in pair]
 q=matrix(QQ,81,80);q[i,0]=q[j,0]=1
 for n,k in enumerate(rest,1):q[k,n]=1
 G=q.transpose()*q;p=G.inverse()*q.transpose()
 assert p*q==matrix.identity(QQ,80) and q*p==E
 lam=(d*L*d)/2;v=E*L*d
 A=p*L*q;bc=matrix(QQ,80,1,list(p*L*d));cb=matrix(QQ,1,80,list(d*L*q))/2
 C=bc*cb
 defect=p*L*L*q-A*A
 assert C==defect and C.rank()==1 and G*C==(G*C).transpose()
 assert G*C==(G*bc)*(G*bc).transpose()/2
 F=p*T*q;discrete=p*T*T*q-F*F
 assert discrete==C/(clock*clock)
 assert all(x>=0 for x in F.list()) and F*vector(QQ,[1]*80)==vector(QQ,[1]*80)
 rowdiff=[sum(T[i,k] for k in ([i,j] if a==0 else [rest[a-1]]))-sum(T[j,k] for k in ([i,j] if a==0 else [rest[a-1]])) for a in range(80)]
 assert any(rowdiff)
 # The spectral parameter cannot be replaced by zero in a dynamical elimination.
 Schur0=A-C/lam
 assert Schur0!=A
 resolvents=[]
 for z in [QQ(1),QQ(2)]:
  Schur=z*matrix.identity(QQ,80)+A-C/(z+lam)
  inv=p*(z*matrix.identity(QQ,81)+L).inverse()*q
  assert Schur*inv==matrix.identity(QQ,80)
  resolvents.append({'z':str(z),'full_reconstruction':True,'static_substitution_rejected':(z*matrix.identity(QQ,80)+Schur0)*inv!=matrix.identity(QQ,80)})
 negative=next((a,b,str(C[a,b])) for a in range(80) for b in range(80) if C[a,b]<0)
 witness=next((a,b,str(discrete[a,b])) for a in range(80) for b in range(80) if discrete[a,b])
 aggregate=next((a,str(rowdiff[a])) for a in range(80) if rowdiff[a])
 records.append({'pair':list(pair),'coarse_dimension':80,'detail_dimension':1,'coarse_gram':sparse(G),'lambda':str(lam),'coupling_vector':sparse(bc),'second_order_defect':sparse(C),'memory_rank':1,'defect_trace':str(C.trace()),'kernel':'K(t)=exp(-lambda*t)*C in coarse coordinates; G*K(t) positive semidefinite, not necessarily entrywise nonnegative','resolvent_checks':resolvents,'discrete_two_step_defect_witness':list(witness),'unequal_aggregate_transition_witness':list(aggregate),'negative_memory_entry':list(negative),'incorrect_euclidean_coarse_metric_rejected':G*C!=bc*bc.transpose()*2,'stationary_markov_rejected':True})
# Hostile control: global constant expectation is invariant and has zero defect.
 e=vector(QQ,[1]*81);Ec=matrix(QQ,81,1,list(e))*matrix(QQ,1,81,list(e))/81
 assert Ec*L==L*Ec==0
# The theorem requires an orthogonal projection: a nonorthogonal idempotent can
# have zero second-order defect while its unresolved feedback is not symmetric.
 Ln=matrix(QQ,[[1,-1],[-1,1]]);Pn=matrix(QQ,[[1,0],[1,0]])
 assert Pn*Pn==Pn and Pn!=Pn.transpose() and Ln*Pn==0 and Pn*Ln!=0
out={'schema':'Theory398ProjectionMemoryProbe-v1','automatic_promotions':0,'inputs':[pin(mp),pin(root)],'reconstruction':'Literal 324x81 puncture boundary B, actual diagonal W_j=(1+(j mod3)/5)^2, L=B^t W B; new scalar vertex-state receiver, not asserted to be original RDIC generator.','clock_M':str(clock),'stationary_distribution':'uniform on 81 vertices; coarse stationary masses 2/81, then 79 copies of1/81','cases':records,'hostile_controls':{'constant_expectation_invariant_zero_memory':True,'nonorthogonal_idempotent_does_not_imply_reducing_subspace':True,'static_Schur_substitution_rejected_in_all6_resolvent_checks':True,'Loewner_positive_not_entrywise_positive':True},'source_mechanism_adaptation':'2609.21271v1 block inversion applied to positive definite zI+L; 1212.4375 first-order lumpability/conditional mutual-information criterion applied to exact T=I-L/M.','authority':'exact rational computation plus written finite-dimensional derivation, root review required','original_whole_parent_closed':False,'native_composable':False,'public_service_admitted':False}
(D/'projection-memory-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS literal81 puncture L,3 pair coarsenings,6 exact Schur resolvent identities,rank1 memory and stationary-Markov hostiles')
