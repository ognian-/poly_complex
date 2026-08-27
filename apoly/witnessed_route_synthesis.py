"""Work 180: read-only synthesis manifest for witnessed route geometry.

The module pins Works 169--179, verifies their linear commit lineage and
frozen artifacts, checks immutable Theory/Ledger 8, validates the additive
integration prefixes, and summarizes Theory/Ledger 9.  It never calls a
predecessor report builder or experiment.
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
from typing import Callable


__all__ = [
    "WORK180_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "WORK_PINS",
    "DOCUMENT_PINS", "INTEGRATION_PREFIX_PINS", "WorkEvidencePin",
    "DocumentPin", "IntegrationPrefixPin", "LedgerSummary", "TheorySummary",
    "Work180WitnessedRouteSynthesisReport",
    "build_work180_witnessed_route_synthesis_report",
    "verify_work180_witnessed_route_synthesis_report", "focused_attacks",
    "self_check",
]


WORK180_IDENTIFIER = "Coh_poly/work180-witnessed-route-synthesis/v1"
EXPECTED_REPORT_DIGEST = "04fc568eaaf55a124ec75f510e05391c7562726dd65811ff6afd8925a4eeecde"


@dataclass(frozen=True, slots=True)
class WorkEvidencePin:
    work: int
    commit: str
    parent_commit: str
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
        169, "30bd97493b7350a175720f8e90bdfea7e151d064",
        "47ef13b31c3458051db199277f734f57cbd699b7",
        "apoly/route_cell_charter.py",
        "618c7ae4d194bd21d0d7a6aa249d0d9278cd18571b4d52b6b18e4b82a2eee18f",
        "Coh_poly/work169-route-cell-charter/v1",
        "662a399b9ebd3da52c53a8a32778c42d8641f0a08d531cada230dbd08a6daa34",
        "apoly/route_cell_charter_review.py",
        "d2b0b7c5f3dbfbd8279c252c22f161dd2b7d6faa5b64b53592c34b57dfbafed9",
        "experiments/exp184_route_cell_charter.py",
        "92ff15efefb0efac8e088ab040656a90d39547d01e02d16ac3038627eacba665",
        None, None, "work-169.md",
        "3110599e546e2844ad74500ca60601e442a89a76447011df783b9d44e65b4dd1",
    ),
    WorkEvidencePin(
        170, "40ea4d2d97106bd369a36038cd03a2e8f72a3159",
        "30bd97493b7350a175720f8e90bdfea7e151d064",
        "apoly/route_cell_core.py",
        "8aba705b8eedc3ffbd98a1d208990910298b6b6350f3eaa7a18b2ee52fd0671e",
        "Coh_poly/work170-route-cell-core/v1",
        "1f5ece8a4a8a52166e08890b00bcbd7891bd330a64a9fc128ff39e6ef9ed5d83",
        "apoly/route_cell_core_review.py",
        "44b7addf376726c3fd8509bf7735e3b26b401f0354087121ad295a2d80d4227c",
        "experiments/exp185_route_cell_core.py",
        "2d2862061a4d8c4bc4c8e1e41c27525f935a69980b574ca10ce009a2cce37c26",
        "env-lean/EnvLean/RouteCellCore.lean",
        "2fc5ccb61d332de9cc5693de4c823ec90ee4c430085196ac7aacc93a4a99e11c",
        "work-170.md",
        "d64565571c27b10f3e6778137f9642babf8619c4595eda49f7a82ff954a2eb2e",
    ),
    WorkEvidencePin(
        171, "3bd7f6550999903543e6022eb1dd40ce37322c9f",
        "40ea4d2d97106bd369a36038cd03a2e8f72a3159",
        "apoly/permutohedral_route_witnesses.py",
        "ccfb0a10279b76770b6bb77f39966705bc2dd522d2e76520609aebb5002ef336",
        "Coh_poly/work171-permutohedral-route-witnesses/v1",
        "08506a8f1068177ead10284535dfe46283a7656205277d26fc9cd3286c310c80",
        "apoly/permutohedral_route_witnesses_review.py",
        "c411891f8f5e407713470748efde8c7a494e75521ef9981027e1d3ca94a7a369",
        "experiments/exp186_permutohedral_route_witnesses.py",
        "f6b8badc24527991eae74bfe150775a8df3cf563ca68e4825f62860e656f1a2e",
        None, None, "work-171.md",
        "e5b8f50465ee5d4a890f510c38bb4b056ae07a88d9dee9396bce04c9d7722d37",
    ),
    WorkEvidencePin(
        172, "60f7231dd83d36ab0f14f4d6227b39b18e5a1c16",
        "3bd7f6550999903543e6022eb1dd40ce37322c9f",
        "apoly/staircase_route_chains.py",
        "3a5f085654e1c23a791a6c0d1f29fa8ec35873b2bbfdbbd390808e80ed09f3c4",
        "Coh_poly/work172-staircase-route-chains/v1",
        "659686ae59daded3f18c30590bafae8004376a28985757d66cdb057cf0c27d0a",
        "apoly/staircase_route_chains_review.py",
        "810b9cbb9fb11326c6998c77e5124b621cab5e6a91101376b73aba0e77560a51",
        "experiments/exp187_staircase_route_chains.py",
        "45943c07d918e87c6aeb4364d46fc08e5cecceea0b8223563c967e98c16e6928",
        None, None, "work-172.md",
        "6f4217ee56a6cd704e726ea598f07c453882fcae4130ac9e9b14b8f701144210",
    ),
    WorkEvidencePin(
        173, "1a2d46633ef6cdbf535614c6a32bdd308f491fd2",
        "60f7231dd83d36ab0f14f4d6227b39b18e5a1c16",
        "apoly/staircase_chain_equivalence.py",
        "b89fb8f1c6c2a16879f23544fb808b2d44b53521424b55506b2dfb41bdb2521c",
        "Coh_poly/work173-staircase-chain-equivalence/v1",
        "75e24935ce85b040e618e3455f5ef090a769bb854237e243bcbe91318c4adab1",
        "apoly/staircase_chain_equivalence_review.py",
        "92dd1293d2a4014f5896e8455717f397d3e3b8eaf6de025dbb22de62915f5ade",
        "experiments/exp188_staircase_chain_equivalence.py",
        "2fc9cf97d332c79c5d5045b9200b40c30a62d4c42bac9698b452f3505c192874",
        None, None, "work-173.md",
        "30faa7250d95152976832ce1689f5dca5725f214dac85bf15696db7b8cb90ed0",
    ),
    WorkEvidencePin(
        174, "62098a0b12495e1dc93c5c2851dfc7819d07f423",
        "1a2d46633ef6cdbf535614c6a32bdd308f491fd2",
        "apoly/witnessed_route_cech.py",
        "f502f3597420027b78bae128a1770c69937627627b18db8bb3ed2e1e681146bf",
        "Coh_poly/work174-witnessed-route-cech/v1",
        "f9766fee3ff1e987376cda4559fee2d337d30097961e2b5dcf240a7320a42127",
        "apoly/witnessed_route_cech_review.py",
        "5956d6b714e52a5eca85b03391752f4b69a7055305169a9c355a596edf5d791d",
        "experiments/exp189_witnessed_route_cech.py",
        "0a31f0f9bf6180be98edf70e883f7e215a7bd793c21cd84f1bba7dc45c1b4854",
        None, None, "work-174.md",
        "6c61436266def94aaa80bc8fa73695e3b67a3bc6c7ce41a3dcce2131faa5ccc5",
    ),
    WorkEvidencePin(
        175, "85fc218ccb968572d1470348d3c5668b9def7ab0",
        "62098a0b12495e1dc93c5c2851dfc7819d07f423",
        "apoly/route_cell_naturality.py",
        "cc16ba2015cd446526d3ba3d56c3d257d84dc34fec002e99bab5c7eef1d010ca",
        "Coh_poly/work175-route-cell-naturality/v1",
        "4f6d690d96752a330c5a196e0c0788e913f310fe3bd0acf5daa9da9ccc3e480f",
        "apoly/route_cell_naturality_review.py",
        "feb10516a3f78392f864139cc3f7689a4e7469c7796f2ba3fbc10c65d689b23c",
        "experiments/exp190_route_cell_naturality.py",
        "bf239fc6e2cf06c707aab8d4ad0c5e90a93ce5e0fb776eb6cc2c69f57389c47b",
        None, None, "work-175.md",
        "c1a5b605a36218096e3068b0e28768171c6d525f48ded45a0c97989aba923d51",
    ),
    WorkEvidencePin(
        176, "3db461a9b89dff73976df3e260703b9b92bd3411",
        "85fc218ccb968572d1470348d3c5668b9def7ab0",
        "apoly/route_dual_hodge_geometry.py",
        "4a1e4d064bd2ef4047f323c2518487a6f3282d3df9e410f2c1c27b9e13ddb192",
        "Coh_poly/work176-route-dual-hodge-geometry/v1",
        "ea559ab42b65b70271a25145ed22f9c5921e898793ba81a2bb9606d1ce18bd72",
        "apoly/route_dual_hodge_geometry_review.py",
        "296235f809e26cf8c41314682491c1f9dff16f03cd83bb3f4ae7f4ba30032732",
        "experiments/exp191_route_dual_hodge_geometry.py",
        "26616bf16ce31d923e3038d756773652337b7fe6c61058b4e2f0a90384f47c99",
        None, None, "work-176.md",
        "cdc10130cc689780de315d8cce1ac8cadf422070e9c0b39f8b71939f21fbdb38",
    ),
    WorkEvidencePin(
        177, "28e837b6a1190a0f1aeead7c69aa132417d04cdc",
        "3db461a9b89dff73976df3e260703b9b92bd3411",
        "apoly/indexed_route_families.py",
        "d3e1b98d34c20d3b5afe33cffe06e25ce7c10703e44910107416072bc5fe6027",
        "Coh_poly/work177-indexed-route-families/v1",
        "6b66e8aead5f39e62f2b61568960013990ecd68fb146c5c5a0d58ce9013bc7b1",
        "apoly/indexed_route_families_review.py",
        "3165436887bd763a8a72d38c818ccf7578730f7ac403187bf73b37a8ccbc3c93",
        "experiments/exp192_indexed_route_families.py",
        "53cf92bec0fdf123cb73f48b688097feae7a847980317d9d26f744842f56647b",
        None, None, "work-177.md",
        "c1059b3f07835201c9ae2fa1711265909cd06e48455f386887f6811c50e1cd6e",
    ),
    WorkEvidencePin(
        178, "594a0bece9c2a0703a8a46cd892edc7a680a4cc9",
        "28e837b6a1190a0f1aeead7c69aa132417d04cdc",
        "apoly/cross_lineage_route_transfer.py",
        "b7c0ef78cc9504fa2ad6971f0bc3c8d99b092565109cd8951ab72b5dd11f0d2f",
        "Coh_poly/work178-cross-lineage-route-transfer/v1",
        "5c231c6fe6866bc23de3933071e7d1a5592b43e6ed97b5ef63f02f04ad0e2c30",
        "apoly/cross_lineage_route_transfer_review.py",
        "cd095b9a26140bc0853c58802a90d5df61b7414f6ce0447dbebce0f2ba83497b",
        "experiments/exp193_cross_lineage_route_transfer.py",
        "6f423da3828cb4cd0e02f3930056794073729cd4dc0aa747c4cf27c2df337887",
        None, None, "work-178.md",
        "93a8815b30e6ea20a409b673afca4b191b30ff1270ca5f34ffbfaca1370eb223",
    ),
    WorkEvidencePin(
        179, "16151459b6e5419a6ce2e4c1d5563516506b8f63",
        "594a0bece9c2a0703a8a46cd892edc7a680a4cc9",
        "apoly/witnessed_route_promotion.py",
        "d0bb1284b02a2226f2192491698752cccb593fd396594348b4dce5cf274f72fa",
        "Coh_poly/work179-witnessed-route-promotion/v1",
        "2675ea78dd94d87bb494d96566082f22b670a9aef123f63889e3dc57bf31ff76",
        "apoly/witnessed_route_promotion_review.py",
        "5bd20b7c1dac8d19620079bc4ce343de07567da1d2ffb630dea9a6fddc804b09",
        "experiments/exp194_witnessed_route_promotion.py",
        "8b07fb9c17f7ffa8ab816797a5e0d73b8dd6a040d51abde22a8ccfe51adbad7f",
        "env-lean/EnvLean/WitnessedRoutePromotion.lean",
        "00118f7c6b3e805d1b18aec85ac428a9145f2910633f8b9c92290fb9c3a87766",
        "work-179.md",
        "f2cf933115b45b7826962b5f3968c63b588ade6ca6c6dc8498b3bd4ea09b7567",
    ),
)


@dataclass(frozen=True, slots=True)
class DocumentPin:
    path: str
    sha256: str
    role: str
    immutable: bool


DOCUMENT_PINS = (
    DocumentPin("theory-8.md",
        "b1a435764c06b718d41799791f8ac9947dd7f3b268a736c4ed8412df4d523e20",
        "immutable predecessor theory", True),
    DocumentPin("theorem-ledger-8.json",
        "b821e504c6c073c488e8226394feb3c064acd3285c726c430ab79484ebe7f5c0",
        "immutable predecessor ledger", True),
    DocumentPin("theory-9.md",
        "a47ad4ab37652a0e6ec2fa013f9c9ef2a4ede4e7945ae94b4f46e59c6c38624b",
        "successor theory", False),
    DocumentPin("theorem-ledger-9.json",
        "4245d320e29f3d25f1e606b1f15d0c0aba54326c0cbca0a57530a2df9ba606fe",
        "successor theorem ledger", False),
    DocumentPin("typed-complex.md",
        "9dda2dad8f356ef398de97a218071089a65bb57992be8d7302574128d53876a4",
        "additive typed-complex integration", False),
    DocumentPin("operation-fold-geometry.md",
        "53bd5791e3a0ae04df5427ecf9d141ce27db865aad1a936117f33379a29a211f",
        "additive HDAG fold integration", False),
    DocumentPin("route-cell-geometry.md",
        "9309b24d3ff69a50b5fe78c119f63447cf6d12dc492588a7a26c3380410f3f57",
        "completed campaign charter", False),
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
        "typed-complex.md", "47ef13b31c3458051db199277f734f57cbd699b7",
        "b9659d6d71599fda311bb90d247bbe91df8a0147b68c3434933a7891d97cda1f",
        88414, "## 23. Post–Work-180 witnessed route and state geometry"),
    IntegrationPrefixPin(
        "operation-fold-geometry.md",
        "47ef13b31c3458051db199277f734f57cbd699b7",
        "0b3aa91a6cb009c6dab449a8336a552680d7ddf7e20908c170b6703fab2d55bc",
        67257, "## 26. Post–Work-180 complete lineages as route geometry"),
    IntegrationPrefixPin(
        "route-cell-geometry.md",
        "30bd97493b7350a175720f8e90bdfea7e151d064",
        "2f22552110f90abbed9d2d9f3e474b0f0cc6718d2021dc3c583b4c446b169675",
        14196, "## 14. Post–Work-180 campaign outcome"),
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
    predecessor_hashes_match: bool
    predecessor_mutation_permitted: bool
    successor_theory: str
    digest: str


@dataclass(frozen=True, slots=True)
class TheorySummary:
    path: str
    sha256: str
    required_fragments: tuple[str, ...]
    required_fragment_failures: int
    equation_tag_count: int
    retained_nonclaim_count: int
    global_theory_complete_claimed: bool
    next_campaign_named: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work180WitnessedRouteSynthesisReport:
    identifier: str
    campaign_root_commit: str
    completed_through_commit: str
    work_pins: tuple[WorkEvidencePin, ...]
    document_pins: tuple[DocumentPin, ...]
    integration_prefix_pins: tuple[IntegrationPrefixPin, ...]
    ledger_summary: LedgerSummary
    theory_summary: TheorySummary
    work_count: int
    independent_review_count: int
    release_gate_count: int
    formal_module_count: int
    frozen_work_report_count: int
    predecessor_report_builder_call_count: int
    predecessor_experiment_replay_count: int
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
    additive_integration_verified: bool
    primary_positive_sector_count: int
    route_dimension_bound: int
    route_counts: tuple[int, ...]
    corner_counts: tuple[int, ...]
    dual_edge_counts: tuple[int, ...]
    factor_face_chain_count: int
    occurrence_face_chain_count: int
    p4_torsion_order: int
    dependency_poset_count: int
    dependency_ideal_count: int
    dependency_linear_extension_count: int
    dependency_swap_edge_count: int
    cross_lineage_fixture_count: int
    geometric_isomorphism_count: int
    semantic_geometric_isomorphism_count: int
    promoted_theorem_count: int
    promoted_negative_boundary_count: int
    promotion_evidence_instance_count: int
    promotion_sector_count: int
    fresh_promotion_check_count: int
    adversarial_collapse_count: int
    prospective_global_record_defined: bool
    global_ontology_claimed: bool
    final_clean_worktree_required: bool
    next_campaign: str
    promoted_claims: tuple[str, ...]
    retained_nonclaims: tuple[str, ...]
    digest: str


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, RuntimeError, TypeError, ValueError,
    ):
        return False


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


def _seal_valid(value: object, expected: type) -> bool:
    return type(value) is expected and value == _seal(value)


def _file_sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _git_bytes(*arguments: str) -> bytes:
    completed = subprocess.run(
        ("git", *arguments), cwd=_root(), stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, check=False,
    )
    if completed.returncode:
        raise AssertionError(completed.stderr.decode(errors="replace").strip())
    return completed.stdout


def _git_text(*arguments: str) -> str:
    return _git_bytes(*arguments).decode().strip()


def _source_constants(path: str) -> tuple[str, str]:
    source = (_root() / path).read_text()
    identifier = re.search(
        r'^WORK\d+_IDENTIFIER\s*=\s*"([^"]+)"', source, re.MULTILINE)
    digest = re.search(
        r'^EXPECTED_REPORT_DIGEST\s*=\s*"([0-9a-f]{64})"',
        source, re.MULTILINE)
    if identifier is None or digest is None:
        raise AssertionError(f"missing frozen report constants in {path}")
    return identifier.group(1), digest.group(1)


def _work_pins_valid() -> tuple[bool, ...]:
    rows = []
    for pin in WORK_PINS:
        actual_parent = _git_text("rev-parse", f"{pin.commit}^")
        subject = _git_text("show", "-s", "--format=%s", pin.commit)
        rows.append(
            actual_parent == pin.parent_commit
            and subject == f"Work {pin.work}"
            and _file_sha(pin.source_path) == pin.source_sha256
            and _source_constants(pin.source_path)
                == (pin.report_identifier, pin.report_digest)
            and _file_sha(pin.review_path) == pin.review_sha256
            and _file_sha(pin.release_gate_path) == pin.release_gate_sha256
            and _file_sha(pin.work_report_path) == pin.work_report_sha256
            and (
                pin.lean_path is None
                or (pin.lean_sha256 is not None
                    and _file_sha(pin.lean_path) == pin.lean_sha256)
            )
        )
    return tuple(rows)


def _integration_prefix_valid(pin: IntegrationPrefixPin) -> bool:
    baseline = _git_bytes("show", f"{pin.base_commit}:{pin.path}")
    current = (_root() / pin.path).read_bytes()
    return (
        len(baseline) == pin.prefix_byte_count
        and hashlib.sha256(baseline).hexdigest() == pin.prefix_sha256
        and current.startswith(baseline)
        and len(current) > len(baseline)
        and pin.appended_heading.encode() in current[len(baseline):]
    )


def _ledger_summary() -> LedgerSummary:
    current = json.loads((_root() / "theorem-ledger-9.json").read_text())
    predecessor = json.loads((_root() / "theorem-ledger-8.json").read_text())
    records = current["records"]
    identifiers = tuple(row["id"] for row in records)
    available = set(identifiers) | {row["id"] for row in predecessor["records"]}
    allowed = set(current["status_vocabulary"])
    predecessor_pin = current["immutable_predecessor"]
    return _seal(LedgerSummary(
        current["schema_version"], current["updated_after_work"],
        current["campaign"], len(records),
        tuple(sorted(Counter(row["status"] for row in records).items())),
        tuple(sorted(Counter(row["work"] for row in records).items())),
        identifiers, len(set(identifiers)) == len(identifiers),
        all(row["status"] in allowed for row in records),
        all(dependency in available for row in records
            for dependency in row.get("dependencies", ())),
        all((_root() / artifact).is_file() for row in records
            for artifact in row.get("artifacts", ())),
        predecessor_pin["theory_sha256"]
            == _file_sha(predecessor_pin["theory_surface"])
        and predecessor_pin["ledger_sha256"]
            == _file_sha(predecessor_pin["ledger_surface"]),
        predecessor_pin["mutation_permitted"],
        current["successor"]["theory_surface"], "",
    ))


def _theory_summary() -> TheorySummary:
    path = "theory-9.md"
    source = (_root() / path).read_text()
    fragments = (
        "## 3. The route cell",
        "## 4. Staircase and permutohedral duality",
        "## 6. Integral chain equivalence and torsion",
        "## 7. Three comparison geometries",
        "## 8. Dependency-ideal geometry",
        "## 9. Sharing as a geometric quotient",
        "## 10. ETP and proof relevance",
        "## 12. HDAG complete lineages",
        "## 16. EML's role after the route campaign",
        "## 20. A prospective global record",
        "## 21. What has become globally significant",
        "## 23. High-value successor campaign",
        "## 24. Retained nonclaims",
    )
    retained = source.split("## 24. Retained nonclaims", 1)[1].split(
        "## 25. Final governing statement", 1)[0]
    return _seal(TheorySummary(
        path, _file_sha(path), fragments,
        sum(fragment not in source for fragment in fragments),
        len(re.findall(r"\\tag\{9\.\d+\}", source)),
        sum(line.startswith("* ") for line in retained.splitlines()),
        "we have a complete global theory" in source.lower(),
        "semantic state functor with one" in source, "",
    ))


@lru_cache(maxsize=1)
def _assemble() -> Work180WitnessedRouteSynthesisReport:
    work_valid = _work_pins_valid()
    linear = all(
        pin.parent_commit
        == ("47ef13b31c3458051db199277f734f57cbd699b7"
            if index == 0 else WORK_PINS[index - 1].commit)
        for index, pin in enumerate(WORK_PINS)
    )
    documents_valid = all(_file_sha(pin.path) == pin.sha256
                          for pin in DOCUMENT_PINS)
    prefix_valid = all(_integration_prefix_valid(pin)
                       for pin in INTEGRATION_PREFIX_PINS)
    ledger = _ledger_summary()
    theory = _theory_summary()
    return _seal(Work180WitnessedRouteSynthesisReport(
        WORK180_IDENTIFIER, "47ef13b31c3458051db199277f734f57cbd699b7",
        WORK_PINS[-1].commit, WORK_PINS, DOCUMENT_PINS,
        INTEGRATION_PREFIX_PINS, ledger, theory,
        len(WORK_PINS), len(WORK_PINS), len(WORK_PINS),
        sum(pin.lean_path is not None for pin in WORK_PINS),
        len(WORK_PINS), 0, 0, linear,
        all(_git_text("show", "-s", "--format=%s", pin.commit)
            == f"Work {pin.work}" for pin in WORK_PINS),
        all(_file_sha(pin.source_path) == pin.source_sha256 for pin in WORK_PINS),
        all(_file_sha(pin.review_path) == pin.review_sha256 for pin in WORK_PINS),
        all(_source_constants(pin.source_path)
            == (pin.report_identifier, pin.report_digest) for pin in WORK_PINS),
        all(_file_sha(pin.release_gate_path) == pin.release_gate_sha256
            for pin in WORK_PINS),
        all(pin.lean_path is None or _file_sha(pin.lean_path) == pin.lean_sha256
            for pin in WORK_PINS),
        all(_file_sha(pin.work_report_path) == pin.work_report_sha256
            for pin in WORK_PINS),
        all(_file_sha(pin.path) == pin.sha256
            for pin in DOCUMENT_PINS if pin.immutable),
        documents_valid, prefix_valid,
        2, 4, (1, 1, 2, 6, 24), (1, 2, 4, 8, 16),
        (0, 0, 1, 6, 36), 81, 113, 2,
        51, 407, 285, 299, 5, 3, 1,
        8, 2, 27, 14, 2387, 9,
        True, False, True,
        "semantic-state-functor with one non-Boolean extension",
        (
            "a supplied Boolean q-cell has 2^q corners and q! token-bearing maximal routes",
            "prefix route simplices form the standard staircase and adjacent swaps are shared internal facets",
            "the supplied internal route dual is permutohedral through dimension four",
            "signed token-preserving staircase chains intertwine native boundaries",
            "explicit integral T,R,H data make the tested staircase subdivisions chain-equivalent",
            "the integral transfer retains the P4 order-two class",
            "witnessed route comparisons map to but need not fill the endpoint Cech nerve",
            "typed relabelling and selected carrier maps transport route and chain geometry",
            "pointwise indexed route families remain symbolic under reindexing and guarded tiling",
            "dependency ideals and linear extensions supply state and route geometry across five lineages",
            "event-poset isomorphisms transport geometry but not unsupplied semantics",
            "Theory 9 defines a typed optional-field WitnessedArrangement interface",
        ),
        (
            "named axes and pairwise squares do not infer a Boolean source cell",
            "routes, state corners, route-dual cells, and endpoint Cech simplices are not identified",
            "a scheduling square is not automatically a proof-comparison cell",
            "unsigned or display-quotiented chains do not inherit the staircase theorem",
            "integral torsion is not inferred from rational Hodge or Cech data",
            "chain naturality does not imply Hodge naturality",
            "no one metric, curvature, or CAT structure is intrinsic",
            "indexed disjoint route fibers are not Cartesian global choices",
            "ordered and IEEE schedules require separate legality or error certificates",
            "safe-real EML equality does not erase branch or monodromy data",
            "dependency geometry does not identify EML, ETP, factor, HDAG, or polynomial semantics",
            "no complete rewrite theory, compiler IR, higher category, or final global ontology is claimed",
        ), "",
    ))


def verify_work180_witnessed_route_synthesis_report(report: object) -> bool:
    def check() -> bool:
        assert _seal_valid(report, Work180WitnessedRouteSynthesisReport)
        assert report == _assemble()
        assert report.identifier == WORK180_IDENTIFIER
        assert not EXPECTED_REPORT_DIGEST or report.digest == EXPECTED_REPORT_DIGEST
        assert report.campaign_root_commit \
            == "47ef13b31c3458051db199277f734f57cbd699b7"
        assert report.completed_through_commit \
            == "16151459b6e5419a6ce2e4c1d5563516506b8f63"
        assert tuple(pin.work for pin in report.work_pins) == tuple(range(169, 180))
        assert len(report.document_pins) == 7
        assert len(report.integration_prefix_pins) == 3
        assert all(_work_pins_valid())
        assert report.work_count == report.independent_review_count \
            == report.release_gate_count == report.frozen_work_report_count == 11
        assert report.formal_module_count == 2
        assert report.predecessor_report_builder_call_count == 0
        assert report.predecessor_experiment_replay_count == 0
        assert report.linear_commit_lineage and report.commit_subjects_exact
        assert report.production_sources_frozen
        assert report.independent_reviews_frozen
        assert report.report_constants_frozen
        assert report.release_gates_frozen
        assert report.formal_modules_frozen
        assert report.work_reports_frozen
        assert report.predecessor_surfaces_immutable
        assert report.successor_surfaces_frozen
        assert report.additive_integration_verified
        ledger = report.ledger_summary
        assert _seal_valid(ledger, LedgerSummary)
        assert (ledger.schema_version, ledger.updated_after_work,
                ledger.campaign, ledger.record_count) == (
            9, 180, "witnessed-route-cell-geometry/v1", 15)
        assert ledger.status_counts == (
            ("computed", 2), ("definition", 2), ("proved", 8), ("refuted", 3))
        assert ledger.work_counts == (
            (169, 1), (170, 1), (171, 2), (172, 1), (173, 1),
            (174, 1), (175, 1), (176, 1), (177, 1), (178, 2),
            (179, 2), (180, 1))
        assert ledger.unique_identifiers and ledger.statuses_valid
        assert ledger.dependencies_resolved and ledger.artifact_paths_present
        assert ledger.predecessor_hashes_match
        assert not ledger.predecessor_mutation_permitted
        assert ledger.successor_theory == "theory-9.md"
        theory = report.theory_summary
        assert _seal_valid(theory, TheorySummary)
        assert theory.path == "theory-9.md"
        assert theory.sha256 == DOCUMENT_PINS[2].sha256
        assert theory.required_fragment_failures == 0
        assert theory.equation_tag_count == 36
        assert theory.retained_nonclaim_count == 21
        assert not theory.global_theory_complete_claimed
        assert theory.next_campaign_named
        assert (report.primary_positive_sector_count, report.route_dimension_bound) \
            == (2, 4)
        assert report.route_counts == (1, 1, 2, 6, 24)
        assert report.corner_counts == (1, 2, 4, 8, 16)
        assert report.dual_edge_counts == (0, 0, 1, 6, 36)
        assert (report.factor_face_chain_count,
                report.occurrence_face_chain_count,
                report.p4_torsion_order) == (81, 113, 2)
        assert (report.dependency_poset_count, report.dependency_ideal_count,
                report.dependency_linear_extension_count,
                report.dependency_swap_edge_count) == (51, 407, 285, 299)
        assert (report.cross_lineage_fixture_count,
                report.geometric_isomorphism_count,
                report.semantic_geometric_isomorphism_count) == (5, 3, 1)
        assert (report.promoted_theorem_count,
                report.promoted_negative_boundary_count,
                report.promotion_evidence_instance_count,
                report.promotion_sector_count,
                report.fresh_promotion_check_count,
                report.adversarial_collapse_count) == (8, 2, 27, 14, 2387, 9)
        assert report.prospective_global_record_defined
        assert not report.global_ontology_claimed
        assert report.final_clean_worktree_required
        assert report.next_campaign \
            == "semantic-state-functor with one non-Boolean extension"
        assert len(report.promoted_claims) == 12
        assert len(report.retained_nonclaims) == 12
        return True
    return _fails_closed(check)


def build_work180_witnessed_route_synthesis_report(
        ) -> Work180WitnessedRouteSynthesisReport:
    report = _assemble()
    if not verify_work180_witnessed_route_synthesis_report(report):
        raise AssertionError("invalid Work-180 witnessed-route synthesis report")
    return report


def focused_attacks(report: Work180WitnessedRouteSynthesisReport
                    ) -> tuple[bool, ...]:
    mutations = (
        replace(report, work_pins=report.work_pins[:-1]),
        replace(report, completed_through_commit=report.work_pins[-2].commit),
        replace(report, predecessor_experiment_replay_count=1),
        replace(report, independent_review_count=10),
        replace(report, linear_commit_lineage=False),
        replace(report, predecessor_surfaces_immutable=False),
        replace(report, additive_integration_verified=False),
        replace(report, ledger_summary=replace(
            report.ledger_summary, record_count=14)),
        replace(report, theory_summary=replace(
            report.theory_summary, retained_nonclaim_count=0)),
        replace(report, p4_torsion_order=0),
        replace(report, dependency_swap_edge_count=0),
        replace(report, promoted_theorem_count=9),
        replace(report, adversarial_collapse_count=0),
        replace(report, global_ontology_claimed=True),
        replace(report, retained_nonclaims=report.retained_nonclaims[:-1]),
    )
    return tuple(not verify_work180_witnessed_route_synthesis_report(
        _seal(row)) for row in mutations)


def self_check() -> Work180WitnessedRouteSynthesisReport:
    report = build_work180_witnessed_route_synthesis_report()
    if not all(focused_attacks(report)):
        raise AssertionError("Work-180 focused attack survived")
    return report


if __name__ == "__main__":
    frozen = self_check()
    print(frozen.identifier)
    print(frozen.digest)
    print("focused-attacks", len(focused_attacks(frozen)))
