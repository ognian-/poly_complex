"""Bounded independent quadrature corroboration, never a promotion boundary."""
import json
from pathlib import Path
import mpmath as m
m.mp.dps = 40
eta = m.exp(m.pi*1j/3); zeta = eta**2; c = m.root(m.mpf(1)/2, 3)
def integrand(t, segment, form):
    tau = t if segment < 2 else 1-t
    sign = 1 if segment < 2 else -1
    e = m.exp(2*m.pi*1j*tau); a = m.exp(2*m.pi*1j*tau/3); h = m.root(2-e, 3)
    da = sign*2*m.pi*1j/3; dh = -sign*2*m.pi*1j*e/(3*(2-e))
    if segment == 0: x,y,dx = eta*c*a, eta*c*h, eta*c*a*da
    elif segment == 1: x,y,dx = zeta*eta*c*h, eta*c*a, zeta*eta*c*h*dh
    elif segment == 2: x,y,dx = eta*c*a, zeta*eta*c*h, eta*c*a*da
    else: x,y,dx = eta*c*h, eta*c*a, eta*c*h*dh
    if form == 1: return dx/y**2
    if form == 2: return x*dx/y
    return (y/x)**(form-2)*dx/x
receipt = {'schema':'Theory359BoundedContourQuadrature-v1', 'decimal_precision':40,
           'automatic_promotions':0, 'authority':'numerical branch/orientation corroboration only', 'rows':[]}
for form in (1,2,3,4):
    value = sum(m.quad(lambda t:integrand(t,s,form), [0,.25,.5,.75,1]) for s in range(4))
    target = eta*m.beta(m.mpf(1)/3,m.mpf(1)/3) if form == 1 else eta**-1*m.beta(m.mpf(2)/3,m.mpf(2)/3) if form == 2 else m.beta(m.mpf(1)/3,m.mpf(2)/3)
    error = abs(value-target)
    assert error < m.mpf('1e-35')
    receipt['rows'].append({'form':form, 'value':m.nstr(value,35), 'target':m.nstr(target,35), 'absolute_error':m.nstr(error,8)})
Path(__file__).with_name('numeric-contour-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Four contour corroborations below1e-35; numerical authority only')
