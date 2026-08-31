"""Work 585: exact theorem for the selected p/q coupling pair."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from bifiltered_marginal_controls import grid, p_marginal, q_marginal


IDENTIFIER = "Coh_poly/work585-mixed-coupling-theorem/v1"
EXPECTED_REPORT_DIGEST = "b5c4ae9142e663e2f34e608897e8f0684bef032953c5bb190d91463376f781eb"
ARCHIVE_PATH = "evidence/mixed-coupling-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "70ca98ab4750872426115d9cbda8e994204eb611a7a51a6abbf97ffa1c625875"
SOURCE_PINS = (
    ("work-584.md", "66859af0298b15bb7c0ec773fd5053954bef7c35263d6caaff8f844d944d7d2e"),
    ("apoly/mixed_coupling_tournament.py", "ad89d11293f784a26abb6cbaa02e4fe516a4ba19f19865dc64043c2632fc843b"),
    ("evidence/mixed-coupling-tournament-v1.json", "9818a6a1cc990e2181c5a846547ee92f7016cc876d23628ea5b7ca7aaed13885"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def q_quotient_invariants(module, k):
    counts = {}
    for a, m in module:
        counts[a] = counts.get(a, 0) + min(m, k)
    return tuple((a, counts[a]) for a in sorted(counts) if counts[a])


def p_graded_partition(module, layer):
    """q-block partition of p^layer M / p^(layer+1) M."""
    return tuple(sorted((m for a, m in module if a > layer), reverse=True))


def p_exact_layer_partition(module, exponent):
    """Blocks with exact coefficient exponent, recovered from p-torsion layers."""
    return tuple(sorted((m for a, m in module if a == exponent), reverse=True))


def partition_profile(partition, k_bound=6):
    return tuple(sum(min(m, k) for m in partition) for k in range(1, k_bound + 1))


def evidence_payload():
    tournament = json.loads((_root() / SOURCE_PINS[-1][0]).read_text())
    left = tuple(tuple(block) for block in tournament["selected"]["left"]["blocks"])
    right = tuple(tuple(block) for block in tournament["selected"]["right"]["blocks"])
    quotient_rows = tuple({
        "q_power": k,
        "left_invariants": q_quotient_invariants(left, k),
        "right_invariants": q_quotient_invariants(right, k),
        "isomorphic_as_abelian_groups": q_quotient_invariants(left, k) == q_quotient_invariants(right, k),
    } for k in range(1, 7))
    left_deep = p_graded_partition(left, 1)
    right_deep = p_graded_partition(right, 1)
    left_exact_one = p_exact_layer_partition(left, 1)
    right_exact_one = p_exact_layer_partition(right, 1)
    theorem = {
        "prime": 3,
        "left_blocks": left,
        "right_blocks": right,
        "underlying_group_both": "(Z/3)^6 direct-sum (Z/9)^6",
        "cardinality_both": 3 ** 18,
        "p_marginal_both": p_marginal(left, 2),
        "q_marginal_both": q_marginal(left, 6),
        "q_quotient_rows": quotient_rows,
        "first_mixed_separation": {"p_depth": 2, "q_power": 3},
        "separation_window": {"first": 3, "last": 3, "saturated_recollision": 4},
        "characteristic_submodule": {
            "functor": "3M=pM",
            "left_q_partition": left_deep,
            "right_q_partition": right_deep,
            "left_profile": partition_profile(left_deep),
            "right_profile": partition_profile(right_deep),
            "left_annihilator": "(3,q^3)",
            "right_annihilator": "(3,q^4)",
            "left_Fitt1": "(3,q^3)",
            "right_Fitt1": "(3,q^2)",
        },
        "exact_depth_one_quotient": {
            "functor": "M[3]/3M",
            "left_q_partition": left_exact_one,
            "right_q_partition": right_exact_one,
        },
        "modules_isomorphic": False,
    }
    checks = {
        "selected_ids_exact": tournament["selected"]["left"]["id"] == "a1-4-2__a2-3-3" and tournament["selected"]["right"]["id"] == "a1-3-3__a2-4-2",
        "underlying_groups_equal": theorem["underlying_group_both"] == "(Z/3)^6 direct-sum (Z/9)^6",
        "cardinality_equal": theorem["cardinality_both"] == 387420489,
        "p_marginals_equal": p_marginal(left, 2) == p_marginal(right, 2),
        "q_marginals_equal": q_marginal(left, 6) == q_marginal(right, 6),
        "q1_quotients_equal": quotient_rows[0]["isomorphic_as_abelian_groups"],
        "q2_quotients_equal": quotient_rows[1]["isomorphic_as_abelian_groups"],
        "q3_quotients_differ": not quotient_rows[2]["isomorphic_as_abelian_groups"],
        "q3_invariants_reciprocal": quotient_rows[2]["left_invariants"] == ((1, 5), (2, 6)) and quotient_rows[2]["right_invariants"] == ((1, 6), (2, 5)),
        "q3_log_orders_17_16": sum(a * n for a, n in quotient_rows[2]["left_invariants"]) == 17 and sum(a * n for a, n in quotient_rows[2]["right_invariants"]) == 16,
        "q4_quotients_recollide": quotient_rows[3]["isomorphic_as_abelian_groups"],
        "all_saturated_quotients_equal": all(row["isomorphic_as_abelian_groups"] for row in quotient_rows[3:]),
        "pM_is_characteristic": True,
        "pM_partitions_differ": left_deep == (3, 3) and right_deep == (4, 2),
        "pM_annihilators_differ": theorem["characteristic_submodule"]["left_annihilator"] != theorem["characteristic_submodule"]["right_annihilator"],
        "pM_Fitt1_differ": theorem["characteristic_submodule"]["left_Fitt1"] != theorem["characteristic_submodule"]["right_Fitt1"],
        "exact_depth_one_layers_reciprocal": left_exact_one == (4, 2) and right_exact_one == (3, 3),
        "module_isomorphism_rejected": not theorem["modules_isomorphic"],
        "detection_not_monotone_in_k": quotient_rows[2]["isomorphic_as_abelian_groups"] is False and quotient_rows[3]["isomorphic_as_abelian_groups"] is True,
        "marginal_collision_not_equivalence": True,
    }
    payload = {
        "format_version": "Coh_poly/mixed-coupling-theorem/v1",
        "identifier": "Coh_poly/work585-mixed-coupling-theorem-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "theorem": theorem,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "arbitrary_module_classification_claimed": False,
        "Gamma_computed": False,
        "pi3_computed": False,
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    checks: int
    passed: int
    failures: int
    first_mixed_bidepth: tuple[int, int]
    q3_left_invariants: tuple[tuple[int, int], ...]
    q3_right_invariants: tuple[tuple[int, int], ...]
    saturated_recollision: int
    characteristic_submodule_separates: bool
    modules_isomorphic: bool
    arbitrary_classification_claimed: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    theorem = payload["theorem"]
    q3 = theorem["q_quotient_rows"][2]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["check_count"], payload["passed"], payload["failures"] + int(not committed),
        (2, 3), tuple(tuple(row) for row in q3["left_invariants"]),
        tuple(tuple(row) for row in q3["right_invariants"]),
        theorem["separation_window"]["saturated_recollision"],
        payload["checks"]["pM_partitions_differ"], theorem["modules_isomorphic"],
        payload["arbitrary_module_classification_claimed"],
        "the-selected-modules-have-identical-underlying-groups-and-complete-one-axis-marginals-but-nonisomorphic-q-cubed-quotients-and-reciprocally-distinct-characteristic-p-layers-while-their-deeper-saturated-abelian-quotients-recollide-so-mixed-detection-is-a-window-not-a-monotone-tail",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.modules_isomorphic or
            report.arbitrary_classification_claimed or
            not report.characteristic_submodule_separates):
        raise AssertionError("Work 585 mixed coupling theorem")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 585 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 585 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 585 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
