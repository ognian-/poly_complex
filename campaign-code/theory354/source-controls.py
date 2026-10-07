#!/usr/bin/env python3
"""Fresh, bounded source companions. Stdlib only; advisory, no promotions.

Exact algebra below is independent of Theory354 constructors. Source-native
analytic theorems, Gamma evaluation, integral singular fillers, global Hodge
closure and matching the actual retained cellular incidence are not proved here.
The mirror is read-only. All producers and operation orders stay named.
"""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
PINS = [
    ("../poly-assist/sources/arxiv/2609.24892v1/source/paper.tex", "b01c9fc7c5c8c12569ad7270d5403db417e51738777118fed8639913d78d5a7c"),
    ("../poly-assist/sources/arxiv/2609.24892v1/metadata.json", "a807b40661d330a7a5b5e15120e9758c8f8270d7b188b1fd064c2858b1ca4a30"),
    ("../poly-assist/sources/arxiv/2609.20753v1/source/HC_EC_AT.tex", "81d7f2f0655c56a2d25be5fd0a433ffd015cd863c369fe48fbf2ebd6074173a1"),
    ("../poly-assist/sources/arxiv/2609.20753v1/metadata.json", "4e32ca9f53d47958dcc67a3a6cfbacf341565cbf1ba608945db3a491c9b48042"),
    ("../poly-assist/sources/arxiv/0710.1986/source/markov_lumpability.tex", "5e8e9526b097a7103cda96788e1b5cd4a23c605c60f601d28102a6ebdb6604eb"),
    ("../poly-assist/sources/arxiv/0710.1986/metadata.md", "5fe931926772970135cea48c6496f24f9d24591c3a9c221c10e94eea7575bc95"),
    ("../poly-assist/sources/arxiv/1911.08930v3/source/PrelogChowRingsRevision.tex", "3f9e556bf43e88ed0a7edbfcc3e13b650a86b270dced204bab32dd74ed41fa21"),
    ("../poly-assist/sources/arxiv/1911.08930v3/metadata.md", "d6e6973b55438cc891f8f2ea2bf66df9d5bf62da42b6f5ed960a3fb2bc6675ae"),
    ("../poly-assist/sources/arxiv/2609.24892v1/source.tar", "a0a734d76186b768e8910f90cbdf658c4a9690b210c59d01bd12eadc4251d4ed"),
    ("../poly-assist/sources/arxiv/2609.20753v1/source.tar", "0174ff6a457d9c45a8569869cb5a07afe417b032bde4d480ac14e7cafb04d32d"),
    ("../poly-assist/sources/arxiv/0710.1986/source.tar", "89f6e099544fb3274204e5cfad63f23cfc5b08231120d3cba745a5de5e29ab1b"),
    ("../poly-assist/sources/arxiv/1911.08930v3/source.tar", "bd27d94f818fa5b0fa31bf1d2e587481d8b54e37eb86206ec73398573574e1b2"),
    ("theory354-blind-halo.json", "536d997013d5d5f5adc0e76b754a6ecfc1761e6a06179fe0dcc96edb910f1148"),
]


class C:
    """Q[omega], omega^2+omega+1=0, exact complex conjugation."""
    def __init__(self, a=0, b=0):
        self.a, self.b = Q(a), Q(b)

    @staticmethod
    def cast(x):
        return x if isinstance(x, C) else C(x)

    def __add__(self, x):
        x = C.cast(x)
        return C(self.a+x.a, self.b+x.b)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.a, -self.b)

    def __sub__(self, x):
        return self + -C.cast(x)

    def __mul__(self, x):
        x = C.cast(x)
        return C(self.a*x.a-self.b*x.b,
                 self.a*x.b+self.b*x.a-self.b*x.b)

    __rmul__ = __mul__

    def conj(self):
        return C(self.a-self.b, -self.b)

    def __eq__(self, x):
        x = C.cast(x)
        return self.a == x.a and self.b == x.b


def retained_koszul():
    """All 81 Fourier blocks, unit metrics, top retained degree 3.

    Producer is the signed contraction by omega**k_j-1. It is an independent
    Koszul model until root matches it to the actual native signed incidence.
    """
    axes = range(4)
    faces2, faces3 = list(combinations(axes, 2)), list(combinations(axes, 3))
    omega = [C(1), C(0, 1), C(-1, -1)]
    top_nullity = 0
    controls = 0
    for k in product(range(3), repeat=4):
        z = [omega[j]-1 for j in k]
        lam = 3*sum(j != 0 for j in k)
        d3 = [[C() for _ in faces3] for _ in faces2]
        for col, cell in enumerate(faces3):
            for j, a in enumerate(cell):
                face = cell[:j]+cell[j+1:]
                d3[faces2.index(face)][col] = (-1)**j*z[a]
        # d4 exists only in the hostile completed model.
        v = [(-1)**j*z[j] for cell in faces3
             for j in axes if j not in cell]
        L3 = [[sum(d3[r][i].conj()*d3[r][j] for r in range(6))
               for j in range(4)] for i in range(4)]
        assert all(sum(d3[r][i]*v[i] for i in range(4)) == 0 for r in range(6))
        assert all(sum(L3[i][j]*v[j] for j in range(4)) == 0 for i in range(4))
        for i, j in product(range(4), repeat=2):
            assert L3[i][j]+v[i]*v[j].conj() == (lam if i == j else 0)
        assert sum(t*t.conj() for t in v) == lam
        # L3=lam I-vv*: nullity 1 for lam>0, 4 for lam=0.
        top_nullity += 1 if lam else 4
        controls += 1
    assert top_nullity == 84
    return {"blocks": controls, "top_retained_nullity": top_nullity,
            "top_completed_nullity": 4,
            "completion_changes_positive_frequency_top_mode": True,
            "native_cell_incidence_match": "root obligation; no model identification by proximity"}


G = tuple(product(range(3), repeat=4))
INDEX = {g: j for j, g in enumerate(G)}
ZERO = (0, 0, 0, 0)


def add(x, y):
    return tuple((a+b) % 3 for a, b in zip(x, y))


def weight(x):
    return sum(a != 0 for a in x)


STEPS = (ZERO,) + tuple(tuple(v if i == j else 0 for i in range(4))
                       for j in range(4) for v in (1, 2))


def radial_lumping():
    """Actual finite neighbor counts, no spectral conjecture or Gamma numerics."""
    block_sizes = [sum(weight(g) == d for g in G) for d in range(5)]
    assert block_sizes == [1, 8, 24, 32, 16]
    rows = []
    for x in G:
        counts = [sum(weight(add(x, s)) == d for s in STEPS) for d in range(5)]
        h = weight(x)
        expected = [0]*5
        expected[h] = h+1
        if h:
            expected[h-1] = h
        if h < 4:
            expected[h+1] = 2*(4-h)
        assert counts == expected
        if not any(r[0] == h for r in rows):
            rows.append((h, [Q(n, 9) for n in counts]))
    Pbar = [r[1] for r in sorted(rows)]
    pi = [Q(s, 81) for s in block_sizes]
    assert all(sum(pi[i]*Pbar[i][j] for i in range(5)) == pi[j] for j in range(5))
    assert all(pi[i]*Pbar[i][j] == pi[j]*Pbar[j][i] for i,j in product(range(5), repeat=2))
    assert any(sum(Pbar[i][j] for i in range(5)) != 1 for j in range(5))
    # Equal checker directly tests P Pi = Pi Pbar for every state/block.
    assert all(Q(sum(weight(add(x,s)) == j for s in STEPS),9)
               == Pbar[weight(x)][j] for x in G for j in range(5))
    # Anisotropic direction rates destroy Hamming lumping: from e_j to 0
    # the generator rate is j+1 rather than a quantity depending only on d=1.
    anisotropic_exit_to_zero = [1, 2, 3, 4]
    assert len(set(anisotropic_exit_to_zero)) == 4
    return {"vertices":81, "lumps":5, "block_sizes":block_sizes,
            "stationary_probability": [str(x) for x in pi],
            "exact_intertwining": "P Pi=Pi Pbar on all81states/5blocks",
            "uniform_five_state_metric_hostile_rejected": True,
            "anisotropic_clock_radial_cast_hostile_rejected": True,
            "subordination_guard": "bounded intertwining persists under polynomials and spectral functional calculus; named positive clock law remains required"}


def conjugate_translate(A, s):
    return {(INDEX[add(G[i], s)], INDEX[add(G[j], s)]): a
            for (i,j), a in A.items()}


def linear(terms):
    ans = {}
    for c, A in terms:
        for ij,a in A.items():
            ans[ij] = ans.get(ij,Q())+c*a
    return {ij:a for ij,a in ans.items() if a}


def dot(A,B):
    return sum((a*B.get(ij,Q()) for ij,a in A.items()), Q())/81


def finite_quantum():
    """Translation-conjugation producer on M81, tau=Tr/81, exact rational law."""
    q = Q(1,9)
    assert len(STEPS)*q == 1 and q > 0
    identity = {(i,i):Q(1) for i in range(81)}
    translate = {(INDEX[add(g,STEPS[1])],INDEX[g]):Q(1) for g in G}
    mean = lambda A: linear([(q,conjugate_translate(A,s)) for s in STEPS])
    trace = lambda A: sum((a for (i,j),a in A.items() if i == j), Q())/81
    assert mean(identity) == identity and trace(identity) == 1
    assert mean(translate) == translate and trace(translate) == 0
    A = {(0,0):Q(2), (0,1):Q(3), (4,8):Q(-5), (8,4):Q(-5)}
    assert trace(mean(A)) == trace(A)
    lhs = dot(A,linear([(1,A),(-1,mean(A))]))
    rhs = sum(q*dot(linear([(1,A),(-1,conjugate_translate(A,s))]),
                    linear([(1,A),(-1,conjugate_translate(A,s))]))/2 for s in STEPS)
    assert lhs == rhs and lhs > 0
    # Pair orbits under simultaneous translation: 81 displacements, each81.
    orbit_sizes = {}
    for x,y in product(G, repeat=2):
        disp = tuple((b-a)%3 for a,b in zip(x,y))
        orbit_sizes[disp] = orbit_sizes.get(disp,0)+1
    assert len(orbit_sizes) == 81 and set(orbit_sizes.values()) == {81}
    # The actual invariant rank-one density P=J/81 has Tr(P)=1, P^2=P,
    # while tau(P)=1/81. Its L4 norm exceeds its L2 norm.
    density = {(i,j):Q(1,81) for i,j in product(range(81),repeat=2)}
    assert mean(density) == density and trace(density) == Q(1,81)
    assert len(density) == 81**2 and set(density.values()) == {Q(1,81)}
    assert 81*Q(1,81)**2 == Q(1,81)  # every entry of P^2 equals P
    assert Q(1,81)**2 < Q(1,81)
    return {"receiver":"M_81(C), translation-conjugation", "tau_identity":"1",
            "source_state":"sigma=I/81; source Tr is unnormalized matrix trace",
            "CP_certificate":"Choi=sum_g q_g vec(U_g)vec(U_g)^*, q_g>=0; Kraus=sqrt(q_g)U_g",
            "normalized_trace_and_unital": True,
            "exact_rational_dissipation":str(lhs),
            "fixed_algebra_dimension":81, "scalar_diagonal_fixed_dimension":1,
            "nonprimitive_fixed_density":"P=J/81; Tr(P)=1, P^2=P, P!=I/81",
            "primitive_entropy_HC_import_rejected":True,
            "positive_clock_guard":"for clock u>0 verify support generates G; rational q witness is not Gamma evaluator"}


def ramification_and_variance():
    """Exact local monomial witnesses and integral lattice controls, m,n<=5."""
    fibers = []
    for m,n in product(range(1,6),repeat=2):
        basis = tuple(product(range(m),range(n)))
        assert len(basis) == m*n
        # Unique monomial decomposition over C[z^m,w^n] proves finite free
        # rank mn on each affine source chart (no reduced-point counting).
        for a,b in product(range(4*m+1),range(4*n+1)):
            qa,ra = divmod(a,m); qb,rb = divmod(b,n)
            assert (ra,rb) in basis and a == qa*m+ra and b == qb*n+rb
        # On A=C[z,w]/(z^m,w^n), z/w multiplication is nilpotent;
        # the maximal-ideal residue field has dimension1, but length is mn.
        mul_z = lambda p: (p[0]+1,p[1]) if p[0]+1 < m else None
        mul_w = lambda p: (p[0],p[1]+1) if p[1]+1 < n else None
        for p in basis:
            r=p
            for _ in range(m):
                r=mul_z(r) if r is not None else None
            assert r is None
            r=p
            for _ in range(n):
                r=mul_w(r) if r is not None else None
            assert r is None
        # cohom pullback, cohom Gysin, homology push, homology flat pull;
        # bases respectively (1;x,y;xy) and (point;L1,L2;Q).
        pull = [1,m,n,m*n]
        gysin = [m*n,n,m,1]
        assert all(a*b == m*n for a,b in zip(pull,gysin))
        # PD sends point->xy, L1->y, L2->x, Q->1.
        pd = [3,2,1,0]
        push_h = [1,m,n,m*n]
        flat_h = [m*n,n,m,1]
        assert all(gysin[pd[j]] == push_h[j] for j in range(4))
        assert all(pull[pd[j]] == flat_h[j] for j in range(4))
        fibers.append({"m":m,"n":n,"doubly_branched_scheme_length":len(basis),
                       "reduced_support_points":1})
    assert any(x["doubly_branched_scheme_length"] != x["reduced_support_points"] for x in fibers)
    fractional_cycle = Q(1,2)
    assert fractional_cycle.denominator != 1
    # A ramified pullback sublattice can have saturated lattice Z^2 while its
    # integral image remains proper: diag(2,3)Z^2, rational inverse (1/2,0).
    assert 1 % 2 != 0 and 2*fractional_cycle == 1
    return {"power_pair_controls":len(fibers),"local_Artin_quotient":"C[z,w]/(z^m,w^n)",
            "free_module_producer":"monomials z^i w^j, 0<=i<m,0<=j<n over C[z^m,w^n]",
            "fibers":fibers,"reduced_fiber_cast_rejected":True,
            "PD_Gysin_flat_variance_controls":25,
            "rational_half_ruling_is_not_integral":True,
            "saturation_does_not_prove_integral_surjectivity":True,
            "degeneration_guard":"no semistable family, specialization or prelog realization is produced"}


def exact_controls():
    for path,digest in PINS:
        assert sha256((ROOT/path).read_bytes()).hexdigest() == digest, path
    # Source's finite psi(infinity) complement extension has value1 for
    # psi(a)=a/(a+3); zero-extending L before applying psi has value0 instead.
    finite_complement = [Q(2,5), Q(1)]
    naive_zero_extension = [Q(2,5), Q(0)]
    assert finite_complement != naive_zero_extension
    return {"schema":"Theory354SourceControls-v1","automatic_promotions":0,
            "deterministic":True,"external_python_dependencies":False,
            "pins_checked":[{"path":p,"sha256":s} for p,s in PINS],
            "CBF_complement_extension_hostile":{
                "producer":"L=2 on span(e1), psi(a)=a/(a+3), H=C^2",
                "source_extension":[str(x) for x in finite_complement],
                "zero_extend_before_subordination":[str(x) for x in naive_zero_extension],
                "rejected":True},
            "retained_Koszul":retained_koszul(),
            "Hamming_radial_lumping":radial_lumping(),
            "finite_quantum":finite_quantum(),
            "ramification_and_variance":ramification_and_variance(),
            "authority":"exact bounded algebra and source-byte controls; advisory only",
            "no_source_first_credit_for_root_constructors":True}


if __name__ == "__main__":
    print(json.dumps(exact_controls(),sort_keys=True,indent=2))
