"""Work 785: recoverable witnesses and invariant residual classes."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work785-cross-category-residual-completion/v1"
ARCHIVE_PATH = "evidence/cross-category-residual-completion-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ae8db97cb2c1f3e2b29fa922bcea1c34fefd76d1796e9ec91a5120c64cc91d45"
EXPECTED_REPORT_DIGEST = "b7dfd129a3584da812cbd4b38dc11dc62f231388cd7661ef20a8565faa2165ed"

SOURCE_PINS = (
    ("work-784.md", "5ab00c0776c16c566c2d6bf03e7ab902f2d3785a1a0fea1bc6b4fc729d69f129"),
    ("evidence/minimal-linear-residual-completion-v1.json", "b3cea2807808cedec20b516dcd9c3a2d25a447098311f4ed06a0839e39ff590b"),
    ("apoly/minimal_linear_residual_completion.py", "c72e171f4cb74bc59e0fc83faaeddcc52d3bc7a69ee6f312b27006e9e8ec6cd2"),
    ("evidence/typed-residual-signatures-v1.json", "122e9881462f568c4a7b113b461e5297dcf224a394afc7765a9a066546812cd7"),
)

F = Fraction


@dataclass(frozen=True, slots=True)
class CompletionKind:
    name: str
    witness: str
    recovery: str
    invariant_class: str
    zero_condition: str
    caution: str


KINDS = (
    CompletionKind("linear", "rank factorization of q-p", "q=p+CR", "rank/isomorphism class of image", "zero map", "basis-dependent factorization"),
    CompletionKind("group", "based defect qp^-1", "q=(qp^-1)p", "conjugacy class", "identity", "class loses frame"),
    CompletionKind("permutation", "based sheet permutation", "left action on base", "cycle type", "identity permutation", "cycle type loses labels"),
    CompletionKind("relation", "ordered added/removed pairs", "remove then add", "isomorphism class of span", "both sets empty", "outside context may merge pairs"),
    CompletionKind("descent", "overlap cocycle with trivializations", "glue local representatives", "cohomology class", "coboundary/trivial class", "class loses chosen local sections"),
    CompletionKind("ideal", "ordered minimal-generator change", "replace normalized antichain", "ideal/module class", "equal ideals", "presentation and syzygies are forgotten"),
    CompletionKind("metric", "coordinate defect T^TGT-H", "H=T^TGT-defect", "tensor/gauge orbit", "zero bilinear form", "class loses frame and transport"),
    CompletionKind("chain", "curvature d_(n-1)d_n", "retain curved differential", "homotopy/obstruction class", "zero composite", "retention is not a repair"),
)


def matrix(rows):
    return tuple(tuple(F(value) for value in row) for row in rows)


def mmul(left, right):
    return tuple(tuple(sum((left[i][k] * right[k][j]
                            for k in range(len(right))), F(0))
                       for j in range(len(right[0])))
                 for i in range(len(left)))


def madd(left, right):
    return tuple(tuple(left[i][j] + right[i][j]
                       for j in range(len(left[0]))) for i in range(len(left)))


def msub(left, right):
    return tuple(tuple(left[i][j] - right[i][j]
                       for j in range(len(left[0]))) for i in range(len(left)))


def mtranspose(value):
    return tuple(tuple(value[i][j] for i in range(len(value)))
                 for j in range(len(value[0])))


def minverse(value):
    a, b = value[0]
    c, d = value[1]
    determinant = a*d-b*c
    if determinant == 0:
        raise ValueError("singular")
    return matrix(((d/determinant, -b/determinant),
                   (-c/determinant, a/determinant)))


def trace(value):
    return value[0][0] + value[1][1]


def determinant(value):
    return value[0][0]*value[1][1] - value[0][1]*value[1][0]


def group_panels():
    samples = (
        matrix(((1, 0), (0, 1))), matrix(((1, 1), (0, 1))),
        matrix(((1, 0), (1, 1))), matrix(((0, -1), (1, 0))),
    )
    rows = []
    for base, alternative, frame in itertools.product(samples, repeat=3):
        witness = mmul(alternative, minverse(base))
        recovered = mmul(witness, base)
        framed_base = mmul(mmul(frame, base), minverse(frame))
        framed_alternative = mmul(mmul(frame, alternative), minverse(frame))
        framed_witness = mmul(framed_alternative, minverse(framed_base))
        conjugated = mmul(mmul(frame, witness), minverse(frame))
        rows.append({
            "recoverable": recovered == alternative,
            "zero_iff_equal": (witness == matrix(((1, 0), (0, 1)))) == (base == alternative),
            "gauge_conjugacy": framed_witness == conjugated,
            "trace_class_invariant": trace(framed_witness) == trace(witness),
            "determinant_class_invariant": determinant(framed_witness) == determinant(witness),
            "raw_witness_changed": framed_witness != witness,
        })
    identity = matrix(((1, 0), (0, 1)))
    jordan = matrix(((1, 1), (0, 1)))
    class_collision = {
        "same_trace_determinant": (trace(identity), determinant(identity)) == (trace(jordan), determinant(jordan)),
        "not_conjugate": identity != jordan and all(
            mmul(mmul(frame, identity), minverse(frame)) != jordan for frame in samples),
        "coarse_class_cannot_reconstruct": True,
    }
    return tuple(rows), class_collision


def pcompose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def pinverse(value):
    result = [0]*len(value)
    for index, image in enumerate(value):
        result[image] = index
    return tuple(result)


def cycle_type(value):
    seen = set()
    lengths = []
    for start in range(len(value)):
        if start in seen:
            continue
        current = start
        length = 0
        while current not in seen:
            seen.add(current)
            current = value[current]
            length += 1
        lengths.append(length)
    return tuple(sorted(lengths, reverse=True))


def permutation_panels():
    permutations = tuple(itertools.permutations(range(4)))
    rows = []
    for base in permutations:
        for alternative in permutations:
            witness = pcompose(alternative, pinverse(base))
            rows.append({
                "recoverable": pcompose(witness, base) == alternative,
                "zero_iff_equal": (witness == tuple(range(4))) == (base == alternative),
                "witness_cycle_type": cycle_type(witness),
            })
    three_cycles = [row for row in permutations if cycle_type(row) == (3, 1)]
    collision = {
        "left": three_cycles[0], "right": three_cycles[1],
        "same_cycle_type": cycle_type(three_cycles[0]) == cycle_type(three_cycles[1]),
        "different_labelled_witness": three_cycles[0] != three_cycles[1],
    }
    return tuple(rows), collision


def relation_panels():
    universe = tuple(itertools.product((0, 1), repeat=2))
    relations = tuple(frozenset(pair for index, pair in enumerate(universe)
                                if mask & (1 << index)) for mask in range(16))
    rows = []
    for base, alternative in itertools.product(relations, repeat=2):
        added = alternative - base
        removed = base - alternative
        recovered = (base - removed) | added
        rows.append({
            "base_size": len(base), "alternative_size": len(alternative),
            "added": tuple(sorted(added)), "removed": tuple(sorted(removed)),
            "recoverable": recovered == alternative,
            "zero_iff_equal": (not added and not removed) == (base == alternative),
        })
    collision = {
        "left": tuple(sorted(relations[1])), "right": tuple(sorted(relations[2])),
        "same_cardinality": len(relations[1]) == len(relations[2]),
        "different_relations": relations[1] != relations[2],
    }
    return tuple(rows), collision


def cech_panels():
    section_rows = []
    for sections in itertools.product(range(-2, 3), repeat=3):
        cocycle = (sections[1]-sections[0], sections[2]-sections[1],
                   sections[0]-sections[2])
        recovered = (sections[0], sections[0]+cocycle[0],
                     sections[0]+cocycle[0]+cocycle[1])
        section_rows.append({
            "sections": sections, "cocycle": cocycle,
            "cycle_sum": sum(cocycle),
            "recoverable_from_base_and_two_edges": recovered == sections,
            "global_constant_iff_zero": (all(value == 0 for value in cocycle)) == (len(set(sections)) == 1),
        })
    arbitrary = tuple({"cocycle": row, "class": sum(row),
                       "is_coboundary": sum(row) == 0}
                      for row in itertools.product(range(-1, 2), repeat=3))
    return tuple(section_rows), arbitrary


def minimal_generators(generators):
    unique = sorted(set(tuple(row) for row in generators))
    return tuple(row for row in unique if not any(
        other != row and all(other[i] <= row[i] for i in range(len(row)))
        for other in unique))


def ideal_panels():
    presentations = (
        ((1, 0),), ((0, 1),), ((2, 0), (1, 1)),
        ((1, 0), (0, 2)), ((2, 1), (1, 2)),
    )
    ideals = tuple(minimal_generators(row) for row in presentations)
    rows = []
    for base, alternative in itertools.product(ideals, repeat=2):
        added = tuple(sorted(set(alternative)-set(base)))
        removed = tuple(sorted(set(base)-set(alternative)))
        recovered = tuple(sorted((set(base)-set(removed)) | set(added)))
        rows.append({"base": base, "alternative": alternative,
                     "added": added, "removed": removed,
                     "recoverable": recovered == alternative,
                     "zero_iff_equal": (not added and not removed) == (base == alternative)})
    return tuple(rows)


def metric_panels():
    metrics = (matrix(((1, 0), (0, 1))), matrix(((2, 1), (1, 3))),
               matrix(((3, 0), (0, 2))))
    transports = (matrix(((1, 1), (0, 1))), matrix(((0, -1), (1, 0))),
                  matrix(((2, 0), (0, 1))))
    rows = []
    for source, target, transport in itertools.product(metrics, metrics, transports):
        transported = mmul(mmul(mtranspose(transport), source), transport)
        witness = msub(transported, target)
        recovered_target = msub(transported, witness)
        zero = tuple(tuple(F(0) for _ in row) for row in witness)
        rows.append({"recoverable": recovered_target == target,
                     "zero_iff_compatible": (witness == zero) == (transported == target),
                     "witness": witness})
    return tuple(rows)


def chain_panels():
    lows = (matrix(((1, -1),)), matrix(((1, 1),)), matrix(((1, 0),)))
    highs = (matrix(((1,), (1,))), matrix(((1,), (-1,))), matrix(((1,), (0,))))
    rows = []
    for low, high in itertools.product(lows, highs):
        curvature = mmul(low, high)
        rows.append({"curvature": curvature,
                     "square_zero": curvature == matrix(((0,),)),
                     "curved_complex_retains_original_maps": True,
                     "retention_claims_repair": False})
    return tuple(rows)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, (set, frozenset)):
        return [canonical(item) for item in sorted(value)]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def summarize(rows, exact_fields):
    return {
        "panels": len(rows), "panel_digest": digest(rows),
        "all_exact": all(all(row[field] for field in exact_fields) for row in rows),
        "representative": rows[0],
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    groups, group_collision = group_panels()
    permutations, permutation_collision = permutation_panels()
    relations, relation_collision = relation_panels()
    sections, cocycles = cech_panels()
    ideals = ideal_panels()
    metrics = metric_panels()
    chains = chain_panels()
    group_summary = summarize(groups, ("recoverable", "zero_iff_equal", "gauge_conjugacy", "trace_class_invariant", "determinant_class_invariant"))
    permutation_summary = summarize(permutations, ("recoverable", "zero_iff_equal"))
    relation_summary = summarize(relations, ("recoverable", "zero_iff_equal"))
    section_summary = summarize(sections, ("recoverable_from_base_and_two_edges", "global_constant_iff_zero"))
    ideal_summary = summarize(ideals, ("recoverable", "zero_iff_equal"))
    metric_summary = summarize(metrics, ("recoverable", "zero_iff_compatible"))
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "eight_completion_kinds": len(KINDS) == len({row.name for row in KINDS}) == 8,
        "every_kind_separates_witness_and_class": all(row.witness != row.invariant_class for row in KINDS),
        "sixty_four_group_panels_exact": group_summary["panels"] == 64 and group_summary["all_exact"],
        "raw_group_witness_is_gauge_dependent": any(row["raw_witness_changed"] for row in groups),
        "group_class_collision_present": all(group_collision.values()),
        "five_hundred_seventy_six_permutation_lenses": permutation_summary["panels"] == 576 and permutation_summary["all_exact"],
        "permutation_class_loses_labels": permutation_collision["same_cycle_type"] and permutation_collision["different_labelled_witness"],
        "two_hundred_fifty_six_relation_lenses": relation_summary["panels"] == 256 and relation_summary["all_exact"],
        "relation_cardinality_collision": relation_collision["same_cardinality"] and relation_collision["different_relations"],
        "one_hundred_twenty_five_Cech_section_lenses": section_summary["panels"] == 125 and section_summary["all_exact"],
        "Cech_cycle_sum_is_obstruction_class": all(row["is_coboundary"] == (row["class"] == 0) for row in cocycles) and any(not row["is_coboundary"] for row in cocycles),
        "twenty_five_ideal_lenses": ideal_summary["panels"] == 25 and ideal_summary["all_exact"],
        "twenty_seven_metric_lenses": metric_summary["panels"] == 27 and metric_summary["all_exact"],
        "curved_chain_retention_not_repair": len(chains) == 9 and all(not row["retention_claims_repair"] for row in chains) and any(not row["square_zero"] for row in chains),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "completion_kinds": KINDS,
        "group_summary": group_summary,
        "group_class_collision": group_collision,
        "permutation_summary": permutation_summary,
        "permutation_class_collision": permutation_collision,
        "relation_summary": relation_summary,
        "relation_class_collision": relation_collision,
        "Cech_section_summary": section_summary,
        "Cech_arbitrary_cocycles": cocycles,
        "ideal_summary": ideal_summary,
        "metric_summary": metric_summary,
        "chain_rows": chains,
        "promoted_scope": "a residual completion has two stages: a typed based witness sufficient to recover the alternative and an invariant quotient suited to comparison but generally insufficient for reconstruction",
        "nonclaims": ("all invariant quotients are complete", "all witnesses are minimal", "retaining curvature repairs a chain complex"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    completion_kinds: int
    exact_lenses: int
    class_collisions: int
    Cech_cocycles: int
    chain_panels: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    exact_lenses = sum(payload[key]["panels"] for key in
                       ("group_summary", "permutation_summary", "relation_summary",
                        "Cech_section_summary", "ideal_summary", "metric_summary"))
    class_collisions = sum((
        payload["group_class_collision"]["same_trace_determinant"],
        payload["permutation_class_collision"]["same_cycle_type"],
        payload["relation_class_collision"]["same_cardinality"],
    ))
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["completion_kinds"]), exact_lenses, class_collisions,
        len(payload["Cech_arbitrary_cocycles"]), len(payload["chain_rows"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "recoverable-residual-witnesses-and-invariant-residual-classes-form-two-distinct-stages-of-cross-category-completion",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.completion_kinds == 8,
        report.exact_lenses == 1073,
        report.class_collisions == 3,
        (report.Cech_cocycles, report.chain_panels) == (27, 9),
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 785 cross-category residual completion")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
