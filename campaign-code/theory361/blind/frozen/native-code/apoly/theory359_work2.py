"""Exact changed star inputs and chosen integral higher Work2 comparison.

Advisory constructors only.  The original F14 graph and retained native
three-skeleton remain separate from the chosen quotient and its extensions.
"""
from fractions import Fraction as Q
from collections import deque
from functools import lru_cache
from itertools import combinations, product
from math import comb
from pathlib import Path
import hashlib
import json

import theory348_integral as native
import theory349_integral as period
import theory358_flow as old_flow

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "campaign-code/theory359/work2"
ZERO = (0, 0, 0, 0)


def decode_derived(degree, rows, integral=False):
    """Derived coefficients may exceed the numerical ingress bound."""
    out = {}
    for address, text in rows:
        value = Q(text)
        if address in out or str(value) != text or (integral and value.denominator != 1):
            raise ValueError("canonical derived native coefficient")
        out[address] = int(value) if integral else value
    native.chain_guard(degree, out, integral=integral)
    return out


def star(root):
    """Existing integral three-cycle; its ambient naming adds no retained C4."""
    native.root_guard(root)
    return native.boundary(4, {root: 1}, native.COMPLETED)


def opposite_ambient_address(root, face):
    vertex, axes = native.decode_cell(3, face)
    missing = next(a for a in range(4) if a not in axes)
    previous = tuple((v-int(a == missing)) % 3 for a, v in enumerate(vertex))
    endpoints = [native.cubical.VERTEX_INDEX[vertex], native.cubical.VERTEX_INDEX[previous]]
    if root not in endpoints:
        raise ValueError("face not incident to selected ambient address")
    return next(v for v in endpoints if v != root)


@lru_cache(None)
def transported_unit(edge):
    native.chain_guard(3, {edge: 1})
    f, g, h = old_flow.certificate()
    origin, axes = native.decode_cell(3, edge)
    missing = next(a for a in range(4) if a not in axes)
    moved = old_flow.transport(3, f, missing, origin)
    if set(moved) != {edge}:
        raise ArithmeticError("signed actual addressed transport")
    sign = moved[edge]
    moved_g = {a: sign*v for a, v in old_flow.transport(3, g, missing, origin).items()}
    moved_h = {a: sign*v for a, v in old_flow.transport(2, h, missing, origin).items()}
    if (period.arithmetic_delta(2, moved_h) != native.add((moved_g, 1), ({edge: 1}, -1))
            or native.inf_norm(moved_g) != Q(1, 8)):
        raise ArithmeticError("changed signed unit transport equations")
    return moved_g, moved_h


def star_input(root=0, amplitudes=None, dense=True, orientation=1):
    b = star(root)
    if amplitudes is None:
        addresses = sorted(b)
        amplitudes = {addresses[0]: Q(1, 10), addresses[3]: Q(1, 7), addresses[7]: Q(1, 12)}
    base = {a: orientation*b[a]*Q(t) for a, t in amplitudes.items() if t}
    h = {a: Q((a*7) % 23-11, 41) for a in range(486) if (a*7) % 23 != 11} if dense else {}
    integer = {a: (a*5) % 11-5 for a in range(324) if (a*5) % 11 != 5} if dense else {}
    return native.add((base, 1), (period.arithmetic_delta(2, h), 1), (integer, 1)), h, integer


def star_packet(root=0, amplitudes=None, dense=True, orientation=1):
    b = star(root)
    if amplitudes is None:
        a = sorted(b)
        amplitudes = {a[0]: Q(1, 10), a[3]: Q(1, 7), a[7]: Q(1, 12)}
    f, h, integer = star_input(root, amplitudes, dense, orientation)
    return {"schema": "Theory359NativeStarFlowInput-v1", "root": root,
            "orientation": orientation, "amplitudes": old_flow.encode(amplitudes),
            "input_cochain": old_flow.encode(f), "given_primitive": old_flow.encode(h),
            "given_integer_cochain": old_flow.encode(integer), "automatic_promotions": 0}


def receive_star(packet):
    fields = {"schema", "root", "orientation", "amplitudes", "input_cochain",
              "given_primitive", "given_integer_cochain", "automatic_promotions"}
    if type(packet) is not dict or set(packet) != fields:
        raise ValueError("literal native star packet fields")
    if packet["schema"] != "Theory359NativeStarFlowInput-v1":
        raise ValueError("native star schema")
    if type(packet["automatic_promotions"]) is not int or packet["automatic_promotions"] != 0:
        raise ValueError("automatic promotion forbidden")
    orientation = packet["orientation"]
    if type(orientation) is not int or orientation not in (-1, 1):
        raise ValueError("literal common orientation")
    b = star(packet["root"])
    amplitudes = old_flow.decode(3, packet["amplitudes"])
    total = sum(amplitudes.values(), Q(0))
    if (not 2 <= len(amplitudes) <= 8 or not set(amplitudes) <= set(b)
            or any(t <= 0 for t in amplitudes.values()) or total > Q(1, 2)):
        raise ValueError("two-to-eight aligned incident phases with total at most1/2")
    f = old_flow.decode(3, packet["input_cochain"])
    h0 = old_flow.decode(2, packet["given_primitive"])
    j0 = old_flow.decode(3, packet["given_integer_cochain"], integral=True)
    base = {a: orientation*b[a]*t for a, t in amplitudes.items()}
    if f != native.add((base, 1), (period.arithmetic_delta(2, h0), 1), (j0, 1)):
        raise ValueError("input outside proved multi-edge star family")
    flows, primitives = [], []
    for a, t in amplitudes.items():
        unit_g, unit_h = transported_unit(a)
        # Equality in the eight-term pairing bound forces saturation on B.
        if any(unit_g.get(face, 0) != b[a]*coefficient/Q(8) for face, coefficient in b.items()):
            raise ArithmeticError("common retained cycle saturation")
        flows.append((unit_g, orientation*b[a]*t))
        primitives.append((unit_h, orientation*b[a]*t))
    g = native.add(*flows)
    h = native.add(*primitives, (h0, -1))
    integer = {a: -v for a, v in j0.items()}
    if g != native.add((f, 1), (period.arithmetic_delta(2, h), 1), (integer, 1)):
        raise ArithmeticError("all324 exact star correction equations")
    before, after = period.periods(f), period.periods(g)
    if any((after[label]-v).denominator != 1 for label, v in before.items()):
        raise ArithmeticError("all85 periods retained")
    cycle = {a: orientation*c for a, c in b.items()}
    value = native.evaluate(f, cycle)
    if (native.boundary(3, cycle) or sum(abs(c) for c in cycle.values()) != 8
            or abs(period.centered(value)) != total or native.inf_norm(g) != total/8):
        raise ArithmeticError("exact global modular lower bound attained")
    leaf_periods = []
    for a, t in amplitudes.items():
        neighbor = opposite_ambient_address(packet["root"], a)
        leaf_cycle = star(neighbor)
        leaf_value = native.evaluate(f, leaf_cycle)
        if period.centered(leaf_value) != -orientation*t:
            raise ArithmeticError("independent actual neighbor period recovers phase")
        leaf_periods.append({"face": a, "neighbor_cycle_address": neighbor,
                             "centered_input_period": str(period.centered(leaf_value)),
                             "recovered_amplitude": str(t)})
    return {"schema": "Theory359NativeStarFlowConstruction-v1", "automatic_promotions": 0,
            "input_cochain": old_flow.encode(f), "output_cochain": old_flow.encode(g),
            "coboundary_primitive": old_flow.encode(h), "integral_correction": old_flow.encode(integer),
            "root": packet["root"], "orientation": orientation,
            "amplitudes": old_flow.encode(amplitudes), "total_phase": str(total),
            "exact_global_modular_optimum": str(total/8), "lower_cycle": old_flow.encode(cycle),
            "input_cycle_period": str(value), "all85periods_retained": True,
            "independent_neighbor_periods": leaf_periods,
            "phase_parameter_rank": len(amplitudes),
            "all324literal_equations": True, "retained_four_cells": 0,
            "arbitrary_rank84_optimum_supplied": False, "canonical_choice": False}


def add_terms(*terms):
    """Laurent-polynomial native chains: (address, deck exponent) -> integer."""
    result = {}
    for chain, scale in terms:
        for key, value in chain.items():
            result[key] = result.get(key, 0)+scale*value
    return {k: v for k, v in result.items() if v}


def minimal_boundary(axes, exponent=ZERO):
    result = {}
    for k, axis in enumerate(axes):
        face = axes[:k]+axes[k+1:]
        shifted = tuple(v+int(a == axis) for a, v in enumerate(exponent))
        result = add_terms((result, 1), ({(face, shifted): (-1)**k}, 1),
                           ({(face, exponent): -(-1)**k}, 1))
    return result


def minimal_differential(chain):
    return add_terms(*[(minimal_boundary(axes, exponent), coefficient)
                       for (axes, exponent), coefficient in chain.items()])


def native_cover_boundary(degree, chain):
    """Universal-cover differential; deck T_i translates by three native steps."""
    result = {}
    receiver = native.COMPLETED if degree == 4 else native.RETAINED
    for (address, exponent), value in chain.items():
        vertex, axes = native.decode_cell(degree, address, receiver)
        for k, axis in enumerate(axes):
            face = axes[:k]+axes[k+1:]
            upper_vertex = tuple((v+int(a == axis)) % 3 for a, v in enumerate(vertex))
            upper_exponent = tuple(v+int(a == axis and vertex[axis] == 2)
                                   for a, v in enumerate(exponent))
            upper = native.cell_address(upper_vertex, face, receiver)
            lower = native.cell_address(vertex, face, receiver)
            result = add_terms((result, 1), ({(upper, upper_exponent): value*(-1)**k}, 1),
                               ({(lower, exponent): -value*(-1)**k}, 1))
    return result


def subdivision(chain):
    result = {}
    for (axes, exponent), coefficient in chain.items():
        receiver = native.COMPLETED if len(axes) == 4 else native.RETAINED
        for positions in product(range(3), repeat=len(axes)):
            values = dict(zip(axes, positions))
            vertex = tuple(values.get(a, 0) for a in range(4))
            address = native.cell_address(vertex, axes, receiver)
            result[(address, exponent)] = result.get((address, exponent), 0)+coefficient
    return {k: v for k, v in result.items() if v}


def augment(chain):
    result = {}
    for (address, _), value in chain.items():
        result[address] = result.get(address, 0)+value
    return {a: v for a, v in result.items() if v}


def encode_cover(chain):
    return [[list(address) if isinstance(address, tuple) else address, list(exponent), coefficient]
            for (address, exponent), coefficient in sorted(chain.items())]


def chosen_kernel_module(group):
    """Alexander module of the actual chosen F14->Z4 kernel, with words."""
    incidence = json.loads((ROOT / "evidence/Work2-native-prism-incidence-v1.json").read_text())["incidence"]
    edges = incidence["face_endpoints"]
    tree_adj = {}
    for index in group["source_tree"]:
        u, v = edges[index]
        tree_adj.setdefault(u, []).append((v, index+1))
        tree_adj.setdefault(v, []).append((u, -index-1))
    def tree_path(start, finish):
        queue = deque([(start, ())]); seen = {start}
        while queue:
            vertex, word = queue.popleft()
            if vertex == finish:
                return word
            for next_vertex, letter in tree_adj[vertex]:
                if next_vertex not in seen:
                    seen.add(next_vertex); queue.append((next_vertex, word+(letter,)))
        raise ArithmeticError("native retained tree path missing")
    basis = []
    for chord in group["source_chords"]:
        u, v = edges[chord]
        tail, head = tree_path(29, u), tree_path(29, v)
        word = tail+(chord+1,)+tuple(-letter for letter in reversed(head))
        vertex = 29
        for letter in word:
            a, b = edges[abs(letter)-1]
            start, finish = (a, b) if letter > 0 else (b, a)
            if start != vertex:
                raise ArithmeticError("literal addressed based-loop word")
            vertex = finish
        if vertex != 29:
            raise ArithmeticError("native based-loop closure")
        basis.append(list(word))
    def lifted_word(word):
        current, chain = ZERO, {}
        for letter in word:
            generator = abs(letter)-1
            step = tuple(int(a == generator) for a in range(4)) if generator < 4 else ZERO
            if letter < 0:
                current = tuple(v-s for v, s in zip(current, step))
            chain = add_terms((chain, 1), ({(generator, current): 1 if letter > 0 else -1}, 1))
            if letter > 0:
                current = tuple(v+s for v, s in zip(current, step))
        if current != ZERO:
            raise ArithmeticError("kernel word must have zero marked displacement")
        return chain
    generators = []
    for axis, other in combinations(range(4), 2):
        word = [axis+1, other+1, -axis-1, -other-1]
        chain = lifted_word(word)
        expected = {(face[0], exponent): value for (face, exponent), value in minimal_boundary((axis, other)).items()}
        if chain != expected:
            raise ArithmeticError("ordered commutator lift equals integral Koszul d2")
        native_word = []
        for letter in word:
            chosen = basis[abs(letter)-1]
            native_word.extend(chosen if letter > 0 else [-x for x in reversed(chosen)])
        generators.append({"ordered_free_word": word, "original_native_based_edge_word": native_word,
                           "lifted_cover_one_cycle": encode_cover(chain)})
    killed = [{"free_generator": generator+1, "original_native_based_edge_word": basis[generator],
               "cover_module_generator": encode_cover(lifted_word([generator+1]))} for generator in range(4, 14)]
    return {"definition": "N_ab=ker(F14->Z4)/[N,N], with deck action by quotient conjugation",
            "actual_based_loops_at_vertex29": basis, "commutator_generators": generators,
            "killed_loop_generators": killed,
            "module": "R^10 directsum im(d2:R^6->R^4)",
            "presentation": "R^4 --(0,d3)--> R^16 -> N_ab ->0; relation kernel im(d4:R->R^4)",
            "free_resolution": "0 -> R --d4--> R^4 --(0,d3)--> R^16 -> N_ab ->0",
            "fraction_field_rank": 13,
            "guard": "presentation is for the abelianized kernel with chosen quotient deck action; kernel group remains countably-rank free and is not its abelianization"}


def polynomial_homotopy_y(chain):
    """Integral Koszul contraction in y_i=T_i-1 monomials; no division by scalars."""
    result = {}
    for (axes, exponent), coefficient in chain.items():
        active = [a for a in range(4) if exponent[a] or a in axes]
        if not active or active[0] in axes:
            continue
        axis = active[0]
        reduced = tuple(v-int(a == axis) for a, v in enumerate(exponent))
        sign = (-1)**sum(a < axis for a in axes)
        key = (tuple(sorted(axes+(axis,))), reduced)
        result[key] = result.get(key, 0)+sign*coefficient
    return {k: v for k, v in result.items() if v}


def polynomial_differential_y(chain):
    result = {}
    for (axes, exponent), coefficient in chain.items():
        for k, axis in enumerate(axes):
            shifted = tuple(v+int(a == axis) for a, v in enumerate(exponent))
            key = (axes[:k]+axes[k+1:], shifted)
            result[key] = result.get(key, 0)+coefficient*(-1)**k
    return {k: v for k, v in result.items() if v}


def polynomial_exponents(max_degree):
    return [e for e in product(range(max_degree+1), repeat=4) if sum(e) <= max_degree]


def polynomial_basis_change(chain, from_y):
    """y=T-1 and T=y+1 give inverse integral, degree-preserving basis maps."""
    result = {}
    for (axes, exponent), coefficient in chain.items():
        for powers in product(*(range(v+1) for v in exponent)):
            factor = coefficient
            for power, selected in zip(exponent, powers):
                factor *= comb(power, selected)
            if from_y:
                factor *= (-1)**(sum(exponent)-sum(powers))
            result = add_terms((result, 1), ({(axes, powers): factor}, 1))
    return result


def polynomial_homotopy_T(chain):
    return polynomial_basis_change(polynomial_homotopy_y(polynomial_basis_change(chain, False)), True)


def higher_comparison(max_filtration=4):
    """Changed source maps, universal-cover syzygies and a finite integral kernel."""
    inherited = ROOT / "campaign-code/theory358/root/work2-poly-group-comparison.json"
    group = json.loads(inherited.read_text())
    triples = []
    column_checks = 0
    for degree in range(1, 5):
        for axes in combinations(range(4), degree):
            minimal = {(axes, ZERO): 1}
            image = subdivision(minimal)
            if native_cover_boundary(degree, image) != subdivision(minimal_differential(minimal)):
                raise ArithmeticError("integral subdivision chain map with deck wrap")
            column_checks += 1
            if degree == 3:
                triples.append({"axes": list(axes), "universal_cover_attaching_cycle": encode_cover(minimal_differential(minimal)),
                                "native_27_cube_image": old_flow.encode(augment(image)),
                                "native_universal_cover_boundary": encode_cover(native_cover_boundary(3, image)),
                                "ordinary_boundary_zero": native.boundary(3, augment(image)) == {},
                                "actual_map": "unit triple cube: vertices at original29, edges literal based chord loops, faces characteristic commutator squares; target phase(alpha_i(s),alpha_j(t),alpha_k(u)) retains tree pauses; subdivision3^3"})
    top = {((0, 1, 2, 3), ZERO): 1}
    top_relation = minimal_differential(top)
    if minimal_differential(top_relation):
        raise ArithmeticError("exact degree4 relation among degree3 relations")
    native_sphere = subdivision(top_relation)
    filled_image = subdivision(top)
    if native_sphere != native_cover_boundary(4, filled_image) or not native_sphere or augment(native_sphere):
        raise ArithmeticError("higher sphere visible on cover but killed by augmentation")
    # Changed inputs: the nontrivial degree3 deck relation must not disappear
    # merely because each ordinary attaching two-chain augments to zero.
    for triple in triples:
        if not triple["universal_cover_attaching_cycle"]:
            raise ArithmeticError("ordinary-boundary surrogate rejected")
    homotopy_checks, affine_checks, finite_map_checks, dimensions = 0, 0, 0, []
    for degree in range(5):
        rows = []
        for axes in combinations(range(4), degree):
            for exponent in polynomial_exponents(max_filtration-degree):
                one = {(axes, exponent): 1}
                lhs = add_terms((polynomial_differential_y(polynomial_homotopy_y(one)), 1),
                                (polynomial_homotopy_y(polynomial_differential_y(one)), 1))
                expected = {} if degree == 0 and exponent == ZERO else one
                if lhs != expected:
                    raise ArithmeticError("literal integral finite filtered contraction")
                if polynomial_basis_change(polynomial_basis_change(one, False), True) != one:
                    raise ArithmeticError("integral affine basis inverse")
                affine_lhs = add_terms((minimal_differential(polynomial_homotopy_T(one)), 1),
                                      (polynomial_homotopy_T(minimal_differential(one)), 1))
                affine_expected = add_terms((one, 1), ({((), ZERO): 1}, -1)) if degree == 0 else one
                if affine_lhs != affine_expected:
                    raise ArithmeticError("literal finite T_i-1 filtered contraction")
                affine_checks += 1
                if degree:
                    if native_cover_boundary(degree, subdivision(one)) != subdivision(minimal_differential(one)):
                        raise ArithmeticError("finite polynomial native deck map")
                    finite_map_checks += 1
                rows.append((axes, exponent)); homotopy_checks += 1
        dimensions.append(len(rows))
    return {"schema": "Theory359ChosenWork2HigherComparison-v1", "automatic_promotions": 0,
            "inherited_comparison_pin": {"path": str(inherited.relative_to(ROOT)), "sha256": hashlib.sha256(inherited.read_bytes()).hexdigest()},
            "source_original_pi1": "F14", "chosen_quotient_pi1": "Z4",
            "chosen_chords": group["chosen_chords"], "retained_tree": group["source_tree"],
            "chosen_kernel_abelianization": chosen_kernel_module(group),
            "separate_source_16_relation_cells": True, "kill10_after_tree_collapse": "legal defining-generator deletion leaves standard six-commutator presentation2complex",
            "coefficient_ring": "R=Z[T0^+/-1,T1^+/-1,T2^+/-1,T3^+/-1]",
            "quotient_2complex_pi2": "coker(d4:R->R^4) via d3; four triple generators, one relation; full torus universal cover contractible",
            "triple_relations": triples, "degree4_relation": encode_cover(top_relation),
            "chosen_source_3extension_pi2": "0", "chosen_source_3extension_pi3": "R, generated by the unit4cube boundary; degree4cell absent",
            "native_target_pi3": "R^81 with the81 lifted ambientcube boundaries; retained C4 absent",
            "induced_pi3_generator": "sum of all81 native ambientcube boundaries in their fundamentalblock lifts",
            "induced_pi3_kernel": "0; coefficient vector(1,...,1) in the81-cell basis",
            "induced_pi3_cokernel": "R^80; a chosen nativecube coordinate splits the diagonal inclusion",
            "induced_pi3_universal_cover_chain": encode_cover(native_sphere),
            "induced_pi3_ordinary_chain": old_flow.encode(augment(native_sphere)),
            "pi3_cover_nonzero_ordinary_chain_zero": True,
            "subdivision_columns_checked": column_checks, "original_target_C4_added": 0,
            "completed_C4_only_comparison_artifact": True, "canonical_choice": False,
            "ordinary_native_H3": "Z^84;80attachment cycles plus4coordinate torus cycles",
            "induced_ordinary_H3": "coordinate inclusion Z^4 -> Z^84; split cokernel Z^80 at the pinned omitted root",
            "finite_integral_filtered_kernel": {"max_total_degree": max_filtration,
                "basis": "T^alpha e_I with |alpha|+|I|<=N; differential(T_i-1), affine y_i=T_i-1 integral basis change",
                "dimensions": dimensions, "literal_y_basis_homotopy_checks": homotopy_checks,
                "literal_T_basis_homotopy_checks": affine_checks,
                "finite_native_deck_chain_map_checks": finite_map_checks,
                "contraction_identity": "d h+h d=id-constant_projection; no scalar denominators",
                "augmented_homology": "Z in degree0 and0 above; degree<=3 truncation retains its top kernel",
                "graded_guard": "leading differential T_i; original differential has the lower constant -1 term",
                "native_map": "T_i sends to actual universal-cover deck translation by3 native edges; subdivision maps every retained degree<=3"},
            "all_degree_general_integral_schreyer_transfer_claimed": False,
            "original_graph_group_equivalence_claimed": False}


def hostile_corrections():
    """Literal changed inputs falsifying omission of two essential guards."""
    b = star(0)
    a, c, t = 0, 111, Q(1, 10)
    ga, ha = transported_unit(a)
    gc, hc = transported_unit(c)
    f = {a: b[a]*t, c: -b[c]*t}
    g = native.add((ga, b[a]*t), (gc, -b[c]*t))
    h = native.add((ha, b[a]*t), (hc, -b[c]*t))
    if period.arithmetic_delta(2, h) != native.add((g, 1), (f, -1)):
        raise ArithmeticError("hostile opposite-sign exact correction")
    opposite = {"guard_omitted": "common cycle orientation", "input_cochain": old_flow.encode(f),
                "output_cochain": old_flow.encode(g), "coboundary_primitive": old_flow.encode(h),
                "integral_correction": [], "actual_feasible_norm": str(native.inf_norm(g)),
                "false_unguarded_unsigned_sum_optimum": "1/40", "selected_cycle_period": "0",
                "actual_optimum_claimed": False}
    wall_f = {a: Q(c, 2) for a, c in b.items()}
    changed = period.lift(wall_f)
    wall = {"guard_omitted": "total phase<=1/2", "input_cochain": old_flow.encode(wall_f),
            "output_cochain": old_flow.encode(changed["lifted_cochain"]),
            "coboundary_primitive": old_flow.encode(changed["coboundary_primitive"]),
            "integral_correction": old_flow.encode(changed["integral_period_cochain"]),
            "actual_feasible_norm": str(changed["actual_norm"]),
            "false_unguarded_sum_optimum": "1/2", "total_phase": "4",
            "each_phase_centered": True, "all85periods_retained": True,
            "actual_optimum_claimed": False,
            "reason_old_constructor_used": "changed hostile input needed to falsify omission of the total-phase guard; no old-input replay"}
    for example in (opposite, wall):
        supplied_f = decode_derived(3, example["input_cochain"])
        supplied_g = decode_derived(3, example["output_cochain"])
        supplied_h = decode_derived(2, example["coboundary_primitive"])
        supplied_j = decode_derived(3, example["integral_correction"], integral=True)
        if supplied_g != native.add((supplied_f, 1), (period.arithmetic_delta(2, supplied_h), 1), (supplied_j, 1)):
            raise ArithmeticError("hostile literal rational correction square")
        if any((period.periods(supplied_g)[label]-v).denominator != 1
               for label, v in period.periods(supplied_f).items()):
            raise ArithmeticError("hostile complete period equations")
    return {"schema": "Theory359Work2HostileCorrections-v1", "automatic_promotions": 0,
            "opposite_sign": opposite, "beyond_total_wall": wall,
            "root_cycle_is_retained": True, "original_target_C4_added": 0}


def write_advisory():
    OUT.mkdir(parents=True, exist_ok=True)
    result = receive_star(star_packet())
    (OUT / "changed-star-input.json").write_text(json.dumps(star_packet(), indent=2)+"\n")
    (OUT / "changed-star-construction.json").write_text(json.dumps(result, indent=2)+"\n")
    higher = higher_comparison()
    (OUT / "higher-comparison.json").write_text(json.dumps(higher, indent=2)+"\n")
    (OUT / "hostile-corrections.json").write_text(json.dumps(hostile_corrections(), indent=2)+"\n")
    return result, higher


if __name__ == "__main__":
    flow, higher = write_advisory()
    print(json.dumps({"star_optimum": flow["exact_global_modular_optimum"],
                      "all85periods": flow["all85periods_retained"],
                      "subdivision_columns": higher["subdivision_columns_checked"],
                      "finite_kernel_checks": higher["finite_integral_filtered_kernel"]["literal_y_basis_homotopy_checks"],
                      "automatic_promotions": 0}))
