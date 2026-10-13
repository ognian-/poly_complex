"""Exact cable realization of the full marked quadratic energy, with clock guard."""
from pathlib import Path
import json, hashlib
from sage.all import QQ, ZZ, matrix, vector, block_matrix, lcm

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent
def enc(A): return [[str(x) for x in row] for row in A.rows()]
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())

p=ROOT/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
M=matrix(QQ,json.loads(p.read_bytes())['full_marked_comparison']['columns'])
B,T=M[:,:81],M[:,81:]
R=matrix.diagonal(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)])
H=R.inverse();N=B[:,:80].augment(T);B0=B[:,:80]
L=B.T*R*B;L0=B0.T*R*B0
shift=L0.inverse()*B0.T*R*T
omega=T-B0*shift
cycles=R*omega
assert B.T*cycles==0 and cycles.rank()==4
theta=omega.T*R*omega
assert theta.is_positive_definite()
K=(N.T*R*N).inverse()
change=block_matrix(QQ,[[matrix.identity(QQ,80),matrix(QQ,80,4)],[-shift.T,matrix.identity(QQ,4)]])
separated=block_matrix(QQ,[[L0.inverse(),matrix(QQ,80,4)],[matrix(QQ,4,80),theta.inverse()]])
assert K==change.T*separated*change
period_checks=[]
for n in (3,7,11):
    z=vector(QQ,[(j+n)%7-3 for j in range(84)])
    current=R*N*K*z
    assert N.T*current==z
    integrals=H*current
    assert cycles.T*integrals==vector(QQ,list(z[80:]))-shift.T*vector(QQ,list(z[:80]))
    assert current*H*current==z*K*z
    # A changed feasible circulation in the 240 unobserved directions costs energy.
    perturb=N.T.right_kernel().basis()[n]
    assert N.T*perturb==0 and current*H*perturb==0
    assert (current+perturb)*H*(current+perturb)>current*H*current
    period_checks.append(dict(input_offset=n,energy=str(z*K*z),exact_minimizer=True,
                              graph_cycle_period_requires_flux_shift=True,positive_hostile_gap=True))
denominators=[lcm([x.denominator() for x in cycles.column(k)]) for k in range(4)]
assert all((cycles.column(k)*denominators[k]).change_ring(ZZ) is not None for k in range(4))
# Exact derivative at z=0 of each edge's positive-z Dirichlet-to-Neumann map:
# sqrt(z)*[[coth(sqrt(z)*ell),-csch(sqrt(z)*ell)],...].
mass=matrix(QQ,81)
edges=[]
for k,row in enumerate(B.rows()):
    pos=[i for i,x in enumerate(row) if x==1];neg=[i for i,x in enumerate(row) if x==-1]
    assert len(pos)==len(neg)==1 and sum(bool(x) for x in row)==2
    i,j=pos[0],neg[0];ell=H[k,k]
    mass[i,i]+=ell/3;mass[j,j]+=ell/3
    mass[i,j]+=ell/6;mass[j,i]+=ell/6
    edges.append(dict(orientation=[j,i],length=str(ell),conductance=str(1/ell)))
assert mass!=matrix.identity(QQ,81) and mass.is_positive_definite()
assert any(mass[i,j] for i in range(81) for j in range(i))
out=dict(schema='Theory399MarkedCableMetric-v1',automatic_promotions=0,inputs=[pin(p)],
         graph=dict(vertices=81,edges=edges,first_Betti=324-81+1,
                    topology='one-dimensional cable graph, not punctured complex abelian surface'),
         full_original_observables=85,independent_observables=84,
         all_original_mark_columns_retained=True,original_quadratic_energy_exact=True,
         ambient_flux_shift=enc(shift),harmonic_period_Gram=enc(theta),
         four_rational_graph_cycles=enc(cycles),integral_cycle_denominators=[str(x) for x in denominators],
         original_ambient_marks_are_unshifted_graph_periods=not bool(shift),
         period_and_energy_checks=period_checks,
         unobserved_circulation_dimensions=240,
         low_frequency_DtN_mass=enc(mass),
         heat_clock_guard='Cable length-measure Laplacian has dynamic DtN L+z*mass+O(z^2), not L+zI; matching static energy does not identify its heat semigroup or Hilbert trace with the finite vertex generator.',
         source_mechanism='Exact Schur orthogonalization and companion right-hand side from pinned2609.21271v1, adapted to actual full84 marked constraints.',
         authority='exact rational computation plus elementary variational derivation; root independent mathematical review required',
         native_composable=False,whole_parent_closed=False)
target=OUT/'cable-metric-output-v1.json';assert not target.exists()
target.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS324metric edges, all85marks, exact84constraint energy,4corrected graph periods,240hidden circulations, changed heat clock')
