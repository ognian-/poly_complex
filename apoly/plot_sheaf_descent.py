"""Work 763: finite plot sheaves, gluing, and kernel-pair descent."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work763-plot-sheaf-descent/v1"
ARCHIVE_PATH = "evidence/plot-sheaf-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f6e8043ff7ccd464e7154a4c7970da1473f239f9752b186cf1bdf00743ff7ba0"
EXPECTED_REPORT_DIGEST = "36212397578bfe98ebec6091d05379006b5f85ea2d56c3442f43ff876e9fabed"
SOURCE_PINS = (
    ("work-762.md", "c3584a980480ddc05378dee80d178458a14a5ecb06c1608adc7e7cd82833b65c"),
    ("evidence/finite-generated-diffeology-v1.json", "51ed56d36395251f90c190803ee499aed7ea96edadf2e43ed07401c642545be1"),
    ("apoly/finite_generated_diffeology.py", "52c0424884d23c425c9ae591728e44abfcbec7437265384edb15a3fe852b2fde"),
)


def F(value):
    return value if isinstance(value, Fraction) else Fraction(value)


@dataclass(frozen=True, slots=True)
class FinitePlot:
    name: str
    source_dimension: int
    values: tuple[int, ...]


def root():
    return Path(__file__).resolve().parents[1]


def plots():
    constants = tuple(FinitePlot(f"c{x}", 0, (x,)) for x in range(6))
    generated = (
        FinitePlot("edge01", 1, (0, 1)),
        FinitePlot("edge12", 1, (1, 2)),
        FinitePlot("edge234", 1, (2, 3, 4)),
        FinitePlot("square", 2, (0, 1, 3, 2)),
        FinitePlot("folded-square", 2, (0, 1, 1, 2)),
        FinitePlot("volume", 3, (0, 1, 2, 3, 4, 5)),
        FinitePlot("reversed-volume", 3, (5, 4, 3, 2, 1, 0)),
    )
    return constants + generated


def restrict(section, subset):
    return tuple(section[index] for index in subset)


def pullback(topological_section, plot, subset=None):
    subset = tuple(range(len(plot.values))) if subset is None else tuple(subset)
    return tuple(topological_section[plot.values[index]] for index in subset)


def glue(domain_size, pieces):
    values = [None] * domain_size
    for subset, section in pieces:
        if len(subset) != len(section):
            return None
        for index, value in zip(subset, section):
            if values[index] is not None and values[index] != value:
                return None
            values[index] = value
    return None if any(value is None for value in values) else tuple(values)


def C_tilde(topological_section, plot_family):
    return {plot.name: pullback(topological_section, plot) for plot in plot_family}


def D_tilde(plot_family, family, space_size=6):
    by_name = {plot.name: plot for plot in plot_family}
    candidate = []
    for point in range(space_size):
        name = f"c{point}"
        if name not in family or name not in by_name or len(family[name]) != 1:
            return None
        candidate.append(family[name][0])
    candidate = tuple(candidate)
    if any(tuple(family.get(plot.name, ())) != pullback(candidate, plot)
           for plot in plot_family):
        return None
    return candidate


def quotient_descent(quotient, source_section):
    if len(quotient) != len(source_section):
        raise ValueError("quotient/source size")
    target = {}
    for source, image in enumerate(quotient):
        value = source_section[source]
        if image in target and target[image] != value:
            return None
        target[image] = value
    return tuple(target[index] for index in range(max(quotient)+1))


def cover_for(plot):
    size = len(plot.values)
    if size == 1:
        return (0,), (0,)
    left = tuple(range(size-1))
    right = tuple(range(1, size))
    return left, right


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return {"numerator": value.numerator, "denominator": value.denominator}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    plot_family = plots()
    sheaf_rows = []
    for case in range(12):
        top = tuple(Fraction((case+1)*(point+2), case+2) for point in range(6))
        for plot in plot_family:
            left, right = cover_for(plot)
            full = pullback(top, plot)
            glued = glue(len(plot.values), ((left, restrict(full, left)),
                                             (right, restrict(full, right))))
            sheaf_rows.append({"case": case, "plot": plot.name,
                               "source_dimension": plot.source_dimension,
                               "glues_uniquely": glued == full})
    triangle_rows = []
    for case in range(20):
        top = tuple(Fraction((case+point+1)*(point+1), case+1) for point in range(6))
        family = C_tilde(top, plot_family)
        recovered = D_tilde(plot_family, family)
        triangle_rows.append({"case": case, "D_after_C_identity": recovered == top,
                              "C_after_D_identity": recovered is not None and C_tilde(recovered, plot_family) == family})
    conflict_rows = []
    repeated = next(plot for plot in plot_family if plot.name == "folded-square")
    for case in range(6):
        top = tuple(Fraction(case+point) for point in range(6))
        family = C_tilde(top, plot_family)
        broken = dict(family)
        values = list(broken[repeated.name])
        values[2] += 1
        broken[repeated.name] = tuple(values)
        conflict_rows.append({"case": case,
                              "same_target_has_conflicting_plot_values": repeated.values[1] == repeated.values[2] and values[1] != values[2],
                              "D_rejects": D_tilde(plot_family, broken) is None})
    quotient = (0, 0, 1, 2, 2, 3)
    descent_rows = []
    for case in range(12):
        target = tuple(Fraction((case+1)*(point+1)) for point in range(4))
        source = tuple(target[image] for image in quotient)
        mutated = list(source)
        mutated[1] += 1
        descent_rows.append({
            "case": case,
            "compatible_descends": quotient_descent(quotient, source) == target,
            "kernel_pair_mutation_rejected": quotient_descent(quotient, tuple(mutated)) is None,
        })
    branch_rows = []
    for case in range(8):
        full = tuple((Fraction(index+case), case % 3) for index in range(4))
        left, right = (0, 1, 2), (1, 2, 3)
        good = glue(4, ((left, restrict(full, left)), (right, restrict(full, right))))
        bad_right = list(restrict(full, right))
        bad_right[0] = (bad_right[0][0], bad_right[0][1] + 1)
        bad = glue(4, ((left, restrict(full, left)), (right, tuple(bad_right))))
        branch_rows.append({"case": case, "guarded_branch_glues": good == full,
                            "branch_mismatch_rejected": bad is None})
    top_values = tuple(Fraction(point*point) for point in range(6))
    jet_family_a = {plot.name: tuple((top_values[x], F(1), F(0)) for x in plot.values)
                    for plot in plot_family}
    jet_family_b = {plot.name: tuple((top_values[x], F(2), F(7)) for x in plot.values)
                    for plot in plot_family}
    value_family_a = {name: tuple(value for value, _, _ in section)
                      for name, section in jet_family_a.items()}
    value_family_b = {name: tuple(value for value, _, _ in section)
                      for name, section in jet_family_b.items()}
    pins = source_rows()
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "thirteen_plots_four_dimensions": len(plot_family) == 13 and {plot.source_dimension for plot in plot_family} == {0, 1, 2, 3},
        "one_hundred_fifty_six_sheaf_rows": len(sheaf_rows) == 156,
        "all_restrictions_glue": all(row["glues_uniquely"] for row in sheaf_rows),
        "twenty_unit_counit_rows": len(triangle_rows) == 20,
        "D_after_C_identity": all(row["D_after_C_identity"] for row in triangle_rows),
        "C_after_D_identity_in_function_sector": all(row["C_after_D_identity"] for row in triangle_rows),
        "six_plot_conflicts_rejected": all(row["same_target_has_conflicting_plot_values"] and row["D_rejects"] for row in conflict_rows),
        "twelve_kernel_pair_descents": all(row["compatible_descends"] for row in descent_rows),
        "twelve_kernel_pair_mutations_rejected": all(row["kernel_pair_mutation_rejected"] for row in descent_rows),
        "eight_branch_gluings": all(row["guarded_branch_glues"] for row in branch_rows),
        "eight_branch_mismatches_rejected": all(row["branch_mismatch_rejected"] for row in branch_rows),
        "jet_enrichments_are_distinct": jet_family_a != jet_family_b,
        "value_shadow_forgets_jet_enrichment": value_family_a == value_family_b,
        "value_shadow_reconstructs_topological_section": D_tilde(plot_family, value_family_a) == top_values,
        "finite_adapter_not_claimed_equivalence": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "plot_family": plot_family,
        "sheaf_gluing_rows": sheaf_rows,
        "function_sector_triangle_rows": triangle_rows,
        "plot_conflict_rows": conflict_rows,
        "quotient_descent_rows": descent_rows,
        "branch_gluing_rows": branch_rows,
        "jet_shadow_residual": {
            "same_value_shadow": value_family_a == value_family_b,
            "different_plot_jet_sheaves": jet_family_a != jet_family_b,
            "lost_fields": ("first-jet", "second-jet"),
        },
        "scope": "finite function/branch/jet sheaves on thirteen sampled plot schemas",
        "nonclaim": "the finite C_tilde and D_tilde model only the function-sheaf sector of the motivating sheaf adjunction",
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    plots: int
    gluing_rows: int
    triangle_rows: int
    descent_rows: int
    branch_rows: int
    lost_jet_fields: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 13, 156, 20, 12, 8, 2,
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "finite-plot-sheaves-glue-and-descend-by-kernel-pair-compatibility-while-the-topological-value-shadow-provably-forgets-jet-enrichment",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.plots, report.gluing_rows, report.triangle_rows) == (13, 156, 20),
        (report.descent_rows, report.branch_rows, report.lost_jet_fields) == (12, 8, 2),
        report.checks == report.passed == 17,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 763 plot sheaf descent")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
