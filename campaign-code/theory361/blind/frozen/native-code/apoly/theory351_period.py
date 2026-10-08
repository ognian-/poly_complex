"""Exact unrestricted distance of the retained one-third/four-flux family.

This is an actual C4=0 retained cochain construction.  Integer phase branches
and affine signs are chosen explicitly; no generic period-quotient optimum,
natural section, completed filling or automatic promotion is inferred.
"""
from argparse import ArgumentParser
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

import theory350_period as previous
from theory316_services import literal

prior = previous.prior
old = previous.old
ROOT = Path(__file__).resolve().parents[1]
SCHEMA = "Theory351FourFluxPeriodInput-v1"
INPUT_SORT = "Theory351FourFluxPeriodInput"
OUTPUT_SORT = "Theory351FourFluxPeriodConstruction"
MODES = ("four-flux-latin-period-lift",)
RETAINED = old.RETAINED
FAMILY_MAXIMUM = Fraction(19, 216)


def rational_vector(values):
    if (type(values) not in (tuple, list) or len(values) != 4 or
            any(type(q) not in (int, Fraction) for q in values)):
        raise ValueError("four exact rational signed fluxes; no bool/float")
    return tuple(Fraction(q) for q in values)


def sign_vector(signs):
    if (type(signs) not in (tuple, list) or len(signs) != 4 or
            any(type(q) is not int or q not in (-1, 1) for q in signs)):
        raise ValueError("four literal affine signs+/-1")
    return tuple(signs)


def family_class(cochain):
    """Only the attachment family is restricted; all four fluxes are arbitrary."""
    old.chain_guard(3, cochain, RETAINED, integral=False)
    periods = prior.periods(cochain)
    phases = {prior.phase(periods[("attachment", v)]) for v in range(81)}
    if phases not in ({Fraction(1, 3)}, {Fraction(2, 3)}):
        raise ValueError("all81 entered attachment phases must be1/3 or all2/3")
    polarity = 1 if phases == {Fraction(1, 3)} else -1
    fluxes = tuple(prior.centered(polarity * previous.signed_flux(periods, j)) for j in range(4))
    return periods, polarity, fluxes


def family_input(fluxes=(Fraction(3, 10), Fraction(3, 10), Fraction(3, 10), Fraction(1, 100)), polarity=1):
    """Actual addressed representative, not a period-vector-only synthetic input."""
    fluxes = tuple(prior.centered(q) for q in rational_vector(fluxes))
    if type(polarity) is not int or polarity not in (-1, 1):
        raise ValueError("literal attachment polarity+/-1")
    cochain = {}
    for axis in range(4):
        for point in old.VERTICES:
            flow = fluxes[axis] / 27
            if axis == 0:
                flow += Fraction(point[0], 3)
            if flow:
                cochain[prior.edge_address(axis, point)] = polarity * (-1) ** axis * flow
    old.chain_guard(3, cochain, RETAINED, integral=False)
    return cochain


def phase_branches(fluxes, signs=(1, 1, 1, 1)):
    """Choose feasible integer branches attaining the centered combined phase.

    No ingress bit limit is imposed on derived exact phases.  The written
    branch lemma proves this fixed sorting rule for every rational input.
    """
    fluxes, signs = rational_vector(fluxes), sign_vector(signs)
    centered = tuple(prior.centered(s * q) for s, q in zip(signs, fluxes))
    total = sum(centered, Fraction(0))
    target = prior.centered(total)
    branch_count = total - target
    if branch_count.denominator != 1 or abs(branch_count) > 2:
        raise ArithmeticError("four centered phases have integer total shift in[-2,2]")
    count = int(branch_count)
    representatives = list(centered)
    shifts = [0] * 4
    if count:
        indices = sorted(range(4), key=lambda j: (-centered[j], j) if count > 0 else (centered[j], j))
        for j in indices[:abs(count)]:
            shifts[j] = -1 if count > 0 else 1
            representatives[j] += shifts[j]
    representatives = tuple(representatives)
    if sum(representatives, Fraction(0)) != target:
        raise ArithmeticError("integer phase branch does not attain the combined target")
    radius = (9 + abs(target)) / 108
    lower, upper = (2 * target - 9 - abs(target)) / 12, (2 * target + 9 + abs(target)) / 12
    if any(not lower <= q <= upper for q in representatives):
        raise ArithmeticError("exact phase branch broke the color2 norm interval")
    return dict(signs=signs, centered_signed_phases=centered,
        unwrapped_sum=total, combined_centered_phase=target,
        total_integer_shift=-count, coordinate_integer_shifts=tuple(shifts),
        chosen_signed_flux_representatives=representatives,
        color2_feasibility_interval=[lower, upper], exact_radius=radius,
        color2_numerators=tuple(12 * q - 2 * target for q in representatives),
        branch_selection="shift largest positive-count components down, or smallest negative-count components up")


def select_branch(fluxes):
    fluxes = rational_vector(fluxes)
    branches = [phase_branches(fluxes, (1,) + tail) for tail in product((-1, 1), repeat=3)]
    chosen = min(branches, key=lambda b: (abs(b["combined_centered_phase"]), b["signs"]))
    return chosen, branches


def coupled_cochain(representatives, signs=(1, 1, 1, 1), polarity=1, offset=0):
    """Literal reflected four-direction producer on the324 retained cells."""
    representatives, signs = rational_vector(representatives), sign_vector(signs)
    total = sum(representatives, Fraction(0))
    if abs(total) > Fraction(1, 2):
        raise ValueError("centered combined signed flux required")
    if type(polarity) is not int or polarity not in (-1, 1):
        raise ValueError("literal attachment polarity+/-1")
    if type(offset) is not int or offset not in range(3):
        raise ValueError("literal affine offset0..2")
    radius = (9 + abs(total)) / 108
    if any(abs(12 * q - 2 * total) > 9 + abs(total) for q in representatives):
        raise ValueError("all four chosen flux branches must satisfy the color2 norm guard")
    output = {}
    for axis in range(4):
        for point in old.VERTICES:
            # For a reflected axis, the native edge v-e_j -> v is reversed;
            # its forward endpoint is v-e_j and its color is chi(v)+1.
            color = (sum(s * v for s, v in zip(signs, point)) - offset + int(signs[axis] == -1)) % 3
            flow = (Fraction(1, 12) + total / 108 if color == 0 else
                    -Fraction(1, 12) + total / 108 if color == 1 else
                    representatives[axis] / 9 - total / 54)
            if flow:
                output[prior.edge_address(axis, point)] = polarity * (-1) ** axis * signs[axis] * flow
    if old.inf_norm(output) != radius:
        raise ArithmeticError("actual324-cell coupled producer norm is not the sharp target")
    return output


def lift(cochain, root=old.DEFAULT_ROOT):
    _, polarity, fluxes = family_class(cochain)
    chosen, branches = select_branch(fluxes)
    signs = chosen["signs"]
    representatives = chosen["chosen_signed_flux_representatives"]
    total = chosen["combined_centered_phase"]
    output = coupled_cochain(representatives, signs, polarity)
    comparison = previous.compare_classes(cochain, output, root)
    cycles = [previous.layer_cycle(signs, c) for c in range(3)]
    pairings = [old.evaluate(output, z) for z in cycles]
    if pairings != [polarity * (9 + total), polarity * (-9 + total), polarity * total]:
        raise ArithmeticError("literal reflected Latin-layer cycle pairings failed")
    distance = chosen["exact_radius"]
    if not distance <= FAMILY_MAXIMUM < previous.ADJACENT_NEGATIVE_THRESHOLD:
        raise ArithmeticError("the unrestricted low-radius lower argument has a threshold gap")
    return dict(receiver=RETAINED, retained_four_cells=0, retained_top_rank=84,
        input_cochain=cochain, lifted_cochain=output, polarity=polarity,
        attachment_phase=Fraction(1, 3) if polarity == 1 else Fraction(2, 3),
        four_centered_signed_flux_phases=fluxes, actual_norm=distance,
        exact_unrestricted_family_distance=distance, family_maximum=FAMILY_MAXIMUM,
        combined_phase_distance=abs(total), selected_branch=chosen,
        all_eight_affine_sign_branches=branches, actual_layer_cycles=cycles,
        actual_layer_pairings=pairings, actual_layer_l1_norms=[108, 108, 108],
        literal_layer_boundaries=[old.boundary(3, z) for z in cycles],
        class_comparison=comparison, chosen_omitted_root=root,
        lower_certificate=dict(adjacent_negative_threshold=previous.ADJACENT_NEGATIVE_THRESHOLD,
            classification="inherited proved order3 affine Latin rigidity; all four fluxes retained",
            combined_phase_lower_bound="min_sigma dist(sum_j sigma_j Phi_j,Z)",
            exact_lower_bound=distance, literal_cycle_bound="(9+abs(S))/108; S has signed-sum phase"),
        derived_exact_arithmetic_unbounded=True, uses_coupled_non_circle_curls=True,
        global_retained_upper_unchanged=prior.UPPER, global_retained_lower_unchanged=prior.LOWER,
        full_rank84_optimum_claimed=False, natural_section_claimed=False,
        noncanonical_choice=True, formal_verification=False, automatic_promotions=0)


def candidate_check(candidate, original):
    """Exact low-radius certificate on an arbitrary candidate in this family."""
    before, polarity, fluxes = family_class(original)
    prior.arithmetic_guard(3, candidate)
    after = prior.periods(candidate)
    if any((after[label] - before[label]).denominator != 1 for label in before):
        return dict(same_period_class=False, obstruction="actual85period comparison", automatic_promotions=0)
    normalized = {a: polarity * Fraction(q) for a, q in candidate.items()}
    radius = old.inf_norm(normalized)
    chosen, _ = select_branch(fluxes)
    receipt = dict(same_period_class=True, norm=radius,
        exact_family_distance=chosen["exact_radius"],
        below_adjacent_negative_threshold=radius < previous.ADJACENT_NEGATIVE_THRESHOLD,
        automatic_promotions=0)
    if radius >= previous.ADJACENT_NEGATIVE_THRESHOLD:
        receipt["classification"] = "high-radius candidate; low-radius rigidity not invoked"
        return receipt
    periods = prior.periods(normalized)
    divergence = [periods[("attachment", v)] for v in range(81)]
    if set(divergence) != {Fraction(-2, 3), Fraction(1, 3)}:
        raise ArithmeticError("low-radius attachment alternatives failed")
    negatives = tuple(v for v, b in enumerate(divergence) if b == -Fraction(2, 3))
    descriptions = [(signs, offset) for tail in product((-1, 1), repeat=3)
                    for signs in ((1,) + tail,) for offset in range(3)
                    if previous.negative_set(signs, offset) == negatives]
    if len(negatives) != 27 or len(descriptions) != 1:
        raise ArithmeticError("low-radius affine maximum-independent-set classification failed")
    signs, offset = descriptions[0]
    cycles = [previous.layer_cycle(signs, c, offset) for c in range(3)]
    total = sum((signs[j] * previous.signed_flux(periods, j) for j in range(4)), Fraction(0))
    pairings = [old.evaluate(normalized, z) for z in cycles]
    if pairings != [9 + total, -9 + total, total]:
        raise ArithmeticError("actual four-flux layer identity failed")
    certificate_bound = (9 + abs(total)) / 108
    if radius < certificate_bound or certificate_bound < chosen["exact_radius"]:
        raise ArithmeticError("actual layer-cycle lower certificate failed")
    receipt.update(classification="maximum independent Latin set", signs=signs, offset=offset,
        negative_vertices=negatives, literal_layer_cycles=cycles, actual_layer_pairings=pairings,
        total_signed_flux=total, literal_cycle_lower_bound=certificate_bound)
    return receipt


def fixture(mode=MODES[0]):
    if mode not in MODES:
        raise ValueError("literal351period mode")
    return dict(schema=SCHEMA, mode=mode, receiver=RETAINED, root=old.DEFAULT_ROOT,
                cochain=prior.cochain_rows(family_input()))


def receive_packet(packet):
    literal(packet)
    if type(packet) is not dict or set(packet) != {"schema", "mode", "receiver", "root", "cochain"}:
        raise ValueError("exact351period input fields")
    if packet["schema"] != SCHEMA or packet["mode"] not in MODES or packet["receiver"] != RETAINED:
        raise ValueError("explicit retained351schema/mode; completed casts rejected")
    old.root_guard(packet["root"])
    cochain = prior.decode_cochain(packet["cochain"])
    construction = lift(cochain, packet["root"])
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=dict(output_sort=OUTPUT_SORT,
        mode=packet["mode"], construction=prior.encode(construction))), automatic_promotions=0)


def certificate():
    examples = []
    for fluxes in ((Fraction(3, 10),) * 3 + (Fraction(1, 100),),
                   (Fraction(2, 5),) * 4,
                   (Fraction(1, 2), Fraction(0), Fraction(0), Fraction(0)),
                   (Fraction(1, 2),) * 4,
                   (Fraction(7, 31), Fraction(-2, 17), Fraction(5, 23), Fraction(11, 47))):
        construction = lift(family_input(fluxes))
        examples.append(dict(fluxes=fluxes, construction=construction,
            actual_low_radius_probe=candidate_check(construction["lifted_cochain"], construction["input_cochain"])))
    wrapped = phase_branches((Fraction(3, 10),) * 3 + (Fraction(1, 100),), (1, 1, 1, 1))
    return dict(theory=351, schema="Theory351FourFluxPeriodEvidence-v1", automatic_promotions=0,
        dependencies={p: sha256((ROOT / p).read_bytes()).hexdigest() for p in
                      ("apoly/theory350_period.py", "theory350-period.md", "theory350-independent-review.md",
                       "apoly/theory349_integral.py", "apoly/theory348_integral.py")},
        discovery_origin="receiver-local signed-flux branch lemma; no literature or source imports",
        exact_four_flux_family_examples=examples, wrapped_branch_example=wrapped,
        family_maximum=FAMILY_MAXIMUM, old_global_bounds_retained=[prior.LOWER, prior.UPPER],
        full_rank84_covering_radius_open=True,
        successor="arbitrary attachment phases: rigidity failure patterns and exact coupled cut/flow certificates",
        native_fixture_roundtrip=receive_packet(fixture()))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--certificate", action="store_true")
    parser.add_argument("--output")
    arguments = parser.parse_args()
    result = prior.encode(certificate() if arguments.certificate else receive_packet(fixture()))
    serialized = json.dumps(result, sort_keys=True, indent=2) + "\n"
    if arguments.output:
        output = Path(arguments.output)
        if output.exists():
            raise SystemExit("refuse to overwrite frozen period evidence")
        output.write_text(serialized)
    else:
        print(serialized)
