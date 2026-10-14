import sympy as s,json
from pathlib import Path
D=Path(__file__).parent;x,y,t=s.symbols('x y t');r=1+x;a=s.Function('a')(x,t);b=s.Function('b')(x,t);V=s.Function('V')(x,t)
C=s.diff(a,x)+a/r;E=s.diff(b,x)+b/r;u=s.Matrix([a*y+b,V-C*y*y/2-E*y]);R=r*(u.diff(t)+u.jacobian([x,y])*u)-s.Matrix([s.diff(r*s.diff(v,x),x)+s.diff(r*s.diff(v,y),y)for v in u])-s.Matrix([0,x]);curl=s.Poly(s.expand(s.diff(R[1],x)-s.diff(R[0],y)),y);coeff={j:s.factor(curl.coeff_monomial(y**j))for j in range(4)}
A,m=s.symbols('A m');power=s.factor(coeff[3].subs(a,A*r**m).doit());power=s.factor(s.powsimp(power,force=True));print('c3',coeff[3]);print('power',power)
out={'schema':'Theory408FullXDependentForceCompatibility-v1','velocity':list(map(str,u)),'curl_coefficients':{str(k):str(v)for k,v in coeff.items()},'power_law_cubic':str(power),'old405family_is_input':True,'automatic_promotions':0}
(D/'force-compatibility-v1.json').write_text(json.dumps(out,indent=2)+'\n')
