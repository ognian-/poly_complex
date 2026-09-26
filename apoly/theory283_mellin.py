"""Finite residue algebra and bounded quadrature diagnostics for two pinches."""
import sympy as sp
import mpmath as mp
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    t,lam,L,g,z2=sp.symbols('t lam L g z2',nonzero=True)
    # Enough of Gamma to determine every negative Laurent coefficient.
    def G(x):return 1/x-g+(g*g+z2)*x/2
    def F(x):return G(x)**2*(1-x*L+x*x*L*L/2)
    anti=sp.series(G(-2*t)*F(t)+G(2*t)*F(-t),t,0,0).removeO().expand()
    assert sp.simplify(anti-L/t**2)==0
    generic=sp.expand((1/((lam-1)*t))*(1/t**2-1/(lam*t)**2))
    assert sp.simplify(generic-(1+lam)/(lam**2*t**3))==0
    x=sp.symbols('x');f=sp.Function('f')
    # Constant coefficient of the two right-residue expressions under b=a+e.
    e=sp.symbols('e');confl=(1/e-g)*f(x)+(-1/e-g)*(f(x)+e*sp.diff(f(x),x))
    assert sp.expand(confl).coeff(e,0)==-sp.diff(f(x),x)-2*g*f(x)
    mp.mp.dps=32
    rows=[]
    for a,b,ll in [(mp.mpf('0.12'),mp.mpf('0.19'),mp.mpf('0.3')),
                   (mp.mpf('0.11'),mp.mpf('0.17'),mp.mpc('0.2','0.1'))]:
        def integ(c):
            fun=lambda y:mp.gamma(c+1j*y)**2*mp.gamma(a-c-1j*y)*mp.gamma(b-c-1j*y)*mp.exp(-(c+1j*y)*ll)
            return mp.quad(fun,[-mp.inf,0,mp.inf])/(2*mp.pi)
        h=integ(min(a,b)/2);k=integ(mp.mpf('.5'))
        res=mp.gamma(b-a)*mp.gamma(a)**2*mp.exp(-a*ll)+mp.gamma(a-b)*mp.gamma(b)**2*mp.exp(-b*ll)
        err=abs(h-k-res);assert err<mp.mpf('1e-23')
        rows.append({'a':str(a),'b':str(b),'L':str(ll),'absolute_error':str(err)})
    # Barnes slice checked separately, not used to fit the other diagnostics.
    a=mp.mpf('.13');b=mp.mpf('.18');c=mp.mpf('.06')
    h=mp.quad(lambda y:mp.gamma(c+1j*y)**2*mp.gamma(a-c-1j*y)*mp.gamma(b-c-1j*y),[-mp.inf,0,mp.inf])/(2*mp.pi)
    barnes=mp.gamma(a)**2*mp.gamma(b)**2/mp.gamma(a+b);err=abs(h-barnes);assert err<mp.mpf('1e-23')
    install('theory283-mellin.json',json_data({'schema':'Theory283Mellin-v1',
      'proof':{'path':'theory283-mellin.md','sha256':file_sha(ROOT/'theory283-mellin.md')},
      'design':{'path':'theory283-mellin-design.json','sha256':file_sha(ROOT/'theory283-mellin-design.json')},
      'exact_symbolic_checks':3,'anti_diagonal_principal_part':'L/t^2',
      'diagonal_blowup_order':3,'generic_axis_pole_orders':[2,2],
      'quadrature_diagnostics':rows,'Barnes_slice_error':str(err),'numerics_are_proof':False,'automatic_promotions':0}))
    print({'exact_checks':3,'quadratures':3},flush=True)
if __name__=='__main__':build()
