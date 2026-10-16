from pathlib import Path
import sympy as s,json,ast,hashlib
D=Path(__file__).parent
old=Path('campaign-code/theory424/analytic/physical_gaussian_jet_v1.py');tree=ast.parse(old.read_text());func=next(n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='curl')
r,y=s.symbols('r y',positive=True);ns={'S':s,'r':r,'y':y};exec(compile(ast.Module(body=[func],type_ignores=[]),str(old),'exec'),ns)
B=s.Function('B')(r);C=s.Function('C')(r);E=s.exp(r*r/2);co=[s.factor(ns['curl'](E*y**3+B*y+C).coeff(y,k))for k in range(6)]
b0,b1,b2,e=s.symbols('b0 b1 b2 e');b3=s.solve(co[3],s.diff(B,r,3))[0];b4=s.diff(b3,r).subs(s.diff(B,r,3),b3)
F=s.factor(b3.subs({B:b0,s.diff(B,r):b1,s.diff(B,r,2):b2,E:e}))
P=s.factor(co[1].subs(s.diff(B,r,4),b4).subs(s.diff(B,r,3),b3).subs({B:b0,s.diff(B,r):b1,s.diff(B,r,2):b2,E:e}))
def deriv(p):return s.factor(s.diff(p,r)+b1*s.diff(p,b0)+b2*s.diff(p,b1)+F*s.diff(p,b2)+r*e*s.diff(p,e))
Ps=[P]
for _ in range(5):Ps.append(deriv(Ps[-1]))
polys=[s.factor(p.subs(r,1))for p in Ps]
oldb2=(-240*e-98)/31
res=[s.factor(p.subs({b0:0,b1:0,b2:oldb2}))for p in polys]
out=dict(schema='Theory425GaussianIntervalCompatibility-v1',receiver='Originalrho=r force(0,r-1); stationarypsi=exp(r²/2)y³+B(r)y+C(r), r>0',q3_B_ODE=str(F),q1_after_ODE=str(P),compatibility_derivatives_at_r1=list(map(str,polys)),inherited_fourjet_compatibility_residuals=list(map(str,res)),old_function_AST_pin=dict(path=str(old),sha256=hashlib.sha256(old.read_bytes()).hexdigest(),selected_function='curl'),automatic_promotions=0,root_adjudicated=False)
(D/'physical-compatibility-initial-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('q1',P);print('old derivative',res[1]);print('polynomial degrees',[s.Poly(p,b0,b1,b2).total_degree()for p in polys])
for n in [3,4,5,6]:
 print('groebner',n,flush=True);G=s.groebner([p.as_numer_denom()[0]for p in polys[:n]],b0,b1,b2,domain=s.QQ.frac_field(e));print('basis',len(G.polys),[str(p.as_expr())[:500]for p in G.polys],flush=True)
 out.setdefault('groebner_checks',[]).append(dict(derivative_count=n,basis=list(map(str,G.exprs)),unit_ideal=list(G.exprs)==[1]))
 (D/'physical-compatibility-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 if list(G.exprs)==[1]:break
