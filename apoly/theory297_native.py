"""Exact companions for the Theory297 integral/native/geometric packets.

These finite calculations do not prove source regulator theorems, native
field embeddings, all-arity transfer, or solid continuity. No files are
written by this module; main-agent integration owns publication.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
import hashlib
import json
from pathlib import Path

import sympy as s
import theory296_coherence as c


def work2_checks():
    t, x, y, z, r, v = s.symbols('t x y z r v')
    f = ((t+1)/(t-1))**2
    assert s.cancel(f.subs(t, x/(x-1))/(f.subs(t, x/(x-1))-1)
                    -(2*x-1)**2/(4*x*(x-1))) == 0
    connection = y*z/(y+z-1)
    assert s.cancel(connection.subs(z, (1-y)/(1+y))) == -1
    assert s.limit((1-y)/(1+y), y, s.oo) == -1
    assert s.limit((1-y)/(1+y), y, -1) in (s.oo, -s.oo)
    # Face columns: 1zero,1infinity,2zero,2infinity,3zero,3infinity.
    # Each scalar is multiplicity of the actual remaining point (eta,eta).
    faces = s.Matrix([
        [0, 0, 2, 0, 0, 0],  # C eta
        [0, 0, 0, 0, 2, 0],  # eta C
        [0, 0, 1, 1, 0, 0],  # eta cube eta
        [0, 0, 0, 0, 1, 1],  # eta eta cube
        [0, 0, 0, 1, 0, 1],  # E
    ])
    weights = s.Matrix([[1, 1, -2, -2, 2]])
    assert weights*faces == s.zeros(1, 6)
    projected = s.Matrix([[1, 1, -2, -2, 0]])*faces
    assert list(projected) == [0, 0, 0, -2, 0, -2]
    diagonal = s.expand(4*r*(r-1)*r-(2*r-1)**2)
    assert diagonal == 4*r**3-8*r**2+4*r-1
    assert diagonal.subs(r, 0) and diagonal.subs(r, 1)
    cutpoly = r*r+2*v*r-1
    positive_root = s.sqrt(1+v*v)-v
    assert s.simplify(cutpoly.subs(r, positive_root)) == 0
    assert s.simplify(s.diff(cutpoly, r).subs(r, positive_root)) == 2*s.sqrt(1+v*v)
    # Actual orientation-independent integral target, without a float.
    period = (-2*s.pi*s.I)**(-1)*(2*s.pi*s.I)**2*(-s.pi*s.I)/(2*s.pi*s.I)**2
    assert s.simplify(period) == s.Rational(1, 2)
    assert {Q(sign, 2) % 1 for sign in (-1, 1)} == {Q(1, 2)}
    return {'normalized_face_table': [list(map(int, row)) for row in faces.tolist()],
            'component_weights': [1, 1, -2, -2, 2], 'all_six_faces_zero': True,
            'projected_precycle_infinity_faces': [-2, -2],
            'connection_pullback_verified': True,
            'diagonal_hostile_polynomial': str(diagonal),
            'cut_polynomial': str(cutpoly), 'positive_root': str(positive_root),
            'transversality_derivative': str(2*s.sqrt(1+v*v)),
            'normalized_integral_period': str(period),
            'source_expanded_formula_used': False,
            'current_normalization': 'ordered integral elementary Deligne triples',
            'authority': 'exact symbolic companions to written current derivation'}


def native_receiver(n, lam=s.Integer(1)):
    """Symbolic values forced by alpha(h)=h+lambda, beta(theta)=1-theta.

    The actual automorphism/representation proof is written separately.
    Symbols are not asserted to realize the infinite coefficient fields.
    """
    p, u, sv = s.symbols('p u sv', nonzero=True)
    bv, uv, hv, sval = [], [], [], []
    for i in range(2*n+1):
        j = i//2
        pj = p if j % 2 == 0 else lam-p
        uj = (-1)**j*u
        sj = sv+(j//2)*lam+(p if j % 2 else 0)
        bv.append(pj/uj)
        hv.append(p+2*sv+j*lam)
        uv.append(-uj if i % 2 else uj)
        sval.append(sj+pj if i % 2 else sj)

    def section(values):
        return s.Matrix(2*n+1, 2*n+1, lambda i, j:
                        values[i] if i == j else
                        values[j]-values[j-1] if i < j and j % 2 == 0 else 0)

    B, X = section(bv), section(hv)
    U, S = s.diag(*uv), s.diag(*sval)
    theta = (s.eye(2*n+1)-U)/2
    delta = u*u
    D = (U*B*U/delta-B)/2
    P = (B+D)*U
    return p, u, B, X, U, S, theta, D, P


def is_zero_matrix(a):
    return all(s.cancel(v) == 0 for v in a)


def native_checks():
    rows = []
    for n in range(1, 5):
        p, u, B, X, U, S, theta, D, P = native_receiver(n)
        comm = lambda a, b: a*b-b*a
        K = comm(P, D)
        assert is_zero_matrix(comm(S, D)+P*D)
        assert is_zero_matrix(comm(S, P)-u*u*D*D)
        assert is_zero_matrix(K-comm(theta, B*B))
        defect = comm(S, P*P+u*u*D*D)
        assert is_zero_matrix(defect-u*u*D*comm(D, P))
        assert s.cancel((K**n)[0, 2*n]-((2*p-1)/u)**n) == 0
        if n >= 2:
            assert s.cancel(defect[0, 4]-(1-2*p)) == 0
        rows.append({'level': n, 'K_power_leading': str(s.factor((K**n)[0, 2*n])),
                     'commutator_identity': True, 'differential_defect_identity': True})
    lam = s.symbols('lambda')
    p, u, B, X, U, S, theta, D, P = native_receiver(1, lam)
    polys = []
    for m in range(1, 8):
        km = theta*B**m-B**m*theta
        expected = -u*((p/u-lam/u)**m-(p/u)**m)
        assert s.cancel(km[0, 2]-expected) == 0
        poly = s.Poly(s.expand(expected), lam)
        assert poly.degree() == m
        assert s.cancel(poly.LC()-(-1)**(m+1)*u**(1-m)) == 0
        polys.append({'m': m, 'receiver_polynomial': str(s.factor(expected)),
                      'degree_in_lambda': m, 'leading_coefficient': str(poly.LC())})
    return {'levels': rows, 'conormal_polynomials': polys,
            'authority': 'symbolic checks; actual fields and all-order separation proved in prose',
            'solid_comparison': False, 'joint_PBW': False}


@lru_cache(None)
def faces_of(facets, degree):
    if degree < 0:
        return ()
    return tuple(sorted({a for facet in facets for a in combinations(facet, degree+1)}))


@dataclass(frozen=True)
class GlobalCochain:
    facets: tuple
    degree: int
    values: tuple

    def __post_init__(self):
        if not self.facets or any(tuple(sorted(set(f))) != f for f in self.facets):
            raise ValueError('nonempty increasing facets required')
        if len(self.values) != len(faces_of(self.facets, self.degree)):
            raise ValueError('global cochain grading mismatch')
        object.__setattr__(self, 'values', tuple(c.p.rational(x) for x in self.values))

    def local(self, facet):
        entries = dict(zip(faces_of(self.facets, self.degree), self.values))
        return c.Cochain(len(facet)-1, self.degree, tuple(
            entries[tuple(facet[i] for i in face)]
            for face in c.simplices(len(facet)-1, self.degree)))

    def d(self):
        if self.degree < 0:
            return GlobalCochain(self.facets, self.degree+1,
                                 (Q(0),)*len(faces_of(self.facets, self.degree+1)))
        entries = dict(zip(faces_of(self.facets, self.degree), self.values))
        return GlobalCochain(self.facets, self.degree+1, tuple(
            sum(((-1)**j*entries[face[:j]+face[j+1:]] for j in range(len(face))), Q(0))
            for face in faces_of(self.facets, self.degree+1)))

    def __add__(self, other):
        if (self.facets, self.degree) != (other.facets, other.degree):
            raise ValueError('global receiver mismatch')
        return GlobalCochain(self.facets, self.degree, tuple(a+b for a, b in zip(self.values, other.values)))

    def scale(self, q):
        return GlobalCochain(self.facets, self.degree, tuple(c.p.rational(q)*x for x in self.values))

    def is_zero(self):
        return not any(self.values)


def global_basis(facets, face):
    degree = len(face)-1
    if face not in faces_of(facets, degree):
        raise ValueError('actual simplex of the complex required')
    return GlobalCochain(facets, degree, tuple(Q(a == face) for a in faces_of(facets, degree)))


def global_op(op, *args):
    if not args or len({a.facets for a in args}) != 1:
        raise ValueError('one global ordered receiver required')
    facets = args[0].facets
    outputs = tuple(op(*(a.local(f) for a in args)) for f in facets)
    entries = c.glue_outputs(facets, outputs)
    degree = outputs[0].degree
    return GlobalCochain(facets, degree, tuple(entries[f] for f in faces_of(facets, degree)))


def geometric_lift(*args):
    """An actual compatible piecewise-polynomial differential form tuple."""
    facets = args[0].facets
    out = tuple(c.lift(*(a.local(f) for a in args)) for f in facets)
    check_form_gluing(facets, out)
    return out


def local_lift_residual(args):
    """The full shifted A-infinity equation into polynomial forms."""
    out = -c.lift(*args).d()
    for cut in range(1, len(args)):
        a, b = c.lift(*args[:cut]), c.lift(*args[cut:])
        out = out+(a*b).scale(c.parity_sign(a.degree))
    for size in range(1, len(args)+1):
        for pos in range(len(args)-size+1):
            reduced = args[:pos]+(c.b(*args[pos:pos+size]),)+args[pos+size:]
            out = out-c.lift(*reduced).scale(c.parity_sign(sum(a.degree-1 for a in args[:pos])))
    return out


def check_form_gluing(facets, outputs):
    if len(facets) != len(outputs):
        raise ValueError('one form per facet required')
    for i, left in enumerate(facets):
        for j in range(i+1, len(facets)):
            common = tuple(sorted(set(left) & set(facets[j])))
            if common:
                a = c.form_pullback(outputs[i], tuple(left.index(v) for v in common))
                b = c.form_pullback(outputs[j], tuple(facets[j].index(v) for v in common))
                if a != b:
                    raise ValueError('piecewise-polynomial face mismatch')


def _global_components(a):
    return {face: str(q) for face, q in zip(faces_of(a.facets, a.degree), a.values) if q}


def glued_checks():
    # Boundary of an ordered 4-simplex: five tetrahedra, H^3=Q.
    facets = tuple(combinations(range(5), 4))
    e = lambda face: global_basis(facets, face)
    edge, triangle, top = e((0, 1)), e((0, 1, 2)), e((0, 1, 2, 3))
    packets = ((edge, edge, triangle), (edge, edge, top),
               (e((0, 1)), e((1, 2)), e((2, 3))),
               (e((0,)), e((0, 1)), e((1, 2))))
    rows = []
    for args in packets:
        f = global_op(c.f, *args)
        inv = global_op(c.inverse_f, *args)
        forms = geometric_lift(*args)
        # Both directed identities and both inverses on every real facet.
        for facet in facets:
            local = tuple(a.local(facet) for a in args)
            for reverse in (False, True):
                assert c.morphism_residual(local, reverse).is_zero()
                assert c.composition_residual(local, reverse).is_zero()
            assert c.coderivation_residual(local).is_zero()
            assert not local_lift_residual(local).terms
        rows.append({'input_degrees': [a.degree for a in args],
                     'f_nonzero': {str(k): v for k, v in _global_components(f).items()},
                     'g_nonzero': {str(k): v for k, v in _global_components(inv).items()},
                     'lift_nonzero_facets': [list(facets[i]) for i, a in enumerate(forms) if a.terms],
                     'shared_form_faces_equal': True})
    ftriangle = global_op(c.f, edge, edge, triangle)
    assert _global_components(ftriangle) == {(0, 1, 2): '25/72'}
    ftop = global_op(c.f, edge, edge, top)
    assert _global_components(ftop) == {(0, 1, 2, 3): '1/10'}
    # Global cohomology, not merely a contractible union test.
    dims = [len(faces_of(facets, d)) for d in range(4)]
    ds = []
    for d in range(3):
        ds.append(s.Matrix.hstack(*(s.Matrix(e(face).d().values) for face in faces_of(facets, d))))
    ranks = [a.rank() for a in ds]
    assert all(ds[i+1]*ds[i] == s.zeros(ds[i+1].rows, ds[i].cols) for i in range(2))
    betti = [dims[d]-(ranks[d-1] if d else 0)-(ranks[d] if d < 3 else 0) for d in range(4)]
    assert betti == [1, 0, 0, 1]
    # Shared-triangle corruption must be rejected by the actual gluer.
    outputs = [ftriangle.local(f) for f in facets]
    pos = facets.index((0, 1, 2, 4))
    outputs[pos] = outputs[pos]+c.Cochain(3, 2, (1, 0, 0, 0))
    try:
        c.glue_outputs(facets, outputs)
    except ValueError as exc:
        assert 'mismatch' in str(exc)
    else:
        raise AssertionError('corrupted boundary data accepted')
    # Coefficient-adic jets with genuinely higher data, on every glued facet.
    jet_checks = 0
    for facet in facets:
        local = tuple(a.local(facet) for a in (edge, edge, triangle))
        if any(a.is_zero() for a in local):
            continue
        # The chosen local restrictions are literal basis vectors.
        word = tuple(c.basis(3).index(a) for a in local)
        jets = [{(): Q(1)}, {}, {word: Q(1)}, {}, {}]
        mapped = c.adic_jet(3, jets, len(jets))
        assert c.adic_jet(3, mapped, len(jets), True) == jets
        assert c.adic_jet(3, jets[:3], 3) == mapped[:3]
        jet_checks += 1
    return {'facets': [list(f) for f in facets], 'cell_counts': dims,
            'differential_ranks': ranks, 'rational_betti': betti,
            'higher_packets': rows, 'corrupt_shared_triangle_rejected': True,
            'higher_adic_facet_jets': jet_checks, 'adic_precision': 5,
            'geometric_receiver': 'compatible rational polynomial forms on boundary Delta4',
            'geometric_partial_cochains': False, 'h_equals_1_continuity': False,
            'authority': 'exact finite computations; all-order geometric extension proved in prose'}


def report():
    root = Path(__file__).resolve().parents[1]
    pin_names = ['theory296-successor-seed.md', 'theory296-work2.md',
                 'theory296-work2-source-adapter.md', 'theory296-solid.md',
                 'theory296-coherence.md', 'theory291-solid.md',
                 'apoly/theory296_coherence.py', 'apoly/theory295_coherence.py',
                 'apoly/theory290_coherence.py', 'apoly/theory297_native.py',
                 'apoly/test_theory297_native.py', 'theory297-native-work2.md',
                 'theory297-native-solid.md', 'theory297-native-coherence.md']
    pins = {name: hashlib.sha256((root/name).read_bytes()).hexdigest() for name in pin_names}
    source = Path('/home/ogi-agent/github/poly-assist/sources/arxiv/1805.04646v2/source/sigma18-118.tex')
    return {'schema': 'Theory297NativeAdvisory-v1',
            'baseline': '2f35de45688e7b3626891f539dc7034583c61316',
            'automatic_promotions': 0, 'advisory_only': True,
            'pins': pins,
            'source': {'path': str(source), 'sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
                       'url': 'https://sigma-journal.com/2018/118/sigma18-118.pdf',
                       'version': 'SIGMA14(2018)118; mirrored arXiv1805.04646v2 TeX',
                       'read_only': True, 'post_blind_clearance': True},
            'work2': work2_checks(), 'native': native_checks(), 'glued': glued_checks(),
            'claims_for_main_review': ['literal normalized integral regulator gives exact order two T',
                                       'native commutator law and infinite independent left-L conormal family',
                                       'geometric piecewise-polynomial h-adic receiver on a glued S3'],
            'nonclaims': ['full integral cubical/simplicial product square', 'full native PBW or solid receiver',
                          'analytic h=1 specialization', 'formal kernel verification']}


if __name__ == '__main__':
    print(json.dumps(report(), sort_keys=True, indent=2))
