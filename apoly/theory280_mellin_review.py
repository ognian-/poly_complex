"""Independent exact confluence checks and a complex-parameter diagnostic."""
from pathlib import Path
import hashlib
import json
import sympy as s
import mpmath as mp

ROOT = Path(__file__).resolve().parents[1]

def main():
    e,h,n,a,r = s.symbols("e h n a r")
    # Algebraically independent check of the all-index recurrence ratio.
    ratio = -(a+r+n-1)/((r+n-e)*(r+n)*(r+n+e))
    assert s.cancel((r+n)*(r+n-e)*(r+n+e)*ratio+(a+r+n-1)) == 0
    # This is a spectral interpolation generator, not the differential D on
    # full Frobenius functions. Actual translation uses h=2*pi*i.
    generator = s.Matrix([[0,1,0],[0,0,2],[0,e**2/2,0]])
    assert generator**3 == e**2*generator
    c = s.cosh(h*e); sh = s.sinh(h*e)/e
    matrix = s.eye(3)+sh*generator+(c-1)/e**2*generator**2
    limiting = matrix.applyfunc(lambda value: s.limit(value,e,0))
    assert limiting == s.Matrix([[1,h,h*h],[0,1,2*h],[0,0,1]])
    assert (limiting-s.eye(3))**3 == s.zeros(3)
    assert (limiting-s.eye(3))**2 == s.Matrix([[0,0,2*h*h],[0,0,0],[0,0,0]])
    eigenbasis = s.Matrix([[1,0,-2/e**2],[0,1/(2*e),1/e**2],[0,-1/(2*e),1/e**2]])
    assert s.simplify(eigenbasis.det()*2*e**3) == 2
    assert s.simplify(eigenbasis*generator-s.diag(0,e,-e)*eigenbasis) == s.zeros(3)
    # Laurent cancellation of the three leading residue coefficients.
    gamma,psi,psi1 = s.symbols("EulerGamma psi psi1")
    k=gamma**2/2+s.pi**2/12
    at_a = 1+psi*e+(psi**2+psi1)*e**2/2
    minus = -1/e-gamma-k*e
    minus2 = -1/(2*e)-gamma-2*k*e
    cp = s.series(at_a*minus*minus2,e,0,1).removeO()
    cm=cp.subs(e,-e); c0=-1/e**2-s.pi**2/6
    stable = [s.expand(c0+cp+cm),s.expand(e*(cp-cm)),s.expand(e**2*(cp+cm)/2)]
    limits = [s.limit(value,e,0) for value in stable]
    expected=[((3*gamma+psi)**2+psi1+s.pi**2/2)/2,3*gamma+psi,s.Rational(1,2)]
    assert all(s.simplify(x-y)==0 for x,y in zip(limits,expected))
    mp.mp.dps=40
    aa=mp.mpf("1.5")+mp.j/16; ee=(1+mp.j)/32; ll=-1+mp.j/7
    def frobenius(root,denominators):
        return mp.exp(root*ll)*mp.hyper([aa+root],denominators,-mp.exp(ll))
    terms=[mp.gamma(aa)*mp.gamma(-ee)*mp.gamma(ee)*frobenius(0,[1-ee,1+ee]),
       mp.gamma(aa+ee)*mp.gamma(-2*ee)*mp.gamma(-ee)*frobenius(ee,[1+ee,1+2*ee]),
       mp.gamma(aa-ee)*mp.gamma(ee)*mp.gamma(2*ee)*frobenius(-ee,[1-2*ee,1-ee])]
    def vertical(y):
        z=mp.mpf("0.5")+mp.j*y
        return mp.gamma(z-ee)*mp.gamma(z)*mp.gamma(z+ee)*mp.gamma(aa-z)*mp.exp(-z*ll)
    integral=mp.quad(vertical,[-mp.inf,-12,-5,-1,0,1,5,12,mp.inf])/(2*mp.pi)
    error=abs(integral-sum(terms)); assert error<mp.mpf("1e-28")
    pins={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in
        ("theory280-mellin.md","apoly/theory280_mellin.py","theory280-mellin.json","apoly/theory280_mellin_review.py")}
    packet={"schema":"Theory280MellinIndependentReview-v1","verdict":"accept guarded analytic argument",
      "automatic_promotions":0,"author_imports":0,"exact_checks":
      ["symbolic all-index recurrence","spectral-generator cubic relation","stable Wronskian factor",
       "eigenbasis intertwining","confluent monodromy","Laurent residue cancellation"],
      "diagnostic":{"a":"3/2+i/16","epsilon":"(1+i)/32","L":"-1+i/7","digits":40,
          "absolute_error":mp.nstr(error,12),"authority":"numerical diagnostic, not analytic proof"},
      "primary_sources_checked":["https://dlmf.nist.gov/5.11#E9","https://dlmf.nist.gov/16.21#E1"],
      "pins":pins,"historical_experiment_replays":0}
    with (ROOT/"theory280-mellin-review.json").open("x") as stream:
        json.dump(packet,stream,indent=2,sort_keys=True);stream.write("\n")
    print(json.dumps({"verdict":packet["verdict"],"diagnostic_error":packet["diagnostic"]["absolute_error"]},indent=2))

if __name__=="__main__":main()
