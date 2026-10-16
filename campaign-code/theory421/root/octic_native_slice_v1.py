"""Investigate the actual native surface restricted to Fermat joining lines.

This constructs its two curve-to-elliptic maps; intersection multiplicities
and compact boundary corrections are separate obligations.
"""
from sage.all import CyclotomicField, PolynomialRing, FunctionField
from pathlib import Path
import json
D=Path(__file__).resolve().parent
K0=CyclotomicField(8); zeta=K0.gen(); I=zeta**2; omega=zeta+zeta**3
P=PolynomialRing(K0,'d'); d=P.gen(); K=K0.extension(d*d-(1+I),'d'); d=K.gen()
I=K(I); omega=K(omega); zeta=K(zeta)
A=K.absolute_field('q'); toA=A.structure()[1]
d=toA(d); I=toA(I); omega=toA(omega); zeta=toA(zeta); K=A
F=FunctionField(K,'x'); x=F.gen()
P=PolynomialRing(F,'y'); y=P.gen(); C=F.extension(y**8+x**8-1,'y'); y=C.gen(); x=C(x)
der=C.derivation()
X=x**4; Y=y**4; H=X+I*Y
fx=2*x*x*(2*x**4+d**4*y**4)/(d*d*y*y)
fy=4*x*(1+d*d*x*x*y*y)*(2*x**4+d**4*y**4)/(d**3*y**3)
assert fy*fy==fx**3+8*fx*fx+8*fx
actual_f=y**7*der(fx)/fy
assert actual_f==d-d**3*x*x*y*y
print('f differential = d v1 - d^3 v3',flush=True)
rows=[]
for h in range(4):
    k=1/(omega*zeta**(2*h))
    gx=2*I*x*x/(d*d*k*k*y*y*H)
    gy=4*I*x**3*(1+d*d*k*k/(x*x*y*y))/y/(d**3*k**3*H)
    assert gy*gy==gx**3+8*gx*gx+8*gx
    differential=y**7*der(gx)/gy
    A=K(differential.list()[0]); B=K(differential.list()[2]/(F.gen()**2))
    phases=[]
    for u in range(8):
        for v in range(8):
            if A==d*zeta**u and B==-d**3*zeta**v:phases.append([u,v])
    assert len(phases)==1
    print(h,'phases',phases,flush=True)
    rows.append(dict(h=h,k=str(k),differential=str(differential),phases=phases[0]))
out=dict(schema='Theory421OcticNativeSliceExploration-v1',automatic_promotions=0,
         status='EXACT-RATIONAL-MAPS-ON-ORIGINAL-FERMAT-CURVE',
         actual_f_differential=str(actual_f),forms='(y dx-x dy) times displayed coefficient; x^8+y^8=1',
         rows=rows,guard='a^2=omega chosen explicitly for this branch; a^2=-omega must be transported. No compact intersection or target marking asserted.')
(D/'octic-native-slice-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
