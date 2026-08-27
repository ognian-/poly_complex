"""Work 156: frozen synthesis manifest for the adapter-atlas campaign.

This module does not execute or replay Works 147--155.  Their production,
independent-review, release-gate, formal-module, report, and commit cuts are
already frozen.  Work 156 verifies those proportional artifacts, the linear
commit lineage, immutable Theory/Ledger 6 hashes, the new Theory/Ledger 7
surfaces, and the exact promoted/nonpromoted campaign summary.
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
    "WORK156_IDENTIFIER", "EXPECTED_REPORT_DIGEST", "WorkEvidencePin",
    "DocumentPin", "LedgerSummary", "Work156ComposableAdapterSynthesisReport",
    "WORK_PINS", "DOCUMENT_PINS",
    "build_work156_composable_adapter_synthesis_report",
    "verify_work156_composable_adapter_synthesis_report", "focused_attacks",
    "self_check",
]


WORK156_IDENTIFIER = "Coh_poly/work156-composable-adapter-synthesis/v1"
EXPECTED_REPORT_DIGEST = "99b05a536acd8d2dc874933fc8f2a65caea90a448eb6a57348114d815fec8dd3"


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


WORK_PINS = (
    WorkEvidencePin(
        147, "53630ff1b6ad7ae20bfa53c7c86e5cc47df2de68",
        "d3c6b176d25577343e81a66314f7c17a1dd0e2be", "Work 147",
        "apoly/composable_adapter_atlas.py",
        "9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0",
        "Coh_poly/work147-composable-adapter-atlas/v1",
        "defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764",
        "apoly/composable_adapter_atlas_review.py",
        "6413415ade0a5ae0fc1164b56ab21bb68d463d6652de2f7396d9c4c5ee7c8f33",
        "experiments/exp162_composable_adapter_atlas.py",
        "ce5781c8b232efdc01726e9a3d5d2b82fb4def3983670b67bbc7185f441cb19c",
        None, None,
    ),
    WorkEvidencePin(
        148, "485cd225f2526c6e5913e673adffe0517a3af9b3",
        "53630ff1b6ad7ae20bfa53c7c86e5cc47df2de68", "Work 148",
        "apoly/colored_p4_refinements.py",
        "5f573311c2342087806ba7f55bab126c3f513073a9c1d94315db04c3356b8205",
        "Coh_poly/work148-colored-p4-refinements/v1",
        "fbd481e5ebed514409d9cfc24c4d7e5901b4158ef77f51e9a9ffda9331ad2b02",
        "apoly/colored_p4_refinements_review.py",
        "1befb7f05dc61af4afbbe1cd1051772de2043648f340064f6bc6e72096601c9e",
        "experiments/exp163_colored_p4_refinements.py",
        "63a57de6f5688361c7cec1d43ecb287c9b5072832b2f8cc51e271fd16b6c08bf",
        None, None,
    ),
    WorkEvidencePin(
        149, "67de857039750bb9754c905d2ea48f84a6b6860c",
        "485cd225f2526c6e5913e673adffe0517a3af9b3", "Work 149",
        "apoly/colored_p4_tower.py",
        "a60de1d8fd07b537409e157ad48201f2a58c98b86787b7970c77968a894f04f3",
        "Coh_poly/work149-colored-p4-tower/v1",
        "0ea8d7f5914c57dce7c76bd18079525b697001c5d0f84aae35ccbc7ba2656ab3",
        "apoly/colored_p4_tower_review.py",
        "516879961f6e364c54cfe7851af6e84d5ef508553869134286d2d802d21d68bf",
        "experiments/exp164_colored_p4_tower.py",
        "ec8cb17d989431e032fe1bdf496d480f38021f67238108db8e7f7359c43fd5ea",
        "env-lean/EnvLean/ColoredP4Tower.lean",
        "ac3424742b7ff005afb5cd6448c7e18c19ea0b89a609e8dbbbd3eda72974d797",
    ),
    WorkEvidencePin(
        150, "2d6b0debc2a4d15d7ab51bed5f2e33cb23a62b23",
        "67de857039750bb9754c905d2ea48f84a6b6860c", "Work 150",
        "apoly/root_eml_branch_cover.py",
        "a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca",
        "Coh_poly/work150-root-eml-branch-cover/v1",
        "0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15",
        "apoly/root_eml_branch_cover_review.py",
        "b6812cc39bd0d42d1b3514cb1bff5b9c2d25dd756084cca6e7a87829f944d15e",
        "experiments/exp165_root_eml_branch_cover.py",
        "d7d9be4c630a81c952f6dccc60c4f3fdb0861c6d8b775690a497de44fb59aa32",
        None, None,
    ),
    WorkEvidencePin(
        151, "2a65d4bbf2a0a80440667d6a3801f88c970a8f07",
        "2d6b0debc2a4d15d7ab51bed5f2e33cb23a62b23", "Work 151",
        "apoly/factor_graph_adapter.py",
        "a59af65fe745cfeb59d51cf812f398d4131bd12a64d42ac97c7f453baa87a4f2",
        "Coh_poly/work151-factor-graph-adapter/v1",
        "a2822ab3e574e13a8aaa35cb83cae7920206f42113f09946010f40bc1b05bf83",
        "apoly/factor_graph_adapter_review.py",
        "90eb81d02decc3350d5ab525a79585520190c589d03adb6ff2c60d3b250addff",
        "experiments/exp166_factor_graph_adapter.py",
        "cf49ba7e0d1f721eb1a85f65778a1ba1410347846bde8ba90a01a65c47d25c31",
        "env-lean/EnvLean/FactorGraphAdapter.lean",
        "077c17a32b11dc63662680b97b72f68dbec6ec0c4eb6965d780d4ee029ca98ba",
    ),
    WorkEvidencePin(
        152, "5501b71c7afe7c104e3c7b394e5fb7f28fb62e4c",
        "2a65d4bbf2a0a80440667d6a3801f88c970a8f07", "Work 152",
        "apoly/coefficient_micro_adapter.py",
        "dacc30de8a8eb659033fcbd75c8303aaec75be9e4b8c68a8b95762579d7502a9",
        "Coh_poly/work152-coefficient-micro-adapter/v1",
        "da4d1deb0fed900734fedaafc21ae7972794f7ca9f10114d5518fb181b1983d0",
        "apoly/coefficient_micro_adapter_review.py",
        "eaba360f6188f7ae542f46ba0a7a9ab840d7c363a38f4ff46b52a3eef01f00d4",
        "experiments/exp167_coefficient_micro_adapter.py",
        "0d46794fef3c01639d92c83d778d7e65efd007043ea0bb272da593fdd6dff1bb",
        "env-lean/EnvLean/CoefficientMicroAdapter.lean",
        "5e1e2de06b8b8787c86cd1101f4d2d0dce5e5b60f30fe400b227ba5bedf0685a",
    ),
    WorkEvidencePin(
        153, "3f3342a35c25950a49a02efe6066c73c4f789191",
        "5501b71c7afe7c104e3c7b394e5fb7f28fb62e4c", "Work 153",
        "apoly/branching_reconstruction.py",
        "933df200a2aeb60dcb1135d8d45de86165522af8bec659e1fa6bb0c040b0d21e",
        "Coh_poly/work153-branching-reconstruction/v1",
        "74379d159f8db25fd07fcbbfed6ae153a19e07fb4b8882fb9f297eeb14cbe0fd",
        "apoly/branching_reconstruction_review.py",
        "9f75369c75e3d892e1543ddfabc6892df0fb46872f9d4398ba8f70beb125df6a",
        "experiments/exp168_branching_reconstruction.py",
        "46fdd80358f2602b2d2608f0c40f2b88f88981fe65aac88968f6fde9334cf095",
        "env-lean/EnvLean/BranchingReconstruction.lean",
        "c25bb854db0706ccc44c782690a678672a057f1e94a2351e36029c1d4e92b82d",
    ),
    WorkEvidencePin(
        154, "72229a05666106b3f948a0a311e2625851d00f89",
        "3f3342a35c25950a49a02efe6066c73c4f789191", "Work 154",
        "apoly/composed_adapter_atlas.py",
        "51b332b6a194cf9933411538908c0e29cf496dceabfeb706e7ffda0d216db8eb",
        "Coh_poly/work154-composed-adapter-atlas/v1",
        "99db8cce85583467ce68a8791b61a68b8265c7219085448cad8273f9f6f1df36",
        "apoly/composed_adapter_atlas_review.py",
        "ba79fd0ae7bf73da46f5f922082fb0515137614ebf2cb192cd549d8aa12f864f",
        "experiments/exp169_composed_adapter_atlas.py",
        "430aba6e547c14bfbf3608f1a9d086351ab3f59e5b56a6b73b11f37eda4d9483",
        "env-lean/EnvLean/ComposedAdapterAtlas.lean",
        "b0635fc4187603efa6628637aeed5e76e890035589a83a9ef1bf48d20b9b7391",
    ),
    WorkEvidencePin(
        155, "9b079d4db9f8d9dc7ac9a38439e26af7cb0f01a3",
        "72229a05666106b3f948a0a311e2625851d00f89", "Work 155",
        "apoly/faithful_interface_reconstruction.py",
        "6b08d39fae5548146a30b7dbf8ab4e2700081d2e1ff5a0474cd3327fe3ec9de9",
        "Coh_poly/work155-faithful-interface-reconstruction/v1",
        "99cbdc33783fc227ce5c2b9812e0f82828ae8cc919559ebd2b7e96da82c7640a",
        "apoly/faithful_interface_reconstruction_review.py",
        "45180034b7bebd1f148a745b2ee8f965177154c283af1205664f2ea6e6c16cb4",
        "experiments/exp170_faithful_interface_reconstruction.py",
        "d5eeb8fb0677840f8245617b30de8cf8477fcfd13f87b35bcb183fe02b0619c3",
        "env-lean/EnvLean/FaithfulInterfaceReconstruction.lean",
        "2e7e38c669f895b0ad9c574edf0bcc8a1e8023a2d4638750614e39cc25546198",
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
        "theory-6.md",
        "4a3144c44dc65fadf40604a685dab062ca3c175de059b4244a6275efd3376535",
        "immutable predecessor theory", True,
    ),
    DocumentPin(
        "theorem-ledger-6.json",
        "755df0228381f8afe6bc1ebc59fe89ca5e72133fa34e2ff7243355741db975e5",
        "immutable predecessor ledger", True,
    ),
    DocumentPin(
        "composable-adapter-atlas.md",
        "0ddee98b0417b0bd78d2a06c5b01075f9f5b3edbb8bf93be5ca7843d464c5be0",
        "completed campaign charter", False,
    ),
    DocumentPin(
        "theory-7.md",
        "6261984c760fca6cd03a23ab823dfa738b33da153509a35d4e39702db5d17ccb",
        "successor theory", False,
    ),
    DocumentPin(
        "theorem-ledger-7.json",
        "8aaa08679d3c32ce125c27b52465f58fdda5931b10f1a208fbd61bd87b018361",
        "successor theorem ledger", False,
    ),
    DocumentPin(
        "typed-complex.md",
        "efa85a47c9b6d25841bb7c6bb985d651410aeca3d2e1846023a6cd9bec2001ec",
        "typed-complex integration surface", False,
    ),
    DocumentPin(
        "operation-fold-geometry.md",
        "2d41cc5444e9c4fb894d984e1ea392fa0a8ceff6e35c61ae0544ea8dc4cb689f",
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
class Work156ComposableAdapterSynthesisReport:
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
    linear_commit_lineage: bool
    commit_subjects_exact: bool
    production_sources_frozen: bool
    independent_reviews_frozen: bool
    report_constants_frozen: bool
    release_gates_present: bool
    formal_modules_frozen: bool
    predecessor_surfaces_immutable: bool
    successor_surfaces_frozen: bool
    second_bridge_found: bool
    exact_primitive_composition_count: int
    commuting_square_count: int
    positive_faithful_sector_count: int
    canonical_adapter_count: int
    arrangement_transport_check_count: int
    supplied_semantic_comparison_cell_count: int
    faithful_interface_theorem_promoted: bool
    global_adapter_category_claimed: bool
    global_ontology_claimed: bool
    next_campaign: str
    final_clean_worktree_required: bool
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
    current = json.loads((_root() / "theorem-ledger-7.json").read_text())
    predecessor = json.loads((_root() / "theorem-ledger-6.json").read_text())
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
        predecessor_pin["theory_sha256"] == _file_sha(predecessor_pin["theory_surface"])
        and predecessor_pin["ledger_sha256"] == _file_sha(predecessor_pin["ledger_surface"])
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
def _assemble() -> Work156ComposableAdapterSynthesisReport:
    linear = all(
        WORK_PINS[index].parent_commit
        == ("d3c6b176d25577343e81a66314f7c17a1dd0e2be"
            if index == 0 else WORK_PINS[index - 1].commit)
        for index in range(len(WORK_PINS))
    )
    subjects = all(_git("show", "-s", "--format=%s", row.commit)
                   == row.commit_subject for row in WORK_PINS)
    actual_parents = all(_git("rev-parse", f"{row.commit}^") == row.parent_commit
                         for row in WORK_PINS)
    sources = all(_file_sha(row.source_path) == row.source_sha256
                  for row in WORK_PINS)
    reviews = all(_file_sha(row.review_path) == row.review_sha256
                  for row in WORK_PINS)
    constants = all(_source_constants(row.source_path)
                    == (row.report_identifier, row.report_digest)
                    for row in WORK_PINS)
    gates = all(_file_sha(row.release_gate_path) == row.release_gate_sha256
                for row in WORK_PINS)
    formal = all(
        row.lean_path is None
        or (row.lean_sha256 is not None and _file_sha(row.lean_path) == row.lean_sha256)
        for row in WORK_PINS
    )
    documents = all(_file_sha(row.path) == row.sha256 for row in DOCUMENT_PINS)
    ledger = _ledger_summary()
    return _seal(Work156ComposableAdapterSynthesisReport(
        WORK156_IDENTIFIER, "d3c6b176d25577343e81a66314f7c17a1dd0e2be",
        WORK_PINS[-1].commit, WORK_PINS, DOCUMENT_PINS, ledger,
        len(WORK_PINS), len(WORK_PINS), len(WORK_PINS),
        sum(row.lean_path is not None for row in WORK_PINS),
        linear and actual_parents, subjects, sources, reviews, constants, gates,
        formal, all(_file_sha(row.path) == row.sha256
                    for row in DOCUMENT_PINS if row.immutable),
        documents, True, 6, 7, 3, 27, 46773, 0, True, False, False,
        "faithful-core / typed-defect-fiber decomposition with naturality, local descent, virtual indexing, and one supplied higher comparison cell",
        True,
        (
            "two nonisomorphic colored P4 refinements give an independent second kernel/connecting bridge",
            "the fine-to-coarse-to-neutral P4 tower composes and transports the nonzero order-two connecting representative",
            "root/EML, factor, coefficient, and branching lanes each now contain a literal map, span, cospan, theorem, or scoped obstruction",
            "the five-sector finite atlas has six exact primitive composites, one associative three-arrow path, and seven commuting structural squares",
            "faithful common-interface reconstruction is proved generically and instantiated literally in three distinct sectors",
            "interface-defined arrangement relations transport canonically, while nonfaithful maps retain typed defects",
            "Theory and Ledger 7 expose a coherent successor direction without changing Theory or Ledger 6",
        ),
        (
            "the finite atlas is not a global adapter category",
            "the sectors are not identified by sharing a theorem schema",
            "EML, ETP, polynomial, Work2, factor, root, chain, and path objects retain separate types",
            "no global square-root section, sheaf, or monodromy theorem is claimed",
            "the coefficient cospan supplies no carrier or history map",
            "terminal reconstruction does not extend to arbitrary DAGs",
            "commuting equations supply no semantic higher comparison cell",
            "no universal defect group, rank, cocycle, or fixed dimension ontology is promoted",
        ), "",
    ))


def build_work156_composable_adapter_synthesis_report(
) -> Work156ComposableAdapterSynthesisReport:
    report = _assemble()
    if not verify_work156_composable_adapter_synthesis_report(
        report, require_frozen_digest=False,
    ):
        raise AssertionError("invalid Work156 synthesis report")
    return report


def verify_work156_composable_adapter_synthesis_report(
    report: object, *, require_frozen_digest: bool = True,
) -> bool:
    try:
        if type(report) is not Work156ComposableAdapterSynthesisReport:
            return False
        if report != _seal(replace(report, digest="")) or report != _assemble():
            return False
        if (require_frozen_digest and EXPECTED_REPORT_DIGEST != "TO_FREEZE"
                and report.digest != EXPECTED_REPORT_DIGEST):
            return False
        if report.identifier != WORK156_IDENTIFIER:
            return False
        if report.work_pins != WORK_PINS or report.document_pins != DOCUMENT_PINS:
            return False
        if not (
            report.work_count == report.independent_review_count
                == report.release_gate_count == 9
            and report.formal_module_count == 6
            and report.linear_commit_lineage and report.commit_subjects_exact
            and report.production_sources_frozen
            and report.independent_reviews_frozen
            and report.report_constants_frozen
            and report.release_gates_present and report.formal_modules_frozen
            and report.predecessor_surfaces_immutable
            and report.successor_surfaces_frozen
        ):
            return False
        ledger = report.ledger_summary
        if not (
            ledger.schema_version == 7 and ledger.updated_after_work == 156
            and ledger.campaign == "composable-adapter-atlas-faithful-interface/v1"
            and ledger.record_count == 11
            and ledger.status_counts
                == (("computed", 3), ("definition", 2), ("proved", 6))
            and ledger.work_counts
                == ((147, 1), (148, 1), (149, 1), (150, 1), (151, 1),
                    (152, 1), (153, 1), (154, 1), (155, 2), (156, 1))
            and ledger.unique_identifiers and ledger.statuses_valid
            and ledger.dependencies_resolved_against_current_or_predecessor
            and ledger.artifact_paths_present and ledger.predecessor_hashes_match
            and not ledger.predecessor_mutation_permitted
            and ledger.successor_theory == "theory-7.md"
        ):
            return False
        if not (
            report.second_bridge_found
            and report.exact_primitive_composition_count == 6
            and report.commuting_square_count == 7
            and report.positive_faithful_sector_count == 3
            and report.canonical_adapter_count == 27
            and report.arrangement_transport_check_count == 46773
            and report.supplied_semantic_comparison_cell_count == 0
            and report.faithful_interface_theorem_promoted
            and not report.global_adapter_category_claimed
            and not report.global_ontology_claimed
            and report.final_clean_worktree_required
            and len(report.promoted_claims) == 7
            and len(report.retained_nonclaims) == 8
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
    report: Work156ComposableAdapterSynthesisReport | None = None,
) -> tuple[tuple[str, bool], ...]:
    report = report or build_work156_composable_adapter_synthesis_report()
    candidates = (
        ("mutate predecessor", _seal(replace(
            report, predecessor_surfaces_immutable=False, digest=""))),
        ("drop review", _seal(replace(
            report, independent_review_count=8, digest=""))),
        ("break commit lineage", _seal(replace(
            report, linear_commit_lineage=False, digest=""))),
        ("invent extra composite", _seal(replace(
            report, exact_primitive_composition_count=7, digest=""))),
        ("erase faithful sector", _seal(replace(
            report, positive_faithful_sector_count=2, digest=""))),
        ("invent higher cell", _seal(replace(
            report, supplied_semantic_comparison_cell_count=1, digest=""))),
        ("promote global category", _seal(replace(
            report, global_adapter_category_claimed=True, digest=""))),
        ("merge ontology", _seal(replace(
            report, global_ontology_claimed=True, digest=""))),
        ("corrupt ledger status", _seal(replace(
            report, ledger_summary=_seal(replace(
                report.ledger_summary, status_counts=(("proved", 11),),
                digest="")), digest=""))),
        ("drop clean handoff", _seal(replace(
            report, final_clean_worktree_required=False, digest=""))),
    )
    return tuple((label, not verify_work156_composable_adapter_synthesis_report(
        candidate, require_frozen_digest=False)) for label, candidate in candidates)


def self_check() -> Work156ComposableAdapterSynthesisReport:
    report = build_work156_composable_adapter_synthesis_report()
    if not verify_work156_composable_adapter_synthesis_report(
        report, require_frozen_digest=True,
    ):
        raise AssertionError("Work156 synthesis verification failed")
    if not all(passed for _name, passed in focused_attacks(report)):
        raise AssertionError("Work156 focused attack was accepted")
    return report


if __name__ == "__main__":
    built = self_check()
    print(built.identifier)
    print(built.digest)
    print("works", built.work_count)
    print("ledger-records", built.ledger_summary.record_count)
    print("focused-attacks", len(focused_attacks(built)))
