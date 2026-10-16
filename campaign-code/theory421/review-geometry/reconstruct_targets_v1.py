from sage.all import *
from pathlib import Path
from itertools import product
import importlib.util,json,time
D=Path(__file__).parent;A=Path('campaign-code/theory421/geometry');start=time.time();out={}
R=PolynomialRing(QQ,'u');u=R.gen();counts=[]
for dd in [5,7,11]:
 ss=[];nn=[]
 for n in range(1,dd):
  K=GF(3**n,'a');q=K.cardinality()
  # Euler's criterion character sum, rather than the author's is_square count.
  charsum=sum(0 if x**dd==1 else 1 if (x**dd-1)**((q-1)//2)==1 else -1 for x in K)
  N=q+1+charsum;nn.append(int(N));ss.append(q+1-N)
 coeff=[QQ(1)]
 for n in range(1,dd):coeff.append(-sum(coeff[n-j]*ss[j-1] for j in range(1,n+1))/n)
 poly=sum(coeff[j]*u**(dd-1-j) for j in range(dd))
 expected={5:u**4+9,7:u**6+27,11:u**10+24*u**5+243}[dd];assert poly==expected
 counts.append({'d':dd,'point_counts':nn,'Weil':str(poly)})
out['actual_target_counts']=counts
print('counts PASS',time.time()-start,flush=True)
ss=[];ns=[]
for n in range(1,7):
 K=GF(3**n,'a');N=1+3*sum((x**4-x*x).trace()==0 for x in K);ns.append(int(N));ss.append(3**n+1-N)
coeff=[QQ(1)]
for n in range(1,7):coeff.append(-sum(coeff[n-j]*ss[j-1] for j in range(1,n+1))/n)
P=sum(coeff[j]*u**(6-j) for j in range(7));assert P==(u*u+3)*(u*u+3*u+3)**2
Q=u**4+9;assert P.gcd(Q)==1
out['AS3']={'point_counts':ns,'Weil':str(P),'gcd_with_A5':str(P.gcd(Q))}
# A new exact all-extension qualification: common eigenvalues are detected by
# angles in units pi/12. Every eigenvalue has common positive scale sqrt(3).
src=[6,18,10,10,14,14];tgt=[3,9,15,21];rows=[]
for n in range(1,73):
 from collections import Counter
 a=Counter((n*k)%24 for k in src);b=Counter((n*k)%24 for k in tgt)
 degree=sum(min(a[k],b[k]) for k in a)
 assert degree==(4 if n%24==0 else 2 if n%8==0 else 0)
 rows.append({'n':n,'common_degree':degree})
# Exact check of all source/target angles in Q(zeta24), with sqrt3=zeta24^2+inverse.
K=CyclotomicField(24);z=K.gen();sq=z**2+z**(-2)
assert sq*sq==3
assert all(P(sq*z**k)==0 for k in src)
assert all(Q(sq*z**k)==0 for k in tgt)
out['all_extensions']={'status':'PASS','source_angles_mod24':src,'target_angles_mod24':tgt,'all_n_rule':'gcd degree is 4 if 24 divides n, 2 if 8 divides n and 24 does not, and 0 otherwise','proof':'All eigenvalues are sqrt(3) times the displayed 24th roots; power equality depends only on n modulo24. The 24 residue classes are exhaustive. Multiplicities come from the displayed exact factorizations.','checked_n':72,'actual_map_supplied':False}
spec=importlib.util.spec_from_file_location('fv','campaign-code/theory420/geometry/hyperelliptic_cech_service_v1.py');fv=importlib.util.module_from_spec(spec);spec.loader.exec_module(fv)
m=9;Amod=Zmod(3**m);a=fv.compute(2,m);F=matrix(Amod,a['F']);V=matrix(Amod,a['V']);I=identity_matrix(Amod,4)
k=1
for j in range(1,m):
 candidates=[k+t*3**j for t in range(3) if ((k+t*3**j)**2+2)%(3**(j+1))==0];assert len(candidates)==1;k=candidates[0]
B=(F+V)/Amod(k);sig=(B-I)/2;J=block_matrix(Amod,[[zero_matrix(Amod,2),identity_matrix(Amod,2)],[-identity_matrix(Amod,2),zero_matrix(Amod,2)]])
assert F**4==-9*I and F*V==3*I and B*B==-3*I and sig*sig+sig+I==0 and sig*F==F*sig and sig*V==V*sig
assert J.inverse()*sig.transpose()*J==sig
assert sig.transpose()*J*sig!=J
out['A5_changed_precision']={'precision':m,'sqrt_minus2_branch':int(k),'norm_zero':True,'F_V_commuting':True,'selfadjoint':True,'not_polarized':True}
j=fv.compute(3,7);FF=matrix(ZZ,j['F']);JJ=json.load(open(A/'target-O-action-output-v1.json'))['J7']['square_root_candidates'];seen=set();witness=[]
for row in JJ:
 p=R(row['sqrt_minus3_polynomial'].replace('x','u'));assert (p*p+3)%(u**6+27)==0
 assert str(p) not in seen;seen.add(str(p));den=lcm(a.denominator() for a in p);num=den*p;M=sum((ZZ(num[i])*FF**i for i in range(6)),zero_matrix(ZZ,6));v=den.valuation(3)
 bad=[(ii,jj,int(M[ii,jj]%(3**v))) for ii in range(6) for jj in range(6) if M[ii,jj]%(3**v)]
 assert bad;witness.append({'polynomial':str(p),'denominator_v3':int(v),'bad_entry':bad[0]})
assert len(seen)==8
out['J7']={'status':'PASS','changed_precision':7,'eight_distinct_roots_checked':8,'all_nonintegral':True,'witnesses':witness,'completeness':'Squarefree degree6 characteristic polynomial equals minimal polynomial. Its three irreducible quadratic factors each contain exactly two square roots of -3; centralizer has precisely eight candidates.'}
f=u**10+24*u**5+243
assert f.gcd(f.derivative())==1
out['C11']={'status':'PASS','Newton_vertices':[[0,5],[5,1],[10,0]],'root_valuations':['4/5 multiplicity5','1/5 multiplicity5'],'irreducibility_argument':'Each slope factor has degree5. Any root has ramification degree divisible by5, so its minimal polynomial already has degree at least5. Each factor is irreducible. No quadratic field embeds unitally into a degree5 field.','scope':'F3-Frobenius centralizer only; residue extension changes the centralizer'}
out['seconds']=time.time()-start;out['automatic_promotions']=0
(D/'target-reconstruction-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('targets PASS',time.time()-start,flush=True)
