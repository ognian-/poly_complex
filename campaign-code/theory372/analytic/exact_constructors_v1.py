"""New exact strict-reset choices and coefficient-bimodule controls."""
from fractions import Fraction as F
import hashlib,json
from pathlib import Path
O=Path(__file__).resolve().parent
def matmul(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def transpose(A):return list(map(list,zip(*A)))
def solve(A,b):
 M=[list(row)+[v] for row,v in zip(A,b)];n=len(M)
 for j in range(n):
  k=next(k for k in range(j,n) if M[k][j]);M[j],M[k]=M[k],M[j]
  p=M[j][j];M[j]=[z/p for z in M[j]]
  for k in range(n):
   if k!=j:
    p=M[k][j];M[k]=[z-p*w for z,w in zip(M[k],M[j])]
 return [r[-1] for r in M]
def encode(x):
 if isinstance(x,F):return dict(numerator=x.numerator,denominator=x.denominator)
 if isinstance(x,dict):return {k:encode(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [encode(v) for v in x]
 return x
q=[F(1)]+[F(1,8*d*d) for d in range(1,7)];p=2*sum(q[1:4]);assert p==F(49,144)<1
c=[F(1)]+[v/p for v in q[1:]];C=[[c[abs(i-j)] for j in range(7)] for i in range(7)]
minor=[r[:6] for r in C[:6]];a=solve(minor,[C[i][6] for i in range(6)])
hm=F(1)-sum(a[i]*C[i][6] for i in range(6));assert hm>0
# r_minus=e6-sum a_i ei; r_plus=e0-sum a_(5-i)e_(i+1).
rm=[-v for v in a]+[F(1)];rp=[F(1)]+[-v for v in reversed(a)]
def dot(x,y):return sum(x[i]*C[i][j]*y[j] for i in range(7) for j in range(7))
assert dot(rm,rm)==dot(rp,rp)==hm
assert all(dot(rm,[F(i==j) for i in range(7)])==0 for j in range(6))
assert all(dot(rp,[F(i==j) for i in range(7)])==0 for j in range(1,7))
extensions=[]
for theta in (F(1),F(-1)):
 U=[[F(i==j+1) if j<6 else theta*rp[i]+(a[i-1] if i else F(0)) for j in range(7)] for i in range(7)]
 assert matmul(transpose(U),matmul(C,U))==C
 power=[[F(i==j) for j in range(7)] for i in range(7)];moments=[]
 for d in range(8):
  moments.append(sum(C[0][i]*power[i][0] for i in range(7)));power=matmul(U,power)
 assert moments[:7]==c
 extensions.append(dict(theta=theta,matrix_in_Gram_basis=U,moments_0_through_7=moments))
assert extensions[0]['moments_0_through_7'][7]-extensions[1]['moments_0_through_7'][7]==2*hm
def reduce_word(w):
 stack=[]
 for a in w:
  if stack and stack[-1]==-a:stack.pop()
  else:stack.append(a)
 return tuple(stack)
def product(x,y):
 out={}
 for (w,d),v in x.items():
  for (z,e),u in y.items():
   k=(reduce_word(w+z),d+e);out[k]=out.get(k,F(0))+u*v
 return {k:v for k,v in out.items() if v}
def R(x):
 # Operator-valued Fourier coefficients in B, with all free words retained.
 return [[{w:v for (w,d),v in x.items() if d==i-j} for j in range(7)] for i in range(7)]
def S(X):
 out={}
 for i in range(7):
  for j in range(7):
   for w,v in X[i][j].items():out[w,i-j]=out.get((w,i-j),F(0))+v/7
 return {k:v for k,v in out.items() if v}
def E(x):return {k:v for k,v in x.items() if k[1]==0}
def D(X):return [[X[i][j] if i==j else {} for j in range(7)] for i in range(7)]
def Q(x):return {k:v*q[abs(k[1])] for k,v in x.items() if abs(k[1])<=6}
def QM(X):return [[{w:v*q[abs(i-j)] for w,v in X[i][j].items()} for j in range(7)] for i in range(7)]
# Literal marks ui=bi*z^i, with seven independent free generators bi.
# Never commute these marks across a coefficient. The old central functions
# above are used only as the explicitly conjugated comparison model.
marks=[(i+1,) for i in range(7)]
def inv(w):return tuple(-v for v in reversed(w))
def bmul(x,y):
 out={}
 for w,v in x.items():
  for z,t in y.items():
   k=reduce_word(w+z);out[k]=out.get(k,F(0))+v*t
 return {k:v for k,v in out.items() if v}
def badd(x,y):
 out=dict(x)
 for k,v in y.items():out[k]=out.get(k,F(0))+v
 return {k:v for k,v in out.items() if v}
def bm(i):return {marks[i]:F(1)}
def bminv(i):return {inv(marks[i]):F(1)}
def RT(x):
 Y=R(x)
 return [[bmul(bminv(i),bmul(Y[i][j],bm(j))) for j in range(7)] for i in range(7)]
def ST(X):
 return S([[bmul(bm(i),bmul(X[i][j],bminv(j))) for j in range(7)] for i in range(7)])
def beta(x):return [[bmul(bminv(i),bmul(x,bm(i))) if i==j else {} for j in range(7)] for i in range(7)]
def mm(A,B):return [[sumdict(bmul(A[i][k],B[k][j]) for k in range(7)) for j in range(7)] for i in range(7)]
def sumdict(seq):
 out={}
 for x in seq:out=badd(out,x)
 return out
def embedB(x):return {(w,0):v for w,v in x.items()}
def traceA(x):return x.get(((),0),F(0))
def traceM(X):return sum(X[i][i].get((),F(0)) for i in range(7))/7
def scalar_reduce(X):return [[{():v.get((),F(0))} if v.get((),F(0)) else {} for v in row] for row in X]
def scalar_R_old(x):
 # Rscalar(a)ij=tau(ui* a uj), recomputed from full group products.
 out=[]
 for i in range(7):
  row=[]
  for j in range(7):
   v=traceA(product({(inv(marks[i]),-i):F(1)},product(x,{(marks[j],j):F(1)})))
   row.append({():v} if v else {})
  out.append(row)
 return out
checks=[]
inputs=[{((1,),0):F(1)}, {((1,2,-1),0):F(2),((2,),3):F(3),((1,-2),-6):F(-1)}, {((2,1),7):F(1)}, {((),0):F(1),((),1):F(1,4),((),-1):F(1,4)}]
for j,x in enumerate(inputs):
 assert R(E(x))==D(R(x));assert E(S(R(x)))==S(D(R(x)))
 if max(abs(d) for w,d in x)<=6:
  assert R(Q(x))==QM(R(x));assert Q(S(R(x)))==S(QM(R(x)))
 expected={k:v*F(7-abs(k[1]),7) for k,v in x.items() if abs(k[1])<=6}
 assert S(R(x))==expected
 checks.append(dict(case=j,input=[dict(word=list(w),degree=d,coefficient=v) for (w,d),v in x.items()],roundtrip_degree_d_factor='(7-|d|)/7 for |d|<=6; 0 otherwise',E_square=True,free_word_retained=True,original_Psi_substitution=False))
b={((1,),0):F(1)};bb=product(b,b);assert S(R(b))==b and S(R(bb))==bb and product(S(R(b)),S(R(b)))==bb
twisted=[];left={(1,2,-1):F(1)};right={(2,3):F(1)}
for j,x in enumerate(inputs):
 Y=RT(x)
 assert RT(E(x))==D(Y)
 assert E(ST(Y))==ST(D(Y))
 assert scalar_reduce(Y)==scalar_R_old(x)
 assert ST(Y)=={k:v*F(7-abs(k[1]),7) for k,v in x.items() if abs(k[1])<=6}
 assert RT(product(embedB(left),product(x,embedB(right))))==mm(beta(left),mm(Y,beta(right)))
 assert ST(mm(beta(left),mm(Y,beta(right))))==product(embedB(left),product(ST(Y),embedB(right)))
 assert traceA(product(ST(Y),x))==traceM(mm(Y,RT(x)))
 if max(abs(d) for w,d in x)<=6:
  assert RT(Q(x))==QM(Y);assert Q(ST(Y))==ST(QM(Y))
 twisted.append(dict(case=j,actual_marks='bi*z^i; bi independent free generators; all conjugations retained',reference_square=True,clock_square_on_band=True,twisted_left_right_products=True,state_adjoint_trace_pairing=True,scalar_factorization=True))
assert RT(embedB(left))==beta(left)
assert ST(beta(left))==embedB(left)
assert mm(beta(left),beta(right))==beta(bmul(left,right))
hostile_diagonal=[[{():F(1 if i==0 else -1 if i==1 else 0)} if i==j and i<2 else {} for j in range(7)] for i in range(7)]
assert S(hostile_diagonal)=={} and R(S(hostile_diagonal))!=hostile_diagonal
assert all(not hostile_diagonal[i][j] for i in range(7) for j in range(7) if i!=j)
obj=dict(reverse_degree_Lipschitz_kernel_hostile=True,schema='Theory372AnalyticExactConstructors-v1',status='PASS',rational_control_is_not_original_clock=True,strict_reset=dict(q=q,p=p,c=c,C=C,projection_coefficients=a,residual_norm_squared=hm,two_extensions=extensions,seventh_moment_difference=2*hm),central_comparison_controls=checks,actual_twisted_coefficient_bimodule_controls=twisted,actual_fixed_B_embedding_and_product_checks=True,all_free_fixed_words_and_products_retained_on_B=True,scalar_word_ball_recovery_not_claimed=True,native_ports=0,automatic_promotions=0,formal_proof=False)
b=(json.dumps(encode(obj),indent=2,sort_keys=True)+'\n').encode();(O/'exact-constructors-v1.json').write_bytes(b)
print(json.dumps(dict(status='PASS',residual_norm_squared=str(hm),seventh_moment_difference=str(2*hm),sha256=hashlib.sha256(b).hexdigest())))
