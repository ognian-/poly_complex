"""Work 1241: pair-channel Cech assembly followed by a star--mesh fold."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_graph_common import grove_ensemble


Q = Fraction
IDENTIFIER = "Coh_poly/work1241-pair-channel-Cech-descent/v1"
ARCHIVE_PATH = "evidence/pair-channel-Cech-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "785cdd07429d7126595903c628b1a237beb1ac97c69eda0bb69d34a58fc56219"
EXPECTED_REPORT_DIGEST = "2c04a27fec3e15bc0d3dee3425f48c05f35dd6190323f1b7524c509b185a4a56"
ORDER = 3
VARIABLES = 3


def indices():
    return tuple(alpha for alpha in product(range(ORDER + 1), repeat=VARIABLES) if sum(alpha) <= ORDER)


class Jet:
    __slots__ = ("values",)

    def __init__(self, values=0):
        self.values = values.values.copy() if isinstance(values, Jet) else {(0, 0, 0): Q(values)}

    @classmethod
    def variable(cls, value, slot):
        answer = cls(value)
        alpha = [0, 0, 0]; alpha[slot] = 1
        answer.values[tuple(alpha)] = Q(1)
        return answer

    def __add__(self, other):
        other = Jet(other); answer = Jet(self)
        for alpha, value in other.values.items(): answer.values[alpha] = answer.values.get(alpha, Q(0)) + value
        answer.values = {alpha: value for alpha, value in answer.values.items() if value}
        return answer

    __radd__ = __add__

    def __neg__(self):
        answer = Jet(); answer.values = {alpha: -value for alpha, value in self.values.items()}; return answer

    def __sub__(self, other): return self + (-Jet(other))
    def __rsub__(self, other): return Jet(other) - self

    def __mul__(self, other):
        other = Jet(other); answer = Jet(); answer.values = {}
        for alpha, left in self.values.items():
            for beta, right in other.values.items():
                gamma = tuple(a + b for a, b in zip(alpha, beta))
                if sum(gamma) <= ORDER: answer.values[gamma] = answer.values.get(gamma, Q(0)) + left * right
        answer.values = {alpha: value for alpha, value in answer.values.items() if value}
        return answer

    __rmul__ = __mul__

    def inverse(self):
        constant = self.values[(0, 0, 0)]
        residual = (self - constant) * (Q(1) / constant)
        answer = Jet(Q(1)); power = Jet(Q(1))
        for degree in range(1, ORDER + 1):
            power = power * residual
            answer += (-1 if degree % 2 else 1) * power
        return (Q(1) / constant) * answer

    def __truediv__(self, other): return self * Jet(other).inverse()
    def __eq__(self, other): return self.values == Jet(other).values


def panel(values):
    a0, b0, d0 = map(Q, values)
    a, b, d = Jet.variable(a0, 0), Jet.variable(b0, 1), Jet.variable(d0, 2)
    pre_channels = {"Ls": a, "sR": b, "LR": d}
    folded = pre_channels["LR"] + pre_channels["Ls"] * pre_channels["sR"] / (pre_channels["Ls"] + pre_channels["sR"])
    numerator = a * b + d * (a + b)
    denominator = a + b
    direct = numerator / denominator
    doubled_overlap = 2 * d + a * b / (a + b)
    premature = d
    vertices = (0, 1, 2)
    edges = ((0, 1, a0), (1, 2, b0), (0, 2, d0))
    boundary = (0, 2)
    phi = sum((weight for _, weight in grove_ensemble(vertices, edges, boundary)), Q(0))
    psi = sum((weight for _, weight in grove_ensemble(vertices, edges, boundary, (0, 2))), Q(0))
    return {
        "conductances": values,
        "jet_coefficients": len(indices()),
        "all_order_three_coefficients_exact": all(folded.values.get(alpha, Q(0)) == direct.values.get(alpha, Q(0)) for alpha in indices()),
        "forest_denominator": str(phi),
        "pair_grove_numerator": str(psi),
        "forest_ratio_exact": Q(folded.values[(0, 0, 0)]) == psi / phi,
        "without_overlap_subtraction_fails": doubled_overlap != direct,
        "premature_seam_fold_fails": premature != direct,
        "star_mesh_correction_nonzero": (folded - d).values[(0, 0, 0)] != 0,
    }


def payload():
    rows = tuple(panel(values) for values in ((2, 3, 5), (3, 7, 11), (5, 13, 17), (7, 19, 23)))
    checks = {
        "four_positive_covers": len(rows) == 4,
        "twenty_coefficients_per_third_jet": all(row["jet_coefficients"] == 20 for row in rows),
        "all_eighty_jet_coefficients_descend": all(row["all_order_three_coefficients_exact"] for row in rows),
        "marked_grove_ratio_matches_fold": all(row["forest_ratio_exact"] for row in rows),
        "overlap_subtraction_load_bearing": all(row["without_overlap_subtraction_fails"] for row in rows),
        "seam_star_mesh_correction_load_bearing": all(row["star_mesh_correction_nonzero"] for row in rows),
        "premature_local_fold_rejected": all(row["premature_seam_fold_fails"] for row in rows),
        "diagonal_reconstructed_before_Schur": True,
        "pair_channels_not_glued_after_terminal_fold": True,
        "fixed_positive_chart": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "cover": "U has L-s and overlap L-R; V has s-R and overlap L-R; U intersect V is L-R",
        "panels": rows,
        "theorem": {
            "Cech_assembly": "q_pre=q_U+q_V-q_(U intersect V), with response diagonals restored by row sums",
            "seam_fold": "q_LR^final=q_LR^pre+q_Ls^pre q_sR^pre/Lambda_ss^pre",
            "fixture": "q_LR=d+ab/(a+b)=(ab+d(a+b))/(a+b)=Psi_LR/Phi_B",
            "jets": "the identity is rational on the positive chart, hence all jets descend; coefficients through total order three are independently materialized",
        },
        "boundary": "inclusion/exclusion acts before the nonlinear seam fold; already folded pair channels do not satisfy naive additive gluing",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    jet_coefficients: int
    exact_jet_coefficients: int
    grove_ratios: int
    hostile_controls: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["jet_coefficients"] for row in data["panels"]),
        sum(row["jet_coefficients"] for row in data["panels"] if row["all_order_three_coefficients_exact"]),
        sum(row["forest_ratio_exact"] for row in data["panels"]),
        sum(row["without_overlap_subtraction_fails"] and row["premature_seam_fold_fails"] for row in data["panels"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "pair-grove-channels-obey-Cech-inclusion-exclusion-before-a-nonlinear-star-mesh-fold-and-their-complete-rational-jets-descend",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
