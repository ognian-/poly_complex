import sympy as s,json
from pathlib import Path
from fractions import Fraction
D=Path(__file__).parent;x,y,k,c=s.symbols('x y k c');r=1+x
u=s.Matrix([k/r,-r*r/(2*(2-k))+c]);p=-(k*k+k)/r-y
R=r*(u.jacobian([x,y])*u)-s.Matrix([s.diff(r*s.diff(v,x),x)+s.diff(r*s.diff(v,y),y)for v in u])-s.Matrix([0,x])+s.Matrix([s.diff(p,x),s.diff(p,y)])
assert all(s.factor(v)==0 for v in R);assert s.diff(r*u[0],x)+s.diff(r*u[1],y)==0
old=json.load(open('campaign-code/theory407/integral-history/physical-force-v1.json'))['actual12endpoints'];rows=[]
for z in old:
 x0=s.Rational(z['actual_start_x']);x1=s.Rational(z['actual_end_x']);K=s.factor(((1+x1)**2-(1+x0)**2)/2);r0=1+x0
 # Keep actual y-displacement as a supplied mark; source artifact below does not contain it.
 dy=s.symbols('delta_y');C=dy+(r0*r0+K)/(2*(2-K));rows.append(dict(z,constant_horizontal_flux=str(K),vertical_constant_for_actual_delta_y=str(C),horizontal_time_one_identity=bool(s.simplify(r0*r0+2*K-(1+x1)**2)==0)))
out={'schema':'Theory408OriginalForceXDependentSolution-v1','receiver':'Original stationary weighted NavierStokes rho=1+x force(0,x) onx>-1, actualtwelve x-changing endpoints','velocity':list(map(str,u)),'pressure':str(p),'symbolic_residual':list(map(str,map(s.factor,R))),'exact_solution':'Forconstantk not2, u=(k/(1+x),c-(1+x)^2/(2(2-k))), p=-(k²+k)/(1+x)-y solvesrho(u dot grad)u-div(rho grad u)+grad p=(0,x), div(rho u)=0.','trajectory':'(1+x(t))²=(1+x0)²+2kt; y(t)=y0+c t-[(1+x0)²t+k t²]/[2(2-k)].','endpoint_constructor':'ForT1,k=((1+x1)²-(1+x0)²)/2 andc=(y1-y0)+[(1+x0)²+k]/[2(2-k)] produceexactendpointwhentheradicandstayspositiveandk!=2. Atk2 choose logarithmicODEsolutioninstead; notimplementedhere.','actual12horizontal_bindings':rows,'vertical_guard':'All12 originalxcoordinatesareverified; actualydisplacement remainsas an explicit symbolic input. Thisis a universal endpointpair formula, not a claim that one commonfieldrealizesall12 distinctbranches.','changed_ansatz':'The permittedxdependence b(x)=k/(1+x) escapespreviousa(t),b(t)obstruction. Weightedhorizontalfluxisconstant; exactsourceforceisretained.','state':'Stationaryflowpreservesrho dxdy onitsflowdomain byweighteddivergencezero. No globalboundaryconditionorcompleteflow claim.','remaining':'Onecommoninitializedfield onall12positivecylinders, branchjetsandgluing, prescribedboundarydata, domainandphysicalclockcomparison withliteralsevenrulemap. EndpointrealizationdoesnotgiveTuringcomputation.','automatic_promotions':0}
(D/'physical-force-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualforce exact rational solution family; all12 horizontal endpoints')
