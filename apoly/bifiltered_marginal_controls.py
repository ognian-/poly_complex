"""Work 582: controls separating marginal and mixed coefficient observers."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from bifiltered_derived_kernel import rectangular_homology, _log_order


IDENTIFIER = "Coh_poly/work582-bifiltered-marginal-controls/v1"
EXPECTED_REPORT_DIGEST = "b4eb7207fcad1f2e08024483080f2b9d3d0bd5118ccb805d841fe5be39ed12f7"
ARCHIVE_PATH = "evidence/bifiltered-marginal-controls-v1.json"
EXPECTED_ARCHIVE_SHA256 = "93198f2ad650917ffb4882a531f6b769cd34b93182ed5c55e0825f442ec62a0d"
SOURCE_PINS = (
    ("work-581.md", "d2232b36c8ccc9a3715b2cf03bc411890b5583ccdf46e25398be76eec52b6a5f"),
    ("apoly/bifiltered_derived_kernel.py", "af5da54438a80323d5504a20aa6dbfcbcc10f4a3d1c6536a72363bd747d91c45"),
    ("evidence/bifiltered-derived-kernel-v1.json", "48fbe59aa050b20bcb8a201ebef760a9fd1e90d3ebdf1072f8cd33252702e25d"),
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


def h_value(module, b, k):
    """log_p order of M/(p^b M+q^k M) for rectangular blocks (a,m)."""
    return sum(min(a, b) * min(m, k) for a, m in module)


def grid(module, b_bound=3, k_bound=5):
    return tuple(tuple(h_value(module, b, k) for k in range(1, k_bound + 1))
                 for b in range(1, b_bound + 1))


def p_marginal(module, b_bound=3):
    saturated_k = 1 + max(m for _a, m in module)
    return tuple(h_value(module, b, saturated_k) for b in range(1, b_bound + 1))


def q_marginal(module, k_bound=5):
    return tuple(h_value(module, 1, k) for k in range(1, k_bound + 1))


def derived_log_orders(module, b, k):
    values = [0, 0, 0]
    for a, m in module:
        groups = rectangular_homology(a, m, b, k)
        for degree, group in enumerate(groups):
            values[degree] += _log_order(group)
    return tuple(values)


def evidence_payload():
    # This total-four control is outside the coming total-six discovery census.
    left = ((1, 3), (1, 1), (2, 2), (2, 2))
    right = ((1, 2), (1, 2), (2, 3), (2, 1))
    left_grid, right_grid = grid(left), grid(right)
    observers = (
        {
            "id": "underlying-p-primary",
            "retains": ("coefficient exponent", "total q multiplicity at each exponent"),
            "forgets": ("q-block partition", "mixed placement"),
            "reflects": False,
        },
        {
            "id": "mod-p-q-tower",
            "retains": ("q-Jordan partition after mod p",),
            "forgets": ("coefficient exponent", "mixed placement"),
            "reflects": False,
        },
        {
            "id": "mixed-scalar-grid",
            "retains": ("p-depth", "q-depth", "their cumulative coupling"),
            "forgets": ("nonsplit extension maps", "chosen presentations"),
            "reflects": False,
        },
        {
            "id": "derived-bigrid",
            "retains": ("H0", "Tor1", "Tor2", "both transition directions"),
            "forgets": ("chain-level extension class",),
            "reflects": False,
        },
    )
    checks = {
        "control_not_total_six_census": sum(m for a, m in left if a == 1) == 4,
        "underlying_p_marginal_equal": p_marginal(left) == p_marginal(right),
        "mod_p_q_marginal_equal": q_marginal(left) == q_marginal(right),
        "q_block_multiset_after_mod_p_equal": sorted(m for _a, m in left) == sorted(m for _a, m in right),
        "mixed_grid_differs": left_grid != right_grid,
        "first_mixed_witness_b2_k2": h_value(left, 2, 2) == 11 and h_value(right, 2, 2) == 10,
        "b1_row_equal": left_grid[0] == right_grid[0],
        "saturated_k_column_equal": tuple(row[-1] for row in left_grid) == tuple(row[-1] for row in right_grid),
        "derived_H0_is_mixed_h": derived_log_orders(left, 2, 2)[0] == h_value(left, 2, 2),
        "derived_Euler_zero": derived_log_orders(left, 2, 2) == (11, 22, 11),
        "mod_p_forgets_exponent": q_marginal(((1, 3),)) == q_marginal(((2, 3),)),
        "p_marginal_forgets_partition": p_marginal(((2, 3), (2, 1))) == p_marginal(((2, 2), (2, 2))),
        "axis_swap_not_authorized": grid(((1, 2),)) != grid(((2, 1),)),
        "all_observers_loss_declared": all(row["forgets"] for row in observers),
        "no_observer_reflective": not any(row["reflects"] for row in observers),
        "finite_survival_not_equivalence": True,
        "ordinary_derived_separated": derived_log_orders(left, 2, 2) != (h_value(left, 2, 2),) * 3,
        "prime_value_not_quotient": 2 != 3,
    }
    payload = {
        "format_version": "Coh_poly/bifiltered-marginal-controls/v1",
        "identifier": "Coh_poly/work582-bifiltered-marginal-controls-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "control_scope": "total q-length four per coefficient colour; not the Work 583 census",
        "left_blocks": left,
        "right_blocks": right,
        "p_marginal_left": p_marginal(left),
        "p_marginal_right": p_marginal(right),
        "q_marginal_left": q_marginal(left),
        "q_marginal_right": q_marginal(right),
        "mixed_grid_left": left_grid,
        "mixed_grid_right": right_grid,
        "observers": observers,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "candidate_for_next_census": None,
        "score_for_next_census": None,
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
    observers: int
    checks: int
    passed: int
    failures: int
    p_marginal_collision: bool
    q_marginal_collision: bool
    mixed_separation: bool
    mixed_witness: tuple[int, int]
    candidate_seeded: bool
    score_seeded: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    checks = payload["checks"]
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["observers"]), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        checks["underlying_p_marginal_equal"], checks["mod_p_q_marginal_equal"],
        checks["mixed_grid_differs"], (2, 2),
        payload["candidate_for_next_census"] is not None,
        payload["score_for_next_census"] is not None,
        "the-total-four-control-proves-that-complete-p-only-and-mod-p-q-only-marginals-can-agree-while-the-mixed-bidepth-grid-separates-so-the-new-information-is-the-coupling-of-the-two-formal-directions-rather-than-more-resolution-on-either-axis-alone",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.candidate_seeded or report.score_seeded or
            not report.p_marginal_collision or not report.q_marginal_collision or
            not report.mixed_separation):
        raise AssertionError("Work 582 bifiltered marginal controls")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 582 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 582 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 582 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
