"""Exact local residue algebra and diagnostic actual-contour quadrature."""
import sympy as s
import mpmath as mp
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    a,L,g,Z2,Z3,P,P1,G=s.symbols('a L g Z2 Z3 P P1 G')
    # Laurent jets of Gamma and its logarithmic derivatives at zero.
    gamma=1/a-g+(g*g/2+Z2/2)*a+(-g**3/6-g*Z2/2-Z3/3)*a*a
    psi=-1/a-g+Z2*a-Z3*a*a
    psi1=1/a**2+Z2-2*Z3*a
    polar=1/a**3-(L+3*g)/a**2+((L+3*g)**2+3*Z2)/(2*a)
    computed=s.expand(gamma*((L+psi+3*g)**2+psi1+3*Z2)/2)
    assert all(s.expand(computed-polar).coeff(a,-k)==0 for k in (1,2,3))
    t=s.Symbol('t')
    gs=1/t-g+(g*g/2+Z2/2)*t
    other=G*(1-(P+L)*t+((P+L)**2+P1)*t*t/2)
    residue=s.expand(gs**3*other).coeff(t,-1)
    target=G*((L+P+3*g)**2+P1+3*Z2)/2
    assert s.expand(residue-target)==0
    O=lambda f:s.diff(f,L,3)+s.exp(L)*(s.diff(f,L)+a*f)
    oo=s.expand(O(polar))
    assert all(s.simplify(oo.coeff(a,-k))==0 for k in (1,2,3))
    R=G*((L+P+3*g)**2+P1+3*Z2)/2
    force=s.exp(L)*G*(2*(L+P+3*g)+a*((L+P+3*g)**2+P1+3*Z2))/2
    assert s.simplify(O(R)-force)==0
    mp.mp.dps=35
    aa=mp.mpf('0.2');ll=mp.mpf('-0.4')
    def integral(c):
        def f(t):
            z=c+1j*t
            return mp.gamma(z)**3*mp.gamma(aa-z)*mp.exp(-z*ll)/(2*mp.pi)
        return mp.quad(f,[-mp.inf,-8,-2,0,2,8,mp.inf])
    right=integral(aa/2);left=integral(mp.mpf('-.5'))
    rr=mp.gamma(aa)/2*((ll+mp.digamma(aa)+3*mp.euler)**2+mp.polygamma(1,aa)+mp.pi**2/2)
    error=abs(right-left-rr)
    assert error<mp.mpf('1e-27')
    install('theory282-mellin.json',json_data({'schema':'Theory282MellinPinch-v1',
      'proof':{'path':'theory282-mellin.md','sha256':file_sha(ROOT/'theory282-mellin.md')},
      'exact_checks':['triple residue','complete principal part','polar ODE','fixed-contour inhomogeneity'],
      'pinch_order':3,'one_factor_control_order':1,'quadrature':{'a':str(aa),'L':str(ll),'dps':35,
      'contour_error':str(error),'authority':'numerical diagnostic only'},'automatic_promotions':0}))
    print({'exact_checks':4,'diagnostic_error':str(error)},flush=True)

if __name__=='__main__':build()
