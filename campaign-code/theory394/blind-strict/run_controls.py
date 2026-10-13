"""Fresh frozen exact local fixtures, separate from all atlas/native execution."""
from fractions import Fraction as Q
from pathlib import Path
import json
OUT=Path(__file__).resolve().parent
checks=[]
def check(id, assertion, **evidence):
    assert assertion, id
    checks.append({'id':id,'passed':bool(assertion),'evidence':evidence,'authority':'exact finite local fixture; no atlas/native receiver consumed this input'})
def mul(a,b): return [[sum((a[i][k]*b[k][j] for k in range(len(b))),Q(0)) for j in range(len(b[0]))] for i in range(len(a))]
def rank(a):
    a=[list(map(Q,row)) for row in a]; k=0
    for j in range(len(a[0])):
        p=next((i for i in range(k,len(a)) if a[i][j]),None)
        if p is None: continue
        a[k],a[p]=a[p],a[k]; d=a[k][j]; a[k]=[x/d for x in a[k]]
        for i in range(len(a)):
            if i!=k:
                d=a[i][j]; a[i]=[x-d*y for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a): break
    return k
I=[[Q(1),Q(0)],[Q(0),Q(1)]]
# CH: exact degree coordinates on the explicitly supplied P1 carrier.
qs=[Q(1),Q(1,2),Q(3,2),Q(-1),Q(0)]
check('CH-C+-degree-map',all(q*Q(1)==q for q in qs),point_degree='1',multiples=qs,degrees=qs)
check('CH-C+-effective-cone',all((q>=0)==(q in [Q(0),Q(1,2),Q(1),Q(3,2)]) for q in qs),effective_test='q >= 0 in the supplied degree coordinate')
check('CH-C--negative-effective',Q(-1)<0,signed_rational_class_allowed=True,effective_class_allowed=False,degree=Q(-1))
# Rational-root theorem reduces rational roots of monic x^2-2 to +-1,+-2.
roots=[-2,-1,1,2]
check('CH-C--irrational-coefficient',all(Q(n)**2!=2 for n in roots),polynomial='x^2-2',branch='positive',candidate_rational_roots=roots,evaluations=[n*n-2 for n in roots],rational_class_allowed=False,argument='A rational root of a monic integer polynomial is integral and divides its constant term. None of +-1,+-2 is a root; the positive root is therefore not rational.')
# CK: named V, explicit full response, identity naturality.
R=[[Q(1),Q(1,2)],[Q(1,2),Q(1)]]
check('CK-C+-full-matrix-square',mul(I,R)==mul(R,I)==R and R[0][1]==Q(1,2),carrier='V=Q^2',response=R,map=I,left=mul(I,R),right=mul(R,I))
check('CK-C--diagonal-insufficient',[R[i][i] for i in range(2)]==[I[i][i] for i in range(2)] and R!=I,response=R,comparison=I,full_equality_allowed=False)
f=[Q(0)]*4; g=[Q(0),Q(0),Q(0),Q(1)]
check('CK-C--finite-jet',f[:3]==g[:3] and sum(f)!=sum(g),f_coefficients=f,g_coefficients=g,two_jets_at_zero=[f[:3],g[:3]],values_at_one=[sum(f),sum(g)],nonlinear_identity_allowed=False)
check('CK-C--carrier-tag','V'!='W',dimensions=[2,2],carrier_tags=['V','W'],same_object_witness_supplied=False,native_geometric_arrow_supplied=False)
# DL: oriented action and identity chain comparison.
S=[[Q(0),Q(1)],[Q(1),Q(0)]]; d=[[Q(-1)],[Q(1)]]; A=[[Q(-1)]]
check('DL-C+-group-action',mul(S,S)==I and mul(A,A)==[[Q(1)]],degree_zero_action=S,degree_one_action=A)
check('DL-C+-equivariant-boundary',mul(S,d)==mul(d,A),boundary=d,left=mul(S,d),right=mul(d,A))
check('DL-C+-identity-comparison',mul(I,d)==mul(d,[[Q(1)]]) and mul(I,S)==mul(S,I),degree_zero_identity=I,degree_one_identity=[[Q(1)]])
check('DL-C--orientation',mul(S,d)!=d,left=mul(S,d),wrong_right=d,wrong_degree_one_action=[[Q(1)]],equivariance_allowed=False)
check('DL-C--isotropy',1!=2,coarse_orbit_counts=[1,1],automorphism_group_orders=[1,2],argument='An equivalence of groupoids induces an isomorphism of automorphism groups at corresponding objects; orders 1 and 2 differ.',equivalence_from_coarse_quotient_allowed=False)
# CP: explicit basis permutation between Q^2 tensor Q^3 and product_3 Q^2.
source=[(i,j) for i in range(2) for j in range(3)]; target=[(i,j) for j in range(3) for i in range(2)]
P=[[Q(int(t==s)) for s in source] for t in target]; Pt=list(map(list,zip(*P))); I6=[[Q(int(i==j)) for j in range(6)] for i in range(6)]
check('CP-C+-finite-free-permutation',mul(Pt,P)==I6 and mul(P,Pt)==I6,source_basis=source,target_basis=target,comparison=P)
stages={n:[Q(1)]*n for n in range(1,5)}
check('CP-C--finite-stage-compatibility',all(stages[n+1][:n]==stages[n] for n in range(1,4)),stages=stages,finite_check_only=True,polynomial_target_membership_inferred=False)
I3=[[Q(int(i==j)) for j in range(3)] for i in range(3)]
check('CP-C--rank-three-obstruction',rank(I3)==3,minor=I3,rank=rank(I3),proposed_common_span_dimension=2,two_dimensional_span_allowed=False)
proofs=[
{'id':'CP-uncompleted-target-argument','authority':'short algebraic argument for this toy system; not native/condensed/perfectoid authority','statement':'The compatible family q_n=sum_{i<n} t^i has a section in Q[[t]] but no section in Q[t].','proof':'The formal series with every coefficient 1 reduces to q_n for each n. For any polynomial p of finite degree d, its coefficient of t^(d+1) is zero. At n=d+2, q_n has coefficient 1 in degree d+1, so p cannot reduce to q_n. The zero polynomial also fails already at n=1. This quantifies over all polynomial degrees and is independent of the four finite checks.'},
{'id':'CP-infinite-rank-tensor-argument','authority':'short algebraic argument for ordinary rational tensor/product; no general condensed statement','statement':'For V=direct_sum_{n>=0} Q e_n the diagonal family (e_n)_n is not in the image of V tensor_Q product_n Q -> product_n V.','proof':'Every tensor is a finite sum sum_{j=1}^r v_j tensor a_j. Every image coordinate lies in the fixed span of v_1,...,v_r, of dimension at most r. If its coordinates were all e_n, then e_0,...,e_r would lie in that span, contradicting their linear independence. The rank-three fixture tests only the special common-span bound two.'}
]
receipt={'schema':'FrozenLocalGuardControls-v1','automatic_promotions':0,'native_atlas_execution':False,'checks':checks,'passed':len(checks),'failed':0,'written_toy_arguments':proofs,'hard_benchmark_gates_closed':0}
(OUT/'local-controls-v1.json').write_text(json.dumps(receipt,indent=2,default=lambda x:str(x) if isinstance(x,Q) else x)+'\n')
print(json.dumps({'passed':len(checks),'failed':0,'native_atlas_execution':False,'written_toy_arguments':len(proofs),'hard_benchmark_gates_closed':0}))
