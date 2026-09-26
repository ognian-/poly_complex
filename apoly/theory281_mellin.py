"""Two-parameter Newton identities plus explicitly numerical germ diagnostics."""
import sympy as s
import mpmath as mp
import unittest
from theory257_adjudication import ROOT,install,json_data,file_sha

class ExactTests(unittest.TestCase):
    def test_recurrence(self):
        a,r,e,d=s.symbols('a r e d')
        coeff=lambda n:(-1)**n*s.rf(a+r,n)/(s.rf(1+r,n)*s.rf(1+r+e,n)*s.rf(1+r+d,n))
        for n in range(1,7):
            self.assertEqual(s.factor((r+n)*(r+n+e)*(r+n+d)*coeff(n)+(r+n-1+a)*coeff(n-1)),0)
    def test_newton(self):
        e,d=s.symbols('e d');r=[0,-e,-d]
        V=s.Matrix([[1,x,x*(x+e)] for x in r]);W=s.Matrix([[1,x,x*x] for x in r]).T
        self.assertEqual(s.factor(W.det()/V.det()),1)
        # Any polynomial interpolant is reconstructed at its nodes, also near collisions.
        x=s.symbols('x');P=1+2*x+3*x*x+4*x**3
        b0=P.subs(x,0);b1=s.cancel((P.subs(x,-e)-b0)/(-e))
        b2=s.cancel(((P.subs(x,-d)-P.subs(x,-e))/(e-d)-b1)/(-d))
        self.assertEqual(s.factor(b0-d*b1+d*(d-e)*b2-P.subs(x,-d)),0)
        self.assertEqual(b2.subs({e:0,d:0}),3)
    def test_wall_forcing(self):
        a,e,d,L=s.symbols('a e d L');f=s.exp(-e*L)
        op=s.diff(f,L,3)+(e+d)*s.diff(f,L,2)+e*d*s.diff(f,L)+s.exp(L)*(s.diff(f,L)+a*f)
        self.assertEqual(s.simplify(op-(a-e)*s.exp((1-e)*L)),0)
    def test_spectral_mellin_pole(self):
        # Residue at z=1/(2a): Gamma numerator has residue -1/a.
        for a in range(1,5):
            z=s.Rational(1,2*a);C=4**(a+1)
            residue=-s.gamma(z)*C**(-z)/(2*s.pi*a)
            heat=s.gamma(z)/(2*s.pi*a*C**z)
            self.assertEqual(s.simplify(residue+heat),0)

def diagnostic():
    mp.mp.dps=35
    def integral(a,e,d,L,c):
        f=lambda t:mp.gamma(c+1j*t)*mp.gamma(c+1j*t-e)*mp.gamma(c+1j*t-d)*mp.gamma(a-c-1j*t)*mp.exp(-(c+1j*t)*L)/(2*mp.pi)
        return mp.quad(f,[-mp.inf,-2,-1,0,1,2,mp.inf])
    def series(a,e,d,L,r):
        return mp.exp(r*L)*sum((-1)**n*mp.rf(a+r,n)*mp.exp(n*L)/(mp.rf(1+r,n)*mp.rf(1+r+e,n)*mp.rf(1+r+d,n)) for n in range(70))
    a=mp.mpc('1.5','.02');e=mp.mpc('.08','.01');d=mp.mpc('-.04','.02');L=mp.mpc('-1.2','.15')
    alpha=[mp.mpf(0),e,d]
    coeff=[mp.gamma(a-x)*mp.fprod(mp.gamma(x-y) for j,y in enumerate(alpha) if j!=i) for i,x in enumerate(alpha)]
    value=integral(a,e,d,L,mp.mpf('.5'))
    matched=sum(c*series(a,e,d,L,-x) for c,x in zip(coeff,alpha))
    a=mp.mpf('1.5');e=mp.mpf('.1');d=mp.mpf('.03');L=mp.mpf('-1.2')
    wall=integral(a,e,d,L,mp.mpf('.5'))-integral(a,e,d,L,mp.mpf('.0625'))
    residue=mp.gamma(e)*mp.gamma(e-d)*mp.gamma(a-e)*mp.exp(-e*L)
    assert abs(value-matched)<mp.mpf('1e-25') and abs(wall-residue)<mp.mpf('1e-25')
    return {'digits':35,'terms':70,'complex_same_germ_absolute_error':str(abs(value-matched)),
      'contour_wall_absolute_error':str(abs(wall-residue)),
      'authority':'numerical diagnostics only; analytic proof separate'}

def build():
    r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ExactTests))
    if not r.wasSuccessful():raise SystemExit(1)
    pin=lambda p:{'path':p,'sha256':file_sha(ROOT/p)}
    install('theory281-mellin.json',json_data({'schema':'Theory281TwoParameterMellin-v1',
      'proof':pin('theory281-mellin.md'),'code':pin('apoly/theory281_mellin.py'),
      'exact_test_groups':r.testsRun,'diagnostic':diagnostic(),'automatic_promotions':0}))

if __name__=='__main__':build()
