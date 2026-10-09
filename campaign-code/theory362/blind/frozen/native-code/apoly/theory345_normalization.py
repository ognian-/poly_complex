"""Actual two-object normalization and free/cyclic signed factorization.

Category composition, coefficient ring, orbit and lower-support boundary are
native inputs.  A graph weighting alone is not an idempotent producer.
"""
from argparse import ArgumentParser
from copy import deepcopy
from itertools import product
import json

from theory316_services import literal as envelope

BASELINE = "098a568df5635a33613ebea6368ca7bc76ac10b4"
SCHEMA = "Theory345CoefficientAwareNormalizationInput-v1"
INPUT_SORT = "CoefficientAwareNormalizationInput"
OUTPUT_SORT = "NativeCoefficientAwareNormalization"
MODES = ("reedy-dual-number", "cyclic-integer", "cyclic-characteristic-two",
         "free-segments", "source-q2-guard")
SOURCE_PINS = {
    "2609.38992v1": {
        "tex_sha256": "56ffd476b061038a5c4099f80ade85616faa54df606f9391650cedc723c95bb9",
        "archive_sha256": "82040c673e597d82d6460c85f4dc889c3f9bfeae4ee6f499ffe717ff84944f60",
        "anchors": "v1.tex:199-574,698-765,944-950",
        "main_reader_anchors": "v1.tex:308-399,492-530",
    },
    "2609.21384v1": {
        "tex_sha256": "c2dc7b45f92fa82bf5411c7c3a1e61fb836458b24a5dafce9a2e2a32a75b2f3b",
        "archive_sha256": "2913ca16f7245b7f5598dbde5f3ad36a36f86f6bbcf73ced961ba3f5dd929caf",
        "anchors": "Mitra_Offen_Sayag_Hypotheses.tex:695-811",
        "main_reader_anchors": "Mitra_Offen_Sayag_Hypotheses.tex:720-811",
    },
}


def exact_literal(left, right):
    if type(left) is not type(right):
        return False
    if type(left) is dict:
        return set(left) == set(right) and all(exact_literal(left[k], right[k]) for k in right)
    if type(left) is list:
        return len(left) == len(right) and all(exact_literal(a, b) for a, b in zip(left, right))
    return left == right


def integer(value, low, high, name="integer"):
    if type(value) is not int or not low <= value <= high:
        raise ValueError("literal bounded " + name)
    return value


def dual(value):
    if type(value) is not list or len(value) != 2:
        raise ValueError("F2 dual number has two literal coefficients")
    return [integer(c, 0, 1, "F2 coefficient") for c in value]


def radd(a, b):
    return [(a[0] + b[0]) % 2, (a[1] + b[1]) % 2]


def rmul(a, b):
    return [a[0] * b[0] % 2, (a[0] * b[1] + a[1] * b[0]) % 2]


ZERO, ONE = [0, 0], [1, 0]
RING_ELEMENTS = tuple(map(list, product(range(2), repeat=2)))
CATEGORY = (
    dict(id="id1", source=1, target=1, values=[1]),
    dict(id="i1", source=1, target=2, values=[1]),
    dict(id="i2", source=1, target=2, values=[2]),
    dict(id="s", source=2, target=1, values=[1, 1]),
    dict(id="id2", source=2, target=2, values=[1, 2]),
    dict(id="c1", source=2, target=2, values=[1, 1]),
    dict(id="c2", source=2, target=2, values=[2, 2]),
)
ARROWS = {a["id"]: a for a in CATEGORY}
END_BASIS = ("id2", "c1", "c2")


def compose(left, right):
    """Literal composition of actual order maps, left after right."""
    a, b = ARROWS[left], ARROWS[right]
    if b["target"] != a["source"]:
        raise ValueError("actual category endpoints do not compose")
    values = [a["values"][i - 1] for i in b["values"]]
    return next(c["id"] for c in CATEGORY
                if c["source"] == b["source"] and c["target"] == a["target"]
                and c["values"] == values)


def algebra_product(left, right):
    result = [deepcopy(ZERO) for _ in END_BASIS]
    for i, a in enumerate(END_BASIS):
        for j, b in enumerate(END_BASIS):
            k = END_BASIS.index(compose(a, b))
            result[k] = radd(result[k], rmul(left[i], right[j]))
    return result


def normalization(a):
    a = dual(a)
    b = radd(ONE, a)  # a+b=-1=1 in the declared ring, no division.
    phi = [deepcopy(ONE), a, b]
    if algebra_product(phi, phi) != phi:
        raise ArithmeticError("native composition idempotence")
    for c in (1, 2):
        basis = [deepcopy(ZERO) for _ in END_BASIS]
        basis[c] = deepcopy(ONE)
        if any(x != ZERO for x in algebra_product(basis, phi)):
            raise ArithmeticError("native singular left annihilation")
    return dict(a=a, b=b, Phi=phi, s_Phi=radd(ONE, radd(a, b)),
                Phi_squared=algebra_product(phi, phi),
                right_singular_products=[algebra_product(phi, [ZERO, ONE, ZERO]),
                                         algebra_product(phi, [ZERO, ZERO, ONE])])


def parallel_section_control():
    """Actual D=[1,0], T_h=[[1,0],[h,0]] forces the section k=h."""
    hs = [deepcopy(ZERO), [0, 1]]
    fibres = [[k for k in RING_ELEMENTS if k == h] for h in hs]
    common = [k for k in RING_ELEMENTS if all(k == h for h in hs)]
    return dict(coefficient="F2[x]/(x^2)", D=deepcopy([[ONE, ZERO]]),
                arrow_occurrences=[dict(id="loop0", h=hs[0]), dict(id="loopx", h=hs[1])],
                section_form="S_k=(1,k)^T", native_equation="T_h*S_k=S_k*1 iff k=h",
                individual_choice_fibres=deepcopy(fibres), simultaneous_choice_fibre=common,
                arbitrary_parallel_diagram_normalization_inferred=False)


def reedy_receiver(a):
    compositions = []
    for left, right in product(ARROWS, repeat=2):
        if ARROWS[right]["target"] == ARROWS[left]["source"]:
            compositions.append([left, right, compose(left, right)])
    triples = 0
    for left, middle, right in product(ARROWS, repeat=3):
        if (ARROWS[right]["target"] == ARROWS[middle]["source"]
                and ARROWS[middle]["target"] == ARROWS[left]["source"]):
            if compose(left, compose(middle, right)) != compose(compose(left, middle), right):
                raise ArithmeticError("actual order-map associativity")
            triples += 1
    choices = [normalization(c) for c in RING_ELEMENTS]
    selected = normalization(a)
    phi = selected["Phi"]
    projection = [[deepcopy(phi[i]) if j == 0 else deepcopy(ZERO)
                   for j in range(3)] for i in range(3)]
    ideal_projection = [[radd(ONE if i == j else ZERO, projection[i][j])
                        for j in range(3)] for i in range(3)]
    return dict(category=deepcopy(list(CATEGORY)), composition_table=compositions,
                associative_composable_triples=triples,
                Reedy_degrees=[dict(object=1, degree=0), dict(object=2, degree=1)],
                negative_generators=["s"], positive_generators=["i1", "i2"],
                singular_factorizations=[["c1", "i1", "s"], ["c2", "i2", "s"]],
                normalization_fibres=[dict(s="s", composite="s", members=list(END_BASIS))],
                boundary=["id2"], fibre_equation="1+a+b=0 in F2[x]/(x^2)",
                choice_count=4, choice_fibre=choices, selected=selected,
                representable_at_1=dict(basis=["s"], R_Phi=deepcopy([[ZERO]]), quotient_rank=0),
                representable_at_2=dict(basis=list(END_BASIS), R_Phi=projection,
                    quotient_projection=deepcopy([ONE, ZERO, ZERO]), section=deepcopy(phi),
                    ideal_projection=ideal_projection,
                    ideal_basis=["c1", "c2"], quotient_basis=["class(id2)"],
                    q_j=deepcopy(ONE)),
                normalized_off_diagonal=dict(source="Delta2", target="Delta1",
                    target_at_2_basis=["i1", "i2"],
                    Phi_on_target=deepcopy([[selected["b"], selected["a"]],
                                           [selected["b"], selected["a"]]]),
                    native_image_basis=deepcopy([ONE, ONE]),
                    native_coordinate_map=deepcopy([selected["b"], selected["a"]]),
                    coordinate_times_image=deepcopy(ONE),
                    Hom_Delta2_Delta1="one free R summand;actual i1-i2 arrow",
                    Hom_Delta1_Delta2=0, core_groupoid_Hom_orthogonality=False),
                construction_counts=dict(objects=2, arrows=len(CATEGORY), endomorphisms_at_2=3,
                    composable_pairs=len(compositions), composable_triples=triples,
                    normalization_fibres=1, normalization_choices=4,
                    off_diagonal_free_summands=1, parallel_occurrences=2,
                    simultaneous_parallel_choices=0),
                object_1_normalization="id1;no negative nonidentity arrow",
                canonical_selector_inferred=False, unique_normalization=False,
                parallel_section_control=parallel_section_control(),
                arbitrary_graph_weighting_to_idempotent=False,
                q2_source_guard=source_guard())


def cyclic_operator(N, characteristic=0):
    N = integer(N, 1, 128, "cyclic orbit size1..128")
    if characteristic not in (0, 2) or type(characteristic) is not int:
        raise ValueError("only native Z or characteristic two")
    matrix = [[0] * N for _ in range(N)]
    for j in range(N):
        # += retains multiplicity when the identity and shift coincide at N=1.
        matrix[j][j] += 1
        matrix[(j + 1) % N][j] += 1
    if characteristic:
        matrix = [[c % 2 for c in row] for row in matrix]
    return matrix


def cyclic_apply(vector, characteristic=0):
    values = [vector[j] + vector[(j - 1) % len(vector)] for j in range(len(vector))]
    return [v % 2 for v in values] if characteristic else values


def signed_stencil(N, characteristic=0):
    matrix = [[0] * N for _ in range(N)]
    for j in range(N):
        for k in range(N):
            matrix[(j + k) % N][j] += (-1) ** k
    if characteristic:
        matrix = [[c % 2 for c in row] for row in matrix]
    rhs = 0 if characteristic else 1 - (-1) ** N
    for j in range(N):
        col = cyclic_apply([matrix[i][j] for i in range(N)], characteristic)
        if col != [rhs if i == j else 0 for i in range(N)]:
            raise ArithmeticError("signed cyclic geometric-series identity")
    return matrix, rhs


def cyclic_receiver(values, characteristic=0):
    if type(values) is not list or not 1 <= len(values) <= 128:
        raise ValueError("cyclic multiplicities are a nonempty list of length1..128")
    bound = 1 if characteristic else 10 ** 6
    values = [integer(v, 0 if characteristic else -bound, bound, "cyclic coefficient") for v in values]
    N = len(values)
    residual = [0] * N
    for j in range(1, N):
        residual[j] = (values[j] - residual[j - 1]) % 2 if characteristic else values[j] - residual[j - 1]
    stencil, rhs = signed_stencil(N, characteristic)
    result = dict(N=N, coefficient="F2" if characteristic else "Z",
                  ordered_orbit=list(range(N)), shift="T(e_j)=e_(j+1 mod N)",
                  multiplicities=values, operator=cyclic_operator(N, characteristic),
                  signed_stencil=stencil, operator_times_stencil_scalar=rhs,
                  wraparound_retained=True, multiplicity_retained=True,
                  construction_counts=dict(input_coefficients=N, native_orbit_addresses=N,
                      operator_coordinates=N*N, entered_identity_and_shift_occurrences=2*N,
                      stencil_coordinates=N*N, stencil_identity_and_shift_words=N))
    if characteristic:
        obstruction = sum(values) % 2
        kernel = [1] * N
        chosen = residual if obstruction == 0 else None
        choices = [residual, [(x + 1) % 2 for x in residual]] if chosen is not None else []
        result.update(image_test="total coefficient sum=0 in F2",
                      obstruction=obstruction, cokernel="F2", cokernel_projection=[1] * N,
                      kernel_basis=[kernel], chosen_section=chosen, choice_fibre=choices,
                      solution_count=len(choices), nonnegative_order_inferred=False)
    elif N % 2:
        obstruction = sum(values) % 2
        numerator = values[0] - residual[-1]
        t = numerator // 2 if obstruction == 0 else None
        chosen = [(-1) ** j * t + residual[j] for j in range(N)] if t is not None else None
        result.update(image_test="total coefficient sum even", obstruction=obstruction,
                      cokernel="Z/2", cokernel_projection=[1] * N,
                      kernel_basis=[], initial_coordinate_numerator=numerator,
                      initial_coordinate_denominator=2, chosen_section=chosen,
                      solution_count=1 if chosen is not None else 0,
                      nonnegative_factorization=chosen is not None and all(x >= 0 for x in chosen))
    else:
        obstruction = sum((-1) ** j * values[j] for j in range(N))
        kernel = [(-1) ** j for j in range(N)]
        chosen = residual if obstruction == 0 else None
        lower = max(-residual[j] for j in range(0, N, 2))
        upper = min(residual[j] for j in range(1, N, 2))
        positive = obstruction == 0 and lower <= upper
        result.update(image_test="alternating coefficient sum=0", obstruction=obstruction,
                      cokernel="Z", cokernel_projection=kernel, kernel_basis=[kernel],
                      chosen_section=chosen, choice_rule="chosen+t*alternating_kernel, t in Z",
                      solution_count="countably-infinite" if chosen is not None else 0,
                      nonnegative_parameter_interval=[lower, upper] if obstruction == 0 else None,
                      nonnegative_solution_count=upper - lower + 1 if positive else 0,
                      nonnegative_section=[residual[j] + lower * kernel[j] for j in range(N)] if positive else None,
                      nonnegative_factorization=positive)
    for vector in ([result["chosen_section"]] if result["chosen_section"] is not None else []):
        if cyclic_apply(vector, characteristic) != values:
            raise ArithmeticError("native cyclic section with wraparound")
    for vector in result["kernel_basis"]:
        if any(cyclic_apply(vector, characteristic)):
            raise ArithmeticError("native cyclic kernel")
    return result


def free_segments(rows):
    if type(rows) is not list or len(rows) > 64:
        raise ValueError("at most64 addressed segment occurrences")
    checked, seen, orbits = [], set(), {}
    for row in rows:
        if type(row) is not dict or set(row) != {"id", "start", "end", "multiplicity"}:
            raise ValueError("actual addressed segment fields")
        name = row["id"]
        if type(name) is not str or not name or len(name) > 32 or name in seen:
            raise ValueError("distinct segment occurrence addresses")
        seen.add(name)
        a = integer(row["start"], -128, 128, "segment start")
        b = integer(row["end"], -128, 128, "segment end")
        ell = b - a + 1
        integer(ell, 1, 16, "segment cardinality1..16")
        count = integer(row["multiplicity"], 0, 10 ** 6, "nonnegative segment multiplicity")
        checked.append(deepcopy(row))
        if count:
            coeffs = orbits.setdefault(ell, {})
            coeffs[a] = coeffs.get(a, 0) + count
    output, producers = [], []
    success = True
    for ell, coeffs in sorted(orbits.items()):
        low, high = min(coeffs), max(coeffs)
        S = {high + 1: 0}
        for a in range(high, low - 2, -1):
            S[a] = coeffs.get(a, 0) - S[a + 1]
        below = S[low - 1]
        finite = below == 0
        nonnegative = all(S[a] >= 0 for a in range(low, high + 1)) and below >= 0
        valid = finite and nonnegative
        negative = next((a for a in range(low - 1, high + 1) if S[a] < 0), None)
        if not valid:
            success = False
        native_n = {a: S[a + 1] for a in range(low - 1, high + 1)} if finite else None
        if native_n is not None:
            for a in range(low - 1, high + 2):
                if native_n.get(a, 0) + native_n.get(a - 1, 0) != coeffs.get(a, 0):
                    raise ArithmeticError("native free shift reconstruction including both boundaries")
        if valid:
            producers.extend(dict(start=a, end=a + ell - 1, multiplicity=native_n[a])
                             for a in sorted(native_n) if native_n[a])
        output.append(dict(cardinality=ell, support_bounds=[low, high],
                           multiplicities=[dict(start=a, coefficient=coeffs.get(a, 0)) for a in range(low, high + 1)],
                           signed_tail=[dict(start=a, coefficient=S[a]) for a in range(low - 1, high + 2)],
                           below_support_check=dict(start=low - 1, coefficient=below, required_zero=True),
                           upper_boundary=dict(start=high + 1, coefficient=0),
                           finite_integer_solution=finite, nonnegative_factorization=valid,
                           first_negative_start=negative,
                           finite_signed_section=None if native_n is None else [dict(start=a, coefficient=native_n[a]) for a in sorted(native_n)],
                           below_tail_rule="S_(low-1-r)=(-1)^r*S_(low-1)",
                           ordered_free_orbit=True, wraparound=False))
    return dict(input_occurrences=checked, orbit_profiles=output,
                speh_type_numerical_criterion=success,
                nonnegative_producer=producers if success else None,
                producer_equation="m_a=n_a+n_(a-1); n_a=S_(a+1)",
                finitely_supported_integer_kernel=0,
                all_lower_tail_checked_by_boundary_and_alternating_recurrence=True,
                distinguishedness_or_padic_representation_inferred=False,
                cyclic_fold_inferred=False,
                construction_counts=dict(input_occurrences=len(checked), free_orbits=len(orbits),
                    distinct_nonzero_segments=sum(len(c) for c in orbits.values()),
                    signed_tail_coordinates=sum(len(p["signed_tail"]) for p in output),
                    explicit_below_and_above_boundaries=2*len(orbits),
                    nonnegative_producer_coordinates=len(producers) if success else 0))


def source_guard():
    two = radd(ONE, ONE)
    inverses = [r for r in RING_ELEMENTS if rmul(two, r) == ONE]
    return dict(source="2609.38992v1:945-950", category="VA_q and its guarded affine extension",
                q=2, coefficient="F2[x]/(x^2)", q_as_coefficient=two,
                q_invertible=False, inverse_fibre=inverses,
                finite_geometry_normalization_theorem_applicable=False,
                simplex_normalization_uses_division=False,
                no_rank_test_over_nonfield=True,
                construction_counts=dict(coefficient_elements_checked=4, q_inverse_choices=0,
                                         actual_q_coefficients=2))


def fixture(mode="reedy-dual-number"):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("named native normalization mode")
    coefficient = "F2[x]/(x^2)" if mode in (MODES[0], MODES[4]) else "F2" if mode == MODES[2] else "Z"
    orientation = "actual order-map composition;left after right" if mode in (MODES[0], MODES[4]) else "T(e_j)=e_(j+1);operator=I+T"
    result = dict(schema=SCHEMA, input_sort=INPUT_SORT,
                  mode=mode, baseline=BASELINE, coefficient=coefficient, orientation=orientation,
                  realization="ordinary actual finite category or declared free/cyclic orbit;no geometric categorical cast",
                  authority="receiver-local written proofs and exact checks;root adjudicates",
                  budget=dict(cyclic_size=128, segment_occurrences=64, segment_cardinality=16),
                  automatic_promotions=0)
    if mode == MODES[0]:
        result["a"] = [0, 1]
    elif mode == MODES[1]:
        result["multiplicities"] = [1, 1, 1, 1]
    elif mode == MODES[2]:
        result["multiplicities"] = [1, 1, 0]
    elif mode == MODES[3]:
        result["segments"] = [dict(id="s0", start=0, end=0, multiplicity=1),
                              dict(id="s1", start=1, end=1, multiplicity=1),
                              dict(id="s2", start=3, end=4, multiplicity=2),
                              dict(id="s3", start=4, end=5, multiplicity=2)]
    return result


def literal_counts(value):
    """JSON-value counts; dictionary keys are counted separately, not as nodes."""
    result = dict(total=0, dictionaries=0, dictionary_keys=0, lists=0,
                  strings=0, integers=0, booleans=0, nulls=0, maximum_depth=0)
    def walk(v, depth):
        result["total"] += 1
        result["maximum_depth"] = max(result["maximum_depth"], depth)
        if type(v) is dict:
            result["dictionaries"] += 1
            result["dictionary_keys"] += len(v)
            for x in v.values(): walk(x, depth + 1)
        elif type(v) is list:
            result["lists"] += 1
            for x in v: walk(x, depth + 1)
        elif type(v) is str: result["strings"] += 1
        elif type(v) is int: result["integers"] += 1
        elif type(v) is bool: result["booleans"] += 1
        elif v is None: result["nulls"] += 1
        else: raise TypeError("nonliteral native output")
    walk(value, 0)
    return result


def utf8_bytes(value):
    return len(json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8"))


def receive_packet(packet):
    envelope(packet)
    if type(packet) is not dict:
        raise ValueError("literal normalization packet")
    expected = fixture(packet.get("mode"))
    variable = {"a", "multiplicities", "segments"}
    if set(packet) != set(expected) or any(not exact_literal(packet[k], v) for k, v in expected.items() if k not in variable):
        raise ValueError("changed category/coefficient/orbit/authority/budget guard")
    mode = packet["mode"]
    if mode == MODES[0]:
        construction = reedy_receiver(packet["a"])
    elif mode == MODES[1]:
        construction = cyclic_receiver(packet["multiplicities"])
    elif mode == MODES[2]:
        construction = cyclic_receiver(packet["multiplicities"], 2)
    elif mode == MODES[3]:
        construction = free_segments(packet["segments"])
    else:
        construction = source_guard()
    result = dict(output_sort=OUTPUT_SORT, mode=mode, construction=construction,
                  source_pins=deepcopy(SOURCE_PINS), automatic_promotions=0,
                  standing_hard_gate_discharged=False, source_equivalence_inferred=False)
    output = dict(accepted=True, analysis=dict(input=deepcopy(packet), result=result), automatic_promotions=0)
    output["io_counts"] = dict(input_utf8_bytes=utf8_bytes(packet),
        input_literal_counts=literal_counts(packet), construction_utf8_bytes=utf8_bytes(construction),
        construction_literal_counts=literal_counts(construction),
        output_utf8_bytes=0, output_literal_counts={})
    # Include the receipt itself in the exact output count and byte measurement.
    for _ in range(8):
        counts, size = literal_counts(output), utf8_bytes(output)
        if output["io_counts"]["output_literal_counts"] == counts and output["io_counts"]["output_utf8_bytes"] == size:
            break
        output["io_counts"]["output_literal_counts"] = counts
        output["io_counts"]["output_utf8_bytes"] = size
    else:
        raise ArithmeticError("native output count fixed point")
    return deepcopy(output)


analyze = execute = receive_packet


def certificate():
    return dict(schema="Theory345CoefficientAwareNormalizationEvidence-v1", baseline=BASELINE,
                modes={mode: receive_packet(fixture(mode))["analysis"]["result"] for mode in MODES},
                automatic_promotions=0)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(receive_packet(fixture(args.mode)) if args.mode else certificate(),
                     sort_keys=True, separators=(",", ":")))
