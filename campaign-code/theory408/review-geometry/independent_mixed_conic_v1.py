from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent; B=D.parent/'root/marking'; rd=lambda p:json.loads(Path(p).read_text()); start=time.time()
a=rd(B/'mixed-conic-actual-output-v1.json'); inv=rd(B/'mixed-conic-inverse-output-v1.json'); cat=rd('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json')['curves']
Q=PolynomialRing(QQ,'x'); K=NumberField(Q(a['field_polynomial']),'k');k=K.gen(); ev={'k':k}; z12=sage_eval(inv['base_generator_in_absolute'],locals=ev);gg=sage_eval(inv['g_in_absolute'],locals=ev)
assert K.degree()==64 and z12**4-z12**2+1==0
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex');t,u,z,y=R.gens();env={'k':k,'t':t,'u':u,'z':z,'y':y}; q=sage_eval(a['quad'],locals=env); BB=sage_eval(a['sheet_polynomial'],locals=env); P=t*z*(t*t-z*z)*(t*t-4*z*z); F=y**6+u**6-P
I=R.ideal(q); assert I.reduce(P-u**6-BB**2)==0
hess=matrix(K,3,3,lambda i,j:q.derivative([t,u,z][i],[t,u,z][j])/2);assert hess.det()!=0
# Rebuild the target period from original marked actual cycles instead of reading the candidate Pd.
ii=z12**3; zz3=z12**4; cc=-sage_eval(cat[0]['field']['c_equation'],locals={'g':gg,'c':K(0)})
env={'g':gg,'c':cc,'ii':ii,'zz3':zz3,'rt2':z12+1/z12,'t':t,'u':u,'z':z,'V':y**3}
def jacperiod(quad,sheet):
 H,rem=(F-(y**3-sheet)*(y**3+sheet)).quo_rem(quad); assert rem==0
 factors=[quad,H,y**3-sheet,y**3+sheet]
 return matrix(R,[[f.derivative(v)for v in R.gens()]for f in factors]).det()
target=R(0)
for idx in [1,4]:
 quad=sage_eval(cat[idx]['ideal_generators'][0],locals=env); sheet=y**3-sage_eval(cat[idx]['ideal_generators'][1],locals=env)
 target+=jacperiod(quad,sheet)/2
for j in [0,2]:
 c=-zz3**j; target+=jacperiod(c*u*u-t*z,ii/c*u*(t*t-2*z*z))/2
for root in [-2,1]:target-=jacperiod(t-root*z,ii*u**3)
actual=jacperiod(q,BB)
J=R.ideal([F.derivative(v)for v in R.gens()]); assert J.reduce(target-actual)==0
# Hostile opposite sheet has a nonzero primitive residue class.
assert J.reduce(target-jacperiod(q,-BB))!=0
# Reconstruct the original22 target using independently pinned known cycle columns.
g=rd(B/'integral-gluing-output-v1.json'); old=rd('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json'); M=lambda x:matrix(QQ,x);h=vector(QQ,[0]*20+[1,1]); K16=M(old['K16_basis_original20']);tau=M(g['tauplus_conic_original22']);ls=M(g['branch_lines_original22'])
anti=lambda j:vector(QQ,list(vector(QQ,cat[j]['original16'])*K16)+[0,0])+h
v=(anti(1)+anti(4)+tau[0]+tau[2])/2-ls[0]-ls[3]
assert v==vector(QQ,a['original22']);G=M(old['original22_Gram']);U=M(g['integral_basis_original22']);assert v*G*v==-2 and v*G*h==2 and all(z in ZZ for z in v*U.inverse())
N=M(g['primitive_NS_original22']);L=span(ZZ,list(M(g['known_geometric_lattice_original22']).rows())); assert v not in L
# Root is not the sum of any known pair of degree-one effective classes.
lines=list(ls.rows())+[vector(QQ,[0]*20+[1,0])]; lines +=[h-x for x in lines[:]]
assert not any(v==x+y for x in lines for y in lines)
out={'schema':'Theory408IndependentMixedConicReview-v1','status':'PASS','field_degree':64,'containment_via_groebner_remainder':True,'conic_smooth_hessian':True,'source_target_rebuilt_from_six_known_cycles':True,'full_ordinary_sextic_Jacobian_class_equality':True,'opposite_sheet_rejected_by_Jacobian_class':True,'original22_target_reconstructed':True,'integral_degree2_root_outside_initial_index16':True,'line_pair_reducibility_excluded':True,'authority':'Independent exact algebra and marked-class reconstruction, with ordinary-sextic source theorem plus K3 Hodge/ample/RR arguments; not formal Lean.','automatic_promotions':0,'seconds':time.time()-start}
(D/'independent-mixed-conic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n'); print('PASS independent full Jacobian comparison',time.time()-start,flush=True)
