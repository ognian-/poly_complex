"""Actual integral native cohomology maps and full normalized complement fibre.

These are cochain/lattice maps on the marked receiver, not an MHS splitting.
The weight interpretation retains the inherited rational SNC source premise.
"""
from sage.all import *
from itertools import product
from pathlib import Path
import json
import theory348_integral as n

D=Path('campaign-code/theory361/period-frontier')
x=json.load(open('campaign-code/theory360/period-hodge/integral-weight-deck-comparison.json'))
steps=[matrix(ZZ,s['basis']) for s in x['rational_weight_steps']]
ranks=[10,40,60,84]; blocks=[10,30,20,24]; starts=[0,10,40,60,84]

def extend(A,B):
    M=B.transpose().solve_right(A.transpose()).transpose()
    assert all(c.denominator()==1 for c in M.list())
    M=M.change_ring(ZZ)
    S,U,V=M.smith_form(); assert U*M*V==S
    assert all(S[i,i]==1 for i in range(A.nrows()))
    Z=M.stack(V.inverse().change_ring(ZZ)[A.nrows():])
    assert abs(Z.det())==1
    F=Z*B; assert F[:A.nrows()]==A
    return F

A=steps[0]
for B in steps[1:]:
    A=extend(A,B)
assert A.dimensions()==(84,84) and abs(A.det())==1
Ai=A.inverse().change_ring(ZZ)
Ds=[matrix(ZZ,d) for d in x['full_deck_matrices']]
Hs=[A*d*Ai for d in Ds]
assert all(h**3==identity_matrix(ZZ,84) for h in Hs)
assert all(a*b==b*a for a,b in product(Hs,repeat=2))
for h in Hs:
    assert all(h[i,j]==0 for i in range(84) for j in range(84)
               if next(b for b in range(4) if i<starts[b+1])<
                  next(b for b in range(4) if j<starts[b+1]))
Es=[diagonal_matrix(ZZ,[int(starts[b]<=i<starts[b+1]) for i in range(84)]) for b in range(4)]
Ps=[Ai*e*A for e in Es]
assert sum(Ps)==identity_matrix(ZZ,84)
assert all(p*q==(p if i==j else zero_matrix(ZZ,84))
           for i,p in enumerate(Ps) for j,q in enumerate(Ps))

# Read all84 actual period functionals as necessary input to the *new* unique
# rational equivariant repair and its denominators; do not recompute old data.
K=CyclotomicField(3);z=K.gen()
Q=matrix(K,[[sum(K(c)*z**i for i,c in enumerate(e)) for e in r]
            for r in x['native_cohomology_functionals']])
old=json.load(open('campaign-code/theory359/periods/actual-full-period-matrix.json'))
full=json.load(open('campaign-code/theory360/period-hodge/full84-actual-period-matrix.json'))
chars=[]
for I,h in old['old_forms']:
    aa=[0]*5
    if h:
        k,e=[i for i in range(5) if i not in I];aa[k]=-h;aa[e]=h
    chars.append(tuple(c%3 for c in aa))
for pair,f in old['new_forms']:
    chars.append(tuple(f*int(i not in pair)%3 for i in range(5)))
for r in full['missing40_residue_rows']:
    chars.append(tuple(c%3 for c in r['homogeneous_exponents']))
weights=[6 if not any(a) else 8-sum(c!=0 for c in a) for a in chars]
assert len(weights)==84
Gr=[]; integral_grades=[]
for w in (3,4,5,6):
    R=matrix(QQ,[[q[i] for q in Q.row(j)] for j,v in enumerate(weights) if v==w for i in range(2)]).row_space().basis_matrix()
    Gr.extend(R.rows())
    O=R.right_kernel_matrix(); den=lcm(c.denominator() for c in O.list()) if O.nrows() else 1
    B=(O*den).change_ring(ZZ).right_kernel_matrix()
    integral_grades.append(B)
G=matrix(QQ,Gr);assert G.rank()==84
Gp=[G.inverse()*e*G for e in Es]
assert all(p*d==d*p for p,d in product(Gp,Ds))
Aprime=matrix(QQ,[list(A.row(i)*Gp[b]) for b in range(4) for i in range(starts[b],starts[b+1])])
U=Aprime*Ai
assert all(U[i,i]==1 for i in range(84))
assert U.det()==1
for b in range(4):
    assert U[starts[b]:starts[b+1],starts[b]:starts[b+1]]==identity_matrix(QQ,blocks[b])
for h in Hs:
    hp=U*h*U.inverse()
    assert all(hp[i,j]==0 for i in range(84) for j in range(84)
               if next(b for b in range(4) if i<starts[b+1])!=
                  next(b for b in range(4) if j<starts[b+1]))
stage=[]
for b,r in enumerate(ranks):
    pure=integral_grades[0]
    for g in integral_grades[1:b+1]:pure=pure.stack(g)
    B=steps[b]; C=B.transpose().solve_right(pure.transpose()).transpose()
    assert all(c.denominator()==1 for c in C.list())
    C=C.change_ring(ZZ); S,T,V=C.smith_form();assert T*C*V==S
    ds=[int(S[i,i]) for i in range(r)]
    stage.append(dict(weight=3+b,rank=r,smith=ds,index=int(abs(C.det()))))

# Complete normalized fibre: every strictly lower block of Utheta is arbitrary
# integral. One explicit nonzero change checks actual map dependence.
Theta=identity_matrix(ZZ,84);Theta[10,0]=2;Theta[40,11]=-3;Theta[60,41]=5
Aprimeint=Theta*A; Ti=Theta.inverse().change_ring(ZZ)
Ps2=[Ai*Ti*e*Theta*A for e in Es]
assert sum(Ps2)==identity_matrix(ZZ,84)
assert any(p!=q for p,q in zip(Ps,Ps2))
assert all((Theta*h*Ti)**3==identity_matrix(ZZ,84) for h in Hs)
assert all(c in ZZ for p in Ps2 for c in p.list())

def rows(M):return [[int(c) for c in r] for r in M.rows()]
def rationals(M):return [[str(c) for c in r] for r in M.rows()]
out={'schema':'Theory361ActualNativeRetainedComplementMaps-v1',
     'automatic_promotions':0,'native_cohomology_rank':84,
     'weight_interpretation_source_premise':x['rational_SNC_weight_premise'],
     'adapted_unimodular_cohomology_frame':rows(A),'frame_inverse':rows(Ai),
     'weight_step_ranks':ranks,'graded_block_ranks':blocks,
     'integral_ordinary_complement_projections':list(map(rows,Ps)),
     'deck_actions_in_adapted_frame':list(map(rows,Hs)),
     'cochain_implementation':'Each frame row is the same integer combination of84 native top_dual cochains; evaluate against actual nativeC3 chains. Inclusion uses top_basis. No originalC4 is inserted.',
     'full_normalized_complement_fibre':{'type':'all integral blocklowerunitriangular84matricesTheta with blocks10,30,20,24','integer_parameter_count':sum(blocks[i]*blocks[j] for i in range(4) for j in range(i)), 'frame':'A_theta=Theta*A','projections':'P_b(theta)=A^-1*Theta^-1*E_b*Theta*A','deck':'H_i(theta)=Theta*H_i*Theta^-1','quotient_basis_preserved':True},
     'nonzero_complement_change':rows(Theta),'nonzero_complement_change_projections':list(map(rows,Ps2)),
     'rational_equivariant_unique_normalized_change':rationals(U),
     'rational_equivariant_change_denominator':int(lcm(c.denominator() for c in U.list())),
     'rational_deck_projector_denominators':[int(lcm(c.denominator() for c in p.list())) for p in Gp],
     'rational_deck_projectors':list(map(rationals,Gp)),
     'stage_pure_weight_integral_gluing':stage,
     'ordinary_integral_complements_exist':True,'integral_deck_equivariant_weight_split':False,
     'integral_MHS_split_claim':False,'compactification_singular_chain_map_claim':False,
     'authority':'advisory receiverlocal exact cochain/lattice maps plus written full fibre/unique equivariant obstruction proof; sourceSNC premise only for weight interpretation'}
(D/'retained-complement-maps.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('adapted_unimodular_cohomology_frame','frame_inverse','integral_ordinary_complement_projections','deck_actions_in_adapted_frame','nonzero_complement_change','nonzero_complement_change_projections','rational_equivariant_unique_normalized_change','rational_deck_projectors')},indent=2),flush=True)
