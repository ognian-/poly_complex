"""Independent analytic reconstructions; no authored Theory406 checker import."""
from pathlib import Path
from fractions import Fraction
import json,hashlib
import sympy as s
from sage.all import QQ, QuadraticField, matrix, vector, RealIntervalField
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
R=RealIntervalField(160)
result={'schema':'Theory406IndependentAnalyticKernels-v1','automatic_promotions':0,'checks':{}}

# AF: actual rank/trace input reconstruction, plus explicit full-matrix toy.
af_path=ROOT/'campaign-code/theory403/root-cantor/af-intertwining-v1.json'
af=json.loads(af_path.read_text());afrows=[]
for level in (1,2,3):
 old,new=af['stages'][level-1:level+1];d=old['cylinders'];m=old['matrix_size'];M=new['matrix_size'];mult=new['connecting_multiplicities']
 ro=[[b-a for a,b in row]for row in old['diagonal_projection_intervals']]
 rn=[[b-a for a,b in row]for row in new['diagonal_projection_intervals']]
 assert new['cylinders']==3*d
 assert all(sum(row)==m for row in ro) and all(sum(row)==M for row in rn)
 profiles=0
 for q in range(d):
  assert mult[3*q]==mult[3*q+1]==mult[3*q+2]
  assert sum(mult[3*q])*m==M
  for parent in range(d):
   seg=rn[3*q][3*parent:3*parent+3]
   assert sum(seg)==sum(mult[3*q][i]*ro[i][parent]for i in range(d))
   for shift in range(3):
    # Invert the target label rotation instead of replicating the author loop.
    assert rn[3*q+shift][3*parent:3*parent+3]==[seg[(c-shift)%3]for c in range(3)]
    profiles+=3
 weights=[Fraction(d*m*sum(mult[q][i]for q in range(3*d)),3*d*M)for i in range(d)]
 assert weights==[Fraction(1)]*d
 afrows.append({'transition':level,'cyclic_profile_identities':profiles,'old_block_trace_weights_all_one':True,'off_diagonal_reason':'A permutation conjugate of a diagonal child projection has zero pairing with every old off-diagonal matrix unit.'})
# Toy actual source positions: two M3 blocks, six M6 blocks. Both parent
# projections have sizes 2 and 1 in each source block. Each target gets both.
old_parent=[0,0,1];targets=[]
for q in range(2):
 for shift in range(3):
  labeling={}
  for parent,sizes in [(0,[2,1,1]),(1,[1,1,0])]:
   positions=[(i,k)for i in range(2)for k in range(3)if old_parent[k]==parent]
   offset=0
   for c,count in enumerate(sizes):
    for pos in positions[offset:offset+count]:labeling[pos]=3*parent+(c+shift)%3
    offset+=count
   assert offset==len(positions)
  targets.append(labeling)
for child in range(6):
 for i in range(2):
  full=matrix(QQ,3,lambda a,b:0 if a!=b else QQ(1)/6*sum(t[(i,a)]==child for t in targets))
  expected=matrix.diagonal(QQ,[QQ(1)/3 if old_parent[a]==child//3 else 0 for a in range(3)])
  assert full==expected
result['checks']['AF']={'actual_stored_transitions':afrows,'explicit_small_full_matrix_partial_traces':12,'all_pass':True,'infinite_scope':'Conditional on every later transition retaining the identical-row and cyclic child-rank hypotheses.'}

# Entropy: independently telescope masses and first moments, giving the tail
# index identity without truncation or an Lp assumption.
n,N=s.symbols('n N',integer=True,positive=True)
p=4/(n*(n+1)*(n+2))
assert s.simplify(p-(2/(n*(n+1))-2/((n+1)*(n+2))))==0
assert s.simplify(n*p-(4/(n+1)-4/(n+2)))==0
q=2/((N+1)*(N+2));mass_first=4/(N+2)
assert s.simplify(mass_first-N*q-2/(N+1))==0
assert s.limit(N*(2*s.log(2)/(N+1)-4*s.log(2)/((N+1)*(N+2))),N,s.oo)==2*s.log(2)
assert s.limit(N*3/N*(2/(N+1)+4/((N+1)*(N+2))),N,s.oo)==0
result['checks']['entropy']={'mass_telescoping':True,'first_moment_telescoping':True,'limit':'N J_N -> 2 log 2','sharp_rate_criterion':'sum_N (beta_(N+1)-beta_N)/N < infinity','initial_derivative_scope':'Uses inherited integrated entropy identity, production monotonicity and lower semicontinuity; these are written dependencies, not newly replayed proofs.'}

# Doob source: reconstruct its eigenvector from the eigenvalue equation.
K=QuadraticField(1609,'r');rad=K.gen();eigen=(67+rad)/150
h=vector(K,[1,(eigen-K(8)/15)/(K(4)/15)])
Q=matrix(K,[[K(8)/15,K(4)/15],[K(6)/25,K(9)/25]])
assert Q*h==eigen*h
pi=vector(K,[9*h[0]**2]*40+[10*h[1]**2]*41);pi/=sum(pi)
def expectation(labels):
 out=matrix(K,81)
 for label in set(labels):
  ix=[i for i,v in enumerate(labels)if v==label];mass=sum(pi[i]for i in ix)
  for i in ix:
   for j in ix:out[i,j]=pi[j]/mass
 return out
A=expectation([i//40 if i<80 else 1 for i in range(81)])
# The expression above intentionally spells the exact 40/41 split.
assert A==expectation([int(i>=40)for i in range(81)])
pf=[]
for mod,rate in [(2,QQ(2)),(3,QQ(3)/2),(5,QQ(7)/4)]:
 B=expectation([i%mod for i in range(81)]);G=matrix.identity(K,81)-A+rate*(matrix.identity(K,81)-B)
 assert A*A==A and B*B==B
 assert matrix.diagonal(K,pi)*G==G.transpose()*matrix.diagonal(K,pi)
 assert pi*G==0 and G*vector(K,[1]*81)==0
 comm=A*G-G*A;assert comm!=0
 assert all(G[i,j]<=0 for i in range(81)for j in range(81)if i!=j)
 # A connects blocks; B crosses the split, proving connectivity directly.
 assert any(B[i,j]>0 for i in range(40)for j in range(40,81))
 pf.append({'modulus':mod,'rate':str(rate),'commutator_rank':int(comm.rank()),'reversible_and_irreducible':True})
L=matrix(K,json.loads((ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_text())['boundary_capacitance'])
assert pi*L!=0
result['checks']['PF']={'source_eigenvector_reconstructed':True,'weighted_generators':pf,'original_L81_not_stationary':True,'changed_third_partition_added':True}

# CIR: derive the h-transform and solve both ODEs by differentiating their
# radial flux. Entrance derivative and boundary values are explicit.
z,a,b=s.symbols('z a b',positive=True)
hit=(1/z-1/b)/(1/a-1/b)
assert s.simplify(s.diff(hit,z,2)+2*s.diff(hit,z)/z)==0
mu=s.simplify(2/z+2*s.diff(hit,z)/hit)
assert s.simplify(mu+2/(b-z))==0
duration=((b-a)**2-(b-z)**2)/6
clock=4*(b+z)/(b-z)*s.log(z/b)-4*(b+a)/(b-a)*s.log(a/b)
for f,rhs in [(duration,-1),(clock,-4/z**2)]:
 assert s.simplify(s.diff(f,z,2)+mu*s.diff(f,z)-rhs)==0
 assert s.simplify(f.subs(z,a))==0
 assert s.limit(s.diff(f,z),z,b,dir='-')==0
result['checks']['CIR']={'harmonic_h':True,'two_poisson_equations':True,'entrance_derivatives_zero':True,'same_path':'Y=B-Z is BES3 with variance coefficient 2, stopped at B-a; H is the additive functional 4/(B-Y)^2 along that same path.'}

# Thorin invariants, reconstructed symbolically with logarithmic t variable.
x,k,r,alpha,bb=s.symbols('x k r alpha bb',positive=True)
t=s.exp(x);v=(bb*t)**(1/r)
logu=s.log(alpha)+(k/r)*s.log(bb)-s.log(r)-s.log(s.gamma(k))+(k/r-1)*x-v
d1,d2,d3=[s.diff(logu,x,i)for i in [1,2,3]]
assert s.simplify(d2/d3-r)==0
assert s.simplify(-r**2*d2-v)==0
assert s.simplify(r*(1+d1-r*d2)-k)==0
result['checks']['Thorin']={'differential_invariants_symbolic':True,'measure_conversion':'t=Y^r/b; rate density u(t)=alpha b^(k/r) t^(k/r-1) exp(-(bt)^(1/r))/(r Gamma(k))','independent_uniqueness':'For finite measures, a Stieltjes transform is a Laplace transform of the measure Laplace transform; two successive uniqueness steps identify u. All transforms are finite for c>0.','Mellin_strip':'1-alpha < Re(s) < 3/2','endpoints':'Logarithmic divergence follows from the c^-alpha and c^1/2 Laplace asymptotics.'}

# Fejer: local Taylor coefficient plus actual row witnesses, avoiding decimals.
witness=[]
for j in [1,40,80]:
 zero=next(i for i in range(81)if i!=j and L[j,i]==0)
 positive=next(i for i in range(81)if i!=j and L[j,i]<0)
 witness.append({'interior_node':j,'absent':zero,'positive':positive,'rate':str(-L[j,positive])})
result['checks']['state']={'interior_sparse_witnesses':witness,'coefficient_derivation':'w_i(u)=[sin(81 pi(u-i/81))/(81 sin(pi(u-i/81)))]^2. Its quadratic coefficient at j/81 is pi^2/sin^2(pi(j-i)/81), so w_i second is twice this positive value.','domain_guard':'T1 must be a smooth coordinate attaining at least one displayed interior level; no boundary node is needed.'}

# Witt length three from universal ghost equations over Z, before mod 3.
a0,a1,a2=s.symbols('a0 a1 a2')
g=[a0,a0**3+3*a1,a0**9+3*a1**3+9*a2]
y0=3*g[0];y1=s.expand((3*g[1]-y0**3)/3);y2=s.expand((3*g[2]-y0**9-3*y1**3)/9)
reduced=[s.Poly(y,(a0,a1,a2),modulus=3).as_expr()for y in [y0,y1,y2]]
assert reduced==[0,a0**3,a1**3]
assert s.rem((s.Symbol('e')**4)**3,s.Symbol('e')**10,s.Symbol('e'))==0
result['checks']['Witt']={'universal_length_three_p_formula':[str(y)for y in reduced],'nonzero_full_Witt_torsion':'[e0^4] != 0 while 3[e0^4]=V([e0^12])=0; full identity, not a truncation inference.','cotangent_transition':'For m_h=10*3^h, relation X_h^m_h maps to X_(h+1)^m_(h+1), coefficient 1; dX_h maps to 3 X_(h+1)^2 dX_(h+1)=0. For h>=1 the finite differential is zero. Filtered colimit gives A[1].','derived_reduction':'H1=W(A)[3], H0=A because F is surjective and 3=VF.'}

# Original endpoint substitution and Vandermonde, exact and independent.
u=s.symbols('u',positive=True);S=u**3+(1-u)**3;xx=u**3/S
assert s.factor(s.diff(xx,u)-3*u**2*(1-u)**2/S**2)==0
assert s.factor(xx*(1-xx)-u**3*(1-u)**3/S**2)==0
v=s.symbols('v0:4');V=s.Matrix([[z**j for j in range(4)]for z in v]).det()
assert s.factor(V-s.prod(v[j]-v[i]for i in range(4)for j in range(i+1,4)))==0
result['checks']['original_period']={'regularizing_substitution_exact':True,'Vandermonde_identity_exact':True,'rank':4,'branches':'Independent intervalwise arg f=0 for even intervals, pi for odd; global horizontal Pham marking is not supplied.'}

# Heisenberg time-volume and pullback scaling.
tt,dd=s.symbols('tt dd',positive=True);aa=1+tt;cc=1+2*tt
assert s.simplify(s.diff(s.log(aa**2*cc),tt)/2-(1/aa+1/cc))==0
assert s.simplify((dd**2*cc)/(dd*aa)**2-cc/aa**2)==0
result['checks']['spin']={'volume_correction_symbolic':True,'bracket_scaling_symbolic':True,'proof_depth':'Common H1 domain and evolution transfer reviewed as compact elliptic family argument; no new analytic PDE formalization. Assumes smooth positive a,c and compatible fixed spin trivialization/pullback.'}
(D/'independent-kernels-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS independent kernels',list(result['checks']))
