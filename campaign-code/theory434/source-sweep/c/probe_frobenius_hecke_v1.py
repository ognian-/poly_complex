from sage.all import *
from pathlib import Path
import json,time,hashlib,itertools,sys
D=Path(next(a for a in sys.argv if a.endswith('probe_frobenius_hecke_v1.py'))).resolve().parent;ROOT=D.parents[3];start=time.time()
K=CyclotomicField(3,'zeta');zeta=K.gen();P=PolynomialRing(K,'c');L=K.extension(P.gen()**3-3,'c');c=L.gen()
P=PolynomialRing(L,'k');f=P.gen()**8-8*(zeta*c)**2*P.gen()**4+4*(zeta*c)**4
assert gcd(f,f.derivative())==1
A=P.quotient(f,'k');k=A.gen();t=k*k/(zeta*c)
w1=k*k;w2=zeta*zeta*w1;Z=-(t**4-4)/(3*t*t)
d1=Z*(2*c/3)*(w1-c*t)/w1**2;d2=Z*(2*c/3)*(w2-c*t)/w2**2
delta=(zeta-1)*k*(d2-d1)
assert delta.is_unit()
basis=[t**i for i in range(4)]+[k*t**i for i in range(4)]
# Matrix columns express this geometric basis in the monomial quotient basis.
E=matrix(L,8,8,lambda i,j:basis[j].lift()[i]);assert E.det()
Ei=E.inverse()
def coords(a):return Ei*vector(L,[a.lift()[i] for i in range(8)])
def tr(a):return (a/delta).matrix().trace()
G=matrix(L,8,8,lambda i,j:tr(basis[i]*basis[j]));assert G.det()
Gi=G.inverse();dual=[sum((Gi[j,i]*basis[j] for j in range(8)),A.zero()) for i in range(8)]
assert all(tr(dual[i]*basis[j])==(i==j) for i in range(8) for j in range(8))
# Multiplication tables in B=A tensor A; tensor order i*8+j.
Amul=[[coords(a*b) for b in basis] for a in basis]
def tensor(a,b):return vector(L,[x*y for x in a for y in b])
e=vector(L,[1]+[0]*7);one=tensor(e,e)
C=vector(L,64)
for i in range(8):
 for j,v in enumerate(coords(dual[i])):C[8*i+j]+=v
S=matrix(L,64,64,lambda i,j:1 if i==8*(j%8)+j//8 else 0,sparse=True)
assert S*C==C
# Each multiplication map on A and on the tensor algebra is independently reconstructed.
MA=[matrix(L,8,8,lambda i,j:Amul[a][j][i],sparse=True) for a in range(8)]
MB=[MA[i].tensor_product(MA[j]) for i in range(8) for j in range(8)]
MC=sum((C[i]*MB[i] for i in range(64)),zero_matrix(L,64,sparse=True))
assert MC*one==C
assert S*MC==MC*S
assert all(MC*MB[i]==MB[8*(i%8)+i//8]*MC for i in range(64))
print('PASS actual trace dual and Casimir',flush=True)
# Generic finite two-strand algebra B + B*T. Left T=[0,S; S,z MC].
checks=[]
for zz in [L(0),L(1),L(3)/2]:
 zero=zero_matrix(L,64,sparse=True);I=identity_matrix(L,64,sparse=True)
 LT=block_matrix([[zero,S],[S,zz*MC]])
 LC=block_diagonal_matrix(MC,MC)
 assert LT*LT==identity_matrix(L,128,sparse=True)+zz*LC*LT
 assert (LT-zz*LC)*LT==identity_matrix(L,128,sparse=True)
 for i in range(64):
  M=block_diagonal_matrix(MB[i],MB[i]);Ms=block_diagonal_matrix(MB[8*(i%8)+i//8],MB[8*(i%8)+i//8])
  assert LT*M==Ms*LT
 print('PASS finite z='+str(zz),flush=True)
 checks.append({'z':str(zz),'quadratic':True,'inverse':True,'all64_coefficient_cross_relations':True})
# A changed Frobenius functional is allowed only if its weight is an algebra unit.
trace_changes=[]
for weight in [A(1),A(2)+k,A(5)+t]:
 assert weight.is_unit()
 GG=matrix(L,8,8,lambda i,j:tr(weight*basis[i]*basis[j]));assert GG.det()
 CC=vector(L,64)
 for i in range(8):
  for j in range(8):CC[8*i+j]=GG.inverse()[j,i]
 MM=sum((CC[i]*MB[i] for i in range(64)),zero_matrix(L,64,sparse=True))
 assert S*CC==CC
 assert all(MM*MB[i]==MB[8*(i%8)+i//8]*MM for i in range(64))
 trace_changes.append({'weight':str(weight),'Gram_det':str(GG.det()),'Casimir_intertwining_all64':True})
# Affine/double-affine n=2 source representation on exact finite-support states.
# key=(coefficient basis index,m1,m2,pi exponent,alternating s0/s1 word).
def add(out,key,v):
 if v:
  out[key]=out.get(key,L(0))+v
  if not out[key]:del out[key]
def plus(*states):
 out={}
 for state in states:
  for key,v in state.items():add(out,key,v)
 return out
def scale(st,a):return {key:a*v for key,v in st.items() if a*v}
def sw(i):return 8*(i%8)+i//8
def multiplyC(st):
 out={}
 for (i,a,b,r,w),v in st.items():
  for j,cj in enumerate(MC.column(i)):
   if cj:add(out,(j,a,b,r,w),v*cj)
 return out
def coeff(st,i):
 out={}
 for (j,a,b,r,w),v in st.items():
  for jj,cj in enumerate(MB[i].column(j)):
   if cj:add(out,(jj,a,b,r,w),v*cj)
 return out
def X(st,j,power=1):
 return {(i,a+(power if j==1 else 0),b+(power if j==2 else 0),r,w):v for (i,a,b,r,w),v in st.items()}
def PI(st,q,inverse=False):
 out={}
 for (i,a,b,r,w),v in st.items():add(out,(sw(i),b,a,r+(-1 if inverse else 1),w),v*(q**a if inverse else q**(-b)))
 return out
def demazure(a,b):
 # (s(X^mu)-X^mu)/(X1/X2-1), finite Laurent expansion for arbitrary integer exponents.
 d=b-a
 if d>0:return {(a+h,b-h):L(1) for h in range(d)}
 if d<0:return {(a-h,b+h):L(-1) for h in range(1,-d+1)}
 return {}
def T1(st,zz):
 out={}
 for (i,a,b,r,w),v in st.items():
  ss=(1-r)%2;decrease=bool(w and w[0]==ss);ww=w[1:] if decrease else(ss,)+w
  add(out,(sw(i),b,a,r,ww),v)
  exps=demazure(a,b+1) if decrease else demazure(a,b)
  for (aa,bb),vv in exps.items():
   if decrease:bb-=1
   for j,cj in enumerate(MC.column(i)):
    if cj:add(out,(j,aa,bb,r,w),v*zz*cj*vv)
 return out
def T(st,j,zz,q):return T1(st,zz) if j==1 else PI(T1(PI(st,q),zz),q,True)
seeds=[{(i,a,b,r,w):L(1)} for i in [0,1,4,7,9,33,63] for a,b in [(0,0),(1,0),(0,-1),(2,-2)] for r,w in [(0,()),(0,(1,)),(1,(0,1)),(-1,(1,0,1))]]
aff=[]
for zz,q in [(L(0),L(2)),(L(1),L(3)),(L(3)/2,L(5)/2)]:
 for st in seeds:
  for j in [0,1]:
   tt=T(T(st,j,zz,q),j,zz,q)
   assert tt==plus(st,scale(multiplyC(T(st,j,zz,q)),zz))
   for ai in [0,1,4,9,33,63]:assert T(coeff(st,ai),j,zz,q)==coeff(T(st,j,zz,q),sw(ai))
  assert T(X(T(st,1,zz,q),1),1,zz,q)==X(st,2)
  assert T(X(T(st,0,zz,q),2),0,zz,q)==scale(X(st,1),1/q)
  assert PI(T(PI(st,q,True),1,zz,q),q)==T(st,0,zz,q)
  assert PI(T(PI(st,q,True),0,zz,q),q)==T(st,1,zz,q)
  assert PI(X(PI(st,q,True),1),q)==X(st,2)
  assert PI(X(PI(st,q,True),2),q)==scale(X(st,1),1/q)
 print('PASS affine z='+str(zz)+' q='+str(q),flush=True)
 aff.append({'z':str(zz),'q':str(q),'seed_count':len(seeds),'quadratic_T0_T1':True,'cross_coeff_generators':[0,1,4,9,33,63],'Bernstein_T1_X1_T1_eq_X2':True,'affine_T0_X2_T0_eq_qinvX1':True,'pi_conjugations':True,'scope':'exact finite-support relation instances; no general all-rank PBW proof'})
# Hostile change: same geometric basis is not its trace-dual basis.
Cwrong=sum((tensor(coords(b),coords(b)) for b in basis),vector(L,64));Mwrong=sum((Cwrong[i]*MB[i] for i in range(64)),zero_matrix(L,64,sparse=True))
hostile_intertwining=any(Mwrong*MB[i]!=MB[sw(i)]*Mwrong for i in range(64));assert hostile_intertwining
# Hostile trace weight k-a for which f(a)=0 would be singular after splitting; use zero for ground-field check.
Gzero=zero_matrix(L,8);assert not Gzero.det()
def input_guard(gram,q):
 if not q:raise ValueError('q must be an invertible ground-field element')
 if not gram.det():raise ValueError('trace Gram must be nondegenerate')
 return True
assert input_guard(G,L(2))
q_zero_rejected=False;trace_zero_rejected=False
try:input_guard(G,L(0))
except ValueError:q_zero_rejected=True
try:input_guard(Gzero,L(2))
except ValueError:trace_zero_rejected=True
assert q_zero_rejected and trace_zero_rejected
# Rational denominators in actual retained field/basis, no integral trace claim.
def den(a):
 vals=[]
 for x in L(a).list():
  for y in K(x).list():vals.append(QQ(y).denominator())
 return lcm(vals) if vals else ZZ(1)
dual_den=lcm([den(x) for d in dual for x in coords(d)])
def pin(p):
 p=Path(p);bb=p.read_bytes();return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'bytes':len(bb),'sha256':hashlib.sha256(bb).hexdigest()}
out={'schema':'Theory434ActualEightPointFrobeniusHecke-v1','status':'PASS-BOUNDED-EXACT-RECEIVER-PILOT','source':'2610.22156','coefficient_field':'L=Q(zeta3,c), c^3=3; all elements even','point_algebra_polynomial':str(f),'algebra_dimension':8,'algebra_etale':True,'actual_trace':'theta(a)=Tr_{A/L}(a/delta), delta=(zeta3-1)k(d2-d1), literal retained transverse tangent determinant','trace_Gram':[[str(v) for v in row] for row in G.rows()],'trace_det':str(G.det()),'dual_basis':[str(d) for d in dual],'dual_coefficient_denominator_lcm':str(dual_den),'Casimir_nonzero_terms':[[i//8,i%8,str(v)] for i,v in enumerate(C) if v],'finite_hecke_dimension':128,'finite_checks':checks,'changed_trace_weight_checks':trace_changes,'affine_relation_checks':aff,'hostiles':{'nondual_basis_Casimir_intertwining_rejected':hostile_intertwining,'zero_trace_Gram_rejected':trace_zero_rejected,'q_zero_rejected_by_source_unit_guard':q_zero_rejected},'independent_argument':'For B=A tensor A, C=s(C) and Cb=s(b)C resolve the ambiguities Tbc,T²b,T³. The normal form B+B T with T²=1+z C T is associative and free of rank128; an exact left regular matrix representation independently verifies generator relations. This is the finite two-strand Frobenius-Hecke subalgebra, not the whole double-affine PBW theorem.','authority':'exact computational instances and written receiver-local finite-subalgebra derivation; advisory root review required','native_composable':False,'separately_callable_checker':True,'global_CY_volume_identified':False,'integral_trace_or_lattice_claim':False,'all_ranks_PBW_claim':False,'C49_braid_identification':False,'remaining':'No geometric volume normalization, integral Frobenius order, Hodge/polarization correspondence or C49 Hurwitz action follows. General infinite affine PBW source theorem remains source-scoped; finite relation tests do not prove it.','public_invocation':'sage /home/ogi-agent/github/poly_complex/campaign-code/theory434/source-sweep/c/probe_frobenius_hecke_v1.py','evidencepins':[pin(ROOT/'campaign-code/theory434/geometry/probe_sameW_dual_pairing_v1.py'),pin(ROOT/'campaign-code/theory434/geometry/sameW-dual-pairing-output-v1.json'),pin(D/'sources/2610.22156/DoubleAffineFrobeniusHeckeAlgebrasPaper.tex')],'automatic_promotions':0,'seconds':time.time()-start}
(D/'frobenius-hecke-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual8point rank128 finite Hecke and bounded affine relations',flush=True)
