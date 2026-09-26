"""Exact confluence algebra and separately labelled numerical germ diagnostics."""
import unittest
import sympy as S
import mpmath as mp
from theory257_adjudication import ROOT,install,json_data,file_sha

class ConfluenceTests(unittest.TestCase):
    def test_frobenius_recurrence(self):
        a,e=S.symbols('a e')
        for r in [0,e,-e]:
            old=S.Integer(1)
            for n in range(1,7):
                new=old*(-a-r-n+1)/((r+n-e)*(r+n)*(r+n+e))
                self.assertEqual(S.cancel((r+n)*(r+n-e)*(r+n+e)*new+(a+r+n-1)*old),0)
                old=new
    def test_stable_basis(self):
        e=S.symbols('e',nonzero=True)
        T=S.Matrix([[1,0,-2/e**2],[0,1/(2*e),1/e**2],[0,-1/(2*e),1/e**2]])
        self.assertEqual(S.simplify(2*e**3*T.det()),2)
    def test_monodromy_and_limit(self):
        e,t,h,z=S.symbols('e t h z',nonzero=True)
        T=S.Matrix([[1,0,-2/e**2],[0,1/(2*e),1/e**2],[0,-1/(2*e),1/e**2]])
        M=S.simplify(T.inv()*S.diag(1,t,1/t)*T)
        c=(t+1/t)/2;s=(t-1/t)/(2*e)
        expected=S.Matrix([[1,s,2*(c-1)/e**2],[0,c,2*s],[0,e**2*s/2,c]])
        self.assertEqual(S.simplify(M-expected),S.zeros(3))
        self.assertEqual(S.factor(M.charpoly(z).as_expr()-(z-1)*(z-t)*(z-1/t)),0)
        M0=M.subs(t,S.exp(h*e)).applyfunc(lambda x:S.limit(x,e,0))
        self.assertEqual(M0,S.Matrix([[1,h,h**2],[0,1,2*h],[0,0,1]]))
        N=M0-S.eye(3)
        self.assertEqual(N**3,S.zeros(3));self.assertEqual((N**2)[0,2],2*h**2)
        self.assertNotEqual(S.simplify((M-S.eye(3))**3),S.zeros(3))

def frobenius(a,r,e,L):
    return mp.exp(r*L)*mp.hyper([a+r],[1+r-e,1+r,1+r+e],-mp.exp(L))*mp.gamma(1) if False else _series(a,r,e,L)

def _series(a,r,e,L):
    # Direct recurrence: one upper and three rising denominators; do not add
    # an unintended n! as an unqualified hypergeometric shortcut would do.
    term=mp.mpf(1);total=term
    for n in range(1,1000):
        term*=-(a+r+n-1)*mp.exp(L)/((r+n-e)*(r+n)*(r+n+e));total+=term
        if abs(term)<mp.eps*max(1,abs(total)):break
    else:raise ArithmeticError('series budget')
    return mp.exp(r*L)*total

def diagnostics():
    mp.mp.dps=45;a=mp.mpf('1.5');L=mp.mpf('-1');out=[]
    F=[mp.diff(lambda r:_series(a,r,0,L),0,j) for j in range(3)]
    C=3*mp.euler+mp.digamma(a);K=mp.polygamma(1,a)+mp.pi**2/2
    H0=mp.gamma(a)/2*(F[2]+2*C*F[1]+(C*C+K)*F[0])
    for den in [16,32,64]:
        e=mp.mpf(1)/den
        cr=[mp.gamma(a)*mp.gamma(-e)*mp.gamma(e),
            mp.gamma(a+e)*mp.gamma(-2*e)*mp.gamma(-e),
            mp.gamma(a-e)*mp.gamma(e)*mp.gamma(2*e)]
        H=sum(c*_series(a,r,e,L) for c,r in zip(cr,[0,e,-e]))
        fn=lambda t:mp.re(mp.gamma(mp.mpf('.5')+1j*t-e)*mp.gamma(mp.mpf('.5')+1j*t)*mp.gamma(mp.mpf('.5')+1j*t+e)*mp.gamma(a-mp.mpf('.5')-1j*t)*mp.exp(-(mp.mpf('.5')+1j*t)*L))
        integral=mp.quad(fn,[0,1,3,7,15,mp.inf])/mp.pi
        err=abs(H-integral);assert err<mp.mpf('1e-35')
        out.append({'epsilon':'1/'+str(den),'series':mp.nstr(H,30),'integral':mp.nstr(integral,30),
          'absolute_error':mp.nstr(err,8),'distance_to_collision':mp.nstr(abs(H-H0),15)})
    return {'a':'3/2','L':'-1','decimal_precision':45,'samples':out,
      'authority':'numerical diagnostics only; no analytic proof or uniform bound inferred'}

def build():
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ConfluenceTests))
    if not result.wasSuccessful():raise SystemExit(1)
    numeric=diagnostics()
    pin=lambda p:{'path':p,'sha256':file_sha(ROOT/p)}
    install('theory280-mellin.json',json_data({'schema':'Theory280ControlledGammaConfluence-v1',
      'proof':pin('theory280-mellin.md'),'code':pin('apoly/theory280_mellin.py'),
      'exact_tests':result.testsRun,'numerical_diagnostics':numeric,
      'parameters':{'a':'5/4<Re(a)<2','epsilon':'|epsilon|<1/8','initial_L':'|Im L|<2pi'},
      'authority':'exact finite recurrence/monodromy companion; analytic argument separately reviewed',
      'automatic_promotions':0}))

if __name__=='__main__':build()
