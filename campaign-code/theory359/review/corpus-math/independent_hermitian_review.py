"""Independent projective-point/incidence reconstruction; no producer imports.

Finite arithmetic tables are constructed by Sage GF(4). The census is from
point incidence, unlike the producer's Grassmannian RREF scan. Plane pairings
come from numbers of common projective points, not stacked matrix ranks.
"""
from pathlib import Path
from itertools import product
from collections import Counter
import hashlib, json, time
from sage.all import GF, ZZ, QQ, matrix, vector, prod

D = Path(__file__).resolve().parent
INPUT = D.parent.parent / 'corpus'
t0 = time.time()
F = GF(4, name='b')
elts = [F(0), F(1), F.gen(), F.gen()+1]
code = {x:i for i,x in enumerate(elts)}
add = [[code[x+y] for y in elts] for x in elts]
mul = [[code[x*y] for y in elts] for x in elts]
inv = [0] + [code[x**(-1)] for x in elts[1:]]
conj = [code[x**2] for x in elts]

def hp(x,y):
    z = 0
    for a,b in zip(x,y):
        z = add[z][mul[a][conj[b]]]
    return z

def normalize(v):
    leading = next(x for x in v if x)
    return tuple(mul[x][inv[leading]] for x in v)

points = []
all_projective_count = 0
for lead in range(6):
    for tail in product(range(4), repeat=5-lead):
        v = (0,)*lead+(1,)+tail
        all_projective_count += 1
        if hp(v,v) == 0:
            points.append(v)
assert all_projective_count == 1365
assert len(points) == 693
lookup = {v:i for i,v in enumerate(points)}

# Orthogonal projective points give a line; each line appears ten times.
adjacency = [0]*len(points)
line_pairs = {}
orthogonal_distinct_pair_count = 0
for i,p in enumerate(points):
    for j in range(i,len(points)):
        q = points[j]
        if hp(p,q) != 0:
            continue
        adjacency[i] |= 1 << j
        adjacency[j] |= 1 << i
        if i == j:
            continue
        orthogonal_distinct_pair_count += 1
        line = 1 << j
        for c in range(4):
            v = normalize(tuple(add[a][mul[c][b]] for a,b in zip(p,q)))
            line |= 1 << lookup[v]
        assert line.bit_count() == 5
        line_pairs.setdefault(line,(i,j))
assert len(line_pairs) == 6237
assert orthogonal_distinct_pair_count == 10*6237

# For a line L and p in L^perp\L, L+<p> is totally isotropic. Twenty-one
# choices of L and sixteen p on the resulting plane produce each plane.
plane_multiplicity = Counter()
for line,(i,j) in line_pairs.items():
    remaining = (adjacency[i] & adjacency[j]) & ~line
    while remaining:
        bit = remaining & -remaining
        remaining -= bit
        k = bit.bit_length()-1
        p,q,r = points[i],points[j],points[k]
        plane = line
        for a,b in product(range(4),repeat=2):
            v = normalize(tuple(add[z][add[mul[a][x]][mul[b][y]]]
                                for x,y,z in zip(p,q,r)))
            plane |= 1 << lookup[v]
        assert plane.bit_count() == 21
        plane_multiplicity[plane] += 1
planes = sorted(plane_multiplicity)
assert len(planes) == 891
assert set(plane_multiplicity.values()) == {21*16}
print('Independent incidence census:',len(points),'points;',len(line_pairs),
      'lines;',len(planes),'planes; seconds',round(time.time()-t0,2),flush=True)

point_plane_counts = [sum((P>>i)&1 for P in planes) for i in range(len(points))]
assert set(point_plane_counts) == {27}
line_plane_counts = [sum((L&P)==L for P in planes) for L in line_pairs]
assert set(line_plane_counts) == {3}
gaussian_grassmannian = prod((4**(6-i)-1)//1 for i in range(3)) // prod(4**(3-i)-1 for i in range(3))
assert gaussian_grassmannian == 376805

# Reconstruct the producer's actual subspace identities using point spans;
# only these marked identities, not any producer matrix computation, enter.
producer = json.loads((INPUT/'hermitian-fourfold.json').read_text())
coordinates = json.loads((INPUT/'hermitian-all-plane-coordinates.json').read_text())
def row_span_points(A):
    out = 0
    for coeff in product(range(4),repeat=3):
        if coeff == (0,0,0):
            continue
        v = tuple(add[add[mul[coeff[0]][A[0][j]]][mul[coeff[1]][A[1][j]]]][mul[coeff[2]][A[2][j]]]
                  for j in range(6))
        out |= 1 << lookup[normalize(v)]
    assert out.bit_count() == 21
    return out
producer_planes = [row_span_points(A) for A in producer['literal_planes']]
assert len(set(producer_planes)) == 891
assert set(producer_planes) == set(planes)
basis = [producer_planes[i] for i in producer['chosen_gram_indices']]
ip_lookup = {0:0,1:1,5:-1,21:3}
def ip(P,Q):
    return ip_lookup[(P&Q).bit_count()]
G = matrix(ZZ,[[ip(P,Q) for Q in basis] for P in basis])
assert list(map(list,G.rows())) == producer['integral_intersection_gram']
assert G.det() == 4 and G.rank() == 23
assert list(G.elementary_divisors()) == [1]*21+[2,2]
C = matrix(QQ,[[ip(P,Q) for Q in basis] for P in producer_planes])*G.inverse()
assert all(c.denominator()==1 for c in C.list())
assert list(map(list,C.rows())) == [[QQ(a)/QQ(b) for a,b in row] for row in coordinates['coordinates']]
C = matrix(ZZ,C)
assert list(C.transpose().elementary_divisors()) == [1]*23
reconstructed = C*G*C.transpose()
pair_histogram = Counter()
residual_count = 0
for i,P in enumerate(producer_planes):
    for j,Q in enumerate(producer_planes):
        value = ip(P,Q)
        pair_histogram[value] += 1
        residual_count += reconstructed[i,j] != value
assert residual_count == 0
full_G = reconstructed
assert full_G.rank() == 23
assert set(full_G.diagonal()) == {3}

# Every two-torsion discriminant class is represented by v/2, with
# v mod 2 in ker G mod 2. Examine the bilinear form; this neither produces
# an algebraic cycle nor proves an ambient numerical saturation.
K = matrix(GF(2),G).right_kernel().basis_matrix()
disc_classes = []
for cs in product(range(2),repeat=K.nrows()):
    if not any(cs):
        continue
    v = vector(ZZ,list(vector(GF(2),cs)*K))
    x = vector(QQ,[a/2 for a in v])
    assert all(z.denominator()==1 for z in G*x)
    square = x*G*x
    disc_classes.append({'binary_lift':list(map(int,v)),
                         'square':str(square),
                         'self_pairing_mod_Z':str(square-square.floor()),
                         'integral_index_two_overlattice_allowed_by_pairing':bool(square.denominator()==1)})

# Smooth-hypersurface Euler derivation is arithmetic/combinatorial; using it
# as an l-adic Betti bound additionally requires weak Lefschetz and GB or a
# smooth proper characteristic-zero lift and proper smooth base change.
chern_h4 = sum(ZZ(6).binomial(i)*(-3)**(4-i) for i in range(5))
euler = 3*chern_h4
b4 = euler-4
assert (chern_h4,euler,b4)==(9,27,23)
out = {
 'schema':'Theory359IndependentHermitianIncidenceReview-v1',
 'method':'Sage GF4 tables; projective points, orthogonal lines, and planes; common-point intersection pairing; full coordinate Gram residual',
 'automatic_promotions':0,
 'receiver':'smooth sum Zi^3=0 in P5 over F4; geometric characteristic 2',
 'input_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [INPUT/'hermitian-fourfold.json',INPUT/'hermitian-all-plane-coordinates.json']},
 'all_projective_points':all_projective_count,
 'isotropic_points':len(points),
 'isotropic_lines':len(line_pairs),
 'orthogonal_distinct_point_pairs':orthogonal_distinct_pair_count,
 'isotropic_planes':len(planes),
 'line_point_plane_construction_multiplicity':21*16,
 'planes_through_each_point':27,
 'planes_through_each_line':3,
 'gaussian_Gr3_6_F4':int(gaussian_grassmannian),
 'all_producer_plane_pointsets_equal_independent_census':True,
 'selected_gram_rank':int(G.rank()),
 'selected_gram_determinant':int(G.det()),
 'selected_gram_smith':list(map(int,G.elementary_divisors())),
 'coordinate_denominator':1,
 'all_coordinate_smith':list(map(int,C.transpose().elementary_divisors())),
 'all_coordinates_equal_producer':True,
 'checked_ordered_plane_pairs':len(planes)**2,
 'full_gram_coordinate_residual_count':int(residual_count),
 'full_gram_rank':int(full_G.rank()),
 'ordered_pair_intersection_histogram':{str(k):v for k,v in sorted(pair_histogram.items())},
 'discriminant_group':'(Z/2)^2',
 'nonzero_discriminant_classes':disc_classes,
 'possible_same_rank_integral_numerical_overlattice_indices':[1,2],
 'chern_h4_coefficient':int(chern_h4),
 'smooth_cubic_fourfold_euler_characteristic':int(euler),
 'middle_Betti_given_standard_comparison_premises':int(b4),
 'comparison_premises':['smooth degree-three cubic lifts to characteristic zero over W(F4)',
                        'proper smooth base change for ell != 2',
                        'weak Lefschetz / hypersurface Gauss-Bonnet'],
 'nonclaims':['Abstract integral overlattice classes do not supply algebraic cycles',
              'Finite characteristic receiver does not solve characteristic-zero Hodge',
              'Numerical lattice saturation is not established',
              'Prime-two cohomology realization requires separate theory',
              'Full cycle lattice modulo rational equivalence is not computed'],
 'elapsed_seconds':round(time.time()-t0,3)
}
(D/'hermitian-independent-receipt.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('Gram rank23, det4, 793881 pair residuals zero; elapsed',round(time.time()-t0,2),flush=True)
