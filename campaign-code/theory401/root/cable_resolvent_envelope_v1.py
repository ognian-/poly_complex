"""Exact higher Green coefficients and all-positive-frequency remainder bounds."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import QQ, PolynomialRing, matrix
ROOT=Path(__file__).resolve().parents[3]; OUT=Path(__file__).parent
p=ROOT/'campaign-code/theory399/root/cable-metric-output-v1.json'
src=json.loads(p.read_bytes()); edges=src['graph']['edges']
R=PolynomialRing(QQ,'u'); u=R.gen()
H1=matrix(QQ,81); H2=matrix(QQ,81); bylength={}
for edge in edges:
    a,b=edge['orientation']; ell=QQ(edge['length'])
    hs=[1-u/ell,u/ell]
    def inverse(f):
        w=-f.integral().integral(); w-=u*w(ell)/ell
        assert w(0)==w(ell)==0 and -w.derivative(2)==f
        return w
    w=list(map(inverse,hs)); v=list(map(inverse,w))
    K1=matrix(QQ,2,2,lambda i,j:(w[i]*w[j]).integral()(ell))
    K2=matrix(QQ,2,2,lambda i,j:(w[i]*v[j]).integral()(ell))
    assert K1.is_positive_definite() and K2.is_positive_definite()
    for i,x in enumerate([a,b]):
        for j,y in enumerate([a,b]): H1[x,y]+=K1[i,j]; H2[x,y]+=K2[i,j]
    bylength[str(ell)]={'H1':[[str(x) for x in r] for r in K1.rows()],
                        'H2':[[str(x) for x in r] for r in K2.rows()]}
assert H1.is_positive_definite() and H2.is_positive_definite()
out=dict(schema='Theory401CableResolventEnvelope-v1',automatic_promotions=0,
    input=dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest()),
    edges=324,distinct_length_coefficients=bylength,
    H1=[[str(x) for x in r] for r in H1.rows()], H2=[[str(x) for x in r] for r in H2.rows()],
    operator_identity='Q(z)=L+zM-z^2H0+z^3H1-z^4 P* A_D^-2(A_D+z)^-1 P',
    all_positive_z_Loewner_bound='Q3(z)-z^4H2 <= Q(z) <= Q3(z), Q3=L+zM-z^2H0+z^3H1',
    proof='Positive spectral calculus gives0 <= A_D^-2(A_D+z)^-1 <= A_D^-3. The exact interval Green inverses give H1=P*A_D^-2P and H2=P*A_D^-3P.',
    domain='A_D is direct sum of Dirichlet -d^2/ds^2 on the324 actual compact intervals; inverse bounded, P finite-dimensional harmonic extension.',
    initializer='For interior datum f0 the eliminated RHS includes P*f0-z P*(A_D+z)^-1 f0; dropping the resolvent term changes the boundary equation.',
    full_marks='All original marks remain separately retained; this scalar boundary resolvent does not identify original degree-three cycles with graph one-form degrees.',
    native_composable=False,whole_parent_closed=False,
    guards=['This is an exact cable domain and frequency envelope, not the original geometric thickening or physical clock.',
            'A polynomial upper/lower envelope is not an exact constant-mass realization.',
            'Original84constraints, flux-shifted periods, chain/cup and initialized state maps require their explicit transports.'])
q=OUT/'cable-resolvent-envelope-output-v1.json';assert not q.exists();q.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS324 actual edge Green inverses, positive H1/H2 and exact all-positive-z envelope')
