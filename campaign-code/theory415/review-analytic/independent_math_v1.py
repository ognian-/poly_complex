"""Selective new exact reconstructions of Theory415 analytic assertions."""
from sage.all import *
from pathlib import Path
import json, importlib.util

D=Path(__file__).resolve().parent
out={'schema':'Theory415IndependentAnalyticMath-v1','automatic_promotions':0}

# Construct conditional expectations by atom incidence, independently of the
# spectral implementation. Every finite flip must commute at every level.
N=5; size=2**N
Es=[matrix(QQ,size,lambda i,j: QQ(1)/2**(N-k) if i//2**(N-k)==j//2**(N-k) else 0) for k in range(N+1)]
flip_checks=[]
for j in range(N):
    X=matrix(QQ,size,lambda a,b: int(b==a^(1<<j)))
    for k,E in enumerate(Es):
        assert X*E==E*X
        flip_checks.append([j,k])
assert all((Es[k]-Es[k-1])**2==Es[k]-Es[k-1] for k in range(1,N+1))
out['cylinder_commutation']={'bits':N,'exact_flip_expectation_pairs':len(flip_checks),'all_pass':True}

# Actual head from the pinned original PF source. Build E directly by groups.
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt()); r=K.gen()
Qh=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
lam=(67+r)/150; other=(67-r)/150
h=(Qh-other*identity_matrix(K,2))*vector(K,[1,1])/(lam-other)
p=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);p/=sum(p)
def cond(groups):
    A=matrix(K,81)
    for group in groups:
        mass=sum(p[j] for j in group)
        for i in group:
            for j in group:A[i,j]=p[j]/mass
    return A
EA=cond([list(range(40)),list(range(40,81))])
EB=cond([list(range(a,81,3)) for a in range(3)])
B=QQ(2)/5*EA+QQ(3)/5*EB
G=QQ(5)/2*(identity_matrix(K,81)-B)
D2=diagonal_matrix(K,[4 if i<40 else 1 for i in range(81)])
assert G*D2!=D2*G
assert p*B==p and B*vector(K,[1]*81)==vector(K,[1]*81)
Bsq=B*B
minor=min(Bsq[i,j]/p[j] for i in range(81) for j in range(81))
assert minor>0
out['head']={'minorization':str(minor),'actual_unequal_pi':True,'head_rate_commutator_nonzero':True,'stationary':True}

# New exact cable test vectors, matrix-unit products and kernel-invariance.
c=json.loads(Path('campaign-code/theory414/analytic/cable-labels-output-v1.json').read_text())
starts,ends,fib=c['edge_starts'],c['edge_ends'],c['outgoing_fibers'];ells=list(map(QQ,c['lengths']))
P=PolynomialRing(QQ,'x');x=P.gen()
def endpoint_flux(f):
    b=vector(QQ,81)
    for j in range(324):b[ends[j]]+=f[j](ells[j]);b[starts[j]]-=f[j](0)
    return b
def J(f):
    b=endpoint_flux(f);ans=[]
    for j in range(324):
        l=ells[j];a=f[j].derivative()(0)+b[starts[j]];z=f[j].derivative()(l)+b[ends[j]]
        ans.append(f[j]-a*(x-2*x*x/l+x**3/l**2)-z*(-x*x/l+x**3/l**2))
    return ans
def A(a,b,f):
    v=[P(0)]*324
    for i,j in zip(fib[a],fib[b]):
        q=AA(ells[j]/ells[i]).sqrt();assert q in QQ
        v[i]=QQ(q)*f[j](x*ells[j]/ells[i])
    return v
seed=[P((j%11)-3)+(j%5+1)*x**6+(j%3-1)*x for j in range(324)]
f=J(seed);assert J(f)==f
assert endpoint_flux(f)==endpoint_flux(seed)
kernel=[seed[j]-f[j] for j in range(324)]
for a,b in [(7,29),(55,12),(80,1)]:assert J(A(a,b,kernel))==[P(0)]*324
for a,b,c0,d in [(7,29,29,55),(55,12,80,1),(80,1,1,7)]:
    assert J(A(a,b,J(A(c0,d,f))))==(J(A(a,d,f)) if b==c0 else [P(0)]*324)
assert [sum(A(a,a,f)[j] for a in range(81)) for j in range(324)]==f
out['cable']={'new_degree6_seed':True,'kernel_invariant_tests':3,'new_matrix_unit_tests':3,'unital':True,'domain_projection':True}

# Independent cohomology reduction: solve a rational linear system for the
# entire primitive at once, rather than the primary descending-pole loop.
U=P.gen();Q=QQ(4)/3*U**3+9*U**2-6*U+1
pole_rows=[]
for m,A0 in [(1,U**5-4*U+2),(2,U**3+2),(4,3*U**2-7)]:
    # F=R/Q^m, degree R<=max(3m,deg A-2); include period coefficients.
    degree=max(3*m,A0.degree()-2)
    polys=[Q**m,U*Q**m]+[Q*(U**j).derivative()+(QQ(1)/2-m)*Q.derivative()*U**j for j in range(degree+1)]
    top=max(A0.degree(),max(z.degree() for z in polys))
    mat=matrix(QQ,top+1,len(polys),lambda i,j:polys[j][i])
    sol=mat.solve_right(vector(QQ,[A0[i] for i in range(top+1)]))
    primitive=sum(sol[j+2]*U**j for j in range(degree+1))/Q**m
    assert A0/Q**m==sol[0]+sol[1]*U+Q*primitive.derivative()+Q.derivative()*primitive/2
    pole_rows.append({'m':m,'numerator':str(A0),'omega':str(sol[0]),'eta':str(sol[1]),'identity':True})
out['branch_poles_independent_linear_system']=pole_rows

# Compact-curve residue hostile at an actual conductor marked point.
Dpoly=U*(U-QQ(1)/4)*(U-1)
residues=[QQ(1)/Dpoly.derivative()(a) for a in [QQ(0),QQ(1)/4,QQ(1)]]
assert residues==[4,-QQ(16)/3,QQ(4)/3]
assert Q(0)==1 and Q(QQ(1)/4)==QQ(1)/12 and Q(1)==QQ(16)/3
out['nonbranch_residue_hostile']={'R':'1','residue_coefficients_over_chosen_V':list(map(str,residues)),'nonzero_all_three':True}

# Two-variable truncated finite box: a new exact naive de Rham complex,
# with t truncated at a multiple of 3 so its formal differential is valid.
F=GF(3);nt=6;nd=9;dim=nt*nd
Dt=matrix(F,dim,lambda i,j: F(j//nd) if i==j-nd else 0)
Dd=matrix(F,dim,lambda i,j: F(j%nd) if i==j-1 else 0)
d0=block_matrix([[Dt],[Dd]]);d1=block_matrix([[-Dd,Dt]])
assert d1*d0==0
betti=[dim-d0.rank(),2*dim-d0.rank()-d1.rank(),dim-d1.rank()]
assert betti==[6,12,6]
out['naive_cartier_tensor_control']={'receiver':'F3[t,d]/(t^6,d^9), finite diagnostic for the tensor splitting','betti':list(map(int,betti)),'derived_or_positive_witt_inference':False}
out['status']='PASS'
(D/'independent-math-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS independent cylinder/head/cable/pole/Cartier checks')
