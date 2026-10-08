"""Supportive contour controls: analytic logarithmic slopes, no producer calls."""
from hashlib import sha256
from pathlib import Path
import json
import mpmath as mp

mp.mp.dps=45
eta=mp.exp(mp.pi*1j/3);z=eta**2;c=mp.root(mp.mpf(1)/2,3)
out=[]
def geometry(segment,t,sx,sy):
    tau=t if segment<2 else 1-t;orientation=1 if segment<2 else -1
    e=mp.exp(2*mp.pi*1j*tau);a=mp.exp(2*mp.pi*1j*tau/3)
    h=mp.exp(mp.log(2-e)/3)
    slope_a=orientation*2*mp.pi*1j/3
    slope_h=-orientation*2*mp.pi*1j*e/(3*(2-e))
    if segment==0:x,y,lx,ly=eta*c*a,eta*c*h,slope_a,slope_h
    elif segment==1:x,y,lx,ly=z*eta*c*h,eta*c*a,slope_h,slope_a
    elif segment==2:x,y,lx,ly=eta*c*a,z*eta*c*h,slope_a,slope_h
    else:x,y,lx,ly=eta*c*h,eta*c*a,slope_h,slope_a
    return x*z**sx,y*z**sy,lx,ly
for sx in range(3):
    for sy in range(3):
        for kind,power in [('Phi',1),('Psi',2)]+[(kind,h) for kind in ['x^h dlog y','y^h dlog x','(y/x)^h dlog x'] for h in (1,2)]:
            def integrand(t,segment):
                x,y,lx,ly=geometry(segment,t,sx,sy)
                if kind=='Phi':return x*lx/y**2
                if kind=='Psi':return x*x*lx/y
                if kind=='x^h dlog y':return x**power*ly
                if kind=='y^h dlog x':return y**power*lx
                return (y/x)**power*lx
            value=sum(mp.quad(lambda t:integrand(t,seg),[0,mp.mpf(1)/2,1]) for seg in range(4))
            if kind=='Phi':expected=eta*mp.beta(mp.mpf(1)/3,mp.mpf(1)/3)*z**(sx+sy)
            elif kind=='Psi':expected=eta**-1*mp.beta(mp.mpf(2)/3,mp.mpf(2)/3)*z**(2*(sx+sy))
            elif kind=='x^h dlog y':expected=2*mp.pi*1j*eta**power*z**(power*sx)*(z**power-1)/3
            elif kind=='y^h dlog x':expected=2*mp.pi*1j*eta**power*z**(power*sy)*(1-z**power)/3
            else:expected=2*mp.pi*1j*z**(power*(sy-sx))*(z**2-z)/3
            error=abs(value-expected)
            assert error<mp.mpf('1e-35'),(sx,sy,kind,power,error)
            out.append({'sheets':[sx,sy],'kind':kind,'power':power,'absolute_error':mp.nstr(error,6)})
packet={'schema':'Theory359PeriodIndependentContourControls-v1','automatic_promotions':0,
        'controls':out,'controls_count':len(out),'precision_decimal_digits':45,
        'error_bound_for_controls':'1e-35','authority':'supportive numerical checks only; exact meridian/Beta/residue arguments carry mathematical authority',
        'producer_calls':0}
path=Path(__file__).resolve().parent/'contour-controls.json'
path.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print(json.dumps({'path':str(path),'sha256':sha256(path.read_bytes()).hexdigest(),'controls':len(out)},sort_keys=True))
