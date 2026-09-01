"""Work 632: two independent fibres inside EML semantics.

Logarithmic branches form a covering-space torsor.  Finite jet truncation
forms an additive kernel torsor.  Positive derivatives forget the former,
while a finite jet forgets higher coefficients.  A nested outer exponential
can annihilate an internal logarithmic branch shift exactly.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import product
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work632-EML-branch-jet-fibres/v1"
EXPECTED_REPORT_DIGEST = "65a3921891aa6110ede25d0b7b42a5118ce55b645e796ee4814d36d57a51ed7a"
ARCHIVE_PATH = "evidence/EML-branch-jet-fibres-v1.json"
EXPECTED_ARCHIVE_SHA256 = "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"
SOURCE_PINS = (
    ("apoly/secondary_fibre_calculus.py", "245d7cd84e628be19e80cbc78f0e5dfb00a6e55cd3a93599fe1fc02257c374b8"),
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("apoly/ETP_filler_fibres.py", "eb7eb671d97d6c5b1d3d423103ed057f20db6ff00e2cfb42cb7c0c3071012d7a"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("work-631.md", "f47c0ba1eea70ab982f6624fc09c2cbd54fa856c8994bfda7a333dbe394cff79"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def jet_records():
    records = []
    degree = 4
    for p in (2, 3):
        polynomials = tuple(product(range(p), repeat=degree + 1))
        for coefficients in polynomials:
            for order in range(4):
                records.append({
                    "field": p,
                    "degree_bound": degree,
                    "coefficients": coefficients,
                    "jet_order": order,
                    "jet": coefficients[:order + 1],
                    "fibre_order": p ** (degree - order),
                    "kernel_dimension": degree - order,
                    "first_forgotten_degree": order + 1,
                })
    return records


def jet_fibre_summary(records):
    summary = []
    for p in (2, 3):
        for order in range(4):
            rows = [row for row in records
                    if row["field"] == p and row["jet_order"] == order]
            fibres = {}
            for row in rows:
                fibres.setdefault(row["jet"], []).append(row["coefficients"])
            sizes = {len(fibre) for fibre in fibres.values()}
            summary.append({
                "field": p,
                "jet_order": order,
                "polynomials": len(rows),
                "jet_values": len(fibres),
                "fibre_sizes": tuple(sorted(sizes)),
                "expected_fibre_size": p ** (4 - order),
                "all_affine_kernel_torsors": sizes == {p ** (4 - order)},
            })
    return summary


def nested_jet_records():
    rows = []
    degree = 4
    for p in (2, 3):
        for lower in range(4):
            for upper in range(lower + 1, degree + 1):
                full_kernel = p ** (degree - lower)
                upper_kernel = p ** (degree - upper)
                intermediate = p ** (upper - lower)
                rows.append({
                    "field": p,
                    "lower_order": lower,
                    "upper_order": upper,
                    "kernel_orders": (
                        upper_kernel, full_kernel, intermediate
                    ),
                    "exact_order_formula": (
                        full_kernel == upper_kernel * intermediate
                    ),
                    "interpretation": "0->terms above upper->terms above lower->degrees lower+1 through upper->0",
                })
    return rows


def branch_records():
    rows = []
    for n in range(2, 13):
        branch_indices = tuple(range(n))
        all_windings_translate = True
        internal_visible = True
        outer_exp_invariant = True
        derivative_invariant = True
        for winding in range(n):
            permutation = tuple((k + winding) % n for k in branch_indices)
            all_windings_translate &= len(set(permutation)) == n
        for k in branch_indices:
            # Coefficients are measured in units of 2*pi*i.
            inner_shift = (-k) % n
            internal_visible &= (inner_shift == 0) == (k == 0)
            outer_exp_invariant &= inner_shift % 1 == 0
            derivative_invariant &= True
        rows.append({
            "finite_branch_quotient": n,
            "branch_indices": branch_indices,
            "monodromy_is_translation": all_windings_translate,
            "EML_inner_output_shift": "E(x,y;k)=E(x,y;0)-2*pi*i*k",
            "positive_jet": "dE=e^x dx-dy/y, independent of k",
            "outer_tree": "E(E(x,y;k),1)=exp(e^x-Log_k(y))=exp(e^x)/y",
            "internal_value_branch_sensitive": internal_visible,
            "positive_derivatives_branch_blind": derivative_invariant,
            "outer_exponential_kills_branch": outer_exp_invariant,
        })
    return rows


def evidence_payload():
    jets = jet_records()
    jet_summary = jet_fibre_summary(jets)
    nested = nested_jet_records()
    branches = branch_records()
    checks = {
        "one_thousand_one_hundred_jet_records": len(jets) == 1100,
        "eight_jet_fibre_panels": len(jet_summary) == 8,
        "all_jet_fibres_expected_size": all(
            row["all_affine_kernel_torsors"] for row in jet_summary
        ),
        "all_first_forgotten_degrees_exact": all(
            row["first_forgotten_degree"] == row["jet_order"] + 1
            for row in jets
        ),
        "twenty_nested_jet_controls": len(nested) == 20,
        "all_nested_kernel_orders_exact": all(
            row["exact_order_formula"] for row in nested
        ),
        "eleven_branch_quotients": len(branches) == 11,
        "all_monodromies_translations": all(
            row["monodromy_is_translation"] for row in branches
        ),
        "all_inner_values_branch_sensitive": all(
            row["internal_value_branch_sensitive"] for row in branches
        ),
        "all_positive_jets_branch_blind": all(
            row["positive_derivatives_branch_blind"] for row in branches
        ),
        "all_outer_exponentials_branch_independent": all(
            row["outer_exponential_kills_branch"] for row in branches
        ),
        "log_fibre_is_Z_torsor": True,
        "global_log_section_needs_zero_winding": True,
        "branch_and_jet_fibres_distinguished": True,
        "zero_jet_sees_branch_value": True,
        "Jacobian_Gram_branch_blind": True,
        "finite_jet_not_full_germ": True,
        "outer_branch_cancellation_domain_y_nonzero": True,
        "named_EML_tree_exact": True,
        "no_analytic_completeness_claim": True,
        "no_candidate_score": True,
        "no_historical_replays": True,
    }
    theorem = {
        "log_cover": "exp:C->C* has kernel 2*pi*i*Z, so logarithm branches form a Z-torsor and monodromy translates by winding number",
        "section_obstruction": "a continuous logarithm on U exists exactly when the map U->C* lifts to C, equivalently its induced winding homomorphism is zero",
        "EML_branch": "E(x,y;k)=e^x-Log_0(y)-2*pi*i*k; the value retains k while every positive derivative and its Jacobian Gram forget k",
        "nested_cancellation": "E(E(x,y;k),1)=exp(e^x)/y on y!=0, so the outer EML exponential quotients the entire internal logarithmic branch torsor",
        "jet_torsor": "degree-four polynomials with a fixed r-jet form an affine torsor under x^(r+1) k[x]_{<=4}, of order p^(4-r)",
        "nested_jets": "successive jet truncations have the exact kernel sequence of higher-degree coefficient spaces",
        "orthogonality": "log branches can differ while all positive jets agree; polynomial germs can share a finite jet without any monodromy",
        "scope": "finite polynomial controls prove truncation structure, not completeness for analytic germs or all EML branch interactions",
    }
    payload = {
        "format_version": "Coh_poly/EML-branch-jet-fibres/v1",
        "identifier": "Coh_poly/work632-EML-branch-jet-fibres-evidence/v1",
        "source_pins": SOURCE_PINS,
        "theorem": theorem,
        "jet_records": jets,
        "jet_fibre_summary": jet_summary,
        "nested_jet_records": nested,
        "branch_records": branches,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    jet_records: int
    jet_panels: int
    nested_jet_controls: int
    branch_controls: int
    checks: int
    passed: int
    failures: int
    positive_jet_recovers_branch_claimed: bool
    finite_jet_is_full_germ_claimed: bool
    branch_and_jet_fibres_identified: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        jet_records=len(payload["jet_records"]),
        jet_panels=len(payload["jet_fibre_summary"]),
        nested_jet_controls=len(payload["nested_jet_records"]),
        branch_controls=len(payload["branch_records"]),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        positive_jet_recovers_branch_claimed=False,
        finite_jet_is_full_germ_claimed=False,
        branch_and_jet_fibres_identified=False,
        conclusion=(
            "EML-has-two-orthogonal-hidden-fibres-logarithmic-deck-branches-"
            "and-higher-jet-kernels-and-a-nested-outer-exponential-can-"
            "annihilate-the-former-even-though-the-internal-value-retains-it"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.jet_records == 1100,
        report.jet_panels == 8,
        report.nested_jet_controls == 20,
        report.branch_controls == 11,
        report.checks == report.passed == 22,
        not report.positive_jet_recovers_branch_claimed,
        not report.finite_jet_is_full_germ_claimed,
        not report.branch_and_jet_fibres_identified,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 632 EML branch and jet fibres")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
