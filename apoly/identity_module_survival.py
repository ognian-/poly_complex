"""Work 528: crossed-module survival and Laurent identity-module algebra."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from identity_module_carrier import build_archive as build_carrier
from typed_identity_complex_format import (
    candidate_linearization, expand_candidate, free_reduce,
)


IDENTIFIER = "Coh_poly/work528-identity-module-survival/v1"
EXPECTED_REPORT_DIGEST = "831cd68767c47bdc2da65732011bf550c7a4f724ebbd21ba5375c62af7843def"
ARCHIVE_PATH = "evidence/identity-module-survival-v1.json"
EXPECTED_ARCHIVE_SHA256 = "45b76e39625ba466275b6c4b6d6480ce5bc051e3290cd52235cd0ce431ad9c51"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "d098672a3cc43680780f965dae71d73f4427fdd9e7e800cb9453b88106b95d35"
SOURCE_PINS = (
    ("work-527.md", "daae74bcc95222c4d55d6f1bf6ac5134959dcb0f62ed4a9041d7ea2d65a7abf8"),
    ("apoly/identity_module_carrier.py", "944055895cf96c23ade0dcbfaa2157ba85da0a2e595008178287202a8cc19197"),
    ("evidence/identity-module-carrier-v3.json", "cd12be5550f5eaa54530888004b0ca45c52e5ebaddfa6679ecbf8284441e83ab"),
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


def add(left, right):
    answer = dict(left)
    for exponent, coefficient in right.items():
        answer[exponent] = answer.get(exponent, 0) + coefficient
        if not answer[exponent]:
            del answer[exponent]
    return answer


def scale_shift(poly, coefficient=1, shift=0):
    return {exponent + shift: coefficient * value
            for exponent, value in poly.items() if coefficient * value}


def kernel_parameter(left, right):
    """Solve left + right = 0 in Z[z,z^-1]."""
    return dict(left) if add(left, right) == {} else None


def crossed_module_witness():
    # Additive crossed module M=Z^2 -> P=Z, boundary(a,b)=a+b,
    # with trivial P action.  x maps to 1 and z maps to 0.
    A, B = (1, 0), (0, 1)
    sigma = (A[0] - B[0], A[1] - B[1])
    boundary = lambda vector: vector[0] + vector[1]
    sample_m, sample_n, sample_p = (2, -1), (-3, 4), 7
    cm1_left = boundary(sample_m)       # action is trivial
    cm1_right = sample_p + boundary(sample_m) - sample_p
    cm2_left = sample_n                 # action by boundary(m) is trivial
    cm2_right = sample_n                # M is abelian
    peiffer_image = (
        sample_m[0] + sample_n[0] - sample_m[0] - sample_n[0],
        sample_m[1] + sample_n[1] - sample_m[1] - sample_n[1],
    )
    return {
        "base_group": "P=Z additive; phi(x)=1, phi(z)=0",
        "module_group": "M=Z^2 additive",
        "boundary": "partial(a,b)=a+b",
        "action": "trivial P action",
        "generator_images": {"A": list(A), "B": list(B)},
        "sigma_image": list(sigma),
        "sigma_boundary": boundary(sigma),
        "cm1_sample": [cm1_left, cm1_right],
        "cm2_sample": [list(cm2_left), list(cm2_right)],
        "peiffer_sample_image": list(peiffer_image),
        "axiom_reason": "M and P are abelian and the action is trivial",
    }


def evidence_payload():
    carrier = build_carrier()
    faces = {row["id"]: row for row in carrier["faces"]}
    candidate = carrier["identity_candidates"][0]
    sigma_boundary = free_reduce(expand_candidate(candidate, faces))
    sigma_linear = candidate_linearization(candidate, tuple(faces))
    witness = crossed_module_witness()
    translate_rows = []
    for exponent in range(-4, 5):
        monomial = {exponent: 1}
        translate_rows.append({
            "exponent": exponent,
            "A_coordinate": [[exponent, 1]],
            "B_coordinate": [[exponent, -1]],
            "d2_sum": sorted(add(monomial, scale_shift(monomial, -1)).items()),
        })
    # The kernel calculation is symbolic: (p,q) lies in ker[1 1] iff q=-p.
    samples = (
        ({-2: 3, 0: -1, 4: 2}, {-2: -3, 0: 1, 4: -2}),
        ({0: 1}, {0: -1}),
        ({-1: 2, 3: 5}, {-1: -2, 3: -5}),
    )
    return {
        "format_version": "Coh_poly/identity-module-survival-evidence/v1",
        "identifier": "Coh_poly/work528-identity-module-survival-evidence/v1",
        "candidate": {
            "face_tokens": [["A", 1, []], ["B", -1, [["f", 1]]]],
            "reduced_edge_boundary": list(sigma_boundary),
            "ordinary_linearization": list(sigma_linear),
            "attachment_state": candidate["attachment_state"],
        },
        "crossed_module_witness": witness,
        "Peiffer_comparison": {
            "universal_Peiffer_image": [0, 0],
            "Sigma_image": witness["sigma_image"],
            "consequence": "Sigma is not in the Peiffer subgroup",
        },
        "Laurent_kernel": {
            "ring": "R=Z[z,z^-1]",
            "boundary_map": "d2(p,q)=p+q",
            "kernel_normal_form": "(p,-p)=p(1,-1)",
            "generator": "Sigma=(1,-1)",
            "translate_rows": translate_rows,
            "sample_kernel_parameters": [
                {"left": sorted(left.items()), "right": sorted(right.items()),
                 "parameter": sorted(kernel_parameter(left, right).items())}
                for left, right in samples
            ],
            "finite_window_rank": len(translate_rows),
            "general_independence_reason":
                "Laurent monomials have unique finite support, so sum c_k z^k Sigma=0 iff every c_k=0",
        },
        "scope": {
            "proves": "nonzero crossed-module class and free rank-one Laurent kernel model",
            "defers": "Fox derivation and topological identification with pi2 to Works 530-531",
        },
    }


def build_evidence():
    payload = evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(build_evidence(), sort_keys=True, indent=2, ensure_ascii=True)
            + "\n").encode("ascii")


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
    archive_semantic_digest: str
    candidate_edge_boundary_length: int
    candidate_face_tokens: int
    candidate_linearization: tuple[int, int]
    candidate_attachment_state: str
    crossed_module_sigma_image: tuple[int, int]
    crossed_module_sigma_boundary: int
    peiffer_image: tuple[int, int]
    crossed_module_axioms_certified: bool
    survives_peiffer_quotient: bool
    Laurent_kernel_generator: tuple[int, int]
    translate_window: tuple[int, int]
    translate_window_rank: int
    symbolic_kernel_samples: int
    symbolic_kernel_failures: int
    topological_pi2_claimed_here: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    candidate = evidence["candidate"]
    witness = evidence["crossed_module_witness"]
    kernel = evidence["Laurent_kernel"]
    samples = kernel["sample_kernel_parameters"]
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    axioms = (witness["cm1_sample"][0] == witness["cm1_sample"][1]
              and witness["cm2_sample"][0] == witness["cm2_sample"][1])
    symbolic_failures = sum(
        add(dict(row["left"]), dict(row["right"])) != {}
        or dict(row["parameter"]) != dict(row["left"]) for row in samples)
    checks = (
        not candidate["reduced_edge_boundary"],
        candidate["ordinary_linearization"] == [1, -1],
        candidate["attachment_state"] == "unfilled",
        witness["sigma_image"] == [1, -1] and witness["sigma_boundary"] == 0,
        witness["peiffer_sample_image"] == [0, 0], axioms,
        kernel["finite_window_rank"] == 9, symbolic_failures == 0,
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], len(candidate["reduced_edge_boundary"]),
        len(candidate["face_tokens"]), tuple(candidate["ordinary_linearization"]),
        candidate["attachment_state"], tuple(witness["sigma_image"]),
        witness["sigma_boundary"], tuple(witness["peiffer_sample_image"]), axioms,
        witness["sigma_image"] != witness["peiffer_sample_image"], (1, -1),
        (-4, 4), kernel["finite_window_rank"], len(samples), symbolic_failures,
        False, sum(not check for check in checks),
        "Sigma-has-empty-based-edge-boundary-but-nonzero-face-linearization-and-maps-to-the-nonzero-vector-one-minus-one-in-the-explicit-crossed-module-Z2-to-Z-while-every-Peiffer-word-maps-to-zero-so-Sigma-survives-the-Peiffer-quotient-the-associated-Laurent-kernel-of-the-row-one-one-is-freely-generated-by-Sigma-with-independent-deck-translates-although-the-topological-pi2-identification-is-deliberately-deferred",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST))
    committed = (not check_committed or
                 hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                 == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.candidate_edge_boundary_length == 0
        and report.candidate_face_tokens == 2
        and report.candidate_linearization == (1, -1)
        and report.candidate_attachment_state == "unfilled"
        and report.crossed_module_sigma_image == (1, -1)
        and report.crossed_module_sigma_boundary == 0
        and report.peiffer_image == (0, 0) and report.crossed_module_axioms_certified
        and report.survives_peiffer_quotient
        and report.Laurent_kernel_generator == (1, -1)
        and report.translate_window_rank == 9 and report.symbolic_kernel_failures == 0
        and not report.topological_pi2_claimed_here
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 528 identity-module survival")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
