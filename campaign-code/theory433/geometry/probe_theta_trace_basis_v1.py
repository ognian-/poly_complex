from sage.all import *
from pathlib import Path
import json,time,hashlib
D=Path(__file__).parent;start=time.time();old=json.load(open('campaign-code/theory432/geometry/theta-algebraic-h2-output-v1.json'));QQy=PolynomialRing(QQ,'y');poly=QQy(old['coefficient_field']);basis=[(i,0)for i in range(5)]+[(i,1)for i in range(4)]
rows=[];attempts=[]
NF=NumberField(poly,'a');an=NF.gen();NR=PolynomialRing(NF,'x');xn=NR.gen();NK=NR.fraction_field();locn={'a':an,'x':xn,'y':NF(1)};parse=lambda s:sage_eval(s,locals=locn)
gn=list(map(parse,old['Gprime_coefficients'][3:]));fn=list(map(parse,old['F_coefficients'][3:]));pxn=NK(parse(old['psi_x']));nxn=NK(parse(old['nu_x']));pyn=NK(parse(old['psi_y']));nyn=NK(parse(old['nu_y']));qpn=list(map(parse,old['kernel_psi_polynomial']));qnn=list(map(parse,old['kernel_nu_polynomial']))
for prime in prime_range(1009,10000):
 kk=GF(prime);roots=poly.change_ring(kk).roots(multiplicities=False)
 if not roots:continue
 try:
  aa=roots[0];assert poly.derivative().change_ring(kk)(aa)!=0;PP=PolynomialRing(kk,'x');x=PP.gen();FF=PP.fraction_field()
  def red(c):return sum((kk(QQ(q).numerator())/kk(QQ(q).denominator())*aa**j for j,q in enumerate(NF(c).list())),kk(0))
  def redrat(q):return FF(PP([red(c)for c in q.numerator().list()]))/PP([red(c)for c in q.denominator().list()])
  ga4,ga6=map(red,gn);fa4,fa6=map(red,fn);px=redrat(pxn);nx=redrat(nxn);pyfac=redrat(pyn);nyfac=redrat(nyn);cp=kk(px.derivative()/pyfac);assert cp**2==-144
  Gp=EllipticCurve(kk,[ga4,ga6]);FC=EllipticCurve(kk,[fa4,fa6]);gc=x**3+ga4*x+ga6
  assert gc*pyfac**2==px**3+fa4*px+fa6
  r=gc*nyfac**2-nx**3;xs=[kk(z)for z in range(2,20)if nx.denominator()(z)]
  g4=(r(xs[0])-r(xs[1]))/(nx(xs[0])-nx(xs[1]));g6=r(xs[0])-g4*nx(xs[0]);assert r==g4*nx+g6
  GC=EllipticCurve(kk,[g4,g6]);qp=PP([red(c)for c in qpn]);qn=PP([red(c)for c in qnn]);psi8=FC.division_polynomial(8,two_torsion_multiplicity=0)
 except (ZeroDivisionError,ValueError,ArithmeticError,TypeError):continue
 print('chosen prime',prime,'root',aa,flush=True);break
else:raise RuntimeError('No good place in bound')
def evalrat(r,z):return r.numerator()(z)/r.denominator()(z)
def pointadd(P,Q):
 xx,yy=P;zz,ww=Q;lam=(ww-yy)/(zz-xx);nx=lam*lam-xx-zz;return nx,lam*(xx-nx)-yy
def double(P):
 xx,yy=P;lam=(3*xx*xx+fa4)/(2*yy);nx=lam*lam-2*xx;return nx,lam*(xx-nx)-yy
def line(P,Q):
 xx,yy=P;zz,ww=Q;return ww-yy-(3*xx*xx+fa4)/(2*yy)*(zz-xx)
def evaluation(T,Q,wrong=False):
 X,Y=T[0],T[1];Z,W=Q[0],Q[1];f=(nx.numerator()-X*nx.denominator()).monic();assert f.degree()==9 and f.is_squarefree();B=PP.quotient(f,'t');t=B.gen();uy=9*Y/evalrat(nx.derivative(),t);assert uy**2==t**3+ga4*t+ga6
 P=(evalrat(px,t),uy*evalrat(pyfac,t));assert P[1]**2==P[0]**3+fa4*P[0]+fa6
 V=pointadd(P,(B(Z),B(W)));P2=double(P);P4=double(P2)
 b8=line(P,V)**4*line(P2,V)**2*line(P4,V)/((V[0]-P2[0])**4*(V[0]-P4[0])**2)
 Hpsi=-cp*uy*qp(t);Hnu=9*qn(t);rig=psi8(P[0])*2*P[1]*b8
 if not wrong:rig*=Hpsi**72/Hnu**63
 rr=1/rig
 C=companion_matrix(f,format='right');tr=[kk(9)]+[(C**j).trace()for j in range(1,9)]
 def trace(b):return sum(c*tr[j]for j,c in enumerate(b.lift().list()))/9
 ub=[t**i*uy**j for i,j in basis];vb=[V[0]**i*V[1]**j for i,j in basis]
 ans=[trace(b*c*rr)for b in ub for c in vb]
 return list(map(int,ans)),dict(X=int(X),Y=int(Y),Z=int(Z),W=int(W),fiber_polynomial=list(map(int,f.list())),rigidifier_norm=int(rig.norm()))
gpoints=[P for P in GC.points()if not P.is_zero()];fpoints=[P for P in FC.points()if not P.is_zero()];accepted=[];wrongrows=[]
for idx in range(200):
 T=gpoints[(idx*7+2)%len(gpoints)];Q=fpoints[(idx*13+5)%len(fpoints)]
 try:a,e=evaluation(T,Q);w,_=evaluation(T,Q,True)
 except (ZeroDivisionError,ValueError,ArithmeticError,TypeError)as exc:attempts.append(dict(i=idx,rejected=str(exc)[:200]));continue
 rows.append(a);wrongrows.append(w);accepted.append(e);rk=matrix(kk,rows).rank();print('eval',idx,'rows',len(rows),'rank',rk,flush=True)
 if len(rows)>=18:break
M=matrix(kk,rows);assert M.rank()==9;ix=list(M.pivots());assert len(ix)==9;sub=M.matrix_from_columns(ix);ri=list(sub.transpose().pivots());minor=sub.matrix_from_rows(ri);det=minor.det();assert det
hostile_rank=matrix(kk,wrongrows).rank();assert hostile_rank>9
out=dict(schema='Theory433ActualThetaTraceBasis-v1',status='PASS-NINE-ACTUAL-TRACE-SECTIONS-SELECTED',prime=int(prime),field_place_derivative=int(poly.derivative().change_ring(kk)(aa)),curve_discriminants={n:int(C.discriminant())for n,C in [('Gprime',Gp),('G',GC),('F',FC)]},all_denominators_good_in_actual_evaluation_algebras=True,field_root=int(aa),field_polynomial=str(poly),curves={'Gprime':list(map(int,Gp.a_invariants())),'G':list(map(int,GC.a_invariants())),'F':list(map(int,FC.a_invariants()))},psi_differential=int(cp),basis_monomials=basis,trace_count=81,evaluations=accepted,evaluation_matrix=rows,selected_flat_indices=ix,selected_pairs=[[j//9,j%9]for j in ix],minor_rows=ri,minor_determinant=int(det),rank=int(M.rank()),hostile_omit_vertical_factors_rank=int(hostile_rank),rejected_specializations=attempts,formula='s_ij=(1/9)Tr_{K(GxF)[T]/(Nnu-XDnu)}(u_basis_i*v_basis_j/R_h2), uy=9Y/nu_xprime(T), v=(Z,W)+psi(u)',authority='Exact good-reduction nonzero minor proves characteristic-zero independence, conditional on inherited global section/divisor proof; together h0=9 these selected actual trace expressions form a basis. No expanded characteristic-zero polynomial numerators, analytic normalization or DGR identification.',remaining='Expand selected9 rational functions over retained coefficient field, product equations and analytic-to-algebraic scalar; N/lambda/globalstack and original maps.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'theta-trace-basis-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS selected',ix,'det',det,'seconds',time.time()-start,flush=True)
