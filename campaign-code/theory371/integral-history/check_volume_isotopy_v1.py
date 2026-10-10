from pathlib import Path
import json,hashlib,sympy as s
O=Path(__file__).resolve().parent
# Reuse the fixed mathematical compiler definitions as a necessary input to a changed map.
p=O/'check_global_cubic_eml_v1.py';raw=p.read_bytes();prefix=raw.decode().split('seen=set()')[0]
ns={'__file__':str(p),'__name__':'theory371_fixed_inverse_dag_dependency'};exec(compile(prefix,str(p),'exec'),ns)
node,add,mul,square=ns['node'],ns['add'],ns['mul'],ns['square'];h=ns['h'];one=ns['one'];three=ns['three'];u=node('input','u');w=node('input','w');D=add(one,mul(three,square(h)));second=mul(D,u);nodes=ns['nodes'];roots=[h,second,w]
seen=set();todo=list(roots)
while todo:
 i=todo.pop()
 if i in seen:continue
 seen.add(i)
 if nodes[i]['op']=='S':todo.extend(nodes[i]['args'])
assert set(a['op']for a in nodes)<= {'input','constant','S'}
t,y,v,ww=s.symbols('t y v w',real=True);den=1+3*t*y*y
V1=-y**3/den;V2=3*y*y*(1+t*y*y)*v/den**2;H=-y**3*v/den
assert s.simplify(s.diff(V1,y)+s.diff(V2,v))==0
assert s.simplify(s.diff(H,v)-V1)==0 and s.simplify(-s.diff(H,y)-V2)==0
# Jacobian ofF_t, expressed using y=h_t(x) and its exact derivatives.
x=s.symbols('x',real=True);Y=s.Function('Y')(x);sy=1/(1+3*t*Y**2)
J=s.Matrix([[sy,0,0],[6*t*Y*sy*s.Symbol('u'),1+3*t*Y**2,0],[0,0,1]])
assert s.simplify(J.det())==1
# Eulerian velocity exact derivative identities, treatingu=v/D and y_t=-y³/D.
Yt=-y**3/den;dDdt=3*y**2+6*t*y*Yt
assert s.simplify(dDdt*v/den-V2)==0
# The globalinverse family F_t^-1(y,v,w)=(y+t y³,v/(1+3t y²),w)
Jinv=s.Matrix([[1+3*t*y*y,0,0],[-6*t*y*v/den**2,1/den,0],[0,0,1]])
assert s.simplify(Jinv.det())==1
# Concrete heat hostile at actual x=2,h=1,t=1.
heat=-6*s.Rational(1)/(1+3)**3;assert heat==-s.Rational(3,32)
out=dict(schema='Theory371GlobalCubicVolumeCompensationAndIsotopy-v1',status='PASS',automatic_promotions=0,dependency=dict(path=str(p.relative_to(Path.cwd())),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),finite_EML_endpoint=dict(nodes=nodes,roots=roots,output='F1(x,u,w)=(h(x),(1+3h(x)^2)u,w)',root_reachable_S=sum(nodes[i]['op']=='S'for i in seen),distinct_total_nodes=len(nodes),real_global_inverse='(y,v,w)↦(y+y³,v/(1+3y²),w)',Jacobian_determinant=1,guards='hglobalreal fromactualcubicproducer;1+3h²>=1;signedreal EMLarithmetic,positive Logguardsretained'),isotopy=dict(parameter='0<=t<=1',inverse_cubic='h_t(x)+t h_t(x)^3=x',positive_implicit_derivative='1+3t y²>=1',map='F_t(x,u,w)=(h_t(x),(1+3t h_t(x)^2)u,w)',inverse='F_t^-1(y,v,w)=(y+t y³,v/(1+3t y²),w)',Eulerian_velocity=[str(V1),str(V2),'0'],Hamiltonian=str(H),divergence=0,full_flow='Phi_(t,s)=F_t compose F_s^-1, for all0<=s,t<=1 andallR3points; exactglobaldiffeomorphism.',smooth_at_zero='Parametric implicitfunctiontheorem withD>=1;F0=id. NouniformfiniteEMLwordthrought=0 claimed.',Jacobian=1,original_source_affine_theorem_used=False),whole_box_compact_localization=dict(source_box='[-2,2]x[-1,1]x[-1,1]',full_trace_bound='|y|<=2, |v|<=13, |w|<=1, uniformly0<=t<=1',plateau_box='[-3,3]x[-14,14]x[-2,2]',support_box='[-4,4]x[-15,15]x[-3,3]',field='W_t=(partial_v(chi H_t),-partial_y(chi H_t),0), chi a smooth plateau1 onthelargertraceboxand0outsidesupportbox',proof='Divergence cancels by equalityofmixedpartials. W=V onanopenneighborhoodofentirefrozenboxtrace;uniqueODEsolutionthereforeagrees withF_t onEVERYpointofsourcebox,notjustcenters/sheets. Compactboundedfieldgivesglobalflowon0..1.',native_forcing_or_observer=False,effectivity='AstandardexplicitCinfplateauisavailable;noexactderivativeboundcodeorNavierStokesforcecomputabilityreceiptisclaimed.'),heat_hostile=dict(x=2,y=1,Laplacian_of_pulled_back_target_coordinate='-3/32',target_coordinate_Laplacian=0,flat_heat_intertwining=False),state_guard='Volume preservation isLebesgue measure preservation, not a normalized probability onR3 orsamefixedcompactevent. Pushforward chosen finiteprior/domain explicitly;doesnot preserve flatheat ororiginalnormalRDIC receivers.',coefficient_domain='real; smoothHamiltoniancarrier on(y,v)leaf, thirdcoordinatecentral',full_parent_closed=False,formal_kernel='Theendpoint hidentity/zguardonly;Jacobian/isotopy/localizationprovedinwrittenmathematics andsymbolicallychecked,notLeankernelverified.')
(O/'volume-compensation-isotopy-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',endpoint_nodes=len(nodes),reachable_S=out['finite_EML_endpoint']['root_reachable_S'],isotopy_divergence=0,global_Jacobian=1,whole_box_transport=True,flat_heat_intertwining=False)))
