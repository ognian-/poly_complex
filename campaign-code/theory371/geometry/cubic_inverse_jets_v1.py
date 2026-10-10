import json,pathlib,hashlib
import sympy as s
P=pathlib.Path(__file__).parent

def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
y,t,a1,a2,a3=s.symbols('y t a1 a2 a3');sig=1/(1+3*y*y);D=lambda f:s.factor(s.diff(f,y)*sig);d1=sig;d2=D(d1);d3=D(d2);assert s.simplify(d2+6*y*sig**3)==0 and s.simplify(d3-6*(15*y*y-1)*sig**5)==0
b1=d1*a1;b2=d1*a2+d2*a1*a1/2;b3=d1*a3+d2*a1*a2+d3*a1**3/6
Y=y+b1*t+b2*t*t+b3*t*t*t;X=y+y**3+a1*t+a2*t*t+a3*t*t*t
coef=[s.factor(s.expand(Y+Y**3-X).coeff(t,i))for i in range(4)];assert coef==[0]*4
out=dict(schema='Theory371GlobalInverseCubicThirdJet-v1',status='PASS',before_constructor=pin(P/'before-constructor-seal-v3.json'),changed_global_producer=pin('campaign-code/theory371/integral-history/global-cubic-inverse-EML-receipt-v1.json'),actual_carrier='uniqueglobalreal h(x) withh+h^3=x; derivative1+3h²>0, smoothnoncritical',first_derivative=str(d1),second_derivative=str(d2),third_derivative=str(d3),input_jet='x=x0+a1*t+a2*t²+a3*t³',output_jet=[str(b1),str(b2),str(b3)],exact_implicit_composition_coefficients=list(map(int,coef)),origin_output_jet=['a1','a2','a3-a1^3'],orientation='hprime>0',coefficient_guard='real/characteristiczero; factorialdivision2,6 cannotbe copied to chars2or3',native_object_per_dimension_coordinate_adapter=False,whole_EML_DAG_claimed=False,global_geometric_compiler_map=False,automatic_promotions=0)
(P/'inverse-cubic-third-jet-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS')
