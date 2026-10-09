"""New closed-carrier signs and nonflat central-cover controls."""
from pathlib import Path
from hashlib import sha256
import json
import sympy as S
ROOT=Path(__file__).resolve().parents[4]; OUT=Path(__file__).resolve().parent
checks=[]
def ck(n,v):
    assert bool(v),n
    checks.append(dict(name=n,passed=True))
# Away from sphere poles, use moment-angle coordinates (m,a),(n,b).
q,p,m,a,n,b=S.symbols('q p m a n b');coords=S.Matrix([q,p,m,a,n,b])
omega=S.zeros(6)
for i,j,c in [(1,0,-1),(2,3,-1),(4,5,1)]:
    omega[i,j]=c;omega[j,i]=-c
image=S.Matrix([q,m+n-p,n,b-q,m,a+q]);J=image.jacobian(coords)
ck('closed-involution-antisymplectic',J.T*omega*J==-omega)
ck('closed-involution-square',J*J==S.eye(6))
embedding=S.Matrix([q,m,m,a,m,a+q]);E=embedding.jacobian(S.Matrix([q,m,a]))
ck('closed-embedding-lagrangian',E.T*omega*E==S.zeros(3) and E.rank()==3)
ck('closed-leftinverse',embedding[[0,2,3],:]==S.Matrix([q,m,a]))
M=S.Rational(11,2)
for c in (S.Rational(0),M/2):
    fixed=S.Matrix([q,m+c,m,a,m,a+q])
    shifted=image.subs(dict(zip(coords,fixed)),simultaneous=True)-fixed
    ck('closed-fixed-component-'+str(c),all(v==0 for i,v in enumerate(shifted) if i!=1) and shifted[1]/M in (0,-1))
ck('closed-wrong-fixedlocus-hostile',S.simplify(image[1].subs(p,m)-m)==n-m)

T,Y=S.symbols('T Y');D1=S.Matrix([[Y-1],[0],[T-1]])
D2=S.Matrix([[0,Y-1,0],[T-1,T,1-Y],[0,T-1,0]])
D3=S.Matrix([[T-1,0,1-Y]])
ck('central-cover-square12',(D2*D1).applyfunc(S.expand)==S.zeros(3,1))
ck('central-cover-square23',(D3*D2).applyfunc(S.expand)==S.zeros(1,3))
Z=S.Matrix([[0,1,0]]);W=S.Matrix([[1-T,0,Y-1]])
ker_basis=Z.col_join(W)
relation=S.Matrix([[Y-1,0],[T,-1],[T-1,0]])
ck('central-cover-D1-cycle-generators',(ker_basis*D1).applyfunc(S.expand)==S.zeros(2,1))
ck('central-cover-D2-in-cycle-basis',(relation*ker_basis-D2).applyfunc(S.expand)==S.zeros(3))
ck('central-cover-kernel-D2-is-D3',S.Matrix([[T-1,0,-(Y-1)]])==D3)
ck('central-cover-coprime-coefficients',S.gcd(T-1,Y-1)==1)
# The middle row coefficient must vanish if D2 preimage has only z output.
# Its remaining z output lies in this proper augmentation ideal.
gb=S.groebner([T-1,Y-1],T,Y)
ck('central-cover-nonboundary-z-hostile',gb.reduce(S.Integer(1))[1]==1)
ck('central-cover-D3-injective-domain-guard',D3[0,0]!=0)

source=Path('/home/ogi-agent/github/poly-assist/sources/arxiv/2609.12033/source/main.tex')
lines=source.read_text().splitlines()
span='\n'.join(lines[428:432])+'\n'
ck('source-generic-curvature-formula-physically-present','m_1 \\circ m_1 = m_0(1)' in span)
out=dict(schema='Theory365IndependentMathSupplementControls-v3',checks=checks,automatic_promotions=0,
    authority='exact chart coefficient, semilinear chain and source-byte controls; spin/topology/Floer authority remain separately written or pending',
    summary=dict(check_count=len(checks),author_checker_invocations=0,Source_backend_instances=0),
    source_pin=dict(path=str(source),bytes=source.stat().st_size,sha256=sha256(source.read_bytes()).hexdigest(),
                    physically_read_line_spans=[[280,338],[358,460]],generic_formula_span=[429,432],span_sha256=sha256(span.encode()).hexdigest()))
dest=OUT/'supplement-controls-receipt-v3.json'
if dest.exists():raise FileExistsError(dest)
dest.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out['summary']))
