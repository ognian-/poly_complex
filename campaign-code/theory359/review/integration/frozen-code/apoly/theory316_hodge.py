"""Literal common-field/root descent for actual normalized elliptic cycles.

The receiver is J_u x J_v x T, not the inherited native quotient X_s,t.
All cycle-class descent conclusions use the geometry in theory316-hodge.md;
field arithmetic alone does not prove a Hodge conjecture or Chow equality.
"""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json

from sage.all import QQ, NumberField, PolynomialRing, matrix, vector, identity_matrix

import theory315_hodge as old


BASELINE = "09d57415f6b1b75cc084197b85fd40bf785db37b"
RECEIVER = "normalized-elliptic-N2222-common-field-descent"
FIELDS = {"coefficient", "receiver", "base_modulus", "base_zeta8",
          "extension_modulus", "base_generator_image", "automorphism_images",
          "left_map", "right_map", "left_field_generator", "right_field_generator",
          "left_normalization_root", "right_normalization_root", "combination"}
R = PolynomialRing(QQ, "t")


def _literal_budget(value, depth=0, counter=None):
    """Reject aliases, nonliteral payloads and unbounded arithmetic requests."""
    if counter is None:
        counter = [0]
    counter[0] += 1
    if counter[0] > 12000 or depth > 10:
        raise ValueError("literal packet node/depth budget exceeded")
    if type(value) is dict:
        if any(type(k) is not str for k in value):
            raise ValueError("literal string dictionary keys required")
        for v in value.values():
            _literal_budget(v, depth+1, counter)
    elif type(value) is list:
        if len(value) > 256:
            raise ValueError("literal list budget exceeded")
        for v in value:
            _literal_budget(v, depth+1, counter)
    elif type(value) is str:
        if len(value) > 320:
            raise ValueError("literal coefficient string budget exceeded")
    elif type(value) is int:
        if abs(value) > 32:
            raise ValueError("integer metadata budget exceeded")
    else:
        raise ValueError("only canonical literal lists/dicts/strings/integers allowed")


def _field(data, name, cap):
    if type(data) is not list or not 3 <= len(data) <= cap+1:
        raise ValueError("bounded absolute number-field polynomial required")
    p = R([old.rational(x) for x in data])
    if p.degree()+1 != len(data) or not p.is_monic() or not p.is_irreducible():
        raise ValueError("canonical monic irreducible absolute field required")
    return NumberField(p, name)


def _element(data, K):
    return old.element(data, K, int(K.degree()))


def _coords(x, K):
    return old.coordinates(x, K, int(K.degree()))


def _rf_data(v, L):
    return {"numerator": old.poly_coordinates(v.numerator(), L, int(L.degree())),
            "denominator": old.poly_coordinates(v.denominator(), L, int(L.degree()))}


def _embed_map(raw, generator_data, B, L, inclusion):
    checked = old.validate_map(raw)
    K, _, n = old.field_from_modulus(raw["field_modulus"])
    image = _element(generator_data, B)
    if K is QQ:
        if image != 0:
            raise ValueError("rational source-field generator must be zero")
        embed = lambda a: L(QQ(a))
    else:
        if R([old.rational(v) for v in raw["field_modulus"]])(image) != 0:
            raise ValueError("source map field does not embed in declared base")
        field_map = K.hom([image], B)
        embed = lambda a: inclusion(field_map(a))
    S = PolynomialRing(L, "x")
    x = S.gen()
    def el(v):
        return embed(old.element(v, K, n))
    def poly(v):
        return S([el(c) for c in v])
    V = poly(raw["x_numerator"])/poly(raw["x_denominator"])
    W = poly(raw["y_numerator"])/poly(raw["y_denominator"])
    u = el(raw["u"])
    a, b, c = map(el, raw["target_coefficients"])
    lam = el(raw["differential_scalar"])
    f = x**3+8*x*x+8*(1+u)*x
    p = b-a*a/3
    if c-a*b/3+2*a**3/27 != 0 or W*W*f != V**3+a*V**2+b*V+c:
        raise ValueError("embedded actual quotient identity fails")
    return {"checked": checked, "ring": S, "u": u, "f": f,
            "V": V, "W": W, "a": a, "p": p, "lambda": lam}


def _normalization(m, ell, h, L):
    if ell == 0 or ell**4 != -m["p"]:
        raise ValueError("normalization root must satisfy ell^4=-p")
    D = m["V"]+m["a"]/3
    Q = m["W"]/(h*ell*D)
    E = (D*D-m["p"])/(2*ell*ell*D)
    f = m["f"]
    if E*E-1-f*f*Q**4 != 0:
        raise ValueError("actual quartic map identity fails")
    if (f*Q.derivative()+f.derivative()*Q/2)/E != m["lambda"]*ell/h:
        raise ValueError("actual quartic differential identity fails")
    return Q, E


def receive_packet(packet):
    _literal_budget(packet)
    if type(packet) is not dict or set(packet) != FIELDS:
        raise ValueError("exact common-field descent packet fields required")
    if packet["coefficient"] != "Q" or packet["receiver"] != RECEIVER:
        raise ValueError("Q cycles on the named normalized elliptic receiver required")
    B = _field(packet["base_modulus"], "base", 32)
    L = _field(packet["extension_modulus"], "theta", 32)
    nb, nl = int(B.degree()), int(L.degree())
    if nl % nb or not 1 <= nl//nb <= 4:
        raise ValueError("relative extension degree must be at most4")
    eta = _element(packet["base_generator_image"], L)
    if B.defining_polynomial()(eta) != 0:
        raise ValueError("base field embedding fails")
    inclusion = B.hom([eta], L)
    zeta_base = _element(packet["base_zeta8"], B)
    if zeta_base**4 != -1:
        raise ValueError("base must contain a supplied primitive eighth root")
    zeta = inclusion(zeta_base)
    ii, h = zeta*zeta, zeta-zeta**3
    if h*h != 2:
        raise ValueError("fixed Fermat coefficient square-root relation fails")
    images = packet["automorphism_images"]
    degree = nl//nb
    if type(images) is not list or len(images) != degree:
        raise ValueError("complete relative automorphism list required")
    roots = [_element(v, L) for v in images]
    if len(set(roots)) != degree:
        raise ValueError("distinct relative automorphisms required")
    automorphisms = []
    for v in roots:
        if L.defining_polynomial()(v) != 0:
            raise ValueError("alleged field automorphism does not preserve modulus")
        a = L.hom([v], L)
        if a(eta) != eta:
            raise ValueError("automorphism does not fix the supplied base embedding")
        automorphisms.append(a)
    if L.gen() not in roots or any(a(b) not in roots for a in automorphisms for b in roots):
        raise ValueError("relative automorphism identity/closure fails")
    maps = [_embed_map(packet[side+"_map"], packet[side+"_field_generator"],
                       B, L, inclusion) for side in ("left", "right")]
    ells = [_element(packet[side+"_normalization_root"], L) for side in ("left", "right")]
    normalized = [_normalization(m, ell, h, L) for m, ell in zip(maps, ells)]
    units = [L(1), ii, L(-1), -ii]
    G = matrix(QQ, [[0, -1], [1, 0]])
    rows, actions = [], []
    for sigma in automorphisms:
        exponents = []
        for m, ell, (Q, E) in zip(maps, ells, normalized):
            ratio = sigma(ell)/ell
            if ratio not in units:
                raise ValueError("normalization change is not in supplied mu4")
            exponent = units.index(ratio)
            exponents.append(exponent)
            S = m["ring"]
            change = lambda v: S([sigma(c) for c in v.numerator().list()])/S([sigma(c) for c in v.denominator().list()])
            if change(Q) != ratio**-1*Q or change(E) != ratio**-2*E:
                raise ValueError("actual normalized map root covariance fails")
        exponent = sum(exponents) % 4
        A = G**((-exponent) % 4)
        actions.append(A)
        rows.append({"root_exponents": exponents, "product_exponent": exponent,
                     "class_action": [[int(v) for v in row] for row in A.rows()]})
    projection = sum(actions, matrix(QQ, 2, 2))/degree
    image_order = len({row["product_exponent"] for row in rows})
    if image_order not in (1, 2, 4) or projection != (identity_matrix(QQ, 2) if image_order == 1 else matrix(QQ, 2, 2)):
        raise ValueError("relative character/Reynolds consistency fails")
    combo = packet["combination"]
    if type(combo) is not list or len(combo) != 2:
        raise ValueError("two rational cycle-combination coordinates required")
    v = vector(QQ, [old.rational(c) for c in combo])
    trace_v = projection*v
    # Compute the exact minimal field generator, not merely its degree.
    beta = ells[0]*ells[1]
    orbit = sorted(set(a(beta) for a in automorphisms), key=lambda x: tuple(_coords(x, L)))
    U = PolynomialRing(L, "T")
    relpoly = U(1)
    for q in orbit:
        relpoly *= U.gen()-q
    embedding_matrix = matrix(QQ, [_coords(eta**j, L) for j in range(nb)]).transpose()
    coeffs = []
    for q in relpoly.list():
        solution = embedding_matrix.solve_right(vector(QQ, _coords(q, L)))
        if inclusion(B(list(solution))) != q:
            raise ValueError("minimal-field coefficient failed descent to base")
        coeffs.append([str(c) for c in solution])
    normalization_data = []
    for m, (Q, E) in zip(maps, normalized):
        normalization_data.append({"checked_quotient_map": m["checked"],
                                   "q_equals_y_times": _rf_data(Q, L), "R_equals": _rf_data(E, L),
                                   "quartic_identity_checked": True, "root_covariance_checked": True})
    scale = 4096*maps[0]["checked"]["map_degree"]*maps[1]["checked"]["map_degree"]
    return {
        "output_kind": "ActualNormalizedCycleCommonFieldDescentCertificate",
        "receiver": RECEIVER, "coefficient": "Q", "base_degree": nb,
        "extension_degree": nl, "relative_galois_degree": degree,
        "input": deepcopy(packet),
        "input_sha256": sha256(json.dumps(packet, sort_keys=True, separators=(",", ":")).encode()).hexdigest(),
        "actual_normalized_maps": normalization_data, "relative_character_table": rows,
        "trace_projection": [[str(c) for c in row] for row in projection.rows()],
        "requested_class": list(combo), "trace_class": [str(c) for c in trace_v],
        "requested_class_realizable_over_base": trace_v == v,
        "base_realizable_subspace_rank": 2 if image_order == 1 else 0,
        "minimal_nonzero_class_field": {"generator": "beta=ell_left*ell_right",
            "generator_coordinates_in_extension": _coords(beta, L),
            "relative_degree": image_order, "relative_minimal_polynomial": coeffs,
            "scope": "intermediate fields inside the supplied Galois extension"},
        "cycle_recipe": "B=(b_left x b_right x id_T)^*Theta_N; B1=g^*B; D_K=(1/[L:K]) pi_*(a B+b B1)",
        "minimal_field_cycle_recipe": "D_F=(1/[L:F]) pi_LF,*(a B+b g^*B), F=K(ell_left*ell_right)",
        "class_gram": [[scale, 0], [0, scale]], "class_span_rank": 2,
        "middle_hodge_rank": 2, "receiver_rank": 8,
        "chow_generator_equality_asserted": False,
        "zero_trace_in_chow_asserted": False,
        "native_quotient_descent_asserted": False,
        "uniform10635_complement4072_unchanged": True, "automatic_promotions": 0,
    }


def _export(B, zeta, L, inclusion, automorphisms, raw_maps, source_images, ells):
    return {"coefficient": "Q", "receiver": RECEIVER,
            "base_modulus": [str(x) for x in B.defining_polynomial().list()],
            "base_zeta8": _coords(zeta, B),
            "extension_modulus": [str(x) for x in L.defining_polynomial().list()],
            "base_generator_image": _coords(inclusion(B.gen()), L),
            "automorphism_images": sorted([_coords(a(L.gen()), L) for a in automorphisms]),
            "left_map": raw_maps[0], "right_map": raw_maps[1],
            "left_field_generator": _coords(source_images[0], B),
            "right_field_generator": _coords(source_images[1], B),
            "left_normalization_root": _coords(ells[0], L),
            "right_normalization_root": _coords(ells[1], L), "combination": ["1", "0"]}


@lru_cache(maxsize=3)
def _example_cached(kind):
    B = NumberField(R.gen()**4+1, "zeta")
    zeta = B.gen()
    h = zeta-zeta**3
    S = PolynomialRing(B, "v")
    v = S.gen()
    if kind in ("shared-degree1", "mixed-degree1-degree2"):
        L1 = B.extension(v*v-B(8)/3, "ell1")
        ell1 = L1.gen()
        if kind == "shared-degree1":
            L = L1.absolute_field("theta")
            torel, toa = L.structure()
            autos = [L.hom([toa(L1.hom([a*ell1], L1)(torel(L.gen())))], L) for a in (1, -1)]
            return _export(B, zeta, L, lambda x: toa(L1(x)), autos,
                           [old.certificate("degree1-old"), old.certificate("degree1-old")],
                           [B(0), B(0)], [toa(ell1), toa(ell1)])
        T = PolynomialRing(L1, "w")
        L2 = L1.extension(T.gen()**2-L1(32*(1+2*h)/21), "ell2")
        ell2 = L2.gen()
        L = L2.absolute_field("theta")
        torel, toa = L.structure()
        autos = []
        for a in (1, -1):
            for b in (1, -1):
                relative = L2.hom([b*ell2], L2, base_map=L1.hom([a*ell1], L1))
                autos.append(L.hom([toa(relative(torel(L.gen())))], L))
        return _export(B, zeta, L, lambda x: toa(L2(x)), autos,
                       [old.certificate("degree1-old"), old.certificate("degree2-new")],
                       [B(0), h], [toa(L2(ell1)), toa(ell2)])
    if kind == "mixed-degree3-degree1":
        Brel = B.extension(v*v-3, "sqrt3")
        K = Brel.absolute_field("base")
        _, tobase = K.structure()
        zeta, sqrt3 = tobase(Brel(zeta)), tobase(Brel.gen())
        S = PolynomialRing(K, "w")
        Lrel = K.extension(S.gen()**4-18*sqrt3, "ell3")
        ell = Lrel.gen()
        L = Lrel.absolute_field("theta")
        torel, toa = L.structure()
        autos = [L.hom([toa(Lrel.hom([Lrel(zeta*zeta)**j*ell], Lrel)(torel(L.gen())))], L)
                 for j in range(4)]
        return _export(K, zeta, L, lambda x: toa(Lrel(x)), autos,
                       [old.certificate("degree3-quadratic"), old.certificate("degree1-old")],
                       [-K(5)/3+sqrt3, K(0)],
                       [toa(ell), toa(Lrel(K(2)/3*(zeta-zeta**3)*sqrt3))])
    raise ValueError("unknown fixture; supply a literal packet")


def example_packet(kind="shared-degree1"):
    """Return literal coefficients; receiver rechecks them and trusts no label."""
    return deepcopy(_example_cached(kind))


def minimal_field_packet(packet):
    """Produce new literal base data for F=K(ell_left ell_right), then recheck.

    The bounded primitive-element search is an implementation limit, not a
    failure of the finite-extension primitive-element theorem.
    """
    receipt = receive_packet(packet)
    L = _field(packet["extension_modulus"], "theta", 32)
    B = _field(packet["base_modulus"], "base", 32)
    eta = _element(packet["base_generator_image"], L)
    include = B.hom([eta], L)
    beta = _element(receipt["minimal_nonzero_class_field"]["generator_coordinates_in_extension"], L)
    expected_degree = int(B.degree())*receipt["minimal_nonzero_class_field"]["relative_degree"]
    for c in range(1, 17):
        primitive = eta+c*beta
        if primitive.minpoly().degree() == expected_degree:
            break
    else:
        raise ValueError("bounded minimal-field primitive-element search exhausted")
    F = NumberField(primitive.minpoly(), "minimal_base")
    basis = matrix(QQ, [_coords(primitive**j, L) for j in range(expected_degree)]).transpose()
    def to_F(x):
        answer = basis.solve_right(vector(QQ, _coords(x, L)))
        if sum(answer[j]*primitive**j for j in range(expected_degree)) != x:
            raise ValueError("minimal-field inverse embedding failed")
        return F(list(answer))
    result = deepcopy(packet)
    result["base_modulus"] = [str(v) for v in F.defining_polynomial().list()]
    result["base_generator_image"] = _coords(primitive, L)
    result["base_zeta8"] = _coords(to_F(include(_element(packet["base_zeta8"], B))), F)
    for side in ("left", "right"):
        result[side+"_field_generator"] = _coords(to_F(include(_element(packet[side+"_field_generator"], B))), F)
    result["automorphism_images"] = [v for v in packet["automorphism_images"]
                                     if L.hom([_element(v, L)], L)(beta) == beta]
    checked = receive_packet(result)
    if checked["base_realizable_subspace_rank"] != 2:
        raise ValueError("constructed minimal base did not restore the class span")
    return result


def evidence():
    receipts = {kind: receive_packet(example_packet(kind)) for kind in
                ("shared-degree1", "mixed-degree1-degree2", "mixed-degree3-degree1")}
    for kind in ("mixed-degree1-degree2", "mixed-degree3-degree1"):
        receipts[kind+"-minimal-base"] = receive_packet(minimal_field_packet(example_packet(kind)))
    return {"schema": "Theory316HodgeCommonField-v1", "baseline_commit": BASELINE,
            "receipts": receipts,
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(evidence(), sort_keys=True, indent=2))
