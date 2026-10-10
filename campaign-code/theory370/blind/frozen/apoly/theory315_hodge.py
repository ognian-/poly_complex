"""Exact supplied-map certificates and a complete bounded degree-three locus.

Geometry/degree arguments are in theory315-hodge.md. Polynomial checks are
not a proof of arbitrary Hodge realization. No strings are evaluated as code.
"""
from functools import lru_cache
from copy import deepcopy
from hashlib import sha256
from itertools import product
import json
import re

from sage.all import QQ, PolynomialRing, NumberField, matrix, identity_matrix, zero_matrix


BASELINE = "6ad629b9e1cdc4e23a3ef273299922ff79f950f2"
RECEIVER = "native-N2222-supplied-isogeny-maps"
FIELDS = {"field_modulus", "u", "x_numerator", "x_denominator",
          "y_numerator", "y_denominator", "target_coefficients", "degree",
          "differential_scalar", "kernel_polynomial"}
R = PolynomialRing(QQ, "r")
r = R.gen()
F2 = 9*r**2+30*r-2
F4 = 43659*r**4+284256*r**3+504576*r**2+270336*r-16384


def rational(value):
    if type(value) is not str or not re.fullmatch(r"-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?", value):
        raise ValueError("canonical rational strings, not floats or booleans, required")
    out = QQ(value)
    if str(out) != value:
        raise ValueError("noncanonical rational string")
    return out


def field_from_modulus(data):
    if type(data) is not list or len(data) > 9:
        raise ValueError("rational field or irreducible field of degree at most8 required")
    if data == []:
        return QQ, None, 1
    p = R([rational(c) for c in data])
    if p.degree() < 2 or p.degree()+1 != len(data) or not p.is_monic() or not p.is_irreducible():
        raise ValueError("canonical monic irreducible field polynomial required")
    K = NumberField(p, "rho")
    return K, K.gen(), p.degree()


def element(data, K, n):
    if type(data) is not list or len(data) != n:
        raise ValueError("exact field-coordinate vector required")
    v = [rational(c) for c in data]
    return K(v[0]) if K is QQ else K(v)


def polynomial(data, ring, K, n, max_degree=6):
    if type(data) is not list or not data or len(data) > max_degree+1:
        raise ValueError("bounded nonempty polynomial coefficient list required")
    p = ring([element(c, K, n) for c in data])
    if len(data) > 1 and p.degree()+1 != len(data):
        raise ValueError("trailing zero coefficients forbidden")
    return p


def coordinates(x, K, n):
    v = [K(x)] if K is QQ else list(K(x))
    return [str(c) for c in v] + ["0"]*(n-len(v))


def poly_coordinates(p, K, n):
    return [coordinates(c, K, n) for c in p.list()] or [["0"]*n]


def certificate(kind="degree3-quadratic"):
    """Supply all coordinate polynomials, not merely a root or j label.

    Each irreducible field packet is a symbolic family over all its labelled
    embeddings into C; actual complex numeric inputs are not silently accepted.
    """
    if kind == "degree1-old":
        K, rho, n, modulus = QQ, None, 1, []
        u = QQ(7)/9
    elif kind == "degree2-new":
        modulus = [str(c) for c in (r*r-2).list()]
        K, rho, n = field_from_modulus(modulus)
        e = (-40+32*rho)/21
        u = (-57-352*rho)/441
    elif kind in ("degree3-quadratic", "degree3-quartic"):
        p = F2 if kind.endswith("quadratic") else F4
        modulus = [str(c) for c in p.monic().list()]
        K, rho, n = field_from_modulus(modulus)
        u = -7*(135*rho**3+1080*rho**2+1800*rho+544)/(216*(21*rho+20))
    else:
        raise ValueError("unknown example; supply an actual certificate to validate_map")
    S = PolynomialRing(K, "x")
    x = S.gen()
    f = x**3+8*x*x+8*(1+u)*x
    if kind == "degree1-old":
        V, target, degree, kernel = S.fraction_field()(x), [K(8), 8*(1+u), K(0)], 1, S(1)
    elif kind == "degree2-new":
        A, B = 3*e+8, 2*e*(e+4)
        V = (x-e)+A+B/(x-e)
        target, degree, kernel = [-2*A, A*A-4*B, K(0)], 2, x-e
    else:
        A, B = 2*f.derivative()(rho), 4*f(rho)
        V = x+A/(x-rho)+B/(x-rho)**2
        target = [K(8), 8*(1+u)-5*A, -32*A-7*(rho*A+B)]
        degree, kernel = 3, x-rho
    W = V.derivative()
    return {
        "field_modulus": modulus, "u": coordinates(u, K, n),
        "x_numerator": poly_coordinates(V.numerator(), K, n),
        "x_denominator": poly_coordinates(V.denominator(), K, n),
        "y_numerator": poly_coordinates(W.numerator(), K, n),
        "y_denominator": poly_coordinates(W.denominator(), K, n),
        "target_coefficients": [coordinates(c, K, n) for c in target],
        "degree": degree, "differential_scalar": coordinates(K(1), K, n),
        "kernel_polynomial": poly_coordinates(kernel, K, n),
    }


def validate_map(packet):
    if type(packet) is not dict or set(packet) != FIELDS:
        raise ValueError("exact supplied-map certificate fields required")
    d = packet["degree"]
    if type(d) is not int or d not in (1, 2, 3):
        raise ValueError("exact integer map degree1,2,3 required")
    K, rho, n = field_from_modulus(packet["field_modulus"])
    S = PolynomialRing(K, "x")
    x = S.gen()
    u = element(packet["u"], K, n)
    if u in (0, 1, -1):
        raise ValueError("smooth nonzero normalized varying family required")
    f = x**3+8*x*x+8*(1+u)*x
    polys = [polynomial(packet[key], S, K, n) for key in
             ("x_numerator", "x_denominator", "y_numerator", "y_denominator")]
    pn, pd, wn, wd = polys
    if pd == 0 or wd == 0 or not pn.gcd(pd).is_constant() or not wn.gcd(wd).is_constant():
        raise ValueError("nonzero denominators and reduced maps required")
    V, W = pn/pd, wn/wd
    if max(pn.degree(), pd.degree()) != d or pn.degree() != pd.degree()+1:
        raise ValueError("claimed degree or origin/pole normalization fails")
    lam = element(packet["differential_scalar"], K, n)
    if lam == 0 or V.derivative() != lam*W:
        raise ValueError("supplied nonzero differential certificate fails")
    tc = packet["target_coefficients"]
    if type(tc) is not list or len(tc) != 3:
        raise ValueError("three target cubic coefficients required")
    a, b, c = [element(z, K, n) for z in tc]
    if W*W*f != V**3+a*V**2+b*V+c:
        raise ValueError("literal rational-function target identity fails")
    p, q = b-a*a/3, c-a*b/3+2*a**3/27
    if q != 0 or p == 0:
        raise ValueError("target must be smooth and have the supplied Ei normalization")
    ker = polynomial(packet["kernel_polynomial"], S, K, n, max_degree=1)
    if not ker.is_monic():
        raise ValueError("monic finite kernel support required")
    if d == 1:
        good = ker == 1 and pd.degree() == 0
    elif d == 2:
        good = ker.degree() == 1 and pd.monic() == ker and f % ker == 0
    else:
        good = ker.degree() == 1 and pd.monic() == ker**2 and f.gcd(ker) == 1
        root = -ker[0]
        good = good and 3*root**4+32*root**3+48*(1+u)*root**2-64*(1+u)**2 == 0
    if not good:
        raise ValueError("kernel divisor certificate fails")
    digest = sha256(json.dumps(packet, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    return {
        "output_kind": "CheckedFiniteMapToEi", "certificate_sha256": digest,
        "map_degree": d, "field_degree": int(n), "map_identity_checked": True,
        "differential_checked": True, "kernel_checked": True,
        "source_parameter_square": coordinates(4*u*u/(u*u-1), K, n),
        "target_scale_square": coordinates(-p, K, n),
        "target_adapter": "k^2=-p,l^2=k,h^2=2;x0=(z+a/3)/k;y0=Y/(k*l);q=y0/(h*x0);R=x0-q^2",
        "differential": "b*(dq/R)=(lambda*l/h) dx/y; dx/y=sqrt(c) dX_J/Y_J",
        "kernel_scope": "finite support plus source infinity; pole divisor certifies degree",
        "symbolic_labelled_embeddings_only": True, "automatic_promotions": 0,
    }


@lru_cache(maxsize=9, typed=True)
def tensor_audit(ds, dt):
    if type(ds) is not int or type(dt) is not int or ds not in (1, 2, 3) or dt not in (1, 2, 3):
        raise ValueError("validated small map degrees required")
    J = matrix(QQ, [[0, 1], [-1, 0]])
    I2, I4 = identity_matrix(QQ, 2), identity_matrix(QQ, 4)
    kron = lambda *v: v[0] if len(v) == 1 else v[0].tensor_product(kron(*v[1:]))
    L = 32*matrix(QQ, [[1, 0], [0, 1], [0, 1], [-1, 0]])
    total = -kron(16*ds*kron(J, I2), 16*dt*kron(J, I2), I2)
    D = kron(I2, J)
    Ks, Kt = kron(D, I4, J), kron(I4, D, J)
    P = sum((Ks**i for i in range(4)), zero_matrix(QQ, 32))/4
    P *= sum((Kt**i for i in range(4)), zero_matrix(QQ, 32))/4
    assert P*P == P and P.rank() == 8 and P.transpose()*total == total*P
    g = kron(I4, I4, J)
    vectors = {}
    for i, j in product(range(2), repeat=2):
        seed = zero_matrix(QQ, 32, 1)
        for a, b, z in product(range(2), repeat=3):
            seed[((2*a+i)*4+(2*b+j))*2+z, 0] = L[2*a+b, z]
        vectors[i, j] = P*seed
    Z = vectors[0, 0]
    basis = Z.augment(g*Z)
    gram = basis.transpose()*total*basis/64
    assert gram == 4096*ds*dt*I2
    assert vectors[1, 0] == g*Z and vectors[0, 1] == g*Z and vectors[1, 1] == -Z
    return {"K_rank": 8, "cycle_rank": 2, "native_degree": 64,
            "native_gram": [[int(z) for z in row] for row in gram.rows()],
            "curve_channel_traces": [16*ds, 16*dt],
            "cup_dual_multiplier": str(QQ(1)/(4096*ds*dt)),
            "eight_translates_rank": 2, "ranks_not_added_across_fibres": True}


def receive_packet(packet):
    fields = {"coefficient", "receiver", "beta", "left_map", "right_map",
              "left_channel", "right_channel", "native_degree"}
    if type(packet) is not dict or set(packet) != fields:
        raise ValueError("exact native supplied-map transport fields required")
    if packet["coefficient"] != "Q" or packet["receiver"] != RECEIVER:
        raise ValueError("Q-cycle same native N2222 receiver required")
    beta = packet["beta"]
    if type(beta) is not list or len(beta) != 4 or any(type(i) is not int for i in beta) or beta not in ([2]*4, [6]*4):
        raise ValueError("literal N2222 surface orbit required")
    if any(packet[k] not in ("plus", "minus") for k in ("left_channel", "right_channel")):
        raise ValueError("both actual varying channels must be available")
    if type(packet["native_degree"]) is not int or packet["native_degree"] != 64:
        raise ValueError("native push-pull degree is64")
    left, right = validate_map(packet["left_map"]), validate_map(packet["right_map"])
    return {
        "output_kind": "NativeCertificateParametricNonTateCycleRecipe",
        "receiver": RECEIVER, "coefficient": "Q", "checked_maps": [left, right],
        "input": deepcopy(packet), "beta": list(beta),
        "channels": [packet["left_channel"], packet["right_channel"]],
        "input_sha256": sha256(json.dumps(packet, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
        "normalization": deepcopy(tensor_audit(left["map_degree"], right["map_degree"])),
        "cycle": "C_ij=(1/64)Gamma_Psi,* K_average(e_s^i x e_t^j x id_T)^*Theta_N; i,j=channels",
        "root_cover": "independent labelled roots for each map and common Ei target; no generator descent",
        "receiver_rank": 8, "middle_Hodge_rank": 2, "cycle_rank": 2,
        "new_uniform_rank": 0, "unchanged_uniform10635_complement4072": True,
        "automatic_promotions": 0,
    }


def example_packet(left="degree1-old", right="degree3-quadratic"):
    return {"coefficient": "Q", "receiver": RECEIVER, "beta": [2]*4,
            "left_map": certificate(left), "right_map": certificate(right),
            "left_channel": "plus", "right_channel": "minus", "native_degree": 64}


def universal_three_identity_audit():
    S = PolynomialRing(QQ, names=("x", "r", "u"))
    x, rr, u = S.gens()
    f = x**3+8*x*x+8*(1+u)*x
    fr = rr**3+8*rr*rr+8*(1+u)*rr
    A, B = 6*rr*rr+32*rr+16*(1+u), 4*fr
    V = x+A/(x-rr)+B/(x-rr)**2
    bp, cp = 8*(1+u)-5*A, -32*A-7*(rr*A+B)
    psi = 3*rr**4+32*rr**3+48*(1+u)*rr**2-64*(1+u)**2
    H = 3*x**3-9*rr*x*x+(3*rr*rr-32*rr-16*u-16)*x-3*rr**3-16*rr*rr-32*rr*(u+1)
    assert V.derivative(x)**2*f-(V**3+8*V**2+bp*V+cp) == -2*psi*H/(x-rr)**4
    assert (3*rr*rr+16*rr+8*(1+u))**2-4*fr*(8+3*rr) == -psi
    return {"universal_map_residual": "-2 psi3 H/(x-r)^4",
            "kernel_doubling_residual": "f'(r)^2-4 f(r)(8+3r)=-psi3",
            "coefficient_checks_exact": True}


def finite_audit():
    S = PolynomialRing(QQ, names=("r", "u"))
    rr, u = S.gens()
    psi = 3*rr**4+32*rr**3+48*(1+u)*rr**2-64*(1+u)**2
    c6half = 945*rr**3+7560*rr**2+4536*rr*u+12600*rr+4320*u+3808
    G = (48*u*u-49)*(2614689*u**4+3205188*u**3+1178886*u*u-3237948*u-3760799)
    assert psi.resultant(c6half, rr) == -20639121408*G
    assert psi.resultant(c6half, u) == -512*(9*rr**2+30*rr-2)*(43659*rr**4+284256*rr**3+504576*rr**2+270336*rr-16384)
    F = F2*F4
    assert F.is_squarefree() and F2.is_irreducible() and F4.is_irreducible()
    denom = 216*(21*r+20)
    numer = -7*(135*r**3+1080*r**2+1800*r+544)
    assert F.gcd(denom) == 1
    # Every exceptional input numerator is coprime to the complete kernel locus.
    Ffield = R.fraction_field()
    uv = Ffield(numer)/denom
    assert 3*r**4+32*r**3+48*(1+uv)*r*r-64*(1+uv)**2 == -8*F/(729*(21*r+20)**2)
    assert numer(-QQ(20)/21) != 0
    fr = r**3+8*r*r+8*(1+uv)*r
    bp = -30*r*r-160*r-72*(1+uv)
    exceptional = [uv, uv-1, uv+1, fr, bp-QQ(64)/3]
    assert all(F.gcd(z.numerator()).degree() == 0 for z in exceptional)
    U = PolynomialRing(QQ, "u")
    uu = U.gen()
    Gu = (48*uu*uu-49)*(2614689*uu**4+3205188*uu**3+1178886*uu*uu-3237948*uu-3760799)
    old = (9*uu-7)*(9*uu+7)*(3969*uu*uu+1026*uu-4991)
    assert Gu.is_squarefree() and Gu.gcd(old) == 1
    T = PolynomialRing(QQ, names=("u", "v"))
    tu, v = T.gens()
    Gt = (48*tu*tu-49)*(2614689*tu**4+3205188*tu**3+1178886*tu*tu-3237948*tu-3760799)
    H = 4096*v**4+9828141056*v**3+1830438125952*v**2-9305755660768*v+14143609118401
    assert Gt.resultant((tu*tu-1)*v-4*tu*tu, tu) == 256*(v-196)**2*H
    Vring = PolynomialRing(QQ, "v")
    vv = Vring.gen()
    Hv = 4096*vv**4+9828141056*vv**3+1830438125952*vv**2-9305755660768*vv+14143609118401
    assert Hv.is_squarefree() and Hv(196) != 0
    assert ((vv-196)*Hv).gcd(vv*(vv-4)*(8*vv+49)*(512*vv*vv+2287232*vv-24910081)) == 1
    # The unique projective boundary point [r:u:w]=[0:1:0] has length6.
    L = PolynomialRing(QQ, names=("R", "W"), order="lex")
    z, w = L.gens()
    ph = 3*z**4+32*z**3*w+48*z*z*w*w+48*z*z*w-64*w*w-128*w**3-64*w**4
    ch = 945*z**3+7560*z*z*w+4536*z*w+12600*z*w*w+4320*w*w+3808*w**3
    assert ph.resultant(ch, z) == -20639121408*w**6*(49*w*w-48)*(3760799*w**4+3237948*w**3-1178886*w*w-3205188*w-2614689)
    expected = [z**3+QQ(24)/5*z*w+QQ(416)/21*w*w,
                z*z*w-QQ(40)/21*w*w, z*w*w, w**3]
    local = L.ideal([ph, ch, w**6])
    assert list(local.groebner_basis()) == expected
    assert local.vector_space_dimension() == 6
    return {"schema": "Theory315BoundedMapCompleteness-v1", "automatic_promotions": 0,
            "kernel_polynomial": str(F), "kernel_components": [str(F2), str(F4)],
            "u_of_r": str(uv), "u_locus": str(Gu),
            "affine_solution_count": 6, "affine_solutions_reduced": True,
            "u_branch_count": 6, "base_square_support_count": 5,
            "base_square_196_multiplicity": 2, "base_square_other_factor": str(H),
            "base_multiplicity_meaning": "two distinct u labels, not nonreduced affine solutions",
            "projective_bezout_total": 12, "infinity_support_count": 1,
            "infinity_local_length": 6, "infinity_standard_monomials": ["1", "R", "R^2", "W", "R W", "W^2"],
            "infinity_groebner_basis": [str(q) for q in expected],
            "exceptional_factors_checked": ["21r+20", "u", "u-1", "u+1", "f(r)", "target depressed p"],
            "old_degree1_degree2_u_loci_disjoint": True,
            "scope": "degree3 elliptic isogenies Ju to Ei up to target translation/isomorphism; normalized kernel-coordinate census",
            "not_all_degrees_or_all_algebraic_cycles": True}


def evidence():
    kinds = ("degree1-old", "degree2-new", "degree3-quadratic", "degree3-quartic")
    return {"schema": "Theory315CertificateParametricHodge-v1", "baseline": BASELINE,
            "automatic_promotions": 0, "certificates": {k: certificate(k) for k in kinds},
            "universal_identity": universal_three_identity_audit(),
            "checks": {k: validate_map(certificate(k)) for k in kinds},
            "mixed_1_3": receive_packet(example_packet()),
            "mixed_2_3": receive_packet(example_packet("degree2-new", "degree3-quartic")),
            "finite": finite_audit(), "hard_benchmark_discharges": 0}


if __name__ == "__main__":
    print(json.dumps(evidence(), indent=2))
