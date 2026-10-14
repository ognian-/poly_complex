"""Exact independent reconstruction of conic, lattice and inertia evidence."""
from sage.all import *
from pathlib import Path
import hashlib, itertools, json, time

START = time.time()
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
GEO = ROOT / 'campaign-code/theory404/geometry'
pins = {}
def read(path):
    raw = path.read_bytes()
    pins[str(path.relative_to(ROOT))] = {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
    return json.loads(raw)

conics = read(GEO / 'conic-output-v2.json')
ordered = read(ROOT / 'campaign-code/theory402/geometry/k3-ordered-output-v1.json')
Qw = PolynomialRing(QQ,'w'); w = Qw.gen()
conic_rows=[]
for row in conics['sections']:
    field = row['coefficient_field']; gp = Qw(field['g_minpoly'])
    K = NumberField(gp,'g'); g = K.gen()
    C = PolynomialRing(K,'c'); cp = C(field['c_selected_factor'])
    if cp.degree() == 1: L=K; c=-cp[0]/cp[1]
    else: L=K.extension(cp,'c'); c=L.gen()
    coeff = {key:sage_eval(value,locals={'g':L(g),'c':c}) for key,value in row['coefficients'].items()}
    R = PolynomialRing(L,names=('t','z')); t,z = R.gens()
    A = coeff['a']*t*t+coeff['b']*t*z+coeff['c']*z*z
    B = coeff['d']*t**3+coeff['e']*t*t*z+coeff['f']*t*z*z+coeff['g']*z**3
    assert B**2-A**3 == t*z*(t*t-z*z)*(t*t-4*z*z)
    discriminant = coeff['b']**2-4*coeff['a']*coeff['c']
    assert discriminant != 0
    # Reconstruct geometric primeness: nondegenerate ternary quadratic cannot factor over Qbar.
    M = matrix(L,[[coeff['a'],coeff['b']/2,0],[coeff['b']/2,coeff['c'],0],[0,0,1]])
    assert M.det() == -discriminant/4
    p=field['split_prime']; F=GF(p); gr=F(field['g_residue']); cr=F(field['c_residue'])
    assert gp.change_ring(F)(gr)==0 and gp.derivative().change_ring(F)(gr)!=0
    def mod_g(x): return sum(F(v)*gr**k for k,v in enumerate(K(x).list()))
    cmod=PolynomialRing(F,'c')([mod_g(v) for v in cp.list()])
    assert cmod(cr)==0 and cmod.derivative()(cr)!=0
    conic_rows.append({'index':row['index'],'degree':int(L.absolute_degree()),
                       'field_degree_matches':L.absolute_degree()==row['field_degree'],
                       'sextic_identity':True,'geometric_smoothness':True,'simple_Hensel_labels':True})
    assert conic_rows[-1]['field_degree_matches']
    print('reconstructed conic', row['index'], flush=True)

H=matrix(ZZ,ordered['Gram']); roots=list(map(lambda v:vector(ZZ,v),ordered['all_root_coordinates']))
assert len(roots)==240 and all(v*H*v==2 for v in roots)
target=vector(ZZ,[1,0,0,0,1,0,0,0]); assert target*H*target==4 and H[0,4]==0
root_map={tuple(v):i for i,v in enumerate(roots)}
pairs=[]
for i,v in enumerate(roots):
    j=root_map.get(tuple(target-v))
    if j is not None and i<j:
        assert v*H*roots[j]==0
        pairs.append([i,j])
producer=read(GEO/'pencil-root-decompositions-v1.json')
assert pairs==[row['root_indices'] for row in producer['decompositions']] and len(pairs)==7
assert (-2*H).det()==256

# Reconstruct finite inertia orbits, not only their cardinality formula.
inertia=[]
for modulus in [3,9]:
    B=Zmod(modulus); R=PolynomialRing(B,'z'); z=R.gen(); A=R.quotient(z**4+z**3+z*z+z+1,'a'); a=A.gen()
    def key(x): return tuple(int(x[i]) for i in range(4))
    elements=[sum(B(c[i])*a**i for i in range(4)) for c in itertools.product(range(modulus),repeat=4)]
    image={}
    for x in elements:
        if all(int(x[i])%3==0 for i in range(4)): continue
        sig=sum(x[i]*a**(3*i) for i in range(4))
        value=x*sig; image[key(value)]=value
    unseen={key(x):x for x in elements}; orbits=[]
    while unseen:
        _,x=next(iter(unseen.items()))
        orbit={key(x*h) for h in image.values()}
        assert orbit<=unseen.keys()
        for item in orbit: del unseen[item]
        orbits.append(len(orbit))
    wanted=[1]+[20]*4+([540]*12 if modulus==9 else [])
    assert sorted(orbits)==wanted
    inertia.append({'modulus':modulus,'image_order':len(image),'actual_orbit_sizes':sorted(orbits),'orbit_count':len(orbits)})
    print('reconstructed inertia mod',modulus,'orbits',len(orbits),flush=True)

# Independently reconstruct character sums with a power table rather than 19th-power bins.
cm=read(GEO/'cm19-donors-output-v1.json'); E=CyclotomicField(19); ze=E.gen(); traces={x['lambda']:[] for x in cm['rows']}
generators=[]
for n in [1,2]:
    F=GF(191**n,'a'); gen=F.multiplicative_generator(); generators.append(gen)
    power=F.one(); chars={}
    for k in range(F.cardinality()-1): chars[power]=k%19; power*=gen
    for lam in traces:
        counts=[0]*19
        for x in F:
            value=x*(1-x)**18*(1-lam*x)
            if value: counts[chars[value]]+=1
        traces[lam].append(counts)
relabel=int(discrete_log(GF(191)(generators[1]**192),generators[0]))%19
cm_rows=[]
for row in cm['rows']:
    lam=row['lambda']; counts=traces[lam]
    assert counts==row['counts']
    tr=-sum(counts[0][i]*ze**i for i in range(19))
    tr2=-sum(counts[1][i]*ze**(relabel*i) for i in range(19))
    det=(tr*tr-tr2)/2; disc=tr*tr-4*det
    assert det==191 and not disc.is_square() and not (tr*tr/det).is_integral()
    cm_rows.append({'lambda':lam,'independent_counts_match':True,'determinant':191,'nonsquare_discriminant':True,'nonintegral_trace_squared_over_det':True})

output={'schema':'Theory404IndependentArithmeticReview-v1','status':'PASS','automatic_promotions':0,
        'conics':conic_rows,'root_pairs':pairs,'primitive_pencil_norm_test':True,
        'actual_inertia_orbit_partitions':inertia,'CM19_independent_donors':cm_rows,
        'input_pins':pins,'seconds':time.time()-START,
        'authority':'Independent exact finite reconstruction. Written global arguments and source application separately reviewed; no formal proof or atlas promotion.'}
(OUT/'independent-arithmetic-output-v1.json').write_text(json.dumps(output,indent=2)+'\n')
print('PASS eight conics, seven root decompositions, actual inertia orbit partitions, three changed CM19 character counts')
