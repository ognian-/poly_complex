"""Actual algebraic deck-projector envelope of the observed geometric lattice.

Rational group-algebra minimality is not minimality among all sub-Hodge structures.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D = Path(__file__).resolve().parent
ROOT = D.parents[2]
def read(p): return json.loads((ROOT / p).read_text())
def pin(p):
    b = (ROOT / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
def serial(m): return [[str(x) for x in row] for row in m.rows()]
def integral_image(P):
    # Saturation in Z^98: row vectors annihilating the right kernel of P.
    ker = P.right_kernel().basis_matrix()
    ker = matrix(ZZ, ker * lcm(x.denominator() for x in ker.list()))
    return ker.right_kernel().basis_matrix()

p0 = 'campaign-code/theory424/root/ns-ribbon-homology-output-v2.json'
p1 = 'campaign-code/theory427/root/expanded-prym-lattice-output-v1.json'
p2 = 'campaign-code/theory427/root/polarized-closure-output-v1.json'
d = read(p0)
J = matrix(ZZ, d['basis_intersection'])
h,s,p = [matrix(ZZ,x['matrix']) for x in d['deck_generators']]
S = matrix(ZZ,read(p1)['saturated_basis'])
T = matrix(ZZ,read(p2)['extended_geometric98'])
Id = identity_matrix(QQ,98)
assert J.det()==1 and S.rank()==8 and T.rank()==14
assert (T*J*T.T).det()==1
assert S*h==S
eG = sum((s**i*p**j for i in range(3) for j in range(3)),zero_matrix(QQ,98))/9
base = [('trivial',eG)]
for label,g in [('s',s),('p',p),('sp',s*p),('spp',s*p*p)]:
    base.append((label,(Id+g+g*g)/3-eG))
pieces=[]
for sign in (1,-1):
    eh=(Id+sign*h)/2
    for label,e in base:
        E=eh*e
        assert E*E==E and E*J==J*E.T
        pieces.append((('even' if sign==1 else 'odd')+'-'+label,E))
assert sum((e for _,e in pieces),zero_matrix(QQ,98))==Id
assert all(e*f==0 for i,(_,e) in enumerate(pieces) for _,f in pieces[i+1:])
rows=[]
P=zero_matrix(QQ,98)
for label,E in pieces:
    image_rank=E.rank(); observed_rank=(S*E).rank()
    if observed_rank:P+=E
    rows.append(dict(label=label,projector_rank=image_rank,observed_projection_rank=observed_rank,
                     projector_denominator=int(lcm(x.denominator() for x in E.list())),
                     selected=bool(observed_rank)))
assert S*P==S and P*P==P and P*J==J*P.T
L=integral_image(P); M=integral_image(Id-P)
assert L*P==L and M*P==0 and L*J*M.T==0
assert matrix(QQ,L).row_space()==P.row_space() and L.rank()==P.rank()
G=L*J*L.T; H=M*J*M.T
def pol(Q):
    sn=[abs(x) for x in Q.smith_form(transformation=False).diagonal()]
    assert all(sn[2*i]==sn[2*i+1] for i in range(len(sn)//2))
    return [int(sn[2*i]) for i in range(len(sn)//2)]
joined=L.stack(M)
gluing=[abs(int(x)) for x in joined.smith_form(transformation=False).diagonal()]
assert all(gluing) and prod(gluing)**2==G.det()*H.det()
spiv=L.pivots()
SC=S.matrix_from_columns(spiv)*L.matrix_from_columns(spiv).inverse()
assert SC*L==S and all(x in ZZ for x in SC.list())
# Each selected rational irreducible character factor is necessary within Q[G].
assert all(S*(P-e)!=S for _,e in pieces if (S*e).rank())
# A primitive integral symplectic projector onto T exists, but it is not
# consequently induced by an algebraic correspondence or Hodge morphism.
PT=J*T.T*(T*J*T.T).inverse()*T
assert PT*PT==PT and T*PT==T and PT*J==J*PT.T
assert all(x in ZZ for x in PT.list())
out=dict(schema='Theory428ActualC49AlgebraicProjectorEnvelope-v1',status='PASS-PENDING-REVIEW',
    inputs=[pin(q)for q in [p0,p1,p2]],projector_pieces=rows,
    envelope_rank=int(L.nrows()),envelope_basis_geometric98=serial(L),
    envelope_gram=serial(G),envelope_polarization_type=pol(G),
    complement_rank=int(M.nrows()),complement_basis_geometric98=serial(M),
    complement_gram=serial(H),complement_polarization_type=pol(H),
    integral_gluing_factors=[x for x in gluing if x!=1],integral_gluing_index=str(prod(gluing)),
    projector_denominator=int(lcm(x.denominator() for x in P.list())),projector_matrix=serial(P),
    observed_S_coordinates_in_envelope=serial(SC),
    proper_unimodular_T_rank=14,T_symplectic_projector_integral=True,
    T_hodge_stable=False,T_rejection_requires_written_theta_argument=True,
    algebraic_realization='Rational sums of graphs of the actual18 deck automorphisms; smooth-curve Jacobian image up to isogeny.',
    minimality='Smallest sum of rational Q[C2 x C3^2] character-idempotent images containing S; not the minimal Hodge closure.',
    guards=['Principal polarization uses actual complex-oriented intersection form.',
            'No original18/84/134/Work2 map or full period matrix inferred.',
            'The nonprincipal polarization and finite gluing are retained; no product ppav claim.',
            'The lattice computation does not prove the theta theorem; written argument and primary-source inputs are separate.'],
    automatic_promotions=0,root_adjudicated=False)
(D/'c49-projector-envelope-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','projector_pieces','envelope_rank','envelope_polarization_type','complement_rank','complement_polarization_type','integral_gluing_factors','integral_gluing_index','projector_denominator']},indent=2),flush=True)
