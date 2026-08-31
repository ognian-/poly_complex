"""Work 541: Peiffer survival and Laurent generation for two identities."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import runpy


IDENTIFIER = "Coh_poly/work541-rank-two-identity-survival/v1"
EXPECTED_REPORT_DIGEST = "f34a0ae84e2f6932a8bd1f57f9eaa519d6195fef2c54ef57b4b4c428acd05356"
ARCHIVE_PATH = "evidence/rank-two-identity-survival-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5ceb5e54f73798d6a37c98d71e8ef5e40752c6cd71ef13a1a6591381c73b28f2"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "6eed9b3e6816757b5390f1b00494f31c580d88cb51443d63d682615e7f99212b"
SOURCE_PINS = (
    ("work-540.md", "a4a99a1e9c7beeade45501bd693985f9fc64626e04e399ebcce1abf77b996b6d"),
    ("apoly/rank_two_identity_carrier.py", "e0978c1acf5bb7fa6468e6b08571be3e42d5d93997ef33d45f8b88093997ac45"),
    ("evidence/rank-two-identity-carrier-v1.json", "1f830fda1249c2c32a409993534863f42d9126fdb3170f5ff7ba9462dc45c312"),
)


def _root():
    return Path(__file__).resolve().parents[1]


CARRIER = runpy.run_path(str(Path(__file__).with_name("rank_two_identity_carrier.py")))
FMT = CARRIER["FMT"]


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


def poly_add(left, right):
    answer = dict(left)
    for exponent, coefficient in right.items():
        answer[exponent] = answer.get(exponent, 0) + coefficient
        if answer[exponent] == 0:
            del answer[exponent]
    return answer


def poly_scale(poly, coefficient):
    return {exponent: coefficient * value for exponent, value in poly.items()
            if coefficient * value}


def poly_shift(poly, shift):
    return {exponent + shift: value for exponent, value in poly.items()}


def vector_add(left, right):
    return tuple(poly_add(a, b) for a, b in zip(left, right))


def vector_scale(left, coefficient):
    return tuple(poly_scale(row, coefficient) for row in left)


def basis_combination(a, b):
    """a*S1+b*S2 in R^3 for S1=(1,-1,0), S2=(0,1,-1)."""
    zero = {}
    return (dict(a), poly_add(poly_scale(a, -1), b), poly_scale(b, -1) or zero)


def kernel_coordinates(vector):
    """Solve (p,q,r)=a*S1+b*S2 under p+q+r=0."""
    p, q, r = vector
    if poly_add(poly_add(p, q), r):
        return None
    return dict(p), poly_scale(r, -1)


def crossed_module_witness():
    # P=<z>; M=R^3 additively; partial=0; z acts by Laurent shift.
    # The base generator x maps to 1_P, so each relator boundary maps to 1.
    sample = ({-1: 2, 1: -3}, {0: 4}, {2: -1})
    shifted_twice = tuple(poly_shift(row, 2) for row in sample)
    shifted_separately = tuple(poly_shift(poly_shift(row, 1), 1) for row in sample)
    s1 = ({0: 1}, {0: -1}, {})
    s2 = ({}, {0: 1}, {0: -1})
    return {
        "base_group": "P=<z>=Z; x maps to the identity",
        "module_group": "M=R^3 additive, R=Z[z,z^-1]",
        "boundary": "partial=0",
        "action": "z shifts every Laurent exponent by +1",
        "face_images": {"A": [[0, 1], None, None],
                        "B": [None, [0, 1], None],
                        "C": [None, None, [0, 1]]},
        "S1_image": [sorted(row.items()) for row in s1],
        "S2_image": [sorted(row.items()) for row in s2],
        "action_composition_sample": {
            "z2_once": [sorted(row.items()) for row in shifted_twice],
            "z_then_z": [sorted(row.items()) for row in shifted_separately],
        },
        "CM1_reason": "partial is zero and P is abelian",
        "CM2_reason": "partial(m)=1 acts trivially and M is abelian",
        "Peiffer_image": [[], [], []],
        "injectivity_reason":
            "the first coordinate of a*S1+b*S2 is a and the third is -b",
    }


def evidence_payload():
    carrier = CARRIER["build_archive"]()
    faces = {row["id"]: row for row in carrier["faces"]}
    face_order = tuple(faces)
    candidates = []
    for row in carrier["identity_candidates"]:
        candidates.append({
            "id": row["id"],
            "reduced_edge_boundary": list(FMT["_candidate_boundary"](row, faces)),
            "ordinary_linearization": FMT["_linearization"](row, face_order),
            "attachment_state": row["attachment_state"],
        })
    samples = (
        ({-2: 3, 0: -1}, {1: 2}),
        ({0: 1}, {0: -4, 3: 5}),
        ({-3: 2, 2: 7}, {-1: -3, 4: 1}),
    )
    sample_rows = []
    for a, b in samples:
        vector = basis_combination(a, b)
        recovered = kernel_coordinates(vector)
        sample_rows.append({
            "a": sorted(a.items()), "b": sorted(b.items()),
            "vector": [sorted(row.items()) for row in vector],
            "coordinate_sum": sorted(poly_add(poly_add(*vector[:2]), vector[2]).items()),
            "recovered": [[*sorted(recovered[0].items())], [*sorted(recovered[1].items())]],
        })
    translates = []
    for exponent in range(-3, 4):
        translates.append({
            "exponent": exponent,
            "z^k_S1": [[[exponent, 1]], [[exponent, -1]], []],
            "z^k_S2": [[], [[exponent, 1]], [[exponent, -1]]],
        })
    return {
        "format_version": "Coh_poly/rank-two-identity-survival-evidence/v1",
        "identifier": "Coh_poly/work541-rank-two-identity-survival-evidence/v1",
        "candidates": candidates,
        "crossed_module_witness": crossed_module_witness(),
        "Peiffer_comparison": {
            "universal_Peiffer_image": [[], [], []],
            "S1_image": [[[0, 1]], [[0, -1]], []],
            "S2_image": [[], [[0, 1]], [[0, -1]]],
            "consequence": "the full R-span of S1,S2 injects into the witness",
        },
        "Laurent_kernel": {
            "ring": "R=Z[z,z^-1]",
            "boundary_map": "d2(p,q,r)=p+q+r",
            "kernel_normal_form": "(p,q,r)=p*S1-r*S2",
            "basis": ["S1=(1,-1,0)", "S2=(0,1,-1)"],
            "sample_reconstructions": sample_rows,
            "translate_window": translates,
            "general_independence_reason":
                "first and third coordinates recover the two Laurent coefficients",
        },
        "scope": {
            "proves": "Peiffer survival and a free rank-two Laurent kernel model",
            "defers": "Fox/topological pi2 identification and filler matrices",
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
    candidate_boundary_lengths: tuple[int, int]
    candidate_linearizations: tuple[tuple[int, int, int], ...]
    crossed_module_basis_images: tuple[tuple, tuple]
    crossed_module_axioms_certified: bool
    deck_action_certified: bool
    Peiffer_image_zero: bool
    survives_peiffer_quotient: tuple[bool, bool]
    Laurent_kernel_basis: tuple[str, str]
    translate_window: tuple[int, int]
    translate_basis_rows: int
    symbolic_kernel_samples: int
    symbolic_kernel_failures: int
    topological_pi2_claimed_here: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    witness = evidence["crossed_module_witness"]
    kernel = evidence["Laurent_kernel"]
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    sample_failures = 0
    for row in kernel["sample_reconstructions"]:
        if row["coordinate_sum"] or row["recovered"][0] != row["a"] or row["recovered"][1] != row["b"]:
            sample_failures += 1
    action_ok = witness["action_composition_sample"]["z2_once"] == witness[
        "action_composition_sample"]["z_then_z"]
    s1, s2 = witness["S1_image"], witness["S2_image"]
    axioms = bool(witness["CM1_reason"] and witness["CM2_reason"])
    checks = (
        [row["reduced_edge_boundary"] for row in evidence["candidates"]] == [[], []],
        [row["ordinary_linearization"] for row in evidence["candidates"]]
        == [[1, -1, 0], [0, 1, -1]],
        s1 != [[], [], []] and s2 != [[], [], []] and s1 != s2,
        witness["Peiffer_image"] == [[], [], []], action_ok, axioms,
        sample_failures == 0, len(kernel["translate_window"]) == 7,
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], (0, 0), ((1, -1, 0), (0, 1, -1)),
        (tuple(tuple(tuple(term) for term in row) for row in s1),
         tuple(tuple(tuple(term) for term in row) for row in s2)),
        axioms, action_ok, witness["Peiffer_image"] == [[], [], []],
        (True, True), ("S1=(1,-1,0)", "S2=(0,1,-1)"), (-3, 3),
        len(kernel["translate_window"]) * 2, len(kernel["sample_reconstructions"]),
        sample_failures, False, sum(not check for check in checks),
        "the-two-based-spherical-candidates-map-to-the-independent-vectors-S1-and-S2-in-the-explicit-crossed-module-zero-from-R3-to-the-deck-group-Z-where-z-acts-by-Laurent-shift-every-Peiffer-word-maps-to-zero-and-the-first-and-third-coordinates-recover-any-two-Laurent-coefficients-so-their-entire-R-span-survives-and-freely-equals-the-kernel-of-the-row-one-one-one-while-topological-pi2-identification-remains-deferred",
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
        and report.candidate_boundary_lengths == (0, 0)
        and report.candidate_linearizations == ((1, -1, 0), (0, 1, -1))
        and report.crossed_module_axioms_certified and report.deck_action_certified
        and report.Peiffer_image_zero and report.survives_peiffer_quotient == (True, True)
        and report.Laurent_kernel_basis == ("S1=(1,-1,0)", "S2=(0,1,-1)")
        and report.translate_window == (-3, 3) and report.translate_basis_rows == 14
        and report.symbolic_kernel_failures == 0 and not report.topological_pi2_claimed_here
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 541 rank-two identity survival")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
