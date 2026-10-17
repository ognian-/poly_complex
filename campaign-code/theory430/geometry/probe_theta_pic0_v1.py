from sage.all import *
from pathlib import Path
import ast,json,time
D=Path(__file__).parent;start=time.time();src=Path('campaign-code/theory428/geometry/probe_theta_rigidification_v1.py');nodes=[]
for node in ast.parse(src.read_text()).body:
 if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='QA'for t in node.targets):break
 if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='D'for t in node.targets):continue
 nodes.append(node)
ns={'__file__':str(src)};exec(compile(ast.Module(body=nodes,type_ignores=[]),str(src),'exec'),ns)
NF,cv,pk,fx=map(ns.get,['NF','cv','pk','xx']);R=pk.parent();x=R.gen();K=R.fraction_field();G=EllipticCurve(NF,[cv[0],cv[1]]);F=EllipticCurve(NF,[cv[2],cv[3]])
k9=pk.gcd(R(G.division_polynomial(9))).monic();eta=G.isogeny(k9);Gp=eta.codomain();ex=K(eta.x_rational_map());nu=eta.dual();print('actual eta/nu',time.time()-start,flush=True)
# Unique degree8 rational map descending the existing degree72 x-coordinate.
u0,v0=R(ex.numerator()),R(ex.denominator());nf,df=R(fx.numerator()),R(fx.denominator());polys=[-df*u0**i*v0**(8-i)for i in range(9)]+[nf*u0**i*v0**(8-i)for i in range(8)]
mat=matrix(NF,[[p[k]for p in polys]for k in range(max(p.degree()for p in polys)+1)]);ker=mat.right_kernel();assert ker.dimension()==1;sol=ker.basis()[0];pp=K(sum(sol[i]*x**i for i in range(9))/sum(sol[9+i]*x**i for i in range(8)));assert pp(ex)==fx
# Recover the differential scalar from the actual normalized rational maps; coordinate rescaling divides x,y by4,8 or9,27 and multiplies the differential by2 or3.
ratio=(pp**3+F.a4()*pp+F.a6())/((x**3+Gp.a4()*x+Gp.a6())*pp.derivative()**2);print('yfactor square',ratio,flush=True);assert ratio in NF;yp=pp.derivative();ysquare=NF(ratio);assert (x**3+Gp.a4()*x+Gp.a6())*yp**2*ysquare==pp**3+F.a4()*pp+F.a6()
assert pp.numerator().degree()==8 and pp.denominator().degree()==7
M=matrix(ZZ,[[-18,-36],[2,0]]);Meta=diagonal_matrix(ZZ,[1,9]);Mnu=diagonal_matrix(ZZ,[9,1]);Mpsi=matrix(ZZ,[[-18,-4],[2,0]]);assert Mpsi*Meta==M and Mnu*Meta==9
sf=Mpsi.smith_form()[0];assert list(sf.diagonal())==[2,4]
# Compute geometric kernel sums by their full exact finite lattice groups.
def group(M):
 n=abs(ZZ(M.det()));mi=M.inverse();vals={tuple(c-floor(c)for c in mi*vector(QQ,[a,b]))for a in range(n)for b in range(n)};assert len(vals)==n
 sums=[sum(v[j]for v in vals)for j in range(2)];total=tuple(c-floor(c)for c in sums);return vals,total
rows=[]
for name,mm in [('psi',Mpsi),('nu',Mnu),('eight_psi',8*Mpsi)]:
 vals,total=group(mm);assert total==(0,0);rows.append(dict(map=name,degree=len(vals),kernel_sum=list(map(str,total)),kernel_exponent=int(lcm(c.denominator()for v in vals for c in v))))
assert 512-63*9+8*8==9
# Product NS matrix and the exact changed tensor powers keep the same Pic0 proof.
J=matrix(ZZ,[[0,1],[-1,0]]);Z=zero_matrix(ZZ,2);KD=block_matrix([[M.T*J*M-63*J,M.T*J],[J*M,9*J]]);H2=block_matrix([[Mnu,Z],[-Mpsi,identity_matrix(ZZ,2)]]);pull=H2.T*KD*H2;assert pull==block_diagonal_matrix([9*J,9*J])
changed=[]
for tensor_power in [1,2,3]:changed.append(dict(tensor_power=tensor_power,degree_on_each_factor=9*tensor_power,Pic0_sum_zero=True,h0_before_final9=81*tensor_power**2,h0_after_final9=9*tensor_power**2))
# Hostile cyclic8 group has nonzero kernel sum; degree alone cannot normalize Pic0.
bad,bsum=group(diagonal_matrix(ZZ,[1,8]));assert bsum!=(0,0)
out=dict(schema='Theory430ActualThetaPic0Normalization-v1',status='PASS',coefficient_field=str(NF.polynomial()),eta_degree=9,eta_curve=list(map(str,Gp.a_invariants())),eta_x=str(ex),nu_x=str(nu.x_rational_map()),psi_degree=8,psi_x=str(pp),psi_y_multiplier='sqrt('+str(ysquare)+')*('+str(yp)+')',CM_embedding='Choose the square-root sign by the retained phi differential and normalized eta',exact_phi_factorization=True,actual_phi_period_matrix=[list(map(int,r))for r in M],eta_period_matrix=[list(map(int,r))for r in Meta],psi_period_matrix=[list(map(int,r))for r in Mpsi],kernel_sums=rows,intermediate_divisor='Gamma_(-8psi)-63 pr1*(nu*[0])+8 Gamma_(psi)',restriction_to_first_factor='([8]psi)*[0]-63nu*[0]+8psi*[0]',restriction_degree=9,first_factor_Pic0_zero=True,second_factor_restriction='9[0]',actual_line_bundle='h2*O(D) is isomorphic to O_Gprime(9[0]) exterior O_F(9[0]) by see-saw and both actual restrictions',NS_cross_term_zero=True,changed_tensor_powers=changed,hostile_cyclic8_kernel_sum=list(map(str,bsum)),remaining='Choose normalized two-variable rigidifying function for this product identification, execute residual cyclic9 action on81 functions, selectnine invariantsections and81products. N/lambda/field/originalmarking remain.',guards=['Characteristiczero, retained coefficient embedding and corrected periodmatrix. Pic0isomorphism is proved; a canonicalscalar trivialization is not supplied.','Sage eta target basis must be marked by the chosen enlarged lattice; matrices name this transported topological marking.','No rationalbasefield descent or stack/globalconductor comparison.'],automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'theta-pic0-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Pic0 actual degree9 product; time',time.time()-start,flush=True)
