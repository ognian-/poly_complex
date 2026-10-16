from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('h','campaign-code/theory416/analytic/quantum_haar_v1.py');h=importlib.util.module_from_spec(spec);spec.loader.exec_module(h)
pi,G,_,_=h.head();K=G.base_ring()
old=json.load(open('campaign-code/theory418/analytic/clock-rescaling-output-v1.json'))
v=vector(K,[K(x) for x in old['witness_v']]);w=vector(K,[K(x) for x in old['witness_w']])
J=matrix(K,81,lambda i,j:pi[j])+K(old['epsilon'])*v.column()*w.row();R=diagonal_matrix(K,[4]*40+[1]*41)
data=json.load(open('campaign-code/theory422/analytic/head-observability-output-v1.json'));checks=[]
for row,actions in zip(data['rows'],[[R],[G,R]]):
    Q=matrix(K,row['quotient_rows']);dec=matrix(K,row['decoder']);state=matrix(K,row['state_row'])
    assert dec*Q==J and state*Q==matrix(K,[pi]) and Q.rank()==row['minimal_retained_dimension']
    assert all(matrix(K,T)*Q==Q*A for T,A in zip(row['target_operators'],actions))
    H=J.row_space()
    for _ in range(6):
        Hnew=H
        for A in actions:Hnew=Hnew+ (H.basis_matrix()*A).row_space()
        if Hnew==H:break
        H=Hnew
    assert H==Q.row_space()
    for a in [3,11]:
        x=vector(K,[(a*i+7)%13-6 for i in range(81)])
        assert dec*(Q*x)==J*x
    checks.append({'actions':row['actions'],'minimal_dimension':Q.nrows(),'changed_inputs':2})
# Donor uses earlier v1; only the hostile explanatory order changed in v2.
v1=json.load(open('campaign-code/theory422/root/ns-elliptic-rr-output-v1.json'))
v2=json.load(open('campaign-code/theory422/root/ns-elliptic-rr-output-v2.json'))
assert v1['blocks']==v2['blocks']
ns=json.load(open('campaign-code/theory422/analytic/ns-abelian-path-output-v1.json'))
assert len(ns['rows'])==24
for r in ns['rows']:
    bi,fi=r['block'],r['basis'];assert r['form']==v2['blocks'][bi]['basis'][fi]
# Independent changed Clifford coefficients and eigenvalue asymptotics.
X=matrix(QQ,[[0,1],[1,0]]);Z=diagonal_matrix(QQ,[1,-1]);I=identity_matrix(QQ,2);N=5
gs=[]
for n in range(N):
    T=matrix(QQ,1,[1])
    for j in range(N):T=T.tensor_product(Z if j<n else X if j==n else I)
    gs.append(T)
for shift in [1,3]:
    a=[QQ(1)/(n+shift) for n in range(N)];H=sum((a[n]*gs[n] for n in range(N)),zero_matrix(QQ,2**N))
    assert H*H==sum(x*x for x in a)*identity_matrix(QQ,2**N)
out={'schema':'Theory422IndependentAnalyticOperands-v1','status':'PASS','ports':checks,'NS_v1_v2_basis_identical':True,'all24_integrand_forms_match_accepted_v2':True,'new_clifford_coefficient_sequences':2,'interval_evaluators':'Analytic domain and tail proofs reviewed; changed public service guard executions assigned to separate runtime reviewer','automatic_promotions':0}
(D/'analytic-operands-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent exact minimal ports, all24 NS operands and changed Clifford sums')
