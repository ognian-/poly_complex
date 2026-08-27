"""Work 168: frozen synthesis manifest for the typed release campaign.

This module does not execute or replay Works 157--167.  Their production,
independent-review, release-gate, formal-module, report, and commit cuts are
already frozen.  Work 168 checks those read-only artifacts, the linear commit
lineage, immutable Theory/Ledger 7 hashes, successor Theory/Ledger 8, and the
exact promoted and obstructed campaign summary.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import subprocess


__all__ = [
    "WORK168_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "WorkEvidencePin",
    "DocumentPin", "LedgerSummary", "Work168FaithfulCoreFiberSynthesisReport",
    "WORK_PINS", "DOCUMENT_PINS",
    "build_work168_faithful_core_fiber_synthesis_report",
    "verify_work168_faithful_core_fiber_synthesis_report", "focused_attacks",
    "self_check",
]


WORK168_IDENTIFIER = "Coh_poly/work168-faithful-core-fiber-synthesis/v1"
EXPECTED_REPORT_DIGEST = "178c46b4d3670402fdcbae8cbd2670833bb17b288169b2907c81ddde4cdf50b9"


@dataclass(frozen=True, slots=True)
class WorkEvidencePin:
    work: int
    commit: str
    parent_commit: str
    commit_subject: str
    source_path: str
    source_sha256: str
    report_identifier: str
    report_digest: str
    review_path: str
    review_sha256: str
    release_gate_path: str
    release_gate_sha256: str
    lean_path: str | None
    lean_sha256: str | None
    work_report_path: str
    work_report_sha256: str


WORK_PINS = (
    WorkEvidencePin(
        157, "473dac7ce09269e3e7421e155b7eff226dc7d8d5",
        "d8123a68a4921a5b41d561ebba8033ff90ccfc75", "Work 157",
        "apoly/typed_defect_fiber_charter.py",
        "d8c6c018b35b3263b73a30fb668ac85f6ce536906729197fb2ad09f6a8420ce6",
        "Coh_poly/work157-typed-defect-fiber-charter/v1",
        "38553249f875f1b6dcb4eb9b01264adb7ee927985c35086fbaffe9d3b031aef2",
        "apoly/typed_defect_fiber_charter_review.py",
        "b588ee05b1dffea0c592868d9d45eee6bbba15a08b75a5c7bba145a05e15b499",
        "experiments/exp172_typed_defect_fiber_charter.py",
        "cd0f118425f0d6dd171f063c804d8178802f360e81f53e2831ff5b511abbda9f",
        None, None, "work-157.md",
        "9f82880aa302b070c8e728c038504b5fc2c292215e4b21a9e21efa2ec9b69567",
    ),
    WorkEvidencePin(
        158, "62ad7fce17346a17eadc452a3fed48c1a0bb61f8",
        "473dac7ce09269e3e7421e155b7eff226dc7d8d5", "Work 158",
        "apoly/dependent_fiber_cores.py",
        "af3b1901137158a3e23e6c5c74bf83795c5440dcaa26764758815dbf23ebd910",
        "Coh_poly/work158-dependent-fiber-cores/v1",
        "866c679de3eb9f69eccd9c21bdaa90241c657faa94776da4b834f40f53de4b48",
        "apoly/dependent_fiber_cores_review.py",
        "330ac56de5d4c8cc73d4b2ec8059a3b721bcd0527f5d0d76f8c4430704ef9687",
        "experiments/exp173_dependent_fiber_cores.py",
        "b856842eb23f099fbcaccd63f994caa98f762dfee1f7325e7d1e7f675596a2be",
        "env-lean/EnvLean/DependentFiberCores.lean",
        "8993a18c8c1222ddf4c7bce936b9279c8301a646324c49b44827ba2187721812",
        "work-158.md",
        "b8aea1ef4aa47926ea886de201f4ef68093413395e6b195da2a23e8206efc7e1",
    ),
    WorkEvidencePin(
        159, "86d7033133027e659c00a280f08d2669c46f8d08",
        "62ad7fce17346a17eadc452a3fed48c1a0bb61f8", "Work 159",
        "apoly/structured_defect_splits.py",
        "f462ae08fde1fc23826cc2e989ace3e6bd4cd5e23e10972bf7c79f0ea5bcb494",
        "Coh_poly/work159-structured-defect-splits/v1",
        "3aacf3aaaf7603b177b6e6287d4c69c4c494b6498b2d764fd8cea0262491480f",
        "apoly/structured_defect_splits_review.py",
        "9210be8dc515a5e445a010620d019190aaa390e0f08f0a4710ee2fe283bbb89b",
        "experiments/exp174_structured_defect_splits.py",
        "1ae8dab911ecdd72af5c999d249c6d4dbec7ea29f7e3b6639c56426f453b0c24",
        "env-lean/EnvLean/StructuredDefectSplits.lean",
        "1348055168865bdb167c57da2334e03517608d0f0f26fd06f69685eef22904cf",
        "work-159.md",
        "7f24ba40303f8a9e6591bfb7427c29afb039464e55b280d570d654bad3aa7fec",
    ),
    WorkEvidencePin(
        160, "5f316c52f3d010ce52986f2d337bd8a3b0e7a30f",
        "86d7033133027e659c00a280f08d2669c46f8d08", "Work 160",
        "apoly/chain_split_obstructions.py",
        "4fe1e495a35fcc20eb68df45ddccbad6821e34a8b3317660582cb07af794aa75",
        "Coh_poly/work160-chain-split-obstructions/v1",
        "d05d0567e3528d74735baffa1b9ae5305edae1459767a0431bbd54c2a86ba7b1",
        "apoly/chain_split_obstructions_review.py",
        "32efcbaab3b6ab2e76a92c1862b4a2890b0f640cf1be069dec8cb22a53eda5e2",
        "experiments/exp175_chain_split_obstructions.py",
        "4c9312f7cb3462759cb6b792f774185460ac71fb28811d75ee18f206bb13c2d6",
        "env-lean/EnvLean/ChainSplitObstructions.lean",
        "32a0d83cd461e440b1a3eb9424965f7844c1e7e08b9c6db99a9462d78f598362",
        "work-160.md",
        "68236a75e48a758132e882b9ea435a4fc5f5ec72fcda17c71cfdd21c43c2faf6",
    ),
    WorkEvidencePin(
        161, "7233804bb908b0b9a5d2ad08f12a5d136a73babb",
        "5f316c52f3d010ce52986f2d337bd8a3b0e7a30f", "Work 161",
        "apoly/root_transition_descent.py",
        "1ee278266c9475ac1af60b24b47c048957f0aeba28ed873dce1c5f132c901f8b",
        "Coh_poly/work161-root-transition-descent/v1",
        "3f7b67a38f0ec2e27589d2fe9fb8f3e154b22f7db601c7f43c4f323d1e24aac9",
        "apoly/root_transition_descent_review.py",
        "55c17269a1552cacdc5481f39291dfc91dd00660cde1ee061ad9094eef42f82f",
        "experiments/exp176_root_transition_descent.py",
        "bdb3a896ef5c7d485471a40dbf00bbcf1230244e4af893b6e000726d307d57f5",
        "env-lean/EnvLean/RootTransitionDescent.lean",
        "96d67e9e04704bfb912ff0fdd3719d3d2f8a3d9a02798150ac8708d86a210d01",
        "work-161.md",
        "1c0b24395ff4d04fbdd73bdc753a3a7573c85a89f6e3ad9224ecbc9a246c8d9b",
    ),
    WorkEvidencePin(
        162, "e57dce187ebf587f02b8b4591b4c69d8fb0910fb",
        "7233804bb908b0b9a5d2ad08f12a5d136a73babb", "Work 162",
        "apoly/fiber_transport_squares.py",
        "f3c30321df501b3313c82d25b1f28e9fce31d79ed900c5aa8373ff244b6bd3d5",
        "Coh_poly/work162-fiber-transport-squares/v1",
        "98bf3296f999260784939659ea17c2de17e2e197652f49c0893bafda1c1b9215",
        "apoly/fiber_transport_squares_review.py",
        "a84e96e45e12dc7629a2b833781eb40733950a34e949682fb2cfadca55746798",
        "experiments/exp177_fiber_transport_squares.py",
        "535287751e3ac793011b18ed55f91141ac0bfbd4516446591a85d110918184ab",
        "env-lean/EnvLean/FiberTransportSquares.lean",
        "7ad4c83ba1caa0a6ceabdf1747ce263f9bd0469d2c968d3247e186f3f4c7f486",
        "work-162.md",
        "24e897deb2ba81268819fc0cb84eb49db11d14a3d4e2a49ad6f9442cb7325151",
    ),
    WorkEvidencePin(
        163, "35cb83cc0fce699e116b469b270d1805322827a1",
        "e57dce187ebf587f02b8b4591b4c69d8fb0910fb", "Work 163",
        "apoly/cech_comparison_cells.py",
        "0498d2fa58e0eff2510f5bba8bae3824fd4dc4564b7e631b7163b6faa7fb91b0",
        "Coh_poly/work163-cech-comparison-cells/v1",
        "0a6572bd624de2995beb522930268bd728160f74091a1c3fb2fcce517fa10bd5",
        "apoly/cech_comparison_cells_review.py",
        "c350953dee1577490bef1cb497294fd645544e5a15ae3538a6e971f860993c8f",
        "experiments/exp178_cech_comparison_cells.py",
        "d1b850ae8499cab91f5985b0e5a8542c1e7c408d797676a91066fd4fc0b41871",
        "env-lean/EnvLean/CechComparisonCells.lean",
        "5dcf1ac03748b64c328728713a35263e826d6561775d41bc6ca185d13edb283a",
        "work-163.md",
        "b2c14eaaa6a67befadbf91b33e7de28911d912c4da96527031ab106494175eef",
    ),
    WorkEvidencePin(
        164, "86246ed1cfd26ac0dd3bd938ed64bee909d37197",
        "35cb83cc0fce699e116b469b270d1805322827a1", "Work 164",
        "apoly/metric_fiber_geometry.py",
        "ac903c512f03d8db70e2d4585e8ddfa3045690cf64ff9bf77434489dca201a4c",
        "Coh_poly/work164-metric-fiber-geometry/v1",
        "defd72359cfc17b7712e3a975009e8585269c74f56e637d98535f4a47b91aa00",
        "apoly/metric_fiber_geometry_review.py",
        "74cffca2cd25dfcb20118c09c51bff9c595a60dc6dacc8850e2c340f609e7cb7",
        "experiments/exp179_metric_fiber_geometry.py",
        "a96faab2b5ab7dfc9092446cc92984ed92d12fa71e969325d3828df2e60a1d28",
        "env-lean/EnvLean/MetricFiberGeometry.lean",
        "4170f4c2a335e3ee7d404717b37c3c1a4932e3615c788231b7a137c1252ddd7a",
        "work-164.md",
        "edf54a88f1efb32e5c75e5aa49f34554f43e18240e9d949dbfcd5e7345c2aa84",
    ),
    WorkEvidencePin(
        165, "5e01ff854fc5f7fc9d830a8bf108e267361f7e40",
        "86246ed1cfd26ac0dd3bd938ed64bee909d37197", "Work 165",
        "apoly/virtual_indexed_families.py",
        "7955a934821ebb6b1f1b5bb1a58ec3205f8591bc8e743c8765d6313e67b6b3f1",
        "Coh_poly/work165-virtual-indexed-families/v1",
        "7bb31f5123c127eb84c5c91eb4e465abfafa37052542f9af35d0fb8e0e023bb7",
        "apoly/virtual_indexed_families_review.py",
        "82da53a2eacbf8567652df3455e2882852c61283eb9ec7cb4f39022126259681",
        "experiments/exp180_virtual_indexed_families.py",
        "afefd1d8e2aa9cfe57404dba382b10e3a48e12ef538fdfa8ba62e507bc2088fc",
        "env-lean/EnvLean/VirtualIndexedFamilies.lean",
        "4bc7861d247cf2b030d26065e30f8bf654cd493e1887a8cda6a456b477d1e312",
        "work-165.md",
        "acd37ab881f2ec163a9f025081c4e4c9d6d53b379628c36f67471c25c64d3aa2",
    ),
    WorkEvidencePin(
        166, "1c49f93171ddd082eddeb8776759e740d2932964",
        "5e01ff854fc5f7fc9d830a8bf108e267361f7e40", "Work 166",
        "apoly/hdag_typed_transfer.py",
        "a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0",
        "Coh_poly/work166-hdag-typed-transfer/v1",
        "6411241cc7e868f045f2d3c635ab84ac789769d96a7c93edb57ded8de6bdb9a3",
        "apoly/hdag_typed_transfer_review.py",
        "0024d05829856e6ce49ae3a7004a87dadd4950f2510ecc0190eeec451ac2430b",
        "experiments/exp181_hdag_typed_transfer.py",
        "ee9e1ed4864d58ef36566c5f64ba8d183853dcb0d5a4bf1d017d9069ee720ae0",
        "env-lean/EnvLean/HdagTypedTransfer.lean",
        "cb7bfdd8f703d5ba31fcdd9357d1b831460f3b1f69c94d481154781aff017617",
        "work-166.md",
        "3ead400c8f4e2e9eba04edbc380b09ac4219f465331f6d06572b75cf64a4ac66",
    ),
    WorkEvidencePin(
        167, "9e233746b8689beb28fecb8a0b7e70816adf402f",
        "1c49f93171ddd082eddeb8776759e740d2932964", "Work 167",
        "apoly/exact_first_promotion.py",
        "038eecda124e914ac6d08fff4a805794de9cd2cd462b311027d09db5ec53220a",
        "Coh_poly/work167-exact-first-promotion/v1",
        "9b6da91f5ba49c443fd0e87fac68b7d380a9fd34b95bc1ead17fd61a098eb666",
        "apoly/exact_first_promotion_review.py",
        "56a491acba9508f77010df2c68af240c58d51dc230ee8a09d822733bee95b096",
        "experiments/exp182_exact_first_promotion.py",
        "7661769a6ad371dedf249fb03bae5f19b0c7a8bd4c2a5575bf01bce2183ec0a0",
        "env-lean/EnvLean/ExactFirstPromotion.lean",
        "c0baf68b692465641fbe916e5041cbdd9647217b00d140fcc4a416cbdf95cf06",
        "work-167.md",
        "a64340e89f2bd70e46a637eb061f9bc8b496d260f020cce70b637f978b692d85",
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
        "theory-7.md",
        "6261984c760fca6cd03a23ab823dfa738b33da153509a35d4e39702db5d17ccb",
        "immutable predecessor theory", True,
    ),
    DocumentPin(
        "theorem-ledger-7.json",
        "8aaa08679d3c32ce125c27b52465f58fdda5931b10f1a208fbd61bd87b018361",
        "immutable predecessor ledger", True,
    ),
    DocumentPin(
        "faithful-core-defect-fiber.md",
        "a05ab46c2dddf5e65e4e6a7fd0516be1ea9e8d0b49f1a5e7677ed60b10e0536f",
        "completed campaign charter", False,
    ),
    DocumentPin(
        "theory-8.md",
        "b1a435764c06b718d41799791f8ac9947dd7f3b268a736c4ed8412df4d523e20",
        "successor theory", False,
    ),
    DocumentPin(
        "theorem-ledger-8.json",
        "b821e504c6c073c488e8226394feb3c064acd3285c726c430ab79484ebe7f5c0",
        "successor theorem ledger", False,
    ),
    DocumentPin(
        "typed-complex.md",
        "b9659d6d71599fda311bb90d247bbe91df8a0147b68c3434933a7891d97cda1f",
        "typed-complex integration surface", False,
    ),
    DocumentPin(
        "operation-fold-geometry.md",
        "0b3aa91a6cb009c6dab449a8336a552680d7ddf7e20908c170b6703fab2d55bc",
        "operation-fold integration surface", False,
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
    unique_identifiers: bool
    statuses_valid: bool
    dependencies_resolved_against_current_or_predecessor: bool
    artifact_paths_present: bool
    predecessor_hashes_match: bool
    predecessor_mutation_permitted: bool
    successor_theory: str
    digest: str


@dataclass(frozen=True, slots=True)
class Work168FaithfulCoreFiberSynthesisReport:
    identifier: str
    campaign_root_commit: str
    completed_through_commit: str
    work_pins: tuple[WorkEvidencePin, ...]
    document_pins: tuple[DocumentPin, ...]
    ledger_summary: LedgerSummary
    work_count: int
    independent_review_count: int
    release_gate_count: int
    formal_module_count: int
    frozen_work_report_count: int
    predecessor_full_replay_count: int
    linear_commit_lineage: bool
    commit_subjects_exact: bool
    production_sources_frozen: bool
    independent_reviews_frozen: bool
    report_constants_frozen: bool
    release_gates_frozen: bool
    formal_modules_frozen: bool
    work_reports_frozen: bool
    predecessor_surfaces_immutable: bool
    successor_surfaces_frozen: bool
    product_coordinate_count: int
    chain_split_count: int
    chain_obstruction_count: int
    local_root_section_count: int
    global_root_descent_count: int
    nonzero_root_holonomy_count: int
    commuting_square_count: int
    cartesian_square_count: int
    noncartesian_square_count: int
    supplied_comparison_cell_count: int
    horn_boundary_check_count: int
    metric_schema_count: int
    virtual_unbounded_schema_count: int
    hdag_lineage_word_count: int
    hdag_semantic_morphism_count: int
    hdag_shortest_core_count: int
    hdag_symmetry_fixed_core_count: int
    promoted_positive_schema_count: int
    promoted_negative_boundary_count: int
    promotion_evidence_instance_count: int
    promotion_sector_count: int
    fresh_promotion_check_count: int
    prospective_global_record_defined: bool
    global_ontology_claimed: bool
    final_clean_worktree_required: bool
    next_campaign: str
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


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
        _canonical(value), sort_keys=True, separators=(",", ":"),
        ensure_ascii=True,
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _file_sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _git(*arguments: str) -> str:
    completed = subprocess.run(
        ("git", *arguments), cwd=_root(), text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if completed.returncode != 0:
        raise AssertionError(completed.stderr.strip())
    return completed.stdout.strip()


def _source_constants(path: str) -> tuple[str, str]:
    source = (_root() / path).read_text()
    identifier = re.search(
        r'^WORK\d+_IDENTIFIER\s*=\s*"([^"]+)"', source, re.MULTILINE,
    )
    digest = re.search(
        r'^EXPECTED_REPORT_DIGEST\s*=\s*"([0-9a-f]{64})"',
        source, re.MULTILINE,
    )
    if identifier is None or digest is None:
        raise AssertionError(f"missing frozen report constants in {path}")
    return identifier.group(1), digest.group(1)


def _ledger_summary() -> LedgerSummary:
    current = json.loads((_root() / "theorem-ledger-8.json").read_text())
    predecessor = json.loads((_root() / "theorem-ledger-7.json").read_text())
    records = current["records"]
    identifiers = tuple(row["id"] for row in records)
    available = set(identifiers) | {row["id"] for row in predecessor["records"]}
    allowed = set(current["status_vocabulary"])
    statuses = Counter(row["status"] for row in records)
    works = Counter(row["work"] for row in records)
    dependencies = all(
        dependency in available
        for row in records for dependency in row.get("dependencies", ())
    )
    artifacts = all(
        (_root() / artifact).is_file()
        for row in records for artifact in row.get("artifacts", ())
    )
    predecessor_pin = current["immutable_predecessor"]
    predecessor_hashes = (
        predecessor_pin["theory_sha256"]
        == _file_sha(predecessor_pin["theory_surface"])
        and predecessor_pin["ledger_sha256"]
        == _file_sha(predecessor_pin["ledger_surface"])
    )
    return _seal(LedgerSummary(
        current["schema_version"], current["updated_after_work"],
        current["campaign"], len(records), tuple(sorted(statuses.items())),
        tuple(sorted(works.items())), len(set(identifiers)) == len(identifiers),
        all(row["status"] in allowed for row in records), dependencies, artifacts,
        predecessor_hashes, predecessor_pin["mutation_permitted"],
        current["successor"]["theory_surface"], "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work168FaithfulCoreFiberSynthesisReport:
    linear = all(
        row.parent_commit
        == ("d8123a68a4921a5b41d561ebba8033ff90ccfc75"
            if index == 0 else WORK_PINS[index - 1].commit)
        for index, row in enumerate(WORK_PINS)
    )
    subjects = all(
        _git("show", "-s", "--format=%s", row.commit) == row.commit_subject
        for row in WORK_PINS
    )
    actual_parents = all(
        _git("rev-parse", f"{row.commit}^") == row.parent_commit
        for row in WORK_PINS
    )
    sources = all(_file_sha(row.source_path) == row.source_sha256
                  for row in WORK_PINS)
    reviews = all(_file_sha(row.review_path) == row.review_sha256
                  for row in WORK_PINS)
    constants = all(
        _source_constants(row.source_path)
        == (row.report_identifier, row.report_digest)
        for row in WORK_PINS
    )
    gates = all(_file_sha(row.release_gate_path) == row.release_gate_sha256
                for row in WORK_PINS)
    formal = all(
        row.lean_path is None
        or (row.lean_sha256 is not None
            and _file_sha(row.lean_path) == row.lean_sha256)
        for row in WORK_PINS
    )
    work_reports = all(
        _file_sha(row.work_report_path) == row.work_report_sha256
        for row in WORK_PINS
    )
    documents = all(_file_sha(row.path) == row.sha256 for row in DOCUMENT_PINS)
    ledger = _ledger_summary()
    return _seal(Work168FaithfulCoreFiberSynthesisReport(
        WORK168_IDENTIFIER, "d8123a68a4921a5b41d561ebba8033ff90ccfc75",
        WORK_PINS[-1].commit, WORK_PINS, DOCUMENT_PINS, ledger,
        len(WORK_PINS), len(WORK_PINS), len(WORK_PINS),
        sum(row.lean_path is not None for row in WORK_PINS), len(WORK_PINS), 0,
        linear and actual_parents, subjects, sources, reviews, constants, gates,
        formal, work_reports,
        all(_file_sha(row.path) == row.sha256
            for row in DOCUMENT_PINS if row.immutable),
        documents,
        3, 1, 2, 4, 0, 1, 6, 5, 1, 5115, 15345, 6, 2,
        40, 6, 9, 0, 7, 2, 27, 10, 1030, True, False, True,
        "construct a two-sector realization/interface/comparison/state record and test composition, naturality, metric transport, and homological interaction without fixing a global ontology",
        (
            "total releases admit canonical dependent-fiber reconstruction",
            "sections are exactly faithful cores, without implied canonicity",
            "supplied coordinates yield structured product decompositions",
            "commuting squares transport fibers and fiberwise equivalences characterize pullback behavior",
            "declared kernel pairs supply genuine Cech comparison cells and horn boundaries",
            "named source metrics induce quotient geometry and a section-distortion lower bound",
            "virtual indexed releases are natural under legal symbolic reindexing without global materialization",
            "chain exactness, analytic descent, state topology, and realization fibers coexist as separate typed layers",
            "the HDAG lineage model literally instantiates the release/core/Cech pattern while preserving the P_m type boundary",
        ),
        (
            "no section is canonical without an invariant selection principle",
            "constant fiber cardinality does not supply a product coordinate",
            "degreewise splitting does not imply chain splitting",
            "local branch sections do not imply global descent",
            "a commuting square need not be Cartesian",
            "an equation does not supply a higher comparison cell",
            "pairwise compatibility does not imply joint historical support",
            "no representation-independent metric, curvature, or optimum is selected",
            "schedule changes are not algebraic decompositions",
            "realization fibers are not partition-forest chain complexes",
            "no global fibration, stack, factorization system, compiler IR, or object-per-dimension ontology is claimed",
        ), "",
    ))


def build_work168_faithful_core_fiber_synthesis_report(
) -> Work168FaithfulCoreFiberSynthesisReport:
    report = _assemble()
    if not verify_work168_faithful_core_fiber_synthesis_report(
        report, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work168 synthesis report")
    return report


def verify_work168_faithful_core_fiber_synthesis_report(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work168FaithfulCoreFiberSynthesisReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK168_IDENTIFIER:
            return False
        if report.work_pins != WORK_PINS or report.document_pins != DOCUMENT_PINS:
            return False
        if not (
            report.work_count == report.independent_review_count
                == report.release_gate_count == report.frozen_work_report_count == 11
            and report.formal_module_count == 10
            and report.predecessor_full_replay_count == 0
            and report.linear_commit_lineage and report.commit_subjects_exact
            and report.production_sources_frozen
            and report.independent_reviews_frozen
            and report.report_constants_frozen and report.release_gates_frozen
            and report.formal_modules_frozen and report.work_reports_frozen
            and report.predecessor_surfaces_immutable
            and report.successor_surfaces_frozen
        ):
            return False
        ledger = report.ledger_summary
        if not (
            ledger.schema_version == 8 and ledger.updated_after_work == 168
            and ledger.campaign == "faithful-core-typed-defect-fiber/v1"
            and ledger.record_count == 13
            and ledger.status_counts == (
                ("computed", 1), ("definition", 2), ("proved", 9),
                ("refuted", 1),
            )
            and ledger.work_counts == (
                (157, 1), (158, 1), (159, 1), (160, 1), (161, 1),
                (162, 1), (163, 1), (164, 1), (165, 1), (166, 1),
                (167, 2), (168, 1),
            )
            and ledger.unique_identifiers and ledger.statuses_valid
            and ledger.dependencies_resolved_against_current_or_predecessor
            and ledger.artifact_paths_present and ledger.predecessor_hashes_match
            and not ledger.predecessor_mutation_permitted
            and ledger.successor_theory == "theory-8.md"
        ):
            return False
        if not (
            report.product_coordinate_count == 3
            and report.chain_split_count == 1
            and report.chain_obstruction_count == 2
            and report.local_root_section_count == 4
            and report.global_root_descent_count == 0
            and report.nonzero_root_holonomy_count == 1
            and report.commuting_square_count == 6
            and report.cartesian_square_count == 5
            and report.noncartesian_square_count == 1
            and report.supplied_comparison_cell_count == 5115
            and report.horn_boundary_check_count == 15345
            and report.metric_schema_count == 6
            and report.virtual_unbounded_schema_count == 2
            and report.hdag_lineage_word_count == 40
            and report.hdag_semantic_morphism_count == 6
            and report.hdag_shortest_core_count == 9
            and report.hdag_symmetry_fixed_core_count == 0
            and report.promoted_positive_schema_count == 7
            and report.promoted_negative_boundary_count == 2
            and report.promotion_evidence_instance_count == 27
            and report.promotion_sector_count == 10
            and report.fresh_promotion_check_count == 1030
            and report.prospective_global_record_defined
            and not report.global_ontology_claimed
            and report.final_clean_worktree_required
            and len(report.promoted_claims) == 9
            and len(report.retained_nonclaims) == 11
        ):
            return False
        return True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RecursionError, RuntimeError, subprocess.SubprocessError,
        TypeError, ValueError,
    ):
        return False


def focused_attacks(
    report: Work168FaithfulCoreFiberSynthesisReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work168_faithful_core_fiber_synthesis_report()
    candidates = (
        ("mutate predecessor", _seal(replace(
            report, predecessor_surfaces_immutable=False, digest=""))),
        ("claim a replay", _seal(replace(
            report, predecessor_full_replay_count=1, digest=""))),
        ("drop a report", _seal(replace(
            report, frozen_work_report_count=10, digest=""))),
        ("break lineage", _seal(replace(
            report, linear_commit_lineage=False, digest=""))),
        ("invent product split", _seal(replace(
            report, product_coordinate_count=4, digest=""))),
        ("erase chain obstruction", _seal(replace(
            report, chain_obstruction_count=1, digest=""))),
        ("force root descent", _seal(replace(
            report, global_root_descent_count=1, digest=""))),
        ("make every square Cartesian", _seal(replace(
            report, cartesian_square_count=6, digest=""))),
        ("infer extra comparison cell", _seal(replace(
            report, supplied_comparison_cell_count=5116, digest=""))),
        ("select symmetry-fixed HDAG core", _seal(replace(
            report, hdag_symmetry_fixed_core_count=1, digest=""))),
        ("promote extra schema", _seal(replace(
            report, promoted_positive_schema_count=8, digest=""))),
        ("freeze global ontology", _seal(replace(
            report, global_ontology_claimed=True, digest=""))),
        ("corrupt ledger status", _seal(replace(
            report, ledger_summary=_seal(replace(
                report.ledger_summary, status_counts=(("proved", 13),),
                digest="")), digest=""))),
        ("drop clean handoff", _seal(replace(
            report, final_clean_worktree_required=False, digest=""))),
    )
    return tuple((label, not verify_work168_faithful_core_fiber_synthesis_report(
        candidate, require_frozen_digest=False,
    )) for label, candidate in candidates)


def self_check() -> Work168FaithfulCoreFiberSynthesisReport:
    report = build_work168_faithful_core_fiber_synthesis_report()
    if not verify_work168_faithful_core_fiber_synthesis_report(report):
        raise AssertionError("Work168 frozen report verification failed")
    attacks = focused_attacks(report)
    if not attacks or not all(rejected for _, rejected in attacks):
        raise AssertionError("Work168 focused attacks were not all rejected")
    return report


if __name__ == "__main__":
    value = self_check()
    print(value.identifier)
    print(value.digest)
