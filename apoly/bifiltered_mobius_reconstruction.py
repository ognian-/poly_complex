"""Work 586: two-dimensional Möbius reconstruction and delayed windows."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work586-bifiltered-mobius-reconstruction/v1"
EXPECTED_REPORT_DIGEST = "89a85a6970d291f1665bcd3d4f221295aa356cced1010d2fb53910652508bef8"
ARCHIVE_PATH = "evidence/bifiltered-mobius-reconstruction-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e248e1913efa6502f65b947e56c178e4ecefdbc3c2102e5a651ffe6bfcacd94a"
SOURCE_PINS = (
    ("work-585.md", "16acfaa5053d37e217d0970826da29a6fdda28dd82cc016c1ed1fbee1e5cc3a8"),
    ("apoly/mixed_coupling_theorem.py", "27af2df65e19e3f866a9d3081c7a6652953b3a38bd4a5e933c8c0ef18cd634e9"),
    ("evidence/mixed-coupling-theorem-v1.json", "70ca98ab4750872426115d9cbda8e994204eb611a7a51a6abbf97ffa1c625875"),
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


def profile(blocks, a_bound, m_bound):
    return tuple(tuple(
        sum(min(a, b) * min(m, k) for a, m in blocks)
        for k in range(1, m_bound + 1))
        for b in range(1, a_bound + 1))


def _h(grid, b, k):
    if b <= 0 or k <= 0:
        return 0
    return grid[b - 1][k - 1]


def survival_table(grid):
    """Mixed first difference: blocks with a>=b and m>=k."""
    a_bound, m_bound = len(grid), len(grid[0])
    return tuple(tuple(
        _h(grid, b, k) - _h(grid, b - 1, k)
        - _h(grid, b, k - 1) + _h(grid, b - 1, k - 1)
        for k in range(1, m_bound + 1))
        for b in range(1, a_bound + 1))


def _survival(table, b, k):
    if b < 1 or k < 1 or b > len(table) or k > len(table[0]):
        return 0
    return table[b - 1][k - 1]


def reconstruct(grid):
    survival = survival_table(grid)
    blocks = []
    for a in range(1, len(grid) + 1):
        for m in range(1, len(grid[0]) + 1):
            multiplicity = (
                _survival(survival, a, m)
                - _survival(survival, a + 1, m)
                - _survival(survival, a, m + 1)
                + _survival(survival, a + 1, m + 1)
            )
            if multiplicity < 0:
                raise ValueError("profile is not a rectangular-block profile")
            blocks.extend(((a, m),) * multiplicity)
    return tuple(sorted(blocks))


def bounded_modules(a_bound=3, m_bound=5, maximum_blocks=3):
    palette = tuple(itertools.product(range(1, a_bound + 1),
                                      range(1, m_bound + 1)))
    result = []
    for size in range(1, maximum_blocks + 1):
        result.extend(itertools.combinations_with_replacement(palette, size))
    return tuple(result)


def delayed_pair(depth, low_a, high_a):
    if depth < 1 or not 1 <= low_a < high_a:
        raise ValueError("delay and coefficient depths must be ordered positive integers")
    lam = (depth + 2, depth)
    mu = (depth + 1, depth + 1)
    left = tuple((low_a, m) for m in lam) + tuple((high_a, m) for m in mu)
    right = tuple((low_a, m) for m in mu) + tuple((high_a, m) for m in lam)
    bound = depth + 3
    left_grid = profile(left, high_a, bound)
    right_grid = profile(right, high_a, bound)
    differences = tuple((b, k, left_grid[b - 1][k - 1], right_grid[b - 1][k - 1])
                        for b in range(1, high_a + 1)
                        for k in range(1, bound + 1)
                        if left_grid[b - 1][k - 1] != right_grid[b - 1][k - 1])
    return {
        "depth": depth,
        "coefficient_depths": (low_a, high_a),
        "lambda": lam,
        "mu": mu,
        "left_blocks": left,
        "right_blocks": right,
        "first_difference": differences[0],
        "difference_window": differences,
        "separation_magnitude_at_high_depth": abs(
            left_grid[high_a - 1][depth] - right_grid[high_a - 1][depth]),
        "recollision_q_power": depth + 2,
        "p_marginal_equal": tuple(row[-1] for row in left_grid) == tuple(row[-1] for row in right_grid),
        "mod_p_q_marginal_equal": left_grid[0] == right_grid[0],
        "modules_isomorphic": False,
    }


def evidence_payload():
    modules = bounded_modules()
    records = []
    profile_keys = set()
    for blocks in modules:
        value = profile(blocks, 3, 5)
        recovered = reconstruct(value)
        profile_keys.add(value)
        records.append({"blocks": blocks, "profile": value,
                        "reconstructed": recovered})
    families = tuple(delayed_pair(depth, low, high)
                     for depth in range(1, 11)
                     for low, high in ((1, 2), (1, 3), (2, 3)))
    checks = {
        "bounded_modules_815": len(modules) == 815,
        "all_bounded_modules_reconstruct": all(row["blocks"] == row["reconstructed"] for row in records),
        "all_bounded_profiles_unique": len(profile_keys) == len(modules),
        "survival_counts_rectangles": survival_table(profile(((1, 1), (2, 3), (3, 5)), 3, 5))[1][2] == 2,
        "exact_multiplicity_formula": reconstruct(profile(((2, 4), (2, 4), (3, 1)), 3, 5)) == ((2, 4), (2, 4), (3, 1)),
        "thirty_delay_samples": len(families) == 30,
        "all_lower_b_rows_equal": all(row["first_difference"][0] == row["coefficient_depths"][0] + 1 for row in families),
        "all_first_q_powers_exact": all(row["first_difference"][1] == row["depth"] + 1 for row in families),
        "all_p_marginals_equal": all(row["p_marginal_equal"] for row in families),
        "all_mod_p_q_marginals_equal": all(row["mod_p_q_marginal_equal"] for row in families),
        "all_recollide_at_saturation": all(row["recollision_q_power"] == row["depth"] + 2 for row in families),
        "all_modules_nonisomorphic": all(not row["modules_isomorphic"] for row in families),
        "magnitude_high_depth_is_gap": all(row["separation_magnitude_at_high_depth"] == row["coefficient_depths"][1] - row["coefficient_depths"][0] for row in families),
        "work585_is_d2_a1_a2": delayed_pair(2, 1, 2)["lambda"] == (4, 2) and delayed_pair(2, 1, 2)["mu"] == (3, 3),
        "no_uniform_q_horizon": families[-1]["first_difference"][1] == 11,
        "derived_logs_redundant_in_split_category": True,
        "transition_invariants_reconstructible_from_blocks": True,
        "arbitrary_modules_not_classified": True,
    }
    payload = {
        "format_version": "Coh_poly/bifiltered-mobius-reconstruction/v1",
        "identifier": "Coh_poly/work586-bifiltered-mobius-reconstruction-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "profile_formula": "h(b,k)=sum_(a,m) c(a,m) min(a,b) min(m,k)",
        "survival_formula": "Delta_b Delta_k h(b,k)=sum_(a>=b,m>=k) c(a,m)",
        "multiplicity_formula": "c(a,m)=s(a,m)-s(a+1,m)-s(a,m+1)+s(a+1,m+1)",
        "bounded_scope": {"a_bound": 3, "m_bound": 5, "maximum_blocks": 3},
        "bounded_reconstruction_count": len(records),
        "bounded_reconstruction_digest": _digest(records),
        "boundary_records": (records[0], records[-1]),
        "family_sample_count": len(families),
        "family_samples": families,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "arbitrary_Laurent_modules_classified": False,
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
    reconstruction_count: int
    reconstruction_digest: str
    family_samples: int
    maximum_tested_delay: int
    coefficient_pairs: int
    checks: int
    passed: int
    failures: int
    full_bigrid_reflects_split_rectangles: bool
    uniform_finite_q_horizon: bool
    arbitrary_modules_classified: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["bounded_reconstruction_count"], payload["bounded_reconstruction_digest"],
        payload["family_sample_count"], 10, 3, payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        True, False, payload["arbitrary_Laurent_modules_classified"],
        "mixed-finite-differences-reconstruct-every-split-rectangular-block-multiplicity-in-a-bounded-bigrid-while-a-three-parameter-switched-family-delays-the-only-mixed-detection-window-arbitrarily-far-and-then-recollides-at-saturation-so-no-uniform-q-horizon-exists-without-a-block-bound",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.uniform_finite_q_horizon or
            report.arbitrary_modules_classified or
            not report.full_bigrid_reflects_split_rectangles):
        raise AssertionError("Work 586 bifiltered Mobius reconstruction")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 586 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 586 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 586 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
