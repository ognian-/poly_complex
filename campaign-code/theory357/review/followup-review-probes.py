"""Independent scalar/cutoff companion; original producers remain unchanged."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial
import hashlib,json,sys,re
from itertools import combinations

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
from theory357_cutoff_spectral import certificate

def mul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def sub(a,b):return [[a[i][j]-b[i][j] for j in range(2)] for i in range(2)]
def comm(a,b):return sub(mul(a,b),mul(b,a))
def encoded(a):return [[str(z) for z in row] for row in a]

records=[]
for a,x in [('1','2'),('1/2','3'),('3','1/4'),('8','8')]:
    r=certificate(a,x);aa,xx=F(a),F(x);h=xx**4+aa**2
    actual=[[xx**2+aa/2,aa/2],[aa/2,2*xx**2+aa/2]]
    def H(b):return comm(actual,comm(actual,b))
    def E(b):return sub(b,[[z/h for z in row] for row in H(b)])
    for local in r['conditional_expectation']:
        i,j=local['matrix_unit']
        b=[[F(int(k==i and l==j)) for l in range(2)] for k in range(2)]
        e=E(b);q=sub(b,e)
        assert encoded(e)==local['E_a'] and encoded(H(b))==local['double_commutator']
        assert E(e)==e and H(e)==[[0,0],[0,0]]
        assert H(q)==[[h*z for z in row] for row in q]
        assert sum(e[k][k] for k in range(2))==sum(b[k][k] for k in range(2))
    assert E([[F(1),F(0)],[F(0),F(1)]])==[[1,0],[0,1]]
    values={str(-n):str(F(factorial(n-1),1)/h**n) for n in range(1,5)}
    assert r['integer_mellin_values']==values
    records.append({'a':a,'x':x,'h':str(h),'integer_Mellin_values':values,
                    'four_matrix_unit_actions_independently_reconstructed':True,
                    'E_idempotent_unital_trace_preserving_H_equals_hQ':True})

rejected=[]
for a,x in [('0','2'),('-1','2'),('2/4','2'),('1','0'),('1','-2'),('9','2')]:
    try:certificate(a,x)
    except ValueError:rejected.append({'a':a,'x':x})
    else:raise AssertionError('expected native guard rejection')

# Distinct symbol names avoid confusing h with the exponential integral variable.
# Scalar substitution y=h/t, then integration by parts, gives these exact values.
elementary={'I(a)':'2*pi*sqrt(a), a>0',
            'integration_by_parts_remainder':'2*a*integral lambda^(-1/2)/(lambda+a) d lambda',
            'arctangent_substitution':'lambda=a*z^2 -> 4*sqrt(a)*integral dz/(1+z^2)',
            'fractional_power_constant':'integral (1-exp(-y))*y^(-p-1)dy=Gamma(1-p)/p, 0<p<1',
            'negative_integer_substitution':'y=h/t -> h^(-n)*integral y^(n-1)exp(-y)dy=(n-1)!/h^n'}

# An optional numerical companion does not replace the written integral proof.
try:
    import mpmath as mp
except ImportError:
    numeric={'executed':False,'reason':'mpmath unavailable; exact elementary derivation retained'}
else:
    mp.mp.dps=60
    base=mp.quad(lambda z:mp.log1p(1/(z*z)),[0,1,mp.inf])
    scalar=[]
    for n in range(1,5):
        val=mp.quad(lambda y:y**(n-1)*mp.exp(-y),[0,1,mp.inf])/mp.mpf(17)**n
        expected=mp.mpf(factorial(n-1))/mp.mpf(17)**n
        assert abs(val-expected)<mp.mpf('1e-50')
        scalar.append({'s':-n,'difference_lt':'1e-50'})
    assert abs(base-mp.pi)<mp.mpf('1e-50')
    numeric={'executed':True,'decimal_precision':60,'arctangent_integral_log_form_difference_lt':'1e-50',
             'negative_integer_values_h17':scalar,'authority':'numerical companion only'}

polynomial=json.loads((ROOT/'theory329-scroll-receiver.json').read_text())['integral_cubic']
monomials={}
for token in re.findall(r'[+-]?[^+-]+',polynomial.replace(' ','')):
    sign=-1 if token.startswith('-') else 1
    token=token.lstrip('+-');factors=token.split('*');coefficient=sign;exponents=[0]*6
    for factor in factors:
        if factor.isdigit():coefficient*=int(factor)
        else:
            match=re.fullmatch(r'x([0-5])(?:\^(\d+))?',factor)
            assert match
            exponents[int(match[1])]+=int(match[2] or 1)
    key=tuple(exponents);monomials[key]=monomials.get(key,0)+coefficient
plane_checks=[]
for kept in combinations(range(6),3):
    count=sum(c!=0 and all(not power or i in kept for i,power in enumerate(exponents))
              for exponents,c in monomials.items())
    assert count>0
    plane_checks.append({'kept':list(kept),'nonzero_terms':count,'contained':False})
frozen=json.loads((ROOT/'campaign-code/theory357/root-followup/exact-probes.json').read_text())
assert plane_checks==frozen['coordinate_plane_family']

def chain_add(*chains):
    result={}
    for chain in chains:
        for simplex,c in chain.items():result[simplex]=result.get(simplex,0)+c
    return {simplex:c for simplex,c in result.items() if c}
def boundary(chain):
    result={}
    for simplex,c in chain.items():
        for j in range(len(simplex)):
            face=simplex[:j]+simplex[j+1:]
            result[face]=result.get(face,0)+c*(-1)**j
    return {face:c for face,c in result.items() if c}
def prism(simplex):
    return {tuple((0,v) for v in simplex[:j+1])+tuple((1,v) for v in simplex[j:]):(-1)**j
            for j in range(len(simplex))}
prism_checks=[]
for dimension in range(9):
    simplex=tuple(range(dimension+1))
    face_prisms=[{s:c*value for s,value in prism(face).items()} for face,c in boundary({simplex:1}).items()]
    lhs=chain_add(boundary(prism(simplex)),*face_prisms)
    rhs={tuple((1,v) for v in simplex):1,tuple((0,v) for v in simplex):-1}
    assert lhs==rhs
    prism_checks.append(dimension)

result={'schema':'Theory357DiscoveryFollowupIndependentProbes-v1','automatic_promotions':0,
        'producer_sha256':hashlib.sha256((ROOT/'apoly/theory357_cutoff_spectral.py').read_bytes()).hexdigest(),
        'actual_fibre_checks':records,'hostile_native_rejections':rejected,
        'elementary_derivation':elementary,'optional_numerical_companion':numeric,
        'tail_example':{'p':'1/4','M':'2','R':'10000','bound':str(F(2,10))},
        'coordinate_planes_independently_reconstructed':plane_checks,
        'ordered_prism_exact_boundary_dimensions_checked':prism_checks,
        'infinite_operator_identity_is_not_a_finite_check':True}
Path(__file__).with_name('followup-review-probes.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(result,sort_keys=True))
