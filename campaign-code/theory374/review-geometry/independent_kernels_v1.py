"""Fresh bounded geometry review: independent exact reconstructions, no admissions.

This script writes only its review directory. It reads constructor packets and
necessary predecessor inputs without running or changing their producers.
"""
from pathlib import Path
from itertools import combinations, product
from collections import Counter
import gzip, hashlib, json, datetime
from sage.all import (QQ, ZZ, CyclotomicField, PolynomialRing, NumberField,
                      matrix, vector, block_matrix, identity_matrix, zero_matrix,
                      ComplexBallField, AA, lcm)

OUT = Path(__file__).resolve().parent
GEO = OUT.parent / 'geometry'
REPO = OUT.parents[2]

def read(path):
    raw = Path(path).read_bytes()
    return json.loads(gzip.decompress(raw) if raw[:2] == b'\x1f\x8b' else raw)

def pin(path):
    raw = Path(path).read_bytes()
    return {'path': str(Path(path)), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}

cm = read(GEO/'primitive-CM19-polarization-Hodge-supports-v1.json')
desc = read(GEO/'CM19-six-support-rational-descent-v1.json')
labels = [pow(2,k,19) for k in range(18)]
v = [1 if a in set(cm['type_positive_labels']) else -1 for a in labels]
assert v == cm['odd_type_signs'] and all(v[k+9] == -v[k] for k in range(9))
weights = matrix(QQ, [[v[(k+j)%18] for j in range(18)] for k in range(18)])
assert weights.rank() == 7
stab = [k for k in range(18) if all(v[(j+k)%18] == v[j] for j in range(18))]
assert stab == [0]
balanced = {}
for degree in [2,4,6]:
    supports = [s for s in combinations(range(18), degree)
                if weights*vector(QQ,[int(i in s) for i in range(18)]) == 0]
    ordinary = [s for s in supports if all((i+9)%18 in s for i in s)]
    exceptional = sorted(set(supports)-set(ordinary))
    packet = cm['H4_H6_supports'][str(degree)]
    actual = {tuple(sorted(labels.index(a) for a in t)) for t in packet['all_Hodge_eigen_supports']}
    assert set(supports) == actual
    assert (len(supports),len(ordinary),len(exceptional)) == (packet['all_count'],packet['ordinary_count'],packet['exceptional_count'])
    balanced[degree] = {'all':len(supports),'ordinary':len(ordinary),'exceptional':len(exceptional)}

type_censuses = {}
for m in [6,9]:
    hist = Counter()
    for bits in product([1,-1],repeat=m):
        sign = list(bits)+[-a for a in bits]
        n = 2*m
        wr = matrix(QQ,[[sign[(i+j)%n] for j in range(n)] for i in range(n)])
        stabilizer = sum(all(sign[(j+k)%n] == sign[j] for j in range(n)) for k in range(n))
        hist[f'rank{wr.rank()}-stabilizer{stabilizer}'] += 1
    type_censuses[str(2*m+1)] = dict(hist)
    assert dict(hist) == cm['bounded_type_census'][f'CM{2*m+1}']

E = CyclotomicField(19,'zeta19'); z=E.gen()
ip = cm['integral_polarization']
xi = sum((ZZ(c)*(z**j-z**(-j)) for j,c in enumerate(ip['anti_imaginary_coefficients'],1)),E(0))
assert xi.conjugate() == -xi
G = matrix(ZZ,18,18,lambda i,j: (xi*z**i*z**(-j)).trace())
assert G == matrix(ZZ,ip['actual_integral_cohomological_Gram'])
assert G == -G.transpose() and G.det() != 0
denominator = lcm(a.denominator() for a in G.inverse().list())
hom = (-denominator*G.inverse()).change_ring(ZZ)
assert hom == matrix(ZZ,ip['actual_integral_dual_Gram'])
snf = hom.smith_form()[0]
dual_type = [int(abs(snf[2*j,2*j])) for j in range(9)]
assert dual_type == ip['polarization_type'] and denominator == ip['dual_inverse_denominator']
CB = ComplexBallField(224); zz = (CB(0,2)*CB.pi()/19).exp()
ball_signs=[]
for k,label in enumerate(labels):
    signval = sum((CB(c)*(zz**(j*label)-zz**(-j*label)) for j,c in enumerate(ip['anti_imaginary_coefficients'],1)),CB(0)).imag()
    assert signval > 0 if v[k] == -1 else signval < 0
    ball_signs.append({'embedding':label,'imaginary_sign':-v[k],'certified':True})

# Descent in the canonical E-split idempotent basis of U(v)=E: it is essential
# that scalar conjugation acts on the coefficients AND on the ordered wedge.
eta = z+z**7+z**11
expected_poly = [7,5,-1,-8,2,1,1]
assert list(eta.minpoly()) == expected_poly
assert eta == E(desc['trace_basis']['coefficients_by_support'][0]['coefficients'][1])
S=(0,1,6,7,12,13)
def act(s,k):
    shifted=[(i+k)%18 for i in s]
    sign=(-1)**sum(shifted[i]>shifted[j] for i in range(len(shifted)) for j in range(i+1,len(shifted)))
    return tuple(sorted(shifted)),sign

orbit = [act(S,k) for k in range(6)]
assert act(S,6) == (S,1)
exceptional6 = sorted(set(s for s in combinations(range(18),6)
    if weights*vector(QQ,[int(i in s) for i in range(18)]) == 0)
    -set(s for s in combinations(range(18),6) if all((i+9)%18 in s for i in s)))
assert {s for s,sgn in orbit} == set(exceptional6)
sigma=E.hom([z**2],E)
coeffs={s:[E(c) for c in row['coefficients']] for row in desc['trace_basis']['coefficients_by_support'] for s in [tuple(row['support'])]}
expected={s:[(sigma**k)(eta**j)*sgn for j in range(6)] for k,(s,sgn) in enumerate(orbit)}
assert coeffs == expected
for j in range(6):
    transported={act(s,1)[0]:sigma(c[j])*act(s,1)[1] for s,c in coeffs.items()}
    assert transported == {s:c[j] for s,c in coeffs.items()}
C = matrix(E,[[coeffs[s][j] for j in range(6)] for s,sgn in orbit])
assert C.det()!=0
assert len([k for k in range(18) if act(S,k)[0] == S]) == 3
assert pow(2,9,19) == 18 and pow(2,18,19)==1

transport = read(GEO/'CM15-common-arithmetic-Schwartz-v1.json.gz')
PP=PolynomialRing(QQ,'T');T=PP.gen()
F=NumberField(T**4-T**3-4*T**2+4*T+1,'t');t=F.gen()
EF=CyclotomicField(15,'z');zf=EF.gen();delta=zf-zf**-1
emb=F.hom([zf+zf**-1],EF)
embedding=matrix(QQ,8,4,lambda i,j:(emb(t**j)).list()[i])
def unembed(x): return F(list(embedding.solve_right(vector(QQ,x.list()))))
trace=matrix(QQ,4,4,lambda i,j:(t**(i+j)).trace())
hs=[-(t+1)*(2*t-1)*(2*t-3),-(t+1)*(2*t-1)]
targets=[[-(2*t-1)*(2*t-3),-(2*t-1)],[-1,-(2*t-3)]]
hv=[F(2),F(2),3-2*t]
formJ=block_matrix(QQ,[[zero_matrix(QQ,24),identity_matrix(QQ,24)],[-identity_matrix(QQ,24),zero_matrix(QQ,24)]])
transports=[]; OE=[]
for switch,ht in zip(transport['switches'],targets):
    M=matrix(EF,[[EF(x) for x in row] for row in switch['multiplicity_matrix']])
    # Independently recover every column by applying M to actual E-vectors;
    # neither the submitted block formula nor its submitted S is a constructor.
    columns=[]
    for c in range(48):
        rv=vector(QQ,[int(i==c) for i in range(24)])
        qv=vector(QQ,[int(i+24==c) for i in range(24)])
        values=[]
        for component in range(3):
            es=[]
            for line in range(2):
                offset=8*component+4*line
                p=F(list(trace.inverse()*rv[offset:offset+4]))
                q=F(list(qv[offset:offset+4]))
                b=-p/(2*(4-t*t)*hv[component]*hs[line])
                es.append(emb(q)+delta*emb(b))
            target=M*vector(EF,es)
            for line,y in enumerate(target):
                a=unembed((y+y.conjugate())/2)
                b=unembed((y-y.conjugate())/(2*delta))
                p=-2*(4-t*t)*hv[component]*ht[line]*b
                values.append((list(trace*vector(QQ,p.list())),a.list()))
        columns.append([x for r,q in values for x in r]+[x for r,q in values for x in q])
    reconstructed=matrix(QQ,columns).transpose()
    assert reconstructed==matrix(QQ,[[QQ(x) for x in row] for row in switch['transport_matrix']])
    assert reconstructed.transpose()*formJ*reconstructed == formJ
    OErep=matrix(ZZ,16,16,lambda i,j:(M[i//8,j//8]*zf**(j%8)).list()[i%8]);OE.append(OErep)
    D=OErep.smith_form()[0]
    transports.append({'switch':switch['switch'],'all_2304_entries_reconstructed':True,'symplectic':True,'Smith_nonunits':[int(abs(D[i,i])) for i in range(16) if abs(D[i,i]) !=1]})
nest=OE[1]*OE[0].inverse();assert all(x in ZZ for x in nest.list())
Ns=nest.change_ring(ZZ).smith_form()[0]
assert [abs(Ns[i,i]) for i in range(16) if abs(Ns[i,i])!=1] == [31,31]
assert abs(OE[1].det())==24025
signature=[]
for e in sorted(F.embeddings(AA),key=lambda f:f(t)):
    hsign=[int(e(h)>0) for h in hs];vsign=[int(e(h)>0) for h in hv]
    signature.append({'switch_positive':sum(hsign),'V_positive':sum(vsign)})
assert signature==[{'switch_positive':1,'V_positive':3}]*3+[{'switch_positive':0,'V_positive':2}]

result={'schema':'Theory374FreshGeometryIndependentKernelReview-v1',
    'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'inputs':[pin(GEO/n) for n in ['primitive-CM19-polarization-Hodge-supports-v1.json','CM19-six-support-rational-descent-v1.json','CM15-common-arithmetic-Schwartz-v1.json.gz']],
    'CM19':{'full18conjugate_weight_rank':7,'primitive_stabilizer':stab,'support_counts':balanced,
        'all512_and64_type_censuses':type_censuses,'integral_trace_Gram_reconstructed':True,
        'dual_Riemann_matrix_reconstructed':True,'dual_polarization_type':dual_type,'independent_224bit_Arb_signs':ball_signs},
    'CM19_descent':{'eta_minpoly_coefficients':expected_poly,'orbit_size':6,'stabilizer_order':3,
        'all36_ordered_coefficients_reconstructed':True,'six_semilinear_sigma_invariance_checks':True,'rank':6,
        'conjugation_residue_exponent':18,'conjugation_C18_shift':9,
        'scope':'Exact rational descent in canonical E-split idempotents of U(v)=E, not an integral physical Betti marking or CH3 cycle.'},
    'CM15':{'transports':transports,'lattice_nesting_Smith_nonunits':[31,31],'total_index':24025,
        'archimedean_signature_separator':signature,
        'scope':'Rational full symplectic and arithmetic lattice reconstruction; Weil formulas/imports require written source review.'},
    'automatic_promotions':0,'native_ports':0,'authority':'independent exact computational corroboration; parent root alone admits'}
(OUT/'independent-kernels-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','CM19_support_counts':balanced,'CM19_descent_rank':6,'CM15_full_matrices_reconstructed':2}))
