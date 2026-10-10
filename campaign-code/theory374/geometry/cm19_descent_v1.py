from sage.all import *
import pathlib,json,hashlib,datetime,itertools
P=pathlib.Path('campaign-code/theory374/geometry')
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
source=pathlib.Path('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/02-tensors.tex');lines=source.read_text().splitlines()
pre=dict(schema='Theory374CM19ChangedOrbitBeforeConstruction-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question='Given the newly reconstructed six-support Galois orbit, compute the actual fixed subfield, ordered exterior signs and an exact scalar-descent trace basis; test a weight3 norm-tensor route without claiming cycle algebraicity or a standing target map.',feedback_from_root='All six exceptional supports form one orbit of unions of two H=<g^6> cosets; primitive CM type itself remains primitive.',source=pin(source),start_line=243,end_line=333,literal_lines=lines[242:333],automatic_promotions=0)
(P/'CM19-six-support-descent-source-freeze-v1.json').write_bytes(canonical(pre)+b'\n')
old=json.loads((P/'primitive-CM19-polarization-Hodge-supports-v1.json').read_bytes())
print(old['H4_H6_supports'].keys())
E=CyclotomicField(19);z=E.gen();labels=[int(pow(2,k,19))for k in range(18)];h=[1,7,11];eta=sum(z**i for i in h);mp=eta.minpoly();assert mp.degree()==6
S=(0,1,6,7,12,13)
def action(s,k):
 l=[(i+k)%18 for i in s];sign=(-1)**sum(l[a]>l[b]for a in range(len(l))for b in range(a+1,len(l)));return tuple(sorted(l)),int(sign)
orbit=[]
for k in range(6):t,sgn=action(S,k);orbit.append(dict(k=k,support=list(t),ordered_sign=sgn))
assert len({tuple(r['support'])for r in orbit})==6
assert action(S,6)==(S,1)
M=matrix(E,6,6,lambda k,j:sum(z**((a*labels[k])%19)for a in h)**j)
assert M.det()!=0
sigma=E.hom([z**2],E)
# A_j=sum_{k=0}^5 sigma^k(eta^j) sigma^k(e_S) with full wedge signs.
# Stabilizer acts trivially both on eta and e_S, so sigma cyclically permutes six terms.
coeffs={tuple(r['support']):[]for r in orbit}
for j in range(6):
 for r in orbit:coeffs[tuple(r['support'])].append(E(M[r['k'],j])*r['ordered_sign'])
for j in range(6):
 transported={}
 for s,cs in coeffs.items():t,sgn=action(s,1);transported[t]=sigma(cs[j])*sgn
 assert all(transported[s]==cs[j]for s,cs in coeffs.items())
summary=dict(schema='Theory374PrimitiveCM19SixSupportScalarDescent-v1',status='exact-algebraic-Galois-descent-of-Hodge-support-space',source_freeze=pin(P/'CM19-six-support-descent-source-freeze-v1.json'),primitive_type_input=pin(P/'primitive-CM19-polarization-Hodge-supports-v1.json'),G='C18, sigma(zeta19)=zeta19^2',H_exponents=h,H_order=3,complex_conjugation_exponent=18,H_fixed_subfield=dict(degree=6,generator='eta=zeta19+zeta19^7+zeta19^11',minimal_polynomial=str(mp),minimal_polynomial_coefficients=[str(x)for x in mp.list()],is_CM='complex conjugation exponent18 is not in H; inherited central conjugation fixes the degree3 real subfield'),support_representative=list(S),complete_orbit=orbit,stabilizer=dict(generator_shift=6,ordered_wedge_sign=1),trace_basis=dict(formula='v_j=sum_{k=0}^5 sigma^k(eta^j) sigma^k(e_S), j=0,...,5; sigma acts with the stored full sorted-wedge sign',coefficients_by_support=[dict(support=list(s),coefficients=[str(c)for c in cs])for s,cs in coeffs.items()],full_embedding_matrix_determinant=str(M.det()),independent=True,all_six_sigma_invariance_checks=True,rationality='Galois descent of E-split Hodge tensor space; a complete rational basis under the pinned CM embedding-line realization, not an integral physical Betti marking'),norm_route=dict(question='Construct and compare the degree3 norm/alternating tensor over K=E^H; determine its actual weight3 Hodge types and rational coefficient descent, then seek actual algebraic cycles or a correspondence for the exceptional weight6 space.',first_receiver='Res_K/Q of the determinant of the rank3 E/K weight-one module; exterior product of two scalar conjugates',guards=['K degree6, E/K degree3; actual primitive CM19 type retained','weight3 determinant need not be weight1 or an abelian endomorphism','ordered tensor signs, rational polarizations and coefficient embeddings retained','actual CH3 algebraicity and proper correspondence must be supplied separately'],status='pending-growing-successor-question'),native_integer_period_marking=False,CH3_cycle_produced=False,norm_tensor_construction_claimed=False,standing_target_map_produced=False,all_broader_parents_pending=True,automatic_promotions=0,nativeports=0)
(P/'CM19-six-support-rational-descent-v1.json').write_bytes(canonical(summary)+b'\n');print(json.dumps(dict(status='PASS',degree6_minpoly=str(mp),orbit=6,basis_rank=6,H_order=3)))
