"""Work 192: read-only synthesis of semantic state and directed geometry.

The module pins Works 181--191, checks their exact linear history and frozen
evidence surfaces, verifies immutable Theory/Ledger 9, checks that the three
living direction documents were extended only by append, and summarizes
Theory/Ledger 10. It never imports a predecessor experiment or calls a
predecessor report builder.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess
from typing import Callable


__all__ = [
    "WORK192_IDENTIFIER",
    "EXPECTED_REPORT_DIGEST",
    "WORK_PINS",
    "DOCUMENT_PINS",
    "INTEGRATION_PREFIX_PINS",
    "WorkEvidencePin",
    "DocumentPin",
    "IntegrationPrefixPin",
    "LedgerSummary",
    "TheorySummary",
    "Work192SemanticStateGeometrySynthesisReport",
    "build_work192_semantic_state_geometry_synthesis_report",
    "verify_work192_semantic_state_geometry_synthesis_report",
    "focused_attacks",
    "self_check",
]


WORK192_IDENTIFIER = (
    "Coh_poly/work192-semantic-state-geometry-synthesis/v1"
)
EXPECTED_REPORT_DIGEST = "eb929414fa4b99b5de8a3d17b10683b1bbcb78cf8513d91cca92ae47c0862d77"


@dataclass(frozen=True, slots=True)
class WorkEvidencePin:
    work: int
    commit: str
    parent_commit: str
    source_path: str
    source_sha256: str
    report_identifier: str
    report_digest: str
    release_gate_path: str
    release_gate_sha256: str
    work_report_path: str
    work_report_sha256: str
    review_path: str | None
    review_sha256: str | None
    formal_path: str | None
    formal_sha256: str | None


WORK_PINS = (
    WorkEvidencePin(
        181,
        "2ce3e310f9bb96a7c9fc068aeef3d18df17012bc",
        "2f50a907b09e313030a1bff6b1a909459f1c8564",
        "apoly/semantic_state_charter.py",
        "55508c5b6377b424413fa2017be1289f365a5d572d76facf36af6644262cf543",
        "Coh_poly/work181-semantic-state-charter/v1",
        "aaf99191c454fd8bf27563e8c0c63e4d5f85cffa1de6b51319e31e996bc5164c",
        "experiments/exp196_semantic_state_charter.py",
        "df829c9cbc0b2717e11f4c6c0025f0a224be8d49c1a0f977f9924786c549dd3a",
        "work-181.md",
        "f35c5e9909d62c6087d0323c82fe16c6297b0d4058b4794b6fada465f0d86ffb",
        None,
        None,
        None,
        None,
    ),
    WorkEvidencePin(
        182,
        "2e57cf4b0e557fd2a9ba9a6bf7208a8dc75857d0",
        "2ce3e310f9bb96a7c9fc068aeef3d18df17012bc",
        "apoly/semantic_state_core.py",
        "f2828143c7fa2564fcc40d361a1a72fd25f415b3810a3182fcec95f3d4a4068a",
        "Coh_poly/work182-semantic-state-core/v1",
        "ed239ae53c4d700635cb9e1953e89a0cbef87c001096e20cdd62b6b984a7a849",
        "experiments/exp197_semantic_state_core.py",
        "8cf610750a253f7c87304b8cec9a106da5aef9ef50285890becd3f07ddda182a",
        "work-182.md",
        "3f81cb7d85d5640de7bb563b6aee806a6609d7809ae6cc84e428e4038fc7e5ac",
        None,
        None,
        "env-lean/EnvLean/SemanticStateCore.lean",
        "fd6e70ff3ceab51f9dc52e5ea14bc3e74047e38bc3d08cb3085689de59268f0c",
    ),
    WorkEvidencePin(
        183,
        "c4e285e46e4de15828ea9a2e61db53a79098d168",
        "2e57cf4b0e557fd2a9ba9a6bf7208a8dc75857d0",
        "apoly/factor_semantic_state.py",
        "fdbdb38ef6cd21011886171f53cc9f2e4d87fde7df0065fb591ce8d31e0558d7",
        "Coh_poly/work183-factor-semantic-state/v1",
        "1623bdd17f9a199b150c571fec090a5004b07bb858184f339df794be22060b2f",
        "experiments/exp198_factor_semantic_state.py",
        "61b6f13eb81069ee6143d638fb77f5887f32f1dba00f138c790cd5ce5bf8c012",
        "work-183.md",
        "33e0b4de86673673ef861297ea3e62d7ce75320e4d5960308ca523f2551aaf8e",
        None,
        None,
        None,
        None,
    ),
    WorkEvidencePin(
        184,
        "d236256728259a8a9ccd6990e689d3d64612b92d",
        "c4e285e46e4de15828ea9a2e61db53a79098d168",
        "apoly/eml_semantic_state.py",
        "8641195b076936457a580c3e36129f80465d402913685bd16e0620f069e63cdc",
        "Coh_poly/work184-eml-semantic-state/v1",
        "44490f83fc9fb52004b69dfa9be4f54e7681ee9e299d0c4dc75f30b97f3b0353",
        "experiments/exp199_eml_semantic_state.py",
        "cc864632260fac86bfb7c6ce37ed9a693c9f94f4d9c9eba0b5bae6e92e2dc738",
        "work-184.md",
        "4de57badbaf48bf178f6de15b3da943aa07dee6fdad349b6d2a52efb2d903153",
        None,
        None,
        None,
        None,
    ),
    WorkEvidencePin(
        185,
        "74e3e296c3f2f1d84ecb62feb5c404ff8033ea9b",
        "d236256728259a8a9ccd6990e689d3d64612b92d",
        "apoly/semantic_state_morphisms.py",
        "4b69f2e263236dc47df7b6689fd4a47c30d54a2df94d6721ebc7b3099cd95a99",
        "Coh_poly/work185-semantic-state-morphisms/v1",
        "fa11aa0b9f47d20c80fa576857de7a9575b020104711a01d3ed46b2952551532",
        "experiments/exp200_semantic_state_morphisms.py",
        "3579a28dab50bbe05d09c1b04fda0c9d733d281de58c7a03920136d09cec0bd4",
        "work-185.md",
        "6ff9c61d31bc6a409faba55fb0360f1888e43fb901d07217f41c300a85a61a9a",
        None,
        None,
        None,
        None,
    ),
    WorkEvidencePin(
        186,
        "2403f233062966454bd55f641a5d2cf0d8ba4426",
        "74e3e296c3f2f1d84ecb62feb5c404ff8033ea9b",
        "apoly/semantic_proof_comparisons.py",
        "a4a5c07dcf2accb856307ef9fecf6a47da9cbc0b773ba67317d27894b195f5da",
        "Coh_poly/work186-semantic-proof-comparisons/v1",
        "c6aca818abc24b47e3526665a278bd4d6a0508e7e89806d2b1c95d40b7af7210",
        "experiments/exp201_semantic_proof_comparisons.py",
        "7a202f3c65f76b771c058577c6d62c4e28624dc4c971412ca8fac8855204f4eb",
        "work-186.md",
        "edf8f90a05ae1ee6df2bb10dbc6f86d468c236f9b04d6620868c5a3d191946c4",
        None,
        None,
        None,
        None,
    ),
    WorkEvidencePin(
        187,
        "9acd31d260c95e9655b4ad23a0616dfa2580473b",
        "2403f233062966454bd55f641a5d2cf0d8ba4426",
        "apoly/nonboolean_candidate_tournament.py",
        "cae7037967920b27be8d3bd7c5e4fa0383cdacc263137edecff7f06ed0fca746",
        "Coh_poly/work187-nonboolean-candidate-tournament/v1",
        "53299a05c9277de4ef52f7041afb760b2dcdce79a64bb31c97c1ae30fa65084e",
        "experiments/exp202_nonboolean_candidate_tournament.py",
        "e9941b7513efaeefb78b147f60c89194013a4c3c62df0f1782e2bdec33d1c8bf",
        "work-187.md",
        "54958182602063ce6f512ed3f8b494d4df7350c18259ae9c4b43366755059992",
        None,
        None,
        None,
        None,
    ),
    WorkEvidencePin(
        188,
        "985f48795629d2f861f56148379b0f155bd07ac5",
        "9acd31d260c95e9655b4ad23a0616dfa2580473b",
        "apoly/nonboolean_triangle_geometry.py",
        "a0414735580ffa2c7767667cb87d81e4e8d3f88912f41cb92cc4d259df9d87c1",
        "Coh_poly/work188-nonboolean-triangle-geometry/v1",
        "f804a5f2a6221d7e75ee19cd5537d01b2e8dc5ae83b93967e5669496025491a1",
        "experiments/exp203_nonboolean_triangle_geometry.py",
        "e199c603bfbe53f98ed6b4fc607780cf963ea02632f4f3398e8027b23c95c88c",
        "work-188.md",
        "c4609105c694f63676940c885ef046b0e58e4f444d07a8c3b87a29de7c263b1e",
        None,
        None,
        None,
        None,
    ),
    WorkEvidencePin(
        189,
        "0fc78fc48634ff5e3562f0ae7c23c208ea25dd93",
        "985f48795629d2f861f56148379b0f155bd07ac5",
        "apoly/nonboolean_native_carrier.py",
        "87a478a0b2fba8d9e5935a2c22660ab1512e31a4c192173de6e43f6f778c8391",
        "Coh_poly/work189-nonboolean-native-carrier/v1",
        "646966e8dc2b848a132a16bf48329a6171fe8c86813a7de8d0aec91bf4447549",
        "experiments/exp204_nonboolean_native_carrier.py",
        "ec704f2c7c1866458a96240dee15fd391bc2c7f8fc860bf8969ff2e2e2e59d2e",
        "work-189.md",
        "e4fe82fc1d03f7d78476d1d5080a8b43de2bcbe3740f67c13e1a491356f73353",
        None,
        None,
        None,
        None,
    ),
    WorkEvidencePin(
        190,
        "8269d23eb099a11fecc46fc46289cc8f382bda24",
        "0fc78fc48634ff5e3562f0ae7c23c208ea25dd93",
        "apoly/symbolic_map_n_lift.py",
        "21933231968aad9a45bceb782f1a4d21d6ee6857cc6f09f5c848722b4fad546c",
        "Coh_poly/work190-symbolic-map-n-lift/v1",
        "c8fba958c3c8c614f7037df54cd32814691f4ae24b8f84efa9bff7e32dfbc10a",
        "experiments/exp205_symbolic_map_n_lift.py",
        "c309be95216e4c48dc5c54d4571a3bb2b8342ba6ffe2836dae86ca14db1bfb9b",
        "work-190.md",
        "31f1aa4472e2eca67a2d04e7b31ad37919a3564a81a5c8c6d75ba5b9ea364afe",
        None,
        None,
        None,
        None,
    ),
    WorkEvidencePin(
        191,
        "57aac187418271dcc73b8d654246fb9fd5d5c096",
        "8269d23eb099a11fecc46fc46289cc8f382bda24",
        "apoly/semantic_state_promotion.py",
        "7884669654eb249c07ca60fbdeea750bfac6a7ee77bb878ef628c664cc7b19d5",
        "Coh_poly/work191-semantic-state-promotion/v1",
        "ff84ec9ca864ce272c2503bb2be39b5c131611c86f745566ff5aaf60f48db29c",
        "experiments/exp206_semantic_state_promotion.py",
        "b5f28722868e1947e33ecbf43fd54d3fc5d999938411c45790124ec7b43f5603",
        "work-191.md",
        "5b13052e8b5f5dd15a839dcc6d34f8dd7172e0a4b79e3f4a35c8802532e76dd2",
        "apoly/semantic_state_promotion_review.py",
        "c5a6f8031df315530fb2250fbd8a33d1f76ab5f648ec627f0f23d5e656f01fcb",
        None,
        None,
    ),
)


@dataclass(frozen=True, slots=True)
class DocumentPin:
    path: str
    sha256: str
    role: str
    immutable: bool


DOCUMENT_PINS = (
    DocumentPin(
        "theory-9.md",
        "a47ad4ab37652a0e6ec2fa013f9c9ef2a4ede4e7945ae94b4f46e59c6c38624b",
        "immutable predecessor theory",
        True,
    ),
    DocumentPin(
        "theorem-ledger-9.json",
        "4245d320e29f3d25f1e606b1f15d0c0aba54326c0cbca0a57530a2df9ba606fe",
        "immutable predecessor ledger",
        True,
    ),
    DocumentPin(
        "theory-10.md",
        "581ddcf784a87011edd1aeaf1932fe76d0e0f709950281615778f2fae5d35653",
        "successor theory",
        False,
    ),
    DocumentPin(
        "theorem-ledger-10.json",
        "d8c6335474474199482bd019ede18170733177ae4639696954298912e25785b8",
        "successor theorem ledger",
        False,
    ),
    DocumentPin(
        "route-cell-geometry.md",
        "52ce3553f917f793f4736651862d95daa8f6103b5dcbe58ff18a90723e697059",
        "additive route-cell integration",
        False,
    ),
    DocumentPin(
        "typed-complex.md",
        "1c03dea683e3f161949f2dcde0b1a5afed00c150e8e1885e6190c3a80e0d4135",
        "additive typed-complex integration",
        False,
    ),
    DocumentPin(
        "operation-fold-geometry.md",
        "083f8876d655c159704c0b956104a1c4ceee39f475eb75dc3c0d7326aa34ce80",
        "additive operation-fold integration",
        False,
    ),
)


@dataclass(frozen=True, slots=True)
class IntegrationPrefixPin:
    path: str
    base_commit: str
    prefix_sha256: str
    prefix_byte_count: int
    appended_heading: str


INTEGRATION_PREFIX_PINS = (
    IntegrationPrefixPin(
        "route-cell-geometry.md",
        "57aac187418271dcc73b8d654246fb9fd5d5c096",
        "9309b24d3ff69a50b5fe78c119f63447cf6d12dc492588a7a26c3380410f3f57",
        17878,
        "## 15. Post–Work-192 semantic functors and native directed cells",
    ),
    IntegrationPrefixPin(
        "typed-complex.md",
        "57aac187418271dcc73b8d654246fb9fd5d5c096",
        "9dda2dad8f356ef398de97a218071089a65bb57992be8d7302574128d53876a4",
        91806,
        "## 24. Post–Work-192 guarded semantic state and directed comparison geometry",
    ),
    IntegrationPrefixPin(
        "operation-fold-geometry.md",
        "57aac187418271dcc73b8d654246fb9fd5d5c096",
        "53bd5791e3a0ae04df5427ecf9d141ce27db865aad1a936117f33379a29a211f",
        70388,
        "## 27. Post–Work-192 semantic-state morphisms and a non-Boolean carrier",
    ),
)


@dataclass(frozen=True, slots=True)
class LedgerSummary:
    schema_version: int
    updated_after_work: int
    campaign: str
    record_count: int
    status_counts: tuple[tuple[str, int], ...]
    work_counts: tuple[tuple[int, int], ...]
    identifiers: tuple[str, ...]
    unique_identifiers: bool
    statuses_valid: bool
    dependencies_resolved: bool
    artifact_paths_present: bool
    evidence_constants_match: bool
    predecessor_hashes_match: bool
    predecessor_mutation_permitted: bool
    successor_theory: str
    synthesis_record_present: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TheorySummary:
    path: str
    sha256: str
    required_fragments: tuple[str, ...]
    required_fragment_failures: int
    equation_tags: tuple[int, ...]
    equation_tags_complete: bool
    retained_nonclaim_count: int
    complete_global_theory_claimed: bool
    interaction_gap_named: bool
    successor_campaign_named: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work192SemanticStateGeometrySynthesisReport:
    identifier: str
    campaign_root_commit: str
    completed_through_commit: str
    work_pins: tuple[WorkEvidencePin, ...]
    document_pins: tuple[DocumentPin, ...]
    integration_prefix_pins: tuple[IntegrationPrefixPin, ...]
    ledger_summary: LedgerSummary
    theory_summary: TheorySummary
    work_count: int
    release_gate_count: int
    independent_review_count: int
    formal_module_count: int
    frozen_work_report_count: int
    predecessor_report_builder_call_count: int
    predecessor_experiment_replay_count: int
    linear_commit_lineage: bool
    commit_subjects_exact: bool
    production_sources_frozen: bool
    release_gates_frozen: bool
    work_reports_frozen: bool
    optional_surfaces_frozen: bool
    predecessor_surfaces_immutable: bool
    successor_surfaces_frozen: bool
    additive_integration_verified: bool
    semantic_sector_count: int
    shared_hypothesis_count: int
    promoted_claim_count: int
    retained_specialization_count: int
    adversarial_boundary_count: int
    semantic_comparison_cell_count: int
    proof_comparison_cell_count: int
    native_face_count: int
    selected_native_cell: int
    selected_boundary: tuple[int, int, int]
    local_native_chain_ranks: tuple[int, int, int]
    local_subdivided_chain_ranks: tuple[int, int, int]
    full_native_chain_ranks: tuple[int, int, int]
    full_subdivided_chain_ranks: tuple[int, int, int]
    full_homology_free_ranks: tuple[int, int, int]
    h2_unimodular: bool
    center_link_f_vector: tuple[int, int]
    center_link_homology_free_ranks: tuple[int, int]
    metric_curvatures: tuple[str, str]
    native_hodge_traces: tuple[int, int, int]
    subdivided_hodge_traces: tuple[int, int, int]
    hodge_nullities: tuple[int, int, int]
    symbolic_family_size: int
    observed_index_count: int
    ambient_enumeration_count: int
    prospective_global_record_defined: bool
    global_ontology_claimed: bool
    final_clean_worktree_required: bool
    next_campaign: str
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _canonical(value),
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _seal_valid(value: object, expected_type: type) -> bool:
    return type(value) is expected_type and value == _seal(value)


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError,
        AssertionError,
        AttributeError,
        IndexError,
        KeyError,
        OSError,
        RuntimeError,
        TypeError,
        ValueError,
    ):
        return False


def _file_sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _git_bytes(*arguments: str) -> bytes:
    completed = subprocess.run(
        ("git", *arguments),
        cwd=_root(),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if completed.returncode:
        raise AssertionError(completed.stderr.decode(errors="replace").strip())
    return completed.stdout


def _git_text(*arguments: str) -> str:
    return _git_bytes(*arguments).decode().strip()


def _source_constants(path: str) -> tuple[str, str]:
    source = (_root() / path).read_text()
    identifier = re.search(
        r'^WORK\d+_IDENTIFIER\s*=\s*"([^"]+)"',
        source,
        re.MULTILINE,
    )
    digest = re.search(
        r'^EXPECTED_REPORT_DIGEST\s*=\s*"([0-9a-f]{64})"',
        source,
        re.MULTILINE,
    )
    if identifier is None or digest is None:
        raise AssertionError("missing frozen report constants in " + path)
    return identifier.group(1), digest.group(1)


def _work_pin_valid(pin: WorkEvidencePin) -> bool:
    optional_review = (
        pin.review_path is None
        and pin.review_sha256 is None
    ) or (
        pin.review_path is not None
        and pin.review_sha256 is not None
        and _file_sha(pin.review_path) == pin.review_sha256
    )
    optional_formal = (
        pin.formal_path is None
        and pin.formal_sha256 is None
    ) or (
        pin.formal_path is not None
        and pin.formal_sha256 is not None
        and _file_sha(pin.formal_path) == pin.formal_sha256
    )
    return (
        _git_text("rev-parse", pin.commit + "^") == pin.parent_commit
        and _git_text("show", "-s", "--format=%s", pin.commit)
        == "Work " + str(pin.work)
        and _file_sha(pin.source_path) == pin.source_sha256
        and _source_constants(pin.source_path)
        == (pin.report_identifier, pin.report_digest)
        and _file_sha(pin.release_gate_path) == pin.release_gate_sha256
        and _file_sha(pin.work_report_path) == pin.work_report_sha256
        and optional_review
        and optional_formal
    )


def _integration_prefix_valid(pin: IntegrationPrefixPin) -> bool:
    baseline = _git_bytes("show", pin.base_commit + ":" + pin.path)
    current = (_root() / pin.path).read_bytes()
    suffix = current[len(baseline):]
    return (
        len(baseline) == pin.prefix_byte_count
        and hashlib.sha256(baseline).hexdigest() == pin.prefix_sha256
        and current.startswith(baseline)
        and len(suffix) > 0
        and pin.appended_heading.encode() in suffix
    )


def _evidence_constants_match(records: list[dict[str, object]]) -> bool:
    for record in records:
        evidence = record.get("evidence")
        if evidence is None:
            continue
        artifacts = record.get("artifacts", [])
        if not artifacts:
            return False
        source_path = str(artifacts[0])
        if not (_root() / source_path).is_file():
            return False
        identifier, digest = _source_constants(source_path)
        if identifier != evidence.get("report_identifier"):
            return False
        if digest != evidence.get("report_digest"):
            return False
        if _file_sha(source_path) != evidence.get("source_sha256"):
            return False
        if "review_digest" in evidence:
            review_paths = [
                str(path) for path in artifacts
                if str(path).endswith("_review.py")
            ]
            if len(review_paths) != 1:
                return False
            review_source = (_root() / review_paths[0]).read_text()
            review_digest = re.search(
                r'^EXPECTED_REVIEW_DIGEST\s*=\s*"([0-9a-f]{64})"',
                review_source,
                re.MULTILINE,
            )
            if (
                review_digest is None
                or review_digest.group(1) != evidence.get("review_digest")
            ):
                return False
    return True


def _ledger_summary() -> LedgerSummary:
    current = json.loads((_root() / "theorem-ledger-10.json").read_text())
    predecessor = json.loads((_root() / "theorem-ledger-9.json").read_text())
    records = current["records"]
    identifiers = tuple(row["id"] for row in records)
    available = set(identifiers) | {
        row["id"] for row in predecessor["records"]
    }
    allowed = set(current["status_vocabulary"])
    predecessor_pin = current["immutable_predecessor"]
    return _seal(LedgerSummary(
        schema_version=current["schema_version"],
        updated_after_work=current["updated_after_work"],
        campaign=current["campaign"],
        record_count=len(records),
        status_counts=tuple(sorted(
            Counter(row["status"] for row in records).items()
        )),
        work_counts=tuple(sorted(
            Counter(row["work"] for row in records).items()
        )),
        identifiers=identifiers,
        unique_identifiers=len(identifiers) == len(set(identifiers)),
        statuses_valid=all(row["status"] in allowed for row in records),
        dependencies_resolved=all(
            dependency in available
            for row in records
            for dependency in row.get("dependencies", ())
        ),
        artifact_paths_present=all(
            (_root() / artifact).is_file()
            for row in records
            for artifact in row.get("artifacts", ())
        ),
        evidence_constants_match=_evidence_constants_match(records),
        predecessor_hashes_match=(
            predecessor_pin["theory_sha256"] == _file_sha("theory-9.md")
            and predecessor_pin["ledger_sha256"]
            == _file_sha("theorem-ledger-9.json")
        ),
        predecessor_mutation_permitted=predecessor_pin["mutation_permitted"],
        successor_theory=current["successor"]["theory_surface"],
        synthesis_record_present=(
            identifiers[-1]
            == "integration.semantic-state-directed-geometry-synthesis-v1"
        ),
        digest="",
    ))


def _theory_summary() -> TheorySummary:
    source = (_root() / "theory-10.md").read_text()
    required = (
        "Guarded semantic-state diagrams",
        "The local-diamond extension theorem",
        "Factor normalization as a semantic functor",
        "Guarded EML functors",
        "Typed morphisms and composition",
        "Semantic cells and proof cells",
        "The non-Boolean candidate tournament",
        "Directed overlap geometry",
        "Oriented subdivision and local Stokes",
        "Assembly in the full native carrier",
        "Metric nonuniqueness",
        "Four exact cross-sector promotions",
        "Relation to EML, ETP, Work2, factorization, and HDAG",
        "High-value successor campaign",
        "Freeze evidence, not ontology",
    )
    tags = tuple(int(value) for value in re.findall(
        r"\\tag\{10\.(\d+)\}", source
    ))
    nonclaim_section = source.split(
        "## 25. Retained nonclaims", 1
    )[1].split("## 26. Final governing statement", 1)[0]
    return _seal(TheorySummary(
        path="theory-10.md",
        sha256=_file_sha("theory-10.md"),
        required_fragments=required,
        required_fragment_failures=sum(
            fragment not in source for fragment in required
        ),
        equation_tags=tags,
        equation_tags_complete=tags == tuple(range(1, 40)),
        retained_nonclaim_count=sum(
            line.startswith("* ") for line in nonclaim_section.splitlines()
        ),
        complete_global_theory_claimed=(
            "This is the final global theory" in source
        ),
        interaction_gap_named=(
            "The principal remaining gap is interaction" in source
        ),
        successor_campaign_named=(
            "interacting semantic carrier with one"
            in source
            and "branch-aware representation comparison" in source
        ),
        digest="",
    ))


def _assemble() -> Work192SemanticStateGeometrySynthesisReport:
    work_valid = tuple(_work_pin_valid(pin) for pin in WORK_PINS)
    documents_valid = tuple(
        _file_sha(pin.path) == pin.sha256 for pin in DOCUMENT_PINS
    )
    prefixes_valid = tuple(
        _integration_prefix_valid(pin) for pin in INTEGRATION_PREFIX_PINS
    )
    return _seal(Work192SemanticStateGeometrySynthesisReport(
        identifier=WORK192_IDENTIFIER,
        campaign_root_commit=(
            "2f50a907b09e313030a1bff6b1a909459f1c8564"
        ),
        completed_through_commit=(
            "57aac187418271dcc73b8d654246fb9fd5d5c096"
        ),
        work_pins=WORK_PINS,
        document_pins=DOCUMENT_PINS,
        integration_prefix_pins=INTEGRATION_PREFIX_PINS,
        ledger_summary=_ledger_summary(),
        theory_summary=_theory_summary(),
        work_count=len(WORK_PINS),
        release_gate_count=len(WORK_PINS),
        independent_review_count=sum(
            pin.review_path is not None for pin in WORK_PINS
        ),
        formal_module_count=sum(
            pin.formal_path is not None for pin in WORK_PINS
        ),
        frozen_work_report_count=len(WORK_PINS),
        predecessor_report_builder_call_count=0,
        predecessor_experiment_replay_count=0,
        linear_commit_lineage=all(
            WORK_PINS[index].parent_commit
            == (
                "2f50a907b09e313030a1bff6b1a909459f1c8564"
                if index == 0
                else WORK_PINS[index - 1].commit
            )
            for index in range(len(WORK_PINS))
        ),
        commit_subjects_exact=all(work_valid),
        production_sources_frozen=all(work_valid),
        release_gates_frozen=all(work_valid),
        work_reports_frozen=all(work_valid),
        optional_surfaces_frozen=all(work_valid),
        predecessor_surfaces_immutable=all(
            valid
            for valid, pin in zip(documents_valid, DOCUMENT_PINS)
            if pin.immutable
        ),
        successor_surfaces_frozen=all(documents_valid),
        additive_integration_verified=all(prefixes_valid),
        semantic_sector_count=2,
        shared_hypothesis_count=11,
        promoted_claim_count=4,
        retained_specialization_count=8,
        adversarial_boundary_count=12,
        semantic_comparison_cell_count=25,
        proof_comparison_cell_count=1,
        native_face_count=83,
        selected_native_cell=23,
        selected_boundary=(27, 45, -29),
        local_native_chain_ranks=(3, 3, 1),
        local_subdivided_chain_ranks=(4, 6, 3),
        full_native_chain_ranks=(50, 111, 83),
        full_subdivided_chain_ranks=(51, 114, 85),
        full_homology_free_ranks=(1, 0, 21),
        h2_unimodular=True,
        center_link_f_vector=(3, 3),
        center_link_homology_free_ranks=(1, 1),
        metric_curvatures=("0", "pi"),
        native_hodge_traces=(222, 479, 257),
        subdivided_hodge_traces=(228, 491, 263),
        hodge_nullities=(1, 0, 21),
        symbolic_family_size=10**12,
        observed_index_count=3,
        ambient_enumeration_count=0,
        prospective_global_record_defined=True,
        global_ontology_claimed=False,
        final_clean_worktree_required=True,
        next_campaign=(
            "interacting semantic carrier with one branch-aware "
            "representation comparison"
        ),
        promoted_claims=(
            "guarded ideal-functor extension",
            "category of typed semantic-state diagrams",
            "lazy pointwise Map_N naturality",
            "guarded legal-schedule independence",
        ),
        retained_nonclaims=(
            "guards and occurrence tokens are not erased",
            "semantic equality does not infer a semantic or proof cell",
            "EML sharing is not an isomorphism",
            "the overlap triangle is not a Boolean cube",
            "free H2 classes are not filled without declared 3-cells",
            "integral subdivision does not select a metric",
            "Hodge traces are not subdivision invariants",
            "pointwise Map_N does not prove interacting fibers",
            "safe-real EML does not supply complex branches",
            "factor topology does not yet expose prime data",
            "the lineages are not semantically identified",
            "no final global ontology or universal compiler IR is claimed",
        ),
        digest="",
    ))


def build_work192_semantic_state_geometry_synthesis_report(
) -> Work192SemanticStateGeometrySynthesisReport:
    return _assemble()


def verify_work192_semantic_state_geometry_synthesis_report(
    report: object,
) -> bool:
    def check() -> bool:
        assert _seal_valid(
            report, Work192SemanticStateGeometrySynthesisReport
        )
        assert report == _assemble()
        assert report.identifier == WORK192_IDENTIFIER
        assert (
            not EXPECTED_REPORT_DIGEST
            or report.digest == EXPECTED_REPORT_DIGEST
        )
        assert tuple(pin.work for pin in report.work_pins) == tuple(
            range(181, 192)
        )
        assert report.work_count == report.release_gate_count == 11
        assert report.independent_review_count == 1
        assert report.formal_module_count == 1
        assert report.frozen_work_report_count == 11
        assert report.predecessor_report_builder_call_count == 0
        assert report.predecessor_experiment_replay_count == 0
        assert report.linear_commit_lineage
        assert report.commit_subjects_exact
        assert report.production_sources_frozen
        assert report.release_gates_frozen
        assert report.work_reports_frozen
        assert report.optional_surfaces_frozen
        assert report.predecessor_surfaces_immutable
        assert report.successor_surfaces_frozen
        assert report.additive_integration_verified

        ledger = report.ledger_summary
        assert _seal_valid(ledger, LedgerSummary)
        assert (
            ledger.schema_version,
            ledger.updated_after_work,
            ledger.campaign,
        ) == (
            10,
            192,
            "semantic-state-directed-comparison-geometry/v1",
        )
        assert ledger.record_count == 18
        assert ledger.status_counts == (
            ("computed", 2),
            ("definition", 2),
            ("proved", 9),
            ("refuted", 5),
        )
        assert ledger.work_counts == (
            (181, 1),
            (182, 2),
            (183, 1),
            (184, 2),
            (185, 1),
            (186, 2),
            (187, 1),
            (188, 1),
            (189, 3),
            (190, 1),
            (191, 2),
            (192, 1),
        )
        assert ledger.unique_identifiers
        assert ledger.statuses_valid
        assert ledger.dependencies_resolved
        assert ledger.artifact_paths_present
        assert ledger.evidence_constants_match
        assert ledger.predecessor_hashes_match
        assert not ledger.predecessor_mutation_permitted
        assert ledger.successor_theory == "theory-10.md"
        assert ledger.synthesis_record_present

        theory = report.theory_summary
        assert _seal_valid(theory, TheorySummary)
        assert theory.sha256 == DOCUMENT_PINS[2].sha256
        assert theory.required_fragment_failures == 0
        assert theory.equation_tags_complete
        assert theory.equation_tags == tuple(range(1, 40))
        assert theory.retained_nonclaim_count == 24
        assert not theory.complete_global_theory_claimed
        assert theory.interaction_gap_named
        assert theory.successor_campaign_named

        assert (
            report.semantic_sector_count,
            report.shared_hypothesis_count,
            report.promoted_claim_count,
            report.retained_specialization_count,
            report.adversarial_boundary_count,
        ) == (2, 11, 4, 8, 12)
        assert (
            report.semantic_comparison_cell_count,
            report.proof_comparison_cell_count,
        ) == (25, 1)
        assert report.native_face_count == 83
        assert report.selected_native_cell == 23
        assert report.selected_boundary == (27, 45, -29)
        assert report.local_native_chain_ranks == (3, 3, 1)
        assert report.local_subdivided_chain_ranks == (4, 6, 3)
        assert report.full_native_chain_ranks == (50, 111, 83)
        assert report.full_subdivided_chain_ranks == (51, 114, 85)
        assert report.full_homology_free_ranks == (1, 0, 21)
        assert report.h2_unimodular
        assert report.center_link_f_vector == (3, 3)
        assert report.center_link_homology_free_ranks == (1, 1)
        assert report.metric_curvatures == ("0", "pi")
        assert report.native_hodge_traces == (222, 479, 257)
        assert report.subdivided_hodge_traces == (228, 491, 263)
        assert report.hodge_nullities == (1, 0, 21)
        assert (
            report.symbolic_family_size,
            report.observed_index_count,
            report.ambient_enumeration_count,
        ) == (10**12, 3, 0)
        assert report.prospective_global_record_defined
        assert not report.global_ontology_claimed
        assert report.final_clean_worktree_required
        assert report.next_campaign == (
            "interacting semantic carrier with one branch-aware "
            "representation comparison"
        )
        assert len(report.promoted_claims) == 4
        assert len(report.retained_nonclaims) == 12
        return True

    return _fails_closed(check)


def focused_attacks(
    report: Work192SemanticStateGeometrySynthesisReport,
) -> tuple[bool, ...]:
    mutations = (
        replace(report, digest="0" * 64),
        _seal(replace(report, predecessor_experiment_replay_count=1)),
        _seal(replace(report, predecessor_report_builder_call_count=1)),
        _seal(replace(report, linear_commit_lineage=False)),
        _seal(replace(report, predecessor_surfaces_immutable=False)),
        _seal(replace(report, additive_integration_verified=False)),
        _seal(replace(report, promoted_claim_count=5)),
        _seal(replace(report, retained_specialization_count=0)),
        _seal(replace(report, selected_native_cell=22)),
        _seal(replace(report, selected_boundary=(27, 45, 29))),
        _seal(replace(report, h2_unimodular=False)),
        _seal(replace(report, metric_curvatures=("0", "0"))),
        _seal(replace(report, ambient_enumeration_count=10**12)),
        _seal(replace(report, global_ontology_claimed=True)),
        _seal(replace(
            report,
            ledger_summary=_seal(replace(
                report.ledger_summary,
                dependencies_resolved=False,
            )),
        )),
        _seal(replace(
            report,
            theory_summary=_seal(replace(
                report.theory_summary,
                equation_tags_complete=False,
            )),
        )),
    )
    return tuple(
        not verify_work192_semantic_state_geometry_synthesis_report(candidate)
        for candidate in mutations
    )


def self_check() -> Work192SemanticStateGeometrySynthesisReport:
    report = build_work192_semantic_state_geometry_synthesis_report()
    if not verify_work192_semantic_state_geometry_synthesis_report(report):
        raise AssertionError("Work 192 synthesis report failed verification")
    attacks = focused_attacks(report)
    if len(attacks) != 16 or not all(attacks):
        raise AssertionError("Work 192 focused attacks failed")
    return report


if __name__ == "__main__":
    current = self_check()
    print(current.identifier)
    print(current.digest)
