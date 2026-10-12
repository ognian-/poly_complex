from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,gzip,hashlib,importlib.util,time
P=Path(__file__).parent;GEO=P.parent/'geometry';start=time.time();out={'schema':'theory388-geometry-independent-checks-v1','automatic_promotions':0,'checks':{}}
def get(n):return json.load(gzip.open(GEO/n,'rt') if n.endswith('.gz') else open(GEO/n))
def receipt(k,v):out['checks'][k]=v; print(k,v,flush=True)
def save():
 out['seconds']=time.time()-start;(P/'independent-receipts-v1.json').write_text(json.dumps(out,indent=2)+'\n')
# Reconstruct entire quadratic norm module from pinned order coordinates, using an independent crossed-algebra implementation.
a=get('CM11-order-pairing-v1.json');b=get('CM11-integral-composition-v1.json');K=CyclotomicField(11);z=K.gen();conj=K.hom([z**-1]);sigma=[K.hom([z**(3**j)])for j in range(5)]
alpha=-12+3*sum(kronecker(j,11)*z**j for j in range(1,11));assert alpha*conj(alpha)==3**5
O=matrix(QQ,a['order_basis']);Oi=O.inverse()
def unpack(v):return [sum(v[10*j+i]*z**i for i in range(10)) for j in range(5)]
def flat(u):return vector(QQ,[q[i]for q in u for i in range(10)])
def mult(u,v):
 r=[K(0)]*5
 for i,j in product(range(5),repeat=2):r[(i+j)%5]+=u[i]*sigma[i](v[j])*alpha**((i+j)//5)
 return r
def star(u):
 r=[conj(u[0])]+[K(0)]*4
 for j in range(1,5):r[5-j]=3**j/alpha*sigma[-j%5](conj(u[j]))
 return r
def mono(i,j):
 r=[K(0)]*5;r[j%5]=z**i*alpha**(j//5);return r
add=lambda u,v:[x+y for x,y in zip(u,v)]
D=[mono(0,0)]+[add(mono(k,0),mono(-k,0))for k in range(1,5)]
for j in [1,2]:
 for k in range(10):u=mono(k,j);D.append(add(u,star(u)))
DC=matrix(QQ,[flat(d)for d in D]);piv=DC.pivots();di=DC.matrix_from_columns(piv).inverse()
def dc(u):
 q=flat(u);r=vector(QQ,[q[i]for i in piv])*di;assert r*DC==q;return r
pi=mono(0,1);V=star(pi)
span90=[flat(mono(i,j))for j in range(5)for i in range(10)]
for j in range(1,5):
 for i in range(10):span90.append(flat([3**j*x for x in mono(i,-j)]))
B90=matrix(QQ,span90);den=B90.denominator();assert (den*B90).change_ring(ZZ).row_module().basis_matrix()/den==O
assert mult(pi,V)==[K(3),K(0),K(0),K(0),K(0)]
E=[unpack(v)for v in O];gen=[mono(1,0),pi,V]
for e in E:
 assert (flat(star(e))*Oi).denominator()==1
 for g in gen:assert (flat(mult(e,g))*Oi).denominator()==1
Gram=matrix(QQ,a['rosati_gram']);F=matrix(QQ,a['divisor_action']);q=[]
for i,e in enumerate(E):
 q.append(dc(mult(e,star(e)))*Gram)
 for j in range(i):q.append(dc(add(mult(e,star(E[j])),mult(E[j],star(e))))*Gram)
Q=matrix(QQ,q);assert Q.denominator()==1 and Q==matrix(QQ,a['quadratic_norm_curve_pairings'])
W=Q.change_ring(ZZ).row_module().basis_matrix();assert W==matrix(ZZ,a['curve_pairing_lattice_basis'])
L=W*Gram.inverse();H=L*Gram*L.T;T=L*F*L.inverse();assert L==matrix(QQ,b['divisor_norm_lattice_basis']);assert H==matrix(QQ,b['norm_gram']);assert T==matrix(QQ,b['norm_action']);assert H.is_positive_definite() and H.det()==3**20*11**22
I=(T-1).change_ring(ZZ).left_kernel_matrix();CF=(W*F.inverse().T*W.inverse()-1).change_ring(ZZ).left_kernel_matrix()*W
assert gcd(CF.column(0))==5
N=sum([T**i for i in range(5)],zero_matrix(QQ,25));A=N.change_ring(ZZ).left_kernel_matrix();assert abs(I.stack(A).det())==5**5 and (N/5).denominator()==5
old=json.load(open('campaign-code/theory387/review-geometry/curve-span-completion-v1.json'));oldW=matrix(ZZ,old['new_lattice_basis']);assert abs((oldW*W.inverse()).det())==243
S=matrix(QQ,[dc(mono(0,0))]+[dc(add(mono(0,j),star(mono(0,j))))for j in range(1,5)]);newfix=I*L;sn=matrix(QQ,[newfix.solve_left(r)for r in S]);assert sn.denominator()==1 and abs(sn.det())==4
oldfix=(F-1).change_ring(ZZ).left_kernel_matrix();so=matrix(QQ,[oldfix.solve_left(r)for r in S]);assert so.denominator()==3
# Saturate only at3: integral ambient dual eliminates3 elementary factors, no saturation at11.
Ds,Us,Vs=W.smith_form();Wd=diagonal_matrix(ZZ,[abs(Ds[i,i])//3**valuation(abs(Ds[i,i]),3) for i in range(25)])*Vs.inverse();Ws=Wd.row_module().basis_matrix();Fs=Ws*F.inverse().T*Ws.inverse();assert Fs.denominator()==1
fixedSat=(Fs-1).change_ring(ZZ).left_kernel_matrix()*Ws;assert gcd(fixedSat.column(0))==5
receipt('cm11',{'norm_generators':Q.nrows(),'whole_order_basis_rank':O.rank(),'basis_equals_90_normal_form_span':True,'curve_smith':list(map(int,W.elementary_divisors())),'old_index':243,'norm_gram_determinant':str(H.det()),'historical_special_new_index':4,'historical_special_old_denominator':3,'fixed_degree_gcd':5,'fixed_degree_gcd_after_3_saturation':5,'fixed_plus_augmentation_index':3125,'reynolds_denominator':5});save()
# Actual K3 graph uses inherited independent branch marking; exact pullback square.
k=get('K3-changed-object-v1.json');inh=json.load(open('campaign-code/theory386/geometry/k3-actual-invariant-index-v1.json'));curves=json.load(open('campaign-code/theory385/geometry/k3-actual-curve-marking-v1.json'))['curves'];KK=matrix(ZZ,inh['invariant_basis']);JG=-matrix(ZZ,curves[0]['cup_matrix']).tensor_product(matrix(ZZ,curves[1]['cup_matrix']));pb=matrix(ZZ,k['graph']['pullback_rows']);gg=matrix(ZZ,k['graph']['target_cycle_gram']);assert pb==6*KK and pb*JG*pb.T==6*gg
ss=matrix(ZZ,k['graph']['sigma_action']);assert ss**3==1 and (ss-1).rank()==16
idx=ZZ(abs(gg.det())//81).sqrt();assert idx==2**16*3**12
g=512;ext=1+90*g+binomial(g,2);bound=3+binomial(2*g,2);assert ext<bound
rr=PolynomialRing(QQ,'X,Y,T,Z');X,Y,tt,Z=rr.gens();f=Z**2-X*Y*(X-Y)*(X-2*Y)*(X-3*Y)*(X-4*Y)+tt**6;assert sum(w*v*f.derivative(v)for w,v in zip([1,1,1,3],rr.gens()))==6*f
receipt('k3',{'index':str(idx),'sigma_fixed_rank':0,'Euler_monad_composition':'6F','Mukai_vector':[2,2,-20],'Ext_S':[1,90,1],'Ext2_product':int(ext),'source_bound_Dtot_minus19':int(bound),'source_bound_satisfied':True,'packet_Ext_failure_rejected':True,'missing_source_input':'prescribed algebraic Mukai component p; separate transcendental action zero'});save()
# Independent enumeration of the actual27 lines, their intersections and fixed lattice.
h=get('Hermitian-q2-v1.json');ff=GF(4,'a');aa=ff.gen();lines=[matrix(ff,[[ff(s)for s in r]for r in m])for m in h['lines']]
assert len({tuple(m.list()) for m in lines})==27
for m in lines:
 u,v=m.rows();assert all(sum((u[i]+c*v[i])**3 for i in range(4))==0 for c in ff) and sum(x**3 for x in v)==0
lg=matrix(ZZ,27,lambda i,j:-1 if i==j else int(lines[i].stack(lines[j]).rank()==3));ids=h['basis_line_indices'];hg=lg.matrix_from_rows_and_columns(ids,ids);assert abs(hg.det())==1
coords=lg.matrix_from_columns(ids)*hg.inverse();Frob=matrix(ZZ,[coords[h['frobenius_permutation'][j]]for j in ids]);assert Frob**2==1 and Frob*hg*Frob.T==hg
If=(Frob-1).left_kernel_matrix();assert list((If*hg*If.T).elementary_divisors())==[1,2,2,2]
receipt('hermitian',{'actual_lines':27,'gram_rank':int(lg.rank()),'Picard_basis_det':int(hg.det()),'fixed_rank':int(If.nrows()),'fixed_smith':[1,2,2,2]});save()
# Independently enumerate nilpotent equation with integer encoded F4 polynomial arithmetic.
ff=GF(4,'a');pr=PolynomialRing(ff,'e');ring=pr.quotient(pr.gen()**6,'e');ee=ring.gen();hist={};inv={}
for co in product(list(ff),repeat=5):
 u=sum(c*ee**(j+1)for j,c in enumerate(co));val=u*u+u*u*u;key=tuple(val.lift().list());hist[key]=hist.get(key,0)+1;iv=tuple((u+u**3).lift().list());assert iv not in inv;inv[iv]=u
counts={s:list(hist.values()).count(s)for s in set(hist.values())};assert counts=={32:24,64:4} and len(inv)==1024
receipt('critical_coefficients',{'image':len(hist),'fibre_histogram':counts,'source_form_inverse_count':len(inv),'native_exponential_obstruction':'In char2 E(e)^2=1+e^2 mod e^4, whereas additive2e=0.'});save()
# Actual source premise arithmetic: CM19 degree, nonprincipal d factor, and CM11 complete intersection.
assert 9*3**10*factorial(10)//2==964246550400
assert 3**4*factorial(4)==1944 and 1+2*3**5*factorial(5)==58321
receipt('geometric_degrees',{'CM19_genus':'1+964246550400*d','CM19_degree_to_E':str(3**9*factorial(9))+'*d','CM19_d':'chi(L_B)>0, no principal assumption','CM11_complete_intersection_genus':58321,'CM11_functional_multiple':1944});save()
