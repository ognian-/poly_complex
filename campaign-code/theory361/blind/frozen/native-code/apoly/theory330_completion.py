"""Exact sparse companions for ordinary stationary towers and S-fracture.

The all-coordinate and countable proofs are in theory330-completion.md.
Finite Laurent vectors, finite Roos rows and declared periodic/monomial tails
are computational companions, not a general infinite-series checker.
"""
from copy import deepcopy

import theory329_completion as old


def fixture(mode="stationary"):
    common = {"mode": mode, "site": "complex-topological",
              "support": "point-0-on-C/(Z+iZ)",
              "tensor_category": "ordinary-abstract-modules"}
    if mode == "stationary":
        return {**common, "receiver": "stationary-injective-U",
                "coefficient": "F_ell[[x]]", "ell": 2,
                "variance": "inverse-split-monomorphism",
                "degree_convention": "Roos-cochain-degrees-zero-one",
                "state": {"e": [{"copy_index": 0, "terms": [[-1, 1], [2, 1]]}],
                          "layers": [[{"copy_index": 1, "terms": [[-2, 1]]}]]},
                "iterations": 3}
    if mode == "roos":
        d = [{"copy_index": 0, "terms": [[-1, 1]]}]
        return {**common, "receiver": "stationary-shift-derived-debt",
                "coefficient": "F_ell[[x]]", "ell": 2,
                "variance": "inverse-split-monomorphism",
                "degree_convention": "Roos-cochain-degrees-zero-one",
                "finite_roos_vectors": [[d, []], [[], d], [d]],
                "product_sequence": {"prefix": [], "period": [d, []]}}
    if mode == "polynomial-fracture":
        return {**common, "receiver": "original-polynomial-S-fracture",
                "coefficient": "F_ell[x]", "ell": 2,
                "variance": "difference-r-minus-m",
                "degree_convention": "homotopy-fibre-degrees-zero-one",
                "coefficient_restriction": "S=k[x]-to-A=k[[x]];x-to-x",
                "localization": "ordinary-common-x-denominator",
                "denominator_power": 2,
                "laurent_tuple": {"prefix": [
                    {"copy_index": 0, "terms": [[-2, 1], [2, 1]]},
                    {"copy_index": 3, "terms": [[-1, 1]]}],
                    "tail_start": 4, "tail_shift": -6},
                "diagonal_polynomial": [{"copy_index": 2, "terms": [[0, 1], [3, 1]]}]}
    raise ValueError("stationary, roos or polynomial-fracture mode required")


def _guard(packet):
    if type(packet) is not dict or type(packet.get("mode")) is not str:
        raise ValueError("literal completion packet required")
    expected = fixture(packet.get("mode"))
    if set(packet) != set(expected):
        raise ValueError("exact fixed-key completion packet required")
    for key, value in expected.items():
        if type(value) is str and (type(packet[key]) is not str or packet[key] != value):
            raise ValueError("ordinary coefficient/site/variance/degree guards required")
    return old.prime(packet["ell"])


def _rows(value, ell, negative=False, nonnegative=False):
    if type(value) is not list or len(value) > 32:
        raise ValueError("bounded literal Laurent rows required")
    result, indices = [], set()
    for row in value:
        if type(row) is not dict or set(row) != {"copy_index", "terms"}:
            raise ValueError("copy-index and Laurent terms required")
        j = old.integer(row["copy_index"], 0, 31)
        if j in indices:
            raise ValueError("duplicate copy index")
        indices.add(j)
        if type(row["terms"]) is not list or len(row["terms"]) > 16:
            raise ValueError("bounded literal terms required")
        terms, exponents = [], set()
        for pair in row["terms"]:
            if type(pair) is not list or len(pair) != 2:
                raise ValueError("literal exponent/coefficient pair required")
            e = old.integer(pair[0], -32, 64)
            c = old.integer(pair[1], 0, ell-1)
            if e in exponents or (negative and e >= 0) or (nonnegative and e < 0):
                raise ValueError("distinct exponents in the declared quotient/domain required")
            exponents.add(e)
            if c:
                terms.append([e, c])
        if terms:
            result.append({"copy_index": j, "terms": sorted(terms)})
    return sorted(result, key=lambda r: r["copy_index"])


def _principal(rows):
    return [{"copy_index": row["copy_index"],
             "terms": [[e, c] for e, c in row["terms"] if e < 0]}
            for row in rows if any(e < 0 for e, _ in row["terms"])]


def _add(left, right, ell, sign=1):
    result = {}
    for rows, factor in ((left, 1), (right, sign)):
        for row in rows:
            terms = result.setdefault(row["copy_index"], {})
            for e, c in row["terms"]:
                terms[e] = (terms.get(e, 0)+factor*c) % ell
    return [{"copy_index": j, "terms": [[e, c] for e, c in sorted(terms.items()) if c]}
            for j, terms in sorted(result.items()) if any(terms.values())]


def _trim(layers):
    layers = deepcopy(layers)
    while layers and not layers[-1]:
        layers.pop()
    return layers


def _read_layers(value, ell):
    if type(value) is not list or len(value) > 32:
        raise ValueError("bounded literal direct-sum layers required")
    return _trim([_rows(row, ell, negative=True) for row in value])


def _read_state(value, ell):
    if type(value) is not dict or set(value) != {"e", "layers"}:
        raise ValueError("literal E element and D direct-sum layers required")
    return {"e": _rows(value["e"], ell), "layers": _read_layers(value["layers"], ell)}


def _sigma(state):
    return {"e": deepcopy(state["e"]),
            "layers": _trim([_principal(state["e"])]+state["layers"])}


def _tail(state):
    return {"e": deepcopy(state["e"]), "layers": _trim(state["layers"][1:])}


def _in_image(state, n):
    principal = _principal(state["e"])
    return all((state["layers"][i] if i < len(state["layers"]) else []) == principal
               for i in range(n))


def stationary_analysis(packet):
    ell = _guard(packet)
    if packet["mode"] != "stationary":
        raise ValueError("stationary mode required")
    state = _read_state(packet["state"], ell)
    n = old.integer(packet["iterations"], 0, 32)
    image = deepcopy(state)
    for _ in range(n):
        image = _sigma(image)
    if _tail(_sigma(state)) != state or not _in_image(image, n):
        raise ValueError("stationary shift/section identity failed")
    return {"schema": "Theory330StationaryInjectiveU-v1", "input": deepcopy(packet),
            "normalized_state": state, "sigma_n_state": image,
            "tail_after_sigma_identity": True, "sigma_n_image_checked": True,
            "input_in_sigma_n_image": _in_image(state, n),
            "entered_state_in_stable_intersection": not _principal(state["e"]) and not state["layers"],
            "modules": {"E": "U_x=direct-sum_j k((x)) e_j",
                        "D": "U_x/U=direct-sum_j (k((x))/k[[x]]) e_j",
                        "I": "E direct-sum D^(omega)"},
            "injectivity_authority": "divisibility plus Baer criterion over the DVR A; written proof",
            "ordinary_limit": "U",
            "derived_limit": {"H0": "U", "H1": "D^omega/(D^(omega)+Delta(D))",
                              "H_i_for_i_ge_2": 0, "H1_nonzero": True,
                              "authority": "written countable Roos proof, not finite iterations"},
            "native_trace_tower_replaced": False,
            "finite_state_check_proves_countable_statement": False,
            "automatic_promotions": 0}


def _w_add(left, right, ell, sign=1):
    return _trim([_add(left[i] if i < len(left) else [],
                       right[i] if i < len(right) else [], ell, sign)
                  for i in range(max(len(left), len(right)))])


def _w_shift(value, n=1):
    return _trim([[] for _ in range(n)]+value)


def _roos_delta(vectors, ell):
    return [_w_add(v, _w_shift(vectors[i+1] if i+1 < len(vectors) else []), ell, -1)
            for i, v in enumerate(vectors)]


def _roos_sum(vectors, ell):
    total = []
    for n, v in enumerate(vectors):
        total = _w_add(total, _w_shift(v, n), ell)
    return total


def _periodic_quotient(value, ell):
    if type(value) is not dict or set(value) != {"prefix", "period"}:
        raise ValueError("literal finite prefix and periodic D-tail required")
    if type(value["prefix"]) is not list or len(value["prefix"]) > 32:
        raise ValueError("bounded literal prefix required")
    if type(value["period"]) is not list or not 1 <= len(value["period"]) <= 8:
        raise ValueError("nonempty bounded literal period required")
    prefix = [_rows(row, ell, negative=True) for row in value["prefix"]]
    period = [_rows(row, ell, negative=True) for row in value["period"]]
    constant = all(row == period[0] for row in period)
    result = {"normalized_sequence": {"prefix": prefix, "period": period},
              "quotient": "D^omega/(D^(omega)+Delta(D))",
              "class_zero": constant,
              "authority": "exact declared periodic-tail argument, not sampled prefix"}
    if constant:
        result["diagonal_D_part"] = period[0]
        result["finite_D_sum_correction"] = _trim([_add(row, period[0], ell, -1) for row in prefix])
    else:
        other = next(i for i, row in enumerate(period) if row != period[0])
        result["distinct_residue_classes_recur_forever"] = [0, other]
        result["nonzero_difference"] = _add(period[0], period[other], ell, -1)
    return result


def roos_analysis(packet):
    ell = _guard(packet)
    if packet["mode"] != "roos":
        raise ValueError("roos mode required")
    value = packet["finite_roos_vectors"]
    if type(value) is not list or not 1 <= len(value) <= 16:
        raise ValueError("nonempty bounded literal finite Roos vectors required")
    vectors = [_read_layers(v, ell) for v in value]
    delta = _roos_delta(vectors, ell)
    total = _roos_sum(delta, ell)
    if total != vectors[0]:
        raise ValueError("Roos telescoping L(delta(w))=w_0 failed")
    # Every finite input is a boundary: w_n=sum_(r>=n) s^(r-n) v_r.
    boundary_preimage = [_roos_sum(vectors[n:], ell) for n in range(len(vectors))]
    if _roos_delta(boundary_preimage, ell) != vectors:
        raise ValueError("literal finite Roos boundary solution failed")
    return {"schema": "Theory330StationaryRoosDebt-v1", "input": deepcopy(packet),
            "finite_delta": delta, "L_of_finite_delta": total,
            "finite_telescoping_identity": True,
            "finite_boundary_preimage": boundary_preimage,
            "finite_boundary_identity": True,
            "periodic_class": _periodic_quotient(packet["product_sequence"], ell),
            "shift_tower": {"H0": 0, "H1": "D^omega/D^(omega)"},
            "stationary_tower": {"H0": "U", "H1": "D^omega/(D^(omega)+Delta(D))"},
            "finite_boundary_solutions_prove_infinite_H1_zero": False,
            "automatic_promotions": 0}


def fracture_analysis(packet):
    ell = _guard(packet)
    if packet["mode"] != "polynomial-fracture":
        raise ValueError("polynomial-fracture mode required")
    denominator = old.integer(packet["denominator_power"], 0, 32)
    split = old.split_punctured(packet["laurent_tuple"], ell, denominator)
    principal = split["finite_principal_Ux_part"]
    # These principal parts are Laurent POLYNOMIALS; the branch is M_x, not U_x.
    mx_part = [{"copy_index": row["copy_index"],
                "terms": [[e, (-c) % ell] for e, c in row["terms"]]}
               for row in principal]
    mx = {row["copy_index"]: dict(row["terms"]) for row in mx_part}
    end = max(split["input"]["tail_start"], split["complete_R_part"]["tail_start"])+5
    for j in range(end):
        r = old.coordinate(split["complete_R_part"], j)
        m = mx.get(j, {})
        difference = {e: (r.get(e, 0)-m.get(e, 0)) % ell for e in set(r)|set(m)}
        if {e: c for e, c in difference.items() if c} != old.coordinate(split["input"], j):
            raise ValueError("literal S-fracture difference preimage failed")
    diagonal = _rows(packet["diagonal_polynomial"], ell, nonnegative=True)
    if _add(diagonal, diagonal, ell, -1):
        raise ValueError("diagonal polynomial kernel failed")
    return {"schema": "Theory330PolynomialCoefficientFracture-v1", "input": deepcopy(packet),
            "sum_split": split,
            "difference_preimage": {"R_part": split["complete_R_part"], "M_x_part": mx_part},
            "checked_coordinates": end, "diagonal_polynomial_kernel": diagonal,
            "exact_sequence": "0->M --(m,m)--> R direct-sum M_x --(r,v)|->r-v--> R_x ->0",
            "coefficient_ring": "S=k[x]; A=k[[x]] modules restricted along S->A",
            "intersection": "R intersect M_x = M", "sum": "R+M_x=R_x",
            "homotopy_pullback": "fib(R direct-sum M_x -> R_x)=M[0] in ordinary D(S)",
            "original_polynomial_M_reconstructed": True,
            "reconstruction_authority": "written all-coordinate proof plus guarded exact monomial-tail companion",
            "old_A_fracture": "R intersect U_x=U; unchanged ordinary D(A) square",
            "principal_split_is_S_linear": False, "polar_split_is_direct_sum": False,
            "wrong_branch_hostile": "1/(1-x)e_0 lies in R intersect U_x=U but not M",
            "missing_branch_hostile": "z=(x^j)_j lies in R but not M",
            "full_product_hostile": "(x^-j)_j has no common denominator; (1)_j is not valuation-null",
            "site_transport": "same point-0 skyscrapers on complex-topological C/(Z+iZ)",
            "geometric_puncture_used": False,
            "ordinary_to_solid_identification": False, "perfectoid_descent_constructed": False,
            "automatic_promotions": 0}


def receive_packet(packet):
    _guard(packet)
    return {"stationary": stationary_analysis, "roos": roos_analysis,
            "polynomial-fracture": fracture_analysis}[packet["mode"]](packet)


def certificate():
    return {"schema": "Theory330CompletionEvidence-v1",
            "baseline": "02211a841a79365b8f6006e0e10470072aaa1857",
            "authority": "written ordinary receiver-local proofs plus exact bounded companions; main adjudication pending",
            "reviewer_freshness": "reused wave42 literature reviewer; not a fresh independent review",
            "source": {"arxiv": "2609.36089v1",
                       "archive_sha256": "c4f4611bc6ad70f6bd963c3f095ee12729804a80ad045657dd154a27a111739b",
                       "tex_sha256": "a1a7941775263fbac86fa3469c9a69072da9e6f135e9953b9c4df10bf2b526a3",
                       "theorem_B_scope": "ordinary stationary split-monic limit, not derived concentration",
                       "theorem_A_Rlim_computed": False},
            "stationary": receive_packet(fixture("stationary")),
            "roos": receive_packet(fixture("roos")),
            "polynomial_fracture": receive_packet(fixture("polynomial-fracture")),
            "finite_free_continuous_section_comparison": "deferred: no supplied topological section receiver",
            "solid_perfectoid_adapter": "missing actual coefficient/site functor; source scope only",
            "automatic_promotions": 0}
