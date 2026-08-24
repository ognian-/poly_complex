"""Audit-6 global-completion campaign contract.

The completed Audit-5 surface is an immutable predecessor.  This module opens
the versioned collared branch and freezes the Work-109--116 responsibilities;
it proves no geometric move by itself.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path


__all__ = [
    "PREDECESSOR_COMMIT",
    "PREDECESSOR_PRESENTATION",
    "PREDECESSOR_PRESENTATION_DIGEST",
    "COLLARED_PRESENTATION_FAMILY",
    "FreezeMode",
    "FrozenArtifact",
    "FrozenWork108Frontier",
    "CampaignBranch",
    "CampaignStage",
    "GlobalCompletionContract",
    "build_frozen_work108_frontier",
    "build_global_completion_contract",
]


PREDECESSOR_COMMIT = "ec17ef5"
PREDECESSOR_PRESENTATION = (
    "M_total/post-audit4/tetra-zero/v2/candidate-0011"
)
PREDECESSOR_PRESENTATION_DIGEST = (
    "08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1"
)
COLLARED_PRESENTATION_FAMILY = (
    "M_total/post-audit5/collared-zero-pachner/v3"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _valid_digest(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


class FreezeMode(str, Enum):
    EXACT = "exact"


@dataclass(frozen=True, order=True)
class FrozenArtifact:
    path: str
    byte_count: int
    sha256: str
    mode: FreezeMode = FreezeMode.EXACT

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return self.path, self.byte_count, self.sha256, self.mode.value

    def verifies(self, repository: Path) -> bool:
        if (
            type(self.path) is not str
            or not self.path
            or self.path.startswith("/")
            or type(self.byte_count) is not int
            or self.byte_count <= 0
            or not _valid_digest(self.sha256)
            or self.mode is not FreezeMode.EXACT
        ):
            return False
        path = repository / self.path
        return (
            path.is_file()
            and path.stat().st_size == self.byte_count
            and _file_sha256(path) == self.sha256
        )


_FROZEN_WORK108_ROWS = (
    ("audit-5.md", 8371,
     "0fb56e2e4acfa589ab51a2b1bf2034c4dca72bf7a054d103e10407b2249008c0"),
    ("audit-5-coverage.md", 13297,
     "4b6bd874899c919877649bc2e97bb44c19d260c096433135f46d58c6738afee9"),
    ("theory-2.md", 14724,
     "afcfdcb6eef1c508b46120490207d91dace2897de29486b71065170abf292588"),
    ("theorem-ledger-2.json", 11203,
     "31f30b7debfc7aca147acb71108984c0da5af7526043d16cbea6c07c6d891ee2"),
    ("audit-5-reviews.json", 8861,
     "058de8a5187aeebf62973148b5deba90be4edf81197a0e21659d69176294facf"),
    ("work-108.md", 7034,
     "31f5876ea5312c7d2035fc141a09f267fcac1883591804c4cd07345d23c2aac2"),
    ("apoly/post_audit4_capstone.py", 44016,
     "6cd848d8fe968ed2903e7bfa6aa53a077fbb1f660032cb6bbffa239a5894cbd1"),
    ("experiments/exp123_post_audit4_capstone.py", 11945,
     "24305d0a8249c75b042032fda2e7724269e43ece8b41e309f60275288679db36"),
)


@dataclass(frozen=True)
class FrozenWork108Frontier:
    commit: str
    presentation_identifier: str
    presentation_digest: str
    artifacts: tuple[FrozenArtifact, ...]
    frontier_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.commit,
            self.presentation_identifier,
            self.presentation_digest,
            tuple(row.canonical_payload for row in self.artifacts),
        )

    def verifies(self) -> bool:
        repository = Path(__file__).resolve().parents[1]
        return (
            self.commit == PREDECESSOR_COMMIT
            and self.presentation_identifier == PREDECESSOR_PRESENTATION
            and self.presentation_digest == PREDECESSOR_PRESENTATION_DIGEST
            and self.artifacts
            == tuple(FrozenArtifact(*row) for row in _FROZEN_WORK108_ROWS)
            and len({row.path for row in self.artifacts}) == len(self.artifacts)
            and all(row.verifies(repository) for row in self.artifacts)
            and self.frontier_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_frozen_work108_frontier() -> FrozenWork108Frontier:
    artifacts = tuple(FrozenArtifact(*row) for row in _FROZEN_WORK108_ROWS)
    provisional = FrozenWork108Frontier(
        PREDECESSOR_COMMIT,
        PREDECESSOR_PRESENTATION,
        PREDECESSOR_PRESENTATION_DIGEST,
        artifacts,
        "",
    )
    result = FrozenWork108Frontier(
        provisional.commit,
        provisional.presentation_identifier,
        provisional.presentation_digest,
        provisional.artifacts,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the frozen Work-108 frontier failed replay")
    return result


class CampaignBranch(str, Enum):
    SHARED = "shared"
    LITERAL_GEOMETRIC = "literal-geometric"
    MORSE_LOCALIZED = "morse-localized"
    INTEGRATION = "integration"


@dataclass(frozen=True, order=True)
class CampaignStage:
    work: int
    experiment: int
    branch: CampaignBranch
    slug: str
    responsibility: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.work,
            self.experiment,
            self.branch.value,
            self.slug,
            self.responsibility,
        )

    def verifies(self) -> bool:
        return (
            type(self.work) is int
            and 109 <= self.work <= 116
            and self.experiment == self.work + 15
            and type(self.branch) is CampaignBranch
            and type(self.slug) is str
            and bool(self.slug)
            and type(self.responsibility) is str
            and bool(self.responsibility)
        )


_STAGE_ROWS = (
    (109, CampaignBranch.SHARED, "collared-zero-pachner",
     "full-edge-interface Z22 and Z13/Z31 schemas, exact cone-sector lifts, and all-n bipyramid paths"),
    (110, CampaignBranch.LITERAL_GEOMETRIC, "defect-wallet-pilot",
     "defect-graded category, local correction wallets, and the Work-54 empty-wallet pilot"),
    (111, CampaignBranch.LITERAL_GEOMETRIC, "wallet-occurrence-lifts",
     "geometric lifts of all four Work-86 occurrence rules and terminal wallet discharge"),
    (112, CampaignBranch.LITERAL_GEOMETRIC, "fibred-global-reduction",
     "literal carrier/semantic/occurrence reduction and geometric-kernel disposition"),
    (113, CampaignBranch.MORSE_LOCALIZED, "morse-global-classification",
     "primal/dual-tree Morse transfer and global localized classification"),
    (114, CampaignBranch.SHARED, "component-moduli-classification",
     "component-map injectivity or an exact arithmetic-moduli fibre classification"),
    (115, CampaignBranch.INTEGRATION, "contextual-coherence",
     "coherence consequences of the contextual presentation and explicit residual debts"),
    (116, CampaignBranch.INTEGRATION, "global-capstone",
     "theory, ledger, coverage, review, adversarial, and clean-cache campaign synthesis"),
)


def _campaign_stages() -> tuple[CampaignStage, ...]:
    return tuple(
        CampaignStage(work, work + 15, branch, slug, responsibility)
        for work, branch, slug, responsibility in _STAGE_ROWS
    )


@dataclass(frozen=True)
class GlobalCompletionContract:
    identifier: str
    predecessor: FrozenWork108Frontier
    presentation_family: str
    stages: tuple[CampaignStage, ...]
    completion_alternatives: tuple[str, ...]
    forbidden_shortcuts: tuple[str, ...]
    contract_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.identifier,
            self.predecessor.frontier_digest,
            self.presentation_family,
            tuple(row.canonical_payload for row in self.stages),
            self.completion_alternatives,
            self.forbidden_shortcuts,
        )

    def verifies(self) -> bool:
        expected_stages = _campaign_stages()
        return (
            self.identifier == "audit6/global-completion/v1"
            and self.predecessor == build_frozen_work108_frontier()
            and self.predecessor.verifies()
            and self.presentation_family == COLLARED_PRESENTATION_FAMILY
            and self.stages == expected_stages
            and all(row.verifies() for row in self.stages)
            and tuple(row.work for row in self.stages) == tuple(range(109, 117))
            and tuple(row.experiment for row in self.stages)
            == tuple(range(124, 132))
            and self.completion_alternatives == (
                "literal component classification by Phi for the declared original geometric category",
                "a global Morse-localized classification plus an exact original-category no-go or residual-moduli theorem",
            )
            and self.forbidden_shortcuts == (
                "bounded examples do not prove a global theorem",
                "formal wallet arithmetic does not supply a geometric wallet port",
                "a Morse-localized path is not a literal vertex-product geometric path",
                "a common scalar evaluator does not manufacture cross-fibre arrows",
                "pi0 completeness does not imply coherence or finite derivation type",
            )
            and self.contract_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_global_completion_contract() -> GlobalCompletionContract:
    provisional = GlobalCompletionContract(
        "audit6/global-completion/v1",
        build_frozen_work108_frontier(),
        COLLARED_PRESENTATION_FAMILY,
        _campaign_stages(),
        (
            "literal component classification by Phi for the declared original geometric category",
            "a global Morse-localized classification plus an exact original-category no-go or residual-moduli theorem",
        ),
        (
            "bounded examples do not prove a global theorem",
            "formal wallet arithmetic does not supply a geometric wallet port",
            "a Morse-localized path is not a literal vertex-product geometric path",
            "a common scalar evaluator does not manufacture cross-fibre arrows",
            "pi0 completeness does not imply coherence or finite derivation type",
        ),
        "",
    )
    result = GlobalCompletionContract(
        provisional.identifier,
        provisional.predecessor,
        provisional.presentation_family,
        provisional.stages,
        provisional.completion_alternatives,
        provisional.forbidden_shortcuts,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Audit-6 global-completion contract failed replay")
    return result
