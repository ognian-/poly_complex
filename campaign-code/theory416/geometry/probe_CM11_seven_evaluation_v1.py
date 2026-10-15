from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();K=GF(3**6,'a');a=K.gen();g=K.multiplicative_generator();L=GF(3**42,'b');embed=K.hom([K.modulus().change_ring(L).roots()[0][0]],L);T=PolynomialRing(L,'s');s=T.gen();ii=embed(g**182);cc=embed(g**13);alpha=embed(g**91)
M12=matrix(L,[[cc,cc,0],[-cc**27,cc**27,0],[0,0,1]]);M23=matrix(L,[[1,0,0],[0,cc,cc],[0,-cc**27,cc**27]]);M=M12*M23;LL=diagonal_matrix(L,[1,embed(g**26),1]);N=LL*M.apply_map(lambda z:z**27)
C=HyperellipticCurve(s**7-1);JJ=C.jacobian()(L);zero=JJ(0);E=EllipticCurve(K,[1,0]);eo=E(0);tors=[P for P in E.points()if 7*P==eo];frob=lambda P:eo if P==eo else E(P[0]**3,P[1]**3);P=next(P for P in tors if P!=eo and frob(P)==2*P);Q=next(P for P in tors if P!=eo and frob(P)==5*P);eta=g**104;scale=next(k for k in range(1,7)if P.weil_pairing(Q,7)**k==eta);Q=scale*Q
old=json.load(open('campaign-code/theory415/geometry/CM11-named-seven-output-v1.json'));assert [str(P[0]),str(P[1])]==old['P_plus'] and [str(Q[0]),str(Q[1])]==old['P_minus']
print('field setup',time.time()-start,flush=True)
def addp(A,p):
 v=A*vector(L,p)
 if not v[2]:return zero
 x=-(v[0]/v[2])**4;y=(v[1]/v[2])**14
 assert y*y==x**7-1
 return JJ([s-x,T(y)])
# q^-1(O): Y=0, X^14=i, multiplicity7 (actual quotient).
base_roots=(s**14-ii).roots(multiplicities=False);assert len(base_roots)==14
baseline={}
for name,U in [('M',M),('N',N)]:
 Ui=U.inverse();v=zero
 for r in base_roots:v+=7*addp(Ui,[r,0,1])
 baseline[name]=v
print('baselines',time.time()-start,flush=True)
def pullback(P,name,U):
 ex=embed(P[0])/alpha**2;ey=embed(P[1])/alpha**3
 assert ey*ey==ex**3-ex
 vv=2*ex/ey;ww=ex*vv*vv/2-1;assert ww*ww==vv**4+1
 xs=(s**14-ii*ww).roots(multiplicities=False);ys=(s**7-vv).roots(multiplicities=False);assert len(xs)==14 and len(ys)==7
 val=-baseline[name];Ui=U.inverse()
 for r in xs:
  for t in ys:
   assert r**28+t**28+1==0;val+=addp(Ui,[r,t,1])
 assert 7*val==zero
 print('evaluated',name,'P'if P==globals()['P']else'Q',time.time()-start,flush=True)
 return val
maps={}
for lab,pt in [('plus',P),('minus',Q)]:maps[lab]=4*(pullback(pt,'M',M)+pullback(pt,'N',N));assert 7*maps[lab]==zero
# Frobenius-conjugate actual F3 map components: psi_i^dagger(P)=F_C^i psi_0^dagger(F_E^-i P).
def fr(j,n):
 if j==zero:return zero
 return JJ([T([v**(3**n)for v in j[0]]),T([v**(3**n)for v in j[1]])])
cols=[]
for i in range(3):
 cols.extend([int(GF(7)(2)**(-i))*fr(maps['plus'],i),int(GF(7)(5)**(-i))*fr(maps['minus'],i)])
def evaluate(v):return sum((int(k)*p for k,p in zip(v,cols)),zero)
line_results=[]
for candidate in old['all_four_candidates']:
 vals=[evaluate(v)for v in candidate['coordinate_generators']]
 line_results.append({'Frobenius_eigenvalues':candidate['Frobenius_eigenvalues'],'generators_zero':[v==zero for v in vals],'actual_kernel':all(v==zero for v in vals)})
chosen=[r for r in line_results if r['actual_kernel']];assert len(chosen)==1
# Different target point on each actual eigenline provides a genuine additivity changed case.
assert evaluate([0]*6)==zero
for v in old['all_four_candidates'][0]['coordinate_generators']:
 assert evaluate([(3*k)%7 for k in v])==3*evaluate(v)
# Every image descends F729: fixed by 3^6, and prime7 torsion.
assert all(fr(j,6)==j and 7*j==zero for j in cols)
def ser(j):return [str(j[0]),str(j[1])]if j!=zero else ['1','0']
out={'schema':'Theory416CM11ActualSevenKernel-v1','status':'PASS','automatic_promotions':0,'receiver':'actual f:J(C7:y²=x⁷−1)->Res_F27/F3(Eprime:y²=x³+x)','target_points_source':'campaign-code/theory415/geometry/CM11-named-seven-output-v1.json','evaluation_field':{'order':'3^42','modulus':str(L.modulus()),'original_F729_embedding_generator':str(embed(a))},'actual_quotient_maps':{'p':'x=−(X/Z)^4,y=(Y/Z)^14','q':'v=(Y/Z)^7,w=(X/Z)^14/i; E=(2(w+1)/v²,4(w+1)/v³)','halfmap':'psi0^dagger(P)=4*(p_*M^-1_*q^*j^-1(P)+p_*N^-1_*q^*j^-1(P)) on7torsion; 4=2^-1 mod7','N':'diag(1,g26,1)*M27','q_origin_pullback':'7 sum_{r^14=i}[r:0:1]'},'all_candidate_evaluations':line_results,'selected_eigenvalues':chosen[0]['Frobenius_eigenvalues'],'component_images_Mumford':[ser(j)for j in cols],'images_F729_fixed':True,'images_killed_by7':True,'changed_valid_control':'Triple each tested generator and compare actual divisor sum','hostile':'The three other stable Lagrangian candidates have at least one nonzero actual correspondence image.','remaining':['Original embedded3primary Dieudonne maps, coefficient pairing, delta7 and physical/state detector.','Independent divisor reconstruction and actual field/target orientation review before promotion.'],'seconds':time.time()-start}
(D/'CM11-seven-evaluation-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual selected kernel',chosen,time.time()-start,flush=True)
