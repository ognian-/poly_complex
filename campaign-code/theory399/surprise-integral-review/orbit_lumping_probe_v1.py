"""New exact Work2 quotient/path-entropy probe; source and graph guards retained."""
from sage.all import QQ, matrix, vector
from pathlib import Path
from itertools import combinations
import json, hashlib

D = Path(__file__).resolve().parent
R = D.parents[2]
p = R / 'campaign-code/theory398/root/marked-flux-metric-v1.json'
L = matrix(QQ, json.loads(p.read_text())['boundary_capacitance'])
I = matrix.identity(QQ, 81)
tau = 1 + max(L[i, i] for i in range(81))
T = I-L/tau
assert all(t >= 0 for t in T.list()) and T*vector(QQ, [1]*81)==vector(QQ,[1]*81)
assert L.rank()==80 and all(T[i,i]>0 for i in range(81))
rows=[]
for size in (1,2):
    for coords in combinations(range(4),size):
        labels=[tuple((i//(3**c))%3 for c in coords) for i in range(81)]
        keys=sorted(set(labels))
        J=matrix(QQ,81,len(keys),lambda i,j: int(labels[i]==keys[j]))
        G=J.T*J; P=G.inverse()*J.T; E=J*P; A=P*L*J
        defect=L*J-J*A
        rec=dict(coordinates=list(coords),blocks=len(keys),block_sizes=[int(G[j,j])for j in range(len(keys))],invariant=not bool(defect),defect_rank=int(defect.rank()))
        if defect:
            rec['falsifier']=next([i,j,str(defect[i,j])]for i in range(81)for j in range(len(keys))if defect[i,j])
        else:
            Q=P*T*J
            assert T*J==J*Q and E*L==L*E and P*L*(I-E)*L*J==0
            assert G*A==A.T*G and Q*vector(QQ,[1]*len(keys))==vector(QQ,[1]*len(keys))
            assert all(q>=0 for q in Q.list())
            assert P*T**3*J==Q**3
            # A split-merge of length1: same endpoints, distinct hidden middle vertices.
            witness=None
            for a in range(81):
                for b,c in combinations(range(81),2):
                    if labels[b]==labels[c] and T[a,b]>0 and T[b,a]>0 and T[a,c]>0 and T[c,a]>0:
                        witness=(a,b,c,a); break
                if witness:break
            assert witness
            a,b,c,z=witness
            weights=[T[a,k]*T[k,z]for k in range(81)if labels[k]==labels[b] and T[a,k]*T[k,z]>0]
            total=sum(weights)
            conditional=[w/total for w in weights]
            alpha=T[a,b]*T[b,z]/(81*6)
            e=vector(QQ,81);e[b]=1
            assert any(x.denominator()>1 for x in E*e)
            rec.update(memory_rank=0,quotient= [[str(x)for x in r]for r in Q.rows()],gram=[[str(x)for x in r]for r in G.rows()],kappa=1,split_merge=list(witness),hidden_middle_probabilities=[str(x)for x in conditional],entropy_lower_bound={'alpha':str(alpha),'L':'-sum p log2 p for displayed hidden_middle_probabilities','positive':True},averaging_integer_delta_denominator=max(int(x.denominator())for x in E*e),mark_guard='Vertex identification loses individually labelled puncture coordinates; no all85 mark preservation.')
        rows.append(rec)
out=dict(schema='Theory399OrbitLumpingProbe-v1',automatic_promotions=0,input={'path':str(p.relative_to(R)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},uniformization_rate=str(tau),stationary_law='uniform1/81; actual finite Work2 auxiliary chain, not original physical clock',cases=rows,strongly_lumpable=sum(x['invariant']for x in rows),source_scope='1212.4375v6 finite irreducible aperiodic stationary theorem; connected rational symmetric graph and positive holding verified',native_composition=False,broader_parent_closed=False)
(D/'orbit-lumping-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',out['strongly_lumpable'],'exact quotients, each memory0 yet positive lost path entropy and nonintegral averaging')
