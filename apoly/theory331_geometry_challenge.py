"""Read-only independent scheme/Work2 challenge with frozen input hashes.

Run under Sage Python. This script never installs or rewrites receipts;
its main entry point prints the deterministic certificate to stdout.
"""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

from sage.all import QQ, ZZ, PolynomialRing, LaurentPolynomialRing, matrix

ROOT = Path(__file__).resolve().parents[1]
PINS = {
    "theory329-scroll-receiver.json": "52136f8d117b00f4398deafb2b879514986c0532301fab64cec8e523fe8aebaf",
    "theory331-geometry.md": "2fbd305c07ceb02dd3891ebe9b1efc40a2b311deefd98846b767e679beabcb69",
    "apoly/theory331_geometry.py": "5e64ec1b0fe724991d8701d1ff49f35a185bafca0c67553db2609605c007af52",
    "apoly/theory331_geometry_cas.py": "26034c357cfec1be1b586cf8356d630788bac68bdf39e1c40e35b2044b018bca",
    "theory331-geometry-cas.json": "7948a01f05d2f1ad1d958b0c43ab1e8dd9827ba596a659da9f491a0f2b0c672e",
    "theory331-work2.md": "e4eba6620033afa811ed88bd88faec114d3e2f8cad4a7d9e68b8029f365d5501",
    "apoly/theory331_work2.py": "ce55333f395186f92e3d0a13a706511f7be955a948eada6673ac3f3cd30db60f",
    "tests/test_theory331_geometry.py": "8b1dc73237d99f4082b635a0db5853bcbd0e8dc60187486285b3b9039c1f849a",
    "tests/test_theory331_work2.py": "a2cf3cfc96ffa4c73ef7ba4518b7cfb60464d84afffec5a24e467fbf2a97975d",
    "apoly/theory316_services.py": "945492e2cefcbad8bb9903edff3736cb4b65ea8f5aa3de11a1ddced0fcc15dd1",
    "apoly/theory330_geometry.py": "9241668df1021aa3027ae8326be6aa232fe7325f35804eeb179c65c3ef905b20",
    "apoly/theory330_work2.py": "0db0a85edd9067f24617e7078f7d4d82791897a21f344a267fa37fc37aef7911",
    "theory330-work2.md": "8eddccc8634e53d76c2fa2728d4d3828a401dd49323d54ba721c8d200832d5f5",
}


def _pins():
    actual = {name: sha256((ROOT/name).read_bytes()).hexdigest() for name in PINS}
    if actual != PINS:
        raise ValueError("changed frozen challenge input; re-review rather than silently repin")
    return actual


def _reject(operation, packet):
    try:
        operation(packet)
    except ValueError:
        return "ValueError"
    raise ArithmeticError("hostile literal was not rejected")


def certificate():
    pins = _pins()
    # Import only after checking all frozen mathematical and checker inputs.
    import theory331_geometry as geometry
    import theory331_work2 as work2

    R = PolynomialRing(QQ, 6, "x")
    x0, x1, x2, x3, x4, x5 = R.gens()
    F = R(json.loads((ROOT/"theory329-scroll-receiver.json").read_text())["integral_cubic"])
    q1, q2, q3 = x0*x2-x1*x1, x0*x4-x1*x3, x1*x4-x2*x3
    J, L, I = R.ideal(q1, q2, q3), R.ideal(x0, x1), R.ideal(q1, q2)
    F0 = F.subs({x5: 0})
    Q = (F-F0)//x5
    if J.reduce(F0) != 0 or F != F0+x5*Q:
        raise ArithmeticError("native cubic factorization guard failed")
    S, U = J+R.ideal(x5), J+R.ideal(Q)
    V, Z = L+R.ideal(F), I+R.ideal(F)
    cut = R.ideal(F, x0, q2)
    Z01, Z03 = R.ideal(F, x0, x1), R.ideal(F, x0, x3)
    identities = {
        "(q1,q2)=J intersection L": I == J.intersection(L),
        "(J,F)=(J,x5) intersection (J,Q)": J+R.ideal(F) == S.intersection(U),
        "(q1,q2,F)=(J,F) intersection (L,F)": Z == (J+R.ideal(F)).intersection(V),
        "(F,x0,q2)=(F,x0,x1) intersection (F,x0,x3)": cut == Z01.intersection(Z03),
    }
    if not all(identities.values()):
        raise ArithmeticError("exact scheme identity challenge failed")
    from math import factorial
    profiles = []
    for name, ideal, expected in [("Sigma", J, 3), ("S", S, 3), ("U", U, 6),
                                   ("V", V, 3), ("Z", Z, 12)]:
        dim, hp = int(ideal.dimension()), ideal.hilbert_polynomial()
        degree = int(hp.leading_coefficient()*factorial(dim-1))
        if degree != expected:
            raise ArithmeticError("independent degree reconstruction failed")
        profiles.append({"scheme": name, "affine_cone_dimension": dim,
                         "projective_dimension": dim-1, "degree": degree,
                         "Hilbert_polynomial": str(hp)})
    triples = []
    for name, W, n, d in [
            ("Wq:q1/(x0*x2)", R.ideal(F, q2), q1, x0*x2),
            ("W0:q2/(x1*x3)", R.ideal(F, x0), q2, x1*x3),
            ("W2:q2/(x1*x3)", R.ideal(F, x2), q2, x1*x3),
            ("W0:x3/x2", R.ideal(F, x0), x3, x2),
            ("W2:x1/x0", R.ideal(F, x2), x1, x0),
            ("W2:x3/x0", R.ideal(F, x2), x3, x0)]:
        triple = [int(W.dimension()), int((W+R.ideal(n)).dimension()),
                  int((W+R.ideal(d)).dimension())]
        if triple != [4, 3, 3]:
            raise ArithmeticError("proper fundamental-component cut guard failed")
        triples.append({"function": name, "carrier_numerator_denominator_cone_dimensions": triple})
    common = {"S_intersection_U": int((S+U).dimension()),
              "V_intersection_Sigma_intersection_X": int((L+J+R.ideal(F)).dimension()),
              "Z01_intersection_Z03": int((Z01+Z03).dimension())}
    if set(common.values()) != {2}:
        raise ArithmeticError("coincident surface component hostile failed")
    inclusion_exclusion = cut.hilbert_polynomial() == (
        Z01.hilbert_polynomial()+Z03.hilbert_polynomial()-(Z01+Z03).hilbert_polynomial())
    if not inclusion_exclusion or R.ideal(x0).reduce(q2+x1*x3) != 0:
        raise ArithmeticError("reducible cut or constant rational function guard failed")

    Cycles = PolynomialRing(ZZ, names=("S", "U", "V", "WqH0", "WqH2", "Z01", "Z03", "Z12", "Z23", "Z02"))
    cS, cU, cV, cA, cB, c01, c03, c12, c23, c02 = Cycles.gens()
    expected_divisors = [cS+cU+cV-cA-cB, cA-c01-c03, cB-c12-c23,
                         c03-c02, c12-c02, c23-c02]
    emitted = geometry.effective_relation()["rational_functions"]
    if [Cycles(row["divisor"]) for row in emitted] != expected_divisors:
        raise ArithmeticError("changed divisor coefficient bookkeeping")
    if sum(expected_divisors).subs({cV: c01}) != cS+cU-3*c02:
        raise ArithmeticError("integral six-divisor telescoping failed")
    gram = matrix(ZZ, [[3, 3, 6], [3, 7, 2], [6, 2, 16]])
    if gram.rank() != 2 or gram*matrix(ZZ, 3, 1, [-3, 1, 1]) != matrix(ZZ, 3, 1, [0, 0, 0]):
        raise ArithmeticError("old-span Gram control failed")

    Laurent = LaurentPolynomialRing(ZZ, "z")
    z = Laurent.gen()
    a = z-1
    P, Pi = matrix(ZZ, [[1, -1], [0, 1]]), matrix(ZZ, [[1, 1], [0, 1]])
    d1, d2 = matrix(Laurent, [[a, a]]), matrix(Laurent, [[-a], [a]])
    if P.det() != 1 or P*Pi != matrix.identity(ZZ, 2):
        raise ArithmeticError("oriented integer DGA basis control failed")
    if d1*P != matrix(Laurent, [[a, 0]]) or Pi*d2 != matrix(Laurent, [[0], [a]]):
        raise ArithmeticError("independent chain isomorphism failed")
    entered = [[0, -1000], [1, -1000], [2, 1000], [3, 1000]]
    packet = work2.fixture("cycle-filling")
    packet["cycle_polynomial"] = entered
    filling = work2.receive_packet(packet)["native_filling"]
    expected_q = [[0, 1000], [1, 2000], [2, 1000]]
    if filling["absolute_filling_emitted"] != expected_q or not filling["cycle_is_boundary"]:
        raise ArithmeticError("repaired allowed-filler counterexample failed")
    p, q = sum(c*z**e for e, c in entered), sum(c*z**e for e, c in expected_q)
    if (z-1)*q != p or p(1) != 0:
        raise ArithmeticError("independent integral filler verification failed")
    hostile_packets = []
    for label, field, value in [("deck bool", "deck_map", [True, 1]),
                                ("deck float", "deck_map", [1.0, 1]),
                                ("deck tuple", "deck_map", (1, 1)),
                                ("retention int", "retain_full_presented_complex", 1)]:
        item = work2.fixture()
        item[field] = value
        hostile_packets.append({"receiver": "Work2", "hostile": label,
                                 "rejection": _reject(work2.receive_packet, item)})
    for label, field, value in [("retention int", "retain_exceptional_component", 1),
                                ("minors tuple", "minors", tuple(geometry.fixture()["minors"]))]:
        item = geometry.fixture()
        item[field] = value
        hostile_packets.append({"receiver": "geometry", "hostile": label,
                                 "rejection": _reject(geometry.receive_packet, item)})
    return {"schema": "Theory331IndependentGeometryWork2Challenge-v1",
            "baseline": "0a9383c1ad20cd315671ee4c04470e5b1becb870",
            "role": "reused completion specialist independently challenges root-owned geometry and Work2; not blind",
            "input_sha256": pins, "exact_scheme_identities": identities,
            "independent_ideal_profiles": profiles, "six_dimension_triples": triples,
            "common_support_affine_cone_dimensions": common,
            "reducible_WqH0_Hilbert_inclusion_exclusion": inclusion_exclusion,
            "q2_on_W0": "-x1*x3; q2/(x1*x3)=-1; normalized principal divisor0",
            "integral_divisor_sum_after_V_equals_Z01": "S+U-3Z02",
            "gram_rank": 2, "new_independent_Hodge_direction": False,
            "DGA_chain_basis_determinant": 1,
            "native_cylinder_review": "(s,t)->(s-t,t); z translates s; dual alpha+beta,beta pull back to exact ds, integral-period dt",
            "repaired_counterexample": {"entered_cycle": entered,
                "old_failure": "ValueError from reparsing valid filler under input coefficient bound1000",
                "current_absolute_filler": expected_q, "augmentation": 0,
                "independent_boundary_identity": True,
                "input_coefficient_bound": 1000, "output_coefficient_bound": 32000,
                "output_bound_proof": "every coefficient is a partial sum of at most32 entered coefficients"},
            "fixed_literal_hostiles": hostile_packets,
            "test_runs": {"geometry": 11, "Work2": 15, "launcher": "absolute Sage10.9 via glibc-local-run"},
            "authority": "exact rational scheme reconstruction, integral identities and written componentwise divisor/DGA review; not formalized",
            "limits": ["no irreducibility/smoothness of U", "no enumerated normalization components or five-chain",
                       "no universal Hodge exhaustion", "no generic cap/cover specialization theorem",
                       "one reviewed family, not fresh blind or independent training examples"],
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2, sort_keys=True))
