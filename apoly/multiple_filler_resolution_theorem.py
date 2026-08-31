"""Work 548: scoped theorem family for multiple fillers and resolutions."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work548-multiple-filler-resolution-theorem/v1"
EXPECTED_REPORT_DIGEST = "7ae778036f0fbaf866d20255d7cc8c94a71ae625dff094d4f46a57193c5ba850"
ARCHIVE_PATH = "evidence/multiple-filler-resolution-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "647a54d66aca9f008c14776486018d53f0aab890fd3b199b8c8fdcc1d40b947f"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "a29b54e30eee4f986a6c1c706548d71ce97caedd7822b141fddbb4a855ec8ddd"
SOURCE_PINS = (
    ("work-547.md", "1ce3c32a9c8b66183e572943a9330d984c94be1fd5658f2fd97791a9daa5c13f"),
    ("apoly/multiple_filler_adapter_intersection.py", "b95913995b273226a8d05dac11d8ed32d52cdf1a39cc5e3fd332ef93774a6f34"),
    ("evidence/multiple-filler-adapter-intersection-v1.json", "c5970c4a1776db7dc9bec659822831960d1abc3fc84c74d7cf844e33984ef732"),
)
SEALED_EVIDENCE = (
    ("evidence/rank-two-identity-carrier-v1.json", "1f830fda1249c2c32a409993534863f42d9126fdb3170f5ff7ba9462dc45c312"),
    ("evidence/rank-two-identity-survival-v1.json", "5ceb5e54f73798d6a37c98d71e8ef5e40752c6cd71ef13a1a6591381c73b28f2"),
    ("evidence/rank-two-forest-transport-v1.json", "55c614b4bd223ce8594867d15755c281e3aab3e62cd9be671caf814df49a4c51"),
    ("evidence/principal-filler-resolution-v1.json", "793ce83766e1b26cf73cf5e2a0fa47b2dbd04953b06f67ce1f45dbeee4085a4a"),
    ("evidence/mixed-hilbert-burch-resolution-v1.json", "efa3f7418904ac8b57ec6c79f3e7dc64a3a0ef54c8d992f11e8b6d3735044ba3"),
    ("evidence/resolution-specialization-v1.json", "e25b135b769dfa4b3e0dbf59c3c6c21c64393977206cff24e19b617171f440f1"),
    ("evidence/resolution-homotopy-boundary-v1.json", "80b08305f1b7d03ed1546fb2bebf5faa363b94d98c01cf7a43feded35b2c53b3"),
    ("evidence/multiple-filler-adapter-intersection-v1.json", "c5970c4a1776db7dc9bec659822831960d1abc3fc84c74d7cf844e33984ef732"),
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


@dataclass(frozen=True, slots=True)
class Claim:
    theorem_id: str
    name: str
    hypotheses: str
    conclusion: str
    evidence: tuple[str, ...]
    forbidden_extension: str
    status: str = "promoted-scoped"


CLAIMS = (
    Claim("T38.1", "typed resolution-state separation",
          "v4 archive validates in the declared basis over Z[z,z^-1]",
          "absent cells, explicit null 3-cells, coefficient syzygies, and actual 4-cells are distinct canonical states",
          ("Work 539",), "reinterpret or mutate v1-v3 evidence"),
    Claim("T38.2", "rank-two identity module",
          "the frozen three-object carrier has faces A,B,C attached along conjugate copies of x",
          "S1=A-B and S2=B-C survive the Peiffer quotient and freely generate ker[1 1 1]=R^2",
          ("Works 540-541",), "generalize to arbitrary presentations without a crossed-module witness"),
    Claim("T38.3", "legal forest-order transport",
          "f and g are the frozen invertible forest and full based typed data are pushed forward",
          "f-then-g, g-then-f, and direct contraction agree on the rooted carrier, basis, matrix, syzygy, 4-cell, deck action, and orientation involution",
          ("Work 542",), "commute path letters or include directed nonunits"),
    Claim("T38.4", "principal redundant resolution",
          "R=Z[z,z^-1] and p is nonzero",
          "Pp=p[[1,0,1],[0,1,1]] has kernel R(-1,-1,1), cokernel (R/(p))^2, Fitt0=(p^2), Fitt1=(p), and the displayed 4-cell resolves H3",
          ("Work 543",), "divide by p when p is a nonunit or infer pi3=0"),
    Claim("T38.5", "mixed arithmetic-monodromy resolution",
          "q=z-1 in R=Z[z,z^-1]",
          "H=[[2,q,0],[0,2,q]] has kernel R(q^2,-2q,4), Fitt1=(2,q), Fitt0=(2,q)^2, and support V(2,z-1); its displayed 4-cell resolves cellular H3",
          ("Work 544",), "replace (2,q) by its gcd or claim the support is a principal divisor"),
    Claim("T38.6", "specialization defect",
          "coefficient extension is the stated augmentation or field action",
          "the principal post-d4 groups are H3=(ker p(T))^2 and H2=(coker p(T))^2; mixed augmentation creates Z/4 in H3 and the residue fiber has dimensions (1,3,2) in degrees (4,3,2)",
          ("Work 545",), "assume nonflat base change commutes with homology"),
    Claim("T38.7", "quadratic pi3 boundary",
          "the integral universal cover has H4=H3=0 after the displayed 4-cell",
          "Whitehead's sequence gives pi3=Gamma(pi2); in the principal p=2 lane pi3 is nonzero",
          ("Work 546",), "apply the integral homotopy conclusion to arbitrary coefficient fibers"),
    Claim("T38.8", "unit asphericity",
          "p is a Laurent unit, equivalently p=+-z^k",
          "the universal cover is contractible and the complex is a K(Z,1) homotopy equivalent to S1",
          ("Work 546",), "promote asphericity for any nonunit or mixed lane"),
    Claim("T38.9", "adapter comparison without reflection",
          "the thirteen observers use the frozen shared carrier and declared comparison maps",
          "matrix attachment, action filtering, Fitting support, higher proof coherence, and resolution are compatible shadows, while nine collisions prevent ontology identification",
          ("Work 547",), "claim any observer reflects the full typed complex"),
)


def _file_checks():
    rows = []
    for relative, expected in SEALED_EVIDENCE:
        path = _root() / relative
        actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else "missing"
        rows.append({"path": relative, "expected_sha256": expected,
                     "actual_sha256": actual, "matches": actual == expected})
    return rows


def evidence_payload():
    return {
        "format_version": "Coh_poly/multiple-filler-resolution-theorem-evidence/v1",
        "identifier": "Coh_poly/work548-multiple-filler-resolution-theorem-evidence/v1",
        "claims": [_canonical(row) for row in CLAIMS],
        "sealed_evidence": _file_checks(),
        "promotion_policy": {
            "scoped_claims_only": True, "pi3_zero_from_cellular_H3": False,
            "mixed_Gamma_computed": False, "common_ontology_claimed": False,
            "permanent_dead_ends": 0,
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
    theorem_ids: tuple[str, ...]
    promoted_claims: int
    sealed_evidence_files: int
    sealed_evidence_matches: int
    claims_with_hypotheses: int
    claims_with_forbidden_extensions: int
    pi3_nonzero_control_promoted: bool
    unit_asphericity_promoted: bool
    mixed_Gamma_computed: bool
    common_ontology_claimed: bool
    permanent_dead_ends: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence()
    raw = evidence_bytes()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    matches = sum(row["matches"] for row in evidence["sealed_evidence"])
    policy = evidence["promotion_policy"]
    checks = (
        tuple(row.theorem_id for row in CLAIMS) == tuple(f"T38.{i}" for i in range(1, 10)),
        all(row.hypotheses and row.forbidden_extension for row in CLAIMS),
        all(row.status == "promoted-scoped" for row in CLAIMS),
        matches == len(SEALED_EVIDENCE) == 8,
        not policy["pi3_zero_from_cellular_H3"], not policy["mixed_Gamma_computed"],
        not policy["common_ontology_claimed"], policy["permanent_dead_ends"] == 0,
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        evidence["archive_digest"], tuple(row.theorem_id for row in CLAIMS), len(CLAIMS),
        len(SEALED_EVIDENCE), matches, sum(bool(row.hypotheses) for row in CLAIMS),
        sum(bool(row.forbidden_extension) for row in CLAIMS), True, True,
        policy["mixed_Gamma_computed"], policy["common_ontology_claimed"],
        policy["permanent_dead_ends"], sum(not check for check in checks),
        "nine-scoped-theorems-are-promoted-for-typed-state-separation-the-rank-two-Peiffer-module-legal-forest-order-transport-principal-and-mixed-free-resolutions-specialization-defects-Whiteheads-quadratic-pi3-boundary-the-p-equal-two-nonvanishing-control-unit-asphericity-and-adapter-nonreflection-each-retains-explicit-hypotheses-and-forbidden-extensions",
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
        and report.theorem_ids == tuple(f"T38.{i}" for i in range(1, 10))
        and report.promoted_claims == report.claims_with_hypotheses == 9
        and report.claims_with_forbidden_extensions == 9
        and report.sealed_evidence_files == report.sealed_evidence_matches == 8
        and report.pi3_nonzero_control_promoted and report.unit_asphericity_promoted
        and not report.mixed_Gamma_computed and not report.common_ontology_claimed
        and report.permanent_dead_ends == 0
        and report.digest == _digest(replace(report, digest="")) and expected and committed
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 548 multiple-filler resolution theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
