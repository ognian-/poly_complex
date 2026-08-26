"""Work 131: typed evidence import for the virtual-complex charter.

This module is an evidence registry, not a global category.  It imports
immutable summaries from the frozen Audit-4 carrier lineage, Works 124--130,
and the Work2-1--50 source snapshot on origin/main.  Every assertion keeps its
literal component, evidence scope, disposition, semantic mode, rank kind,
coefficient system, and missing obligations.

Positive arrows are admitted only inside an already certified comparison
component.  Cross-lineage records are obstructions or deliberate
incomparabilities.  No common vocabulary, matching rank, equal evaluator, or
shared endpoint manufactures an arrow.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import subprocess
from typing import Callable


__all__ = [
    "WORK131_IDENTIFIER",
    "WORK2_SOURCE_COMMIT",
    "FROZEN_LOCAL_SOURCES",
    "FROZEN_WORK2_SOURCES",
    "EXPECTED_CHILD_DIGESTS",
    "EXPECTED_REPORT_DIGEST",
    "Component",
    "SourceStorage",
    "EvidenceScope",
    "Disposition",
    "SemanticMode",
    "RankKind",
    "EqualityKind",
    "OperationRole",
    "ComparisonKind",
    "RankRef",
    "SourceRef",
    "EvidenceRecord",
    "ViewNode",
    "ComparisonRecord",
    "ScopeAudit",
    "TypedImportRegistry",
    "Work131TypedVirtualComplexReport",
    "build_source_refs",
    "build_evidence_records",
    "build_view_nodes",
    "build_comparison_records",
    "build_scope_audit",
    "build_typed_import_registry",
    "build_typed_virtual_complex_report",
    "verify_typed_virtual_complex_report",
    "self_check",
]


WORK131_IDENTIFIER = "Coh_poly/work131-typed-virtual-complex/v1"
WORK2_SOURCE_COMMIT = "a06cdf89ddd4526251a034eedc9ba3c3e2e5bf5e"

FROZEN_LOCAL_SOURCES: tuple[tuple[str, str], ...] = (
    ("typed-complex.md", "6a1c72671c1a2944b346172da1cfcbcf04b05aea5eaa6c43ae9570415e6568e4"),
    ("audit-4.md", "b851826b80380658d2fbffed14778ffc40223e4a802b5d644791c8a4bed5fbae"),
    ("work-79.md", "6f4a7c180cf1c114beec5562feb55ea617fc7ef6b05af64609dc0b825e617636"),
    ("work-85.md", "ce6f1bead733da35b82b9dae1cb1fd3f9eda5b9c7df04b3a002c58a8fb7c747d"),
    ("work-97.md", "e7d8898210bc428bd68bb3ba734f73137e62d4865bc27eb6ee44f92339dedfd8"),
    ("work-123.md", "f668327cdeb5e657dafafda0b61543462aa6552c1de365a68057fac5d4d5d4fb"),
    ("work-124.md", "1b162143e20632d93c5bb6656b0efc53cc71640d4a39e6e80d66483ec30b5821"),
    ("work-125.md", "c188ac5cae5798881d8128e419432be73147551ef3bc470011d2d8b8426387db"),
    ("work-126.md", "59b79c7c128cf4a2c52e9c2041454ec61373564fc94f1dae106bcf4008b7ecff"),
    ("work-127.md", "f0f92e56304130fb8ef53b326d2dd8d6fabae618b436b04aec18cfc2ee8b7576"),
    ("work-128.md", "36bb177b8398a68bb1e8acdd0712c0eff06e7ec0f33c49c8cc916155cc8ef577"),
    ("work-129.md", "06f531fb89e3871a19927d416535055b565d068721369db04e64e53a97653aa5"),
    ("work-130.md", "2ddbfe85833c196e675119e8752d1ffc60d2bd79ad0b8e2b35e4e562412322d8"),
)

FROZEN_WORK2_SOURCES: tuple[tuple[int, str], ...] = (
    (1, "4b24f118537b1f8ef7a0b574edb2bcbef75fc98fe0ea92ffddd5e8c4aac4031f"),
    (2, "936054685e2aa3b5d348f51c03c6613fcbdbc41c026bd280be2444b32ad98462"),
    (3, "ee2e14cb69ed35003021dd351f3e2149a58d28bb0de23e77e71459b16633381c"),
    (4, "a2a06e572c4b29123af6f62373431400bba374f83da1538551604932db4498e9"),
    (5, "fc3ed970bd693f999aea4ffb113125b94f74d548ca0077f3e11ef57e0bb13055"),
    (6, "72fe72ba4b881770ece2c42c0aba567adb12068c2ef4c315d31c089f667c2563"),
    (7, "b8cb6ecad2b0891bf21fb20d8a0cb3cc0dd13ac61a764be59dd6013bcd09531e"),
    (8, "75ad043548a019b88747df487c1d8a18035e4e616cbe3346550e9a32a49a166f"),
    (9, "21529b9122a54a378db24f3aefdb4b90ff46d570e3ee4a7e37795b14cdff09a2"),
    (10, "64caa5e0e9cd144f22d903177bf0bd0f12d6d837db50c887fc0f15d37881ded1"),
    (11, "5f606ac5605a1d11805e06a536e9afa3ec107de43108d11529320ffa2f20b165"),
    (12, "c9ac544809cd54d448096b25e2cc029db33b7891ffaf11badc7eeb3a69f56fa6"),
    (13, "4dcbfca61ca1623216a2405423d1196ecf3551812167839a4a35471aca3d9dee"),
    (14, "82d0fb50f51f3200fbb24d50306d268d021c85dffff0b068f878f2a661b8b97d"),
    (15, "c0069b801811fc000c93064b785f56eb789743a10897e8438b497fcde719acbc"),
    (16, "8bc8fb4196a123ed76c04edda48e96177ea44c24e8efb6d0925d9a361f9537dd"),
    (17, "a2658161a01b2ba5c13eae379def231abdb117dc77731a44427fa0c446d91285"),
    (18, "08b24a3d3529b3dc22e6778ef4f37e14cb2e147ce0391430c8e1e533570b4666"),
    (19, "7455b836cdae859012235916dd50d021bfede634631d81d52600139009f5016b"),
    (20, "ddbc4319d032d8dcaa36df661ed8b75f9688f992b62294a17fcb0b54fffcb5b4"),
    (21, "a8db81bf54d4e27d784650818780bfb3bf7029a71113d6af70a4ecfee2ac9bd5"),
    (22, "e3b324fe9df25b04c48d67a9662a629eb4d214268f41f958ad498bf0f2049d6e"),
    (23, "baeb742d4a62a7bb5a9b38a3a79c217c33f549a83633ce708ef721bdc6b2a6b5"),
    (24, "defcb64e103e7df6e4bae55d63481c0467f7c021703b764ceee470575e66c034"),
    (25, "a96d8fc23b60c563bc7c24c0f66817781bea5a1384b96e651d8decd0505645fc"),
    (26, "e1828c55ea8823613de5acb0b590c21942e1ef300ca711b9ed063299d3b814a5"),
    (27, "a2f51cc598765287fc7ff9f398b44bb41911221f3bd34c590430366656af7583"),
    (28, "e0b9c80dfe31115639fd11d8f66d521cf54ef8d3f47b0016ee3140e8afb6fb8b"),
    (29, "774aa3248f47ef44ba834be22ef26030f43375aa0db6a39555fda69ee79527ca"),
    (30, "042b401b17ed58c211cdbef9ea65f22ced5692308495db986930562390cde723"),
    (31, "2b427b0088d218b7e20c28c91ad89e6288b68723b0c293e5cf30a21645ca9cb3"),
    (32, "7edfc8d013d05091694275fcb7d4031314c3619d6994852bcc493b06c8fc77af"),
    (33, "c0a450e10228d100a3fb480b63a4822b02e7776636109b60edf129e10059dc49"),
    (34, "357d7e61aa2cc99db85ef40482def39716b1af245f7cd03f6cd31e6857ebdbe2"),
    (35, "970d4492e2faf52adc1b4976f297d0918ccbf94aab1d40664dbca19e104f77bd"),
    (36, "199de8eee6b237ce0560dfab51d364d5cead84d24ce28585ad469aba980cf24f"),
    (37, "f8d4d0cc70455fa3e649bcf9df3371a4c5a4c1cbe4900023a175abede3ae99ee"),
    (38, "3cf8357a704ce88a41583f436225749f96a9349ad7af3b613cc828534fe52fad"),
    (39, "d526b5f5a82f125a403b41f01d0ca24bc41ad0774e25c23fc3c374d034a66020"),
    (40, "7a2d903b7d1e2cf33d59fa94c9cac540a839bf3511f23b462996bcd4d00c4e5b"),
    (41, "408e16e4a1233ae6ee080fb2a0a8150f3939d4a46d96b0bbc73458881f8b2cda"),
    (42, "2cc9acf0f0a7c5d3e042fa00186d592c8698356b6ca6e0003ac1efc28a5b8365"),
    (43, "c18aee4b812d30efafa24ca957d50de47fe4a73adda44a6f6d39b7e2e0b6b9c8"),
    (44, "f5752bf2899e9e4b0547ba68585268555909c1004568c3b6c48e7c911860d211"),
    (45, "76eafcd76db760e66dfd1c069aeaad9786c2519b1abe5d558f00b4b95ddf51bd"),
    (46, "5e470d9e0b9bb646aff971ad7fb57d3211e3f9da9cdd3a13a74e5bf9a1e558cf"),
    (47, "aa1ed27b62752b1c849bda5e76d59a02ec725626d2fd21ae25989b1ac404d7c6"),
    (48, "25ede12385d5fc4fcc12964742be14cac1f40004b4da1dd116385abfe3e12085"),
    (49, "05daa32a2278574213e4d68da5bb5453660c2a5a0201469cf23bd4e159224033"),
    (50, "a60415bc2a6cb4e6fa2076b8fba150bab4af8de4a66a8b2a33e29bf4fd5cbbc5"),
)

# Frozen only after replaying all 63 source objects and every child seal.
EXPECTED_CHILD_DIGESTS: tuple[str, ...] = (
    "c022f8ccbbbf4439235836d2078fedf33edec83622a5346c605c0dcf8b1d4a4f",
    "bd71aa9e70fa6d3a385518a42bbda07155d3a451f6b1026e0f7efee3cadc6cfb",
    "c1e1dd5fb8ad400ae4a6dc9f61e098882d4d2d6a7d4e41a455ce4acf5fbc4b7d",
    "851a27dcb1ddfd2591d3245409ca4e3eeacec49d9f355fa088f02f2ebc1d6761",
    "e16ea7d7a08660503b16fd38a1aac33bdcf957417a68a6eadb8fa8c3d545ed25",
    "708121108dd383e980b440e70bdf30058001e898bf7d7ccdf2795c16520d281a",
    "b0c644c4993e0d7acac2aea1aa4d3c8bbb3f72f6aa8f2b4f5d631c63a4effa20",
    "42b5bd9397858f2ef036a9dcb975fecdf1b1318c7f269b460bd5f45414a04d53",
    "7983e8eba63182ccca7f53985357d6c3d263b3df414c076dab0db7bbb998e4cd",
    "7914d85d76bdbc17f467572d8c34ac914b32c4420f3fb4814a7ed3691529bca1",
    "f3d6cd38fc5e303aa82f8a2c3f4c0f91fc2db6741d08cae55fba6f8912fe69c6",
    "ceb4accb3b18a49cf359137ef9be590253469e3a23bec4684bea5b43f5f6338f",
    "c66b1ac558ac09297d1dc54ede875f8e3ec1491e83a7b07f582b69f43a56e501",
    "bd25bfb5e8cb7d4f30d979db9b2b82882118e5d6497adadb2563a92251d953bf",
    "563c7254250063813e58596ae5e0a790d9f53e3f5a4f9c7a6e38cf15f6e13571",
    "4f3e7865a4d73047f8cf03e5970350ebef91daa91e321d018195f7ad3b383092",
    "be0ab3658d642ba6930a08787a7312458b6dcbf7dc8a842b5fd5f6baf3dc6427",
    "de53041c3463e67f48af5db862627e58d2f724932d239bf8729239db81615684",
    "9dbe34ace6c8acda96e82eca6b1928fda554e11f87090552ad2858d43eb296b6",
    "31785a6f7e8524932b605ef2b921fbdb3e813dc8f71ba661e3a31044ef4f0800",
    "09bfaed2aaa950ade794e79664effaf7e4457de3bbf7df3a8f2dbca3c05c498e",
    "bb57f9f0615f729ba45efd801e522eb74cc9a8685ae1c90a3f481fe061fd2308",
    "fee8c0cfdeff379d2d0b3346f16fe1ddfa49e91d9ac2c131eaf820e07263e868",
    "6690f6d206d3ddd854c4a8bade51bcaf5b9bf81d16ba2906d761355b8dd6b7ef",
    "e5c5fd1f43aeb6c696796cb64682b7cd60a6c4ec78d998e0b15b9e72717d0ef0",
    "0ff8bc46baf1bb3ca2d99a8ca0e3426d6901d66e369c294ec0c0d436769fb112",
    "771f2e7aeb0dc660696dcef0db7e0e0e95d6904410e78f754620b85cea4d7ad1",
    "a193f7b65fb184db7cc65c685c041a677499656c2a329cd5ec27220a9ab8ea0e",
    "5bd1c33695cb5c48ceb20ef38ba23f332e59fe1f667616e4f68a05cb2ea52f0d",
    "d3248409d6d0d212b49b05004041b79f3d53ba0f61525f9605e6e9af242ff176",
    "29421c26801624b59c96826e0244ffc9afc1d384509ff89f5150b2abb45b1320",
    "ccd512772597403bc36bfa4f88934499abacf8f10a04312a0ce243bffb224cfb",
    "b95992c1cf26e76af00d53014bf4e0ca023870881d2a10f2862da93e7231d300",
    "716f0c4a9476af0d189e44f7483f41d23db83b878c63336035c5c6ab708a66ba",
    "86654d8bee0feb4791980e74258bef216629067d2558ab60ec8c9329217685ee",
    "e1fd5a78052446f6cb544ef30152ca78cfd5420077745436182838a6884b98c1",
    "fcaa83dedc3659cefe1f935ae5e318b23456783c019e8e1fa27a420989d95943",
    "b2a0ecb3f9c3f1e8ec5341b152b9fb57ba1f4c80729bdd8f5da707d4c0644492",
    "31dd0109516e94f2ba031b676ead97816e9268567c3bc52a9a205f87f8ba967a",
    "84c4bf19492fe48ea995607cdb54a0c9be8138bb838f587738bc963fa878a56b",
    "0edb868bf5b4edcaf12e8040fe9bbbef371d2d50439efaf41ea5e3a4ac1791ee",
    "7ead3b2c8162f228c293723715dc00d91f3443a54f8964d387b0cd1bbde924ad",
)
EXPECTED_REPORT_DIGEST = "cfacc5c0e36655a3b902c883fb9164155de8786188146205df58517ed6cc4c1b"


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _typed(value: object) -> object:
    if value is None:
        return ["none"]
    if type(value) is bool:
        return ["bool", value]
    if type(value) is int:
        return ["int", str(value)]
    if type(value) is str:
        return ["str", value]
    if isinstance(value, Enum):
        return ["enum", f"{type(value).__module__}.{type(value).__qualname__}",
                _typed(value.value)]
    if is_dataclass(value):
        return [
            "dataclass",
            f"{type(value).__module__}.{type(value).__qualname__}",
            [[field.name, _typed(getattr(value, field.name))]
             for field in fields(value)],
        ]
    if type(value) in (tuple, list):
        return [type(value).__name__, [_typed(item) for item in value]]
    raise TypeError(f"unsupported canonical payload type: {type(value)!r}")


def _sha256(value: object) -> str:
    return hashlib.sha256(json.dumps(
        _typed(value), sort_keys=True, separators=(",", ":")
    ).encode("utf-8")).hexdigest()


def _is_sha256(value: object) -> bool:
    return (
        type(value) is str and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


def _exact(left: object, right: object) -> bool:
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact(getattr(left, field.name), getattr(right, field.name))
            for field in fields(left)
        )
    if isinstance(left, Enum):
        return left is right
    if type(left) in (tuple, list):
        return len(left) == len(right) and all(
            _exact(a, b) for a, b in zip(left, right, strict=True)
        )
    return bool(left == right)


def _seal(value: object) -> object:
    provisional = replace(value, digest="")
    return replace(provisional, digest=_sha256(provisional))


def _seal_valid(value: object, expected_type: type) -> bool:
    return (
        type(value) is expected_type and _is_sha256(value.digest)
        and value.digest == _sha256(replace(value, digest=""))
    )


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AssertionError, AttributeError, IndexError, KeyError,
        OSError, subprocess.SubprocessError, TypeError, ValueError,
    ):
        return False


class Component(str, Enum):
    CHARTER = "typed-charter"
    PRIMARY_CARRIER = "primary-carrier"
    POST123_ATLAS = "post123-typed-atlas"
    WORK2_TOPOLOGY = "work2-topology-1-22"
    WORK2_INTEGRAL = "work2-integral-coherence-23-30"
    WORK2_GRADED = "work2-graded-coherence-31-50"


class SourceStorage(str, Enum):
    LOCAL_FILE = "local-file"
    GIT_OBJECT = "git-object"


class EvidenceScope(str, Enum):
    UNRESTRICTED = "unrestricted"
    ALL_FINITE = "all-finite"
    BOUNDED_PANEL = "bounded-panel"
    TOWER_RELATIVE = "tower-relative"
    LOCAL_CHART = "local-chart"
    FIXED_FIXTURE = "fixed-fixture"
    FINITE_PRESENTATION = "finite-presentation"


class Disposition(str, Enum):
    PROVED = "proved"
    COMPUTED = "computed"
    FINITE_EVIDENCE = "finite-evidence"
    CONDITIONAL = "conditional"
    DEFINITION = "definition"
    PRESENTATION_ONLY = "presentation-only"
    SCREEN = "screen"
    RETRACTED = "retracted"
    OPEN = "open"
    REFUTED = "refuted"


class SemanticMode(str, Enum):
    EXACT_INTEGER = "exact-integer"
    F2 = "F2"
    INTEGRAL_CHAIN = "integral-chain"
    SAFE_REAL = "safe-real-partial"
    FORMAL_PRESENTATION = "formal-presentation"
    TOPOLOGICAL = "topological"


class RankKind(str, Enum):
    GEOMETRIC = "geometric"
    REWRITE = "rewrite"
    REPRESENTATION = "representation"
    CHAIN_LINEARIZATION = "chain-linearization"
    PLAIN_GRADING = "plain-grading"


class EqualityKind(str, Enum):
    SYNTACTIC = "syntactic"
    FORMAL_POLYNOMIAL = "formal-polynomial"
    SAME_PHI = "same-phi"
    SAME_KAPPA = "same-kappa"
    PARTIAL_EXTENSIONAL = "partial-extensional"
    SAME_HOMOLOGY = "same-homology"
    CHAIN_HOMOTOPY = "chain-homotopy"
    TIETZE_POLYGRAPHIC = "tietze-polygraphic"
    GEOMETRIC_EQUIVALENCE = "geometric-equivalence"
    MOVE_CONNECTIVITY = "move-connectivity"
    NOT_APPLICABLE = "not-applicable"


class OperationRole(str, Enum):
    SEMANTIC = "semantic-operation"
    BOUNDARY = "boundary-structure"
    CELL_COMPOSITION = "cell-composition"
    AGGREGATION = "carrier-aggregation"
    CHAIN_LINEARIZATION = "chain-linearization"
    RELATION_CONSTRAINT = "relation-constraint"
    STRUCTURAL_WIRING = "structural-wiring"
    INDEXED_BINDER = "indexed-binder"
    DIFFERENTIAL = "differential-operator"
    MACHINE = "machine-operation"


class ComparisonKind(str, Enum):
    PROVED_ROUTE_EQUALITY = "proved-route-equality"
    COMMON_SOURCE_AGREEMENT = "common-source-agreement"
    EXACT_OBSTRUCTION = "exact-obstruction"
    DELIBERATE_INCOMPARABILITY = "deliberate-incomparability"
    DIRECTIONAL_REFINEMENT = "directional-refinement"


@dataclass(frozen=True, slots=True)
class RankRef:
    kind: RankKind
    level: int

    def verifies(self) -> bool:
        return type(self.kind) is RankKind and type(self.level) is int and self.level >= 0


@dataclass(frozen=True, slots=True)
class SourceRef:
    identifier: str
    component: Component
    storage: SourceStorage
    path: str
    commit: str | None
    sha256: str

    def verifies(self, *, replay_bytes: bool = True) -> bool:
        if (
            type(self.identifier) is not str or not self.identifier
            or type(self.component) is not Component
            or type(self.storage) is not SourceStorage
            or type(self.path) is not str or not self.path
            or not _is_sha256(self.sha256)
        ):
            return False
        if self.storage is SourceStorage.LOCAL_FILE:
            if self.commit is not None:
                return False
            path = _root() / self.path
            return (
                not replay_bytes
                or path.is_file()
                and hashlib.sha256(path.read_bytes()).hexdigest() == self.sha256
            )
        if self.commit != WORK2_SOURCE_COMMIT:
            return False
        if not replay_bytes:
            return True
        payload = subprocess.run(
            ["git", "show", f"{self.commit}:{self.path}"],
            cwd=_root(), check=True, capture_output=True,
        ).stdout
        return hashlib.sha256(payload).hexdigest() == self.sha256


@dataclass(frozen=True, slots=True)
class EvidenceRecord:
    identifier: str
    component: Component
    source_ids: tuple[str, ...]
    disposition: Disposition
    scope: EvidenceScope
    model_class: str
    coefficient_system: str
    domain: str
    semantic_mode: SemanticMode
    rank: RankRef | None
    equality_kind: EqualityKind
    operation_role: OperationRole
    statement: str
    missing_obligations: tuple[str, ...]
    digest: str


@dataclass(frozen=True, slots=True)
class ViewNode:
    identifier: str
    component: Component
    anchor_identifier: str | None
    theory: str
    carrier: str
    semantic_mode: SemanticMode
    digest: str


@dataclass(frozen=True, slots=True)
class ComparisonRecord:
    identifier: str
    source_view: str
    target_view: str
    kind: ComparisonKind
    disposition: Disposition
    evidence_ids: tuple[str, ...]
    missing_obligations: tuple[str, ...]
    digest: str

    @property
    def is_positive_arrow(self) -> bool:
        return self.kind in (
            ComparisonKind.PROVED_ROUTE_EQUALITY,
            ComparisonKind.COMMON_SOURCE_AGREEMENT,
            ComparisonKind.DIRECTIONAL_REFINEMENT,
        ) and self.disposition is Disposition.PROVED


@dataclass(frozen=True, slots=True)
class ScopeAudit:
    local_source_count: int
    work2_source_count: int
    evidence_count: int
    view_count: int
    comparison_count: int
    positive_cross_component_arrows: int
    deliberate_incomparabilities: int
    work2_17_wording_anomaly_retained: bool
    integral_graded_merger_absent: bool
    primary_work2_realization_absent: bool
    digest: str


@dataclass(frozen=True, slots=True)
class TypedImportRegistry:
    identifier: str
    source_refs: tuple[SourceRef, ...]
    evidence: tuple[EvidenceRecord, ...]
    views: tuple[ViewNode, ...]
    comparisons: tuple[ComparisonRecord, ...]
    audit: ScopeAudit
    digest: str


@dataclass(frozen=True, slots=True)
class Work131TypedVirtualComplexReport:
    identifier: str
    registry: TypedImportRegistry
    promoted_mechanisms: tuple[str, ...]
    retained_absences: tuple[str, ...]
    next_lanes: tuple[str, ...]
    digest: str


def _component_for_work2(number: int) -> Component:
    if 1 <= number <= 22:
        return Component.WORK2_TOPOLOGY
    if 23 <= number <= 30:
        return Component.WORK2_INTEGRAL
    if 31 <= number <= 50:
        return Component.WORK2_GRADED
    raise ValueError("Work2 source number outside frozen 1--50 scope")


@lru_cache(maxsize=1)
def build_source_refs() -> tuple[SourceRef, ...]:
    local = tuple(
        SourceRef(f"local/{path}", (
            Component.CHARTER if path == "typed-complex.md"
            else Component.POST123_ATLAS if path.startswith("work-12") or path == "work-130.md"
            else Component.PRIMARY_CARRIER
        ), SourceStorage.LOCAL_FILE, path, None, digest)
        for path, digest in FROZEN_LOCAL_SOURCES
    )
    work2 = tuple(
        SourceRef(
            f"work2/{number}",
            _component_for_work2(number),
            SourceStorage.GIT_OBJECT,
            f"work2-{number}.md",
            WORK2_SOURCE_COMMIT,
            digest,
        )
        for number, digest in FROZEN_WORK2_SOURCES
    )
    result = local + work2
    if len(result) != 63 or len({row.identifier for row in result}) != 63:
        raise AssertionError("the frozen source registry is not one-to-one")
    return result


def _evidence(
    identifier: str,
    component: Component,
    source_ids: tuple[str, ...],
    disposition: Disposition,
    scope: EvidenceScope,
    model_class: str,
    coefficient: str,
    domain: str,
    mode: SemanticMode,
    rank: RankRef | None,
    equality: EqualityKind,
    role: OperationRole,
    statement: str,
    missing: tuple[str, ...] = (),
) -> EvidenceRecord:
    return _seal(EvidenceRecord(
        identifier, component, source_ids, disposition, scope, model_class,
        coefficient, domain, mode, rank, equality, role, statement, missing, "",
    ))


@lru_cache(maxsize=1)
def build_evidence_records() -> tuple[EvidenceRecord, ...]:
    p = Component.PRIMARY_CARRIER
    a = Component.POST123_ATLAS
    t = Component.WORK2_TOPOLOGY
    i = Component.WORK2_INTEGRAL
    g = Component.WORK2_GRADED
    rows = (
        _evidence(
            "primary/audit4-noninjective-frozen-cut", p,
            ("local/audit-4.md", "local/work-79.md", "local/work-85.md", "local/work-97.md"),
            Disposition.REFUTED, EvidenceScope.BOUNDED_PANEL,
            "Work-79 certified arithmetic macroballs", "Z[X]",
            "frozen Work-85 M_total=M_v presentation", SemanticMode.EXACT_INTEGER,
            RankRef(RankKind.GEOMETRIC, 1), EqualityKind.MOVE_CONNECTIVITY,
            OperationRole.CELL_COMPOSITION,
            "K0 and G(empty) have equal Phi but distinct frozen M_total components",
            ("every other finite-local presentation", "unrestricted evaluation connectivity"),
        ),
        _evidence(
            "primary/work123-bounded-three-cell", a, ("local/work-123.md",),
            Disposition.PROVED, EvidenceScope.BOUNDED_PANEL,
            "one primitive nine-face shell", "integral incidence chains",
            "declared bounded shell", SemanticMode.FORMAL_PRESENTATION,
            RankRef(RankKind.REWRITE, 3), EqualityKind.CHAIN_HOMOTOPY,
            OperationRole.CELL_COMPOSITION,
            "one independently attached bounded 3-cell fills the selected shell",
            ("global coherence", "arbitrary exterior context"),
        ),
        _evidence(
            "atlas/work124-typed-partial-kernel", a, ("local/work-124.md",),
            Disposition.PROVED, EvidenceScope.ALL_FINITE,
            "intrinsically sorted finite algebras", "typed finite carriers",
            "maximal strong domains", SemanticMode.FORMAL_PRESENTATION,
            RankRef(RankKind.REPRESENTATION, 0), EqualityKind.PARTIAL_EXTENSIONAL,
            OperationRole.SEMANTIC,
            "total and partial operations, law scopes, and literal rank kinds are separated",
        ),
        _evidence(
            "atlas/work125-etp-panel", a, ("local/work-125.md",),
            Disposition.FINITE_EVIDENCE, EvidenceScope.BOUNDED_PANEL,
            "declared finite ETP micro-atlas", "finite sorted algebras",
            "bounded declared panel", SemanticMode.FORMAL_PRESENTATION,
            RankRef(RankKind.REWRITE, 1), EqualityKind.NOT_APPLICABLE,
            OperationRole.RELATION_CONSTRAINT,
            "bounded ETP edges are retained as evidence rather than global laws",
            ("global implication graph",),
        ),
        _evidence(
            "atlas/work126-contextual-paths", a, ("local/work-126.md",),
            Disposition.PROVED, EvidenceScope.UNRESTRICTED,
            "typed contextual rewrite syntax", "formal terms",
            "composable contextual seams", SemanticMode.FORMAL_PRESENTATION,
            RankRef(RankKind.REWRITE, 1), EqualityKind.SYNTACTIC,
            OperationRole.CELL_COMPOSITION,
            "oriented contextual paths replay substitutions and occurrence addresses",
            ("automatic fillers from common endpoints",),
        ),
        _evidence(
            "atlas/work127-safe-real-eml", a, ("local/work-127.md",),
            Disposition.PROVED, EvidenceScope.LOCAL_CHART,
            "seven-operation real source panel", "R",
            "maximal strong real domains", SemanticMode.SAFE_REAL,
            RankRef(RankKind.REPRESENTATION, 1), EqualityKind.PARTIAL_EXTENSIONAL,
            OperationRole.SEMANTIC,
            "EML target compilation preserves source value and maximal domain",
            ("complex branches", "differentiation constructor", "carrier geometry"),
        ),
        _evidence(
            "atlas/work128-pareto-and-bridges", a, ("local/work-128.md",),
            Disposition.FINITE_EVIDENCE, EvidenceScope.BOUNDED_PANEL,
            "five declared binary bases", "mixed typed coefficients",
            "basis-specific domains", SemanticMode.FORMAL_PRESENTATION,
            RankRef(RankKind.REPRESENTATION, 1), EqualityKind.NOT_APPLICABLE,
            OperationRole.SEMANTIC,
            "a Pareto atlas and exact division/log-coordinate bridges are retained",
            ("one globally optimal basis", "carrier realization"),
        ),
        _evidence(
            "atlas/work129-rank-skip", a, ("local/work-129.md",),
            Disposition.PROVED, EvidenceScope.FIXED_FIXTURE,
            "selected chain and finite-group pilots", "F3 and generic groups",
            "literal selected examples", SemanticMode.FORMAL_PRESENTATION,
            RankRef(RankKind.CHAIN_LINEARIZATION, 2), EqualityKind.NOT_APPLICABLE,
            OperationRole.CHAIN_LINEARIZATION,
            "a nonzero skip is not two consecutive differentials; one F3 skip has a private readout repair",
            ("universal repair", "readout as a differential", "geometry"),
        ),
        _evidence(
            "atlas/work130-faceword-delta", a, ("local/work-130.md",),
            Disposition.PROVED, EvidenceScope.FIXED_FIXTURE,
            "Work-97 endpoint adapters", "free abelian face-word group",
            "K0 and G(empty)", SemanticMode.FORMAL_PRESENTATION,
            RankRef(RankKind.REPRESENTATION, 1), EqualityKind.SAME_PHI,
            OperationRole.AGGREGATION,
            "Delta is nonzero before collection and collect(Delta)=0",
            ("candidate d_kappa columns", "composable carrier path", "geometric inverse"),
        ),
        _evidence(
            "work2/homology-cover", t, ("work2/5",),
            Disposition.PROVED, EvidenceScope.FIXED_FIXTURE,
            "mod-two homology-cover fixture", "F2", "declared cover",
            SemanticMode.TOPOLOGICAL, RankRef(RankKind.PLAIN_GRADING, 1),
            EqualityKind.GEOMETRIC_EQUIVALENCE, OperationRole.BOUNDARY,
            "sheet labels, deck translation, and pulled-back exact potential are certified",
        ),
        _evidence(
            "work2/surface-algebra-characterization", t, ("work2/7",),
            Disposition.PROVED, EvidenceScope.UNRESTRICTED,
            "closed connected surfaces", "F2", "surface classification",
            SemanticMode.TOPOLOGICAL, None, EqualityKind.NOT_APPLICABLE,
            OperationRole.SEMANTIC,
            "group and cup algebras agree ungraded exactly on the torus",
        ),
        _evidence(
            "work2/dual-crossing-fixtures", t, ("work2/8", "work2/13"),
            Disposition.COMPUTED, EvidenceScope.BOUNDED_PANEL,
            "six dual-boundary and four closed-surface crossing fixtures", "F2",
            "declared fixtures", SemanticMode.TOPOLOGICAL,
            RankRef(RankKind.PLAIN_GRADING, 2), EqualityKind.GEOMETRIC_EQUIVALENCE,
            OperationRole.BOUNDARY,
            "dual boundary/coboundary and crossing/cup tables match on their exact fixture panels",
            ("natural equivalence for arbitrary surfaces", "Audit-4 carrier realization"),
        ),
        _evidence(
            "work2/strict-separation-witnesses", t, ("work2/11", "work2/12"),
            Disposition.FINITE_EVIDENCE, EvidenceScope.BOUNDED_PANEL,
            "declared topology fixtures", "mixed", "bounded witness panel",
            SemanticMode.TOPOLOGICAL, None, EqualityKind.NOT_APPLICABLE,
            OperationRole.SEMANTIC,
            "embedded, isomorphism, ring, homology, and Phi comparisons are strictly separated by witnesses",
            ("classification theorem",),
        ),
        _evidence(
            "work2/untwisted-state-sum-no-go", t, ("work2/17",),
            Disposition.REFUTED, EvidenceScope.BOUNDED_PANEL,
            "five F2 crossing algebras", "F2", "untwisted all-labelling sums",
            SemanticMode.F2, None, EqualityKind.NOT_APPLICABLE,
            OperationRole.AGGREGATION,
            "the declared untwisted sums vanish on all five tested algebras",
            ("topology separation without a new twist",),
        ),
        _evidence(
            "work2/integral-sign-recovery", t, ("work2/20", "work2/21", "work2/22"),
            Disposition.COMPUTED, EvidenceScope.BOUNDED_PANEL,
            "oriented surface fixtures", "Z", "ordered faces",
            SemanticMode.INTEGRAL_CHAIN, RankRef(RankKind.CHAIN_LINEARIZATION, 2),
            EqualityKind.NOT_APPLICABLE, OperationRole.CHAIN_LINEARIZATION,
            "integral coefficients recover ordered-face, Koszul, determinant, and even defect data",
            ("framing theory in the mod-two linking lane",),
        ),
        _evidence(
            "work2/equality-clique-no-go", i, ("work2/24",),
            Disposition.REFUTED, EvidenceScope.BOUNDED_PANEL,
            "canonical-equality buckets", "Z", "flag completion",
            SemanticMode.INTEGRAL_CHAIN, RankRef(RankKind.REWRITE, 2),
            EqualityKind.CHAIN_HOMOTOPY, OperationRole.CELL_COMPOSITION,
            "flag filling makes discrepancy tautologically exact and kills bucket H1",
            ("use as a nontrivial coherence detector",),
        ),
        _evidence(
            "work2/global-curvature-coboundary", i,
            ("work2/27", "work2/28", "work2/29", "work2/30"),
            Disposition.COMPUTED, EvidenceScope.BOUNDED_PANEL,
            "integral representative-groupoid and polygon complexes", "Z",
            "globally glued bounded complexes", SemanticMode.INTEGRAL_CHAIN,
            RankRef(RankKind.REWRITE, 2), EqualityKind.CHAIN_HOMOTOPY,
            OperationRole.CHAIN_LINEARIZATION,
            "locally stable curvatures become coboundaries after global completion",
            ("promotion from local curvature before global cohomology",),
        ),
        _evidence(
            "work2/graded-residual", g, ("work2/31", "work2/32"),
            Disposition.PROVED, EvidenceScope.FIXED_FIXTURE,
            "fixed 3x3 named torus and 315-move root star", "F2",
            "degree-correct declared moves", SemanticMode.F2,
            RankRef(RankKind.CHAIN_LINEARIZATION, 2), EqualityKind.SAME_HOMOLOGY,
            OperationRole.CHAIN_LINEARIZATION,
            "the combined arithmetic/homological residual is preserved",
            ("arithmetic/arithmetic coherence", "global transport"),
        ),
        _evidence(
            "work2/symbolic-local-nucleus", g, ("work2/40", "work2/41", "work2/45"),
            Disposition.PROVED, EvidenceScope.TOWER_RELATIVE,
            "declared arbitrary-generation local histories", "F2",
            "same-face, incident-face, and guarded inverse contexts",
            SemanticMode.F2, RankRef(RankKind.REWRITE, 2),
            EqualityKind.TIETZE_POLYGRAPHIC, OperationRole.CELL_COMPOSITION,
            "birth link, mixed pentagon, and guarded square/diamond factorization form the current local nucleus",
            ("exhaustive descendant taxonomy",),
        ),
        _evidence(
            "work2/finite-completion-topology", g, ("work2/43", "work2/44"),
            Disposition.PROVED, EvidenceScope.FINITE_PRESENTATION,
            "completed finite named-torus complex", "F2", "declared completion",
            SemanticMode.F2, RankRef(RankKind.REWRITE, 3),
            EqualityKind.TIETZE_POLYGRAPHIC, OperationRole.CELL_COMPOSITION,
            "H1=H2=H3=0 over F2 and pi1=1 for the finite completion",
            ("contractibility", "integral higher-homology acyclicity"),
        ),
        _evidence(
            "work2/inverse-registry-completion", g, ("work2/45", "work2/46"),
            Disposition.PROVED, EvidenceScope.FINITE_PRESENTATION,
            "finite named-torus inverse registry", "F2", "exact guarded replay",
            SemanticMode.F2, RankRef(RankKind.REWRITE, 2),
            EqualityKind.TIETZE_POLYGRAPHIC, OperationRole.CELL_COMPOSITION,
            "315 independent guarded inverse instances, and also the full 16956 registry, suffice for the finite presentation",
            ("generic use where guards do not replay",),
        ),
        _evidence(
            "work2/tested-section-naturality-failure", g, ("work2/47", "work2/48", "work2/49"),
            Disposition.REFUTED, EvidenceScope.TOWER_RELATIVE,
            "tested deterministic pair-resolution section", "F2",
            "generation-two selected frames", SemanticMode.F2,
            RankRef(RankKind.REWRITE, 2), EqualityKind.NOT_APPLICABLE,
            OperationRole.CELL_COMPOSITION,
            "the tested deterministic section is not strictly natural",
            ("impossibility of every deterministic natural section", "bounded nonjoinability"),
        ),
        _evidence(
            "work2/bounded-compatible-choices", g, ("work2/50",),
            Disposition.COMPUTED, EvidenceScope.BOUNDED_PANEL,
            "436 productive frames in the declared named-torus chain", "F2",
            "residual connector depth at most two", SemanticMode.F2,
            RankRef(RankKind.REWRITE, 2), EqualityKind.TIETZE_POLYGRAPHIC,
            OperationRole.CELL_COMPOSITION,
            "all productive frames have bounded compatible alternatives and common extensions",
            ("157 composite-tail laws", "attached 3-cell fillers", "global coherence"),
        ),
    )
    if len({row.identifier for row in rows}) != len(rows):
        raise AssertionError("evidence identifiers are not unique")
    return rows


def _view(
    identifier: str,
    component: Component,
    anchor: str | None,
    theory: str,
    carrier: str,
    mode: SemanticMode,
) -> ViewNode:
    return _seal(ViewNode(identifier, component, anchor, theory, carrier, mode, ""))


@lru_cache(maxsize=1)
def build_view_nodes() -> tuple[ViewNode, ...]:
    return (
        _view("view/primary-carrier", Component.PRIMARY_CARRIER, "Phi",
              "frozen Audit-4 move presentation", "certified arithmetic macroballs",
              SemanticMode.EXACT_INTEGER),
        _view("view/faceword-group", Component.POST123_ATLAS, "collect",
              "free abelian oriented face-word presentation", "formal group completion",
              SemanticMode.FORMAL_PRESENTATION),
        _view("view/safe-real-source", Component.POST123_ATLAS, "seven-op-source",
              "partial elementary source", "syntax", SemanticMode.SAFE_REAL),
        _view("view/eml-target", Component.POST123_ATLAS, "seven-op-source",
              "Exp-Minus-Log target", "syntax", SemanticMode.SAFE_REAL),
        _view("view/direct5-target", Component.POST123_ATLAS, "seven-op-source",
              "direct-five target", "syntax", SemanticMode.SAFE_REAL),
        _view("view/chain-coordinates", Component.POST123_ATLAS, "additive-group",
              "contractible additive chain", "algebraic coordinates",
              SemanticMode.FORMAL_PRESENTATION),
        _view("view/globular-coordinates", Component.POST123_ATLAS, "additive-group",
              "small globular presentation", "algebraic coordinates",
              SemanticMode.FORMAL_PRESENTATION),
        _view("view/work2-topology", Component.WORK2_TOPOLOGY, None,
              "homological and dual-cell semantics", "fixture atlas",
              SemanticMode.TOPOLOGICAL),
        _view("view/work2-integral", Component.WORK2_INTEGRAL, None,
              "integral discrepancy coherence", "bounded proof complexes",
              SemanticMode.INTEGRAL_CHAIN),
        _view("view/work2-graded", Component.WORK2_GRADED, None,
              "graded named-torus coherence", "finite/tower-relative proof complexes",
              SemanticMode.F2),
    )


def _comparison(
    identifier: str,
    source: str,
    target: str,
    kind: ComparisonKind,
    disposition: Disposition,
    evidence: tuple[str, ...],
    missing: tuple[str, ...] = (),
) -> ComparisonRecord:
    return _seal(ComparisonRecord(
        identifier, source, target, kind, disposition, evidence, missing, "",
    ))


@lru_cache(maxsize=1)
def build_comparison_records() -> tuple[ComparisonRecord, ...]:
    return (
        _comparison(
            "comparison/source-to-eml", "view/safe-real-source", "view/eml-target",
            ComparisonKind.COMMON_SOURCE_AGREEMENT, Disposition.PROVED,
            ("atlas/work127-safe-real-eml",),
        ),
        _comparison(
            "comparison/source-to-direct5", "view/safe-real-source", "view/direct5-target",
            ComparisonKind.COMMON_SOURCE_AGREEMENT, Disposition.PROVED,
            ("atlas/work128-pareto-and-bridges",),
        ),
        _comparison(
            "comparison/chain-globular", "view/chain-coordinates", "view/globular-coordinates",
            ComparisonKind.PROVED_ROUTE_EQUALITY, Disposition.PROVED,
            ("atlas/work129-rank-skip",),
        ),
        _comparison(
            "absence/eml-direct5-syntax", "view/eml-target", "view/direct5-target",
            ComparisonKind.DELIBERATE_INCOMPARABILITY, Disposition.OPEN, (),
            ("target-language compiler", "syntax-level representation arrow"),
        ),
        _comparison(
            "absence/faceword-carrier-lift", "view/faceword-group", "view/primary-carrier",
            ComparisonKind.EXACT_OBSTRUCTION, Disposition.OPEN,
            ("atlas/work130-faceword-delta",),
            ("candidate d_kappa columns", "full-collar carrier lift"),
        ),
        _comparison(
            "absence/primary-work2-realization", "view/primary-carrier", "view/work2-topology",
            ComparisonKind.DELIBERATE_INCOMPARABILITY, Disposition.OPEN, (),
            ("common realization object", "generator-natural functor"),
        ),
        _comparison(
            "absence/work2-integral-graded-merger", "view/work2-integral", "view/work2-graded",
            ComparisonKind.DELIBERATE_INCOMPARABILITY, Disposition.OPEN, (),
            ("chain map", "theorem-level lineage merger"),
        ),
    )


def _positive_reachable(
    source: str,
    target: str,
    comparisons: tuple[ComparisonRecord, ...],
) -> bool:
    adjacency: dict[str, set[str]] = {}
    for row in comparisons:
        if row.is_positive_arrow:
            adjacency.setdefault(row.source_view, set()).add(row.target_view)
    seen = {source}
    frontier = [source]
    while frontier:
        cursor = frontier.pop()
        for neighbor in adjacency.get(cursor, ()):
            if neighbor not in seen:
                seen.add(neighbor)
                frontier.append(neighbor)
    return target in seen


@lru_cache(maxsize=1)
def build_scope_audit() -> ScopeAudit:
    sources = build_source_refs()
    evidence = build_evidence_records()
    views = build_view_nodes()
    comparisons = build_comparison_records()
    view_lookup = {row.identifier: row for row in views}
    cross = tuple(
        row for row in comparisons
        if row.is_positive_arrow
        and view_lookup[row.source_view].component
            is not view_lookup[row.target_view].component
    )
    incomparable = tuple(
        row for row in comparisons
        if row.kind is ComparisonKind.DELIBERATE_INCOMPARABILITY
    )
    result = _seal(ScopeAudit(
        sum(row.storage is SourceStorage.LOCAL_FILE for row in sources),
        sum(row.storage is SourceStorage.GIT_OBJECT for row in sources),
        len(evidence), len(views), len(comparisons), len(cross), len(incomparable),
        True,
        not _positive_reachable("view/work2-integral", "view/work2-graded", comparisons),
        not _positive_reachable("view/primary-carrier", "view/work2-topology", comparisons),
        "",
    ))
    return result


def _record_valid(
    row: EvidenceRecord,
    source_ids: set[str],
) -> bool:
    return (
        _seal_valid(row, EvidenceRecord)
        and type(row.component) is Component
        and type(row.source_ids) is tuple and bool(row.source_ids)
        and all(source in source_ids for source in row.source_ids)
        and type(row.disposition) is Disposition
        and type(row.scope) is EvidenceScope
        and type(row.model_class) is str and bool(row.model_class)
        and type(row.coefficient_system) is str and bool(row.coefficient_system)
        and type(row.domain) is str and bool(row.domain)
        and type(row.semantic_mode) is SemanticMode
        and (row.rank is None or type(row.rank) is RankRef and row.rank.verifies())
        and type(row.equality_kind) is EqualityKind
        and type(row.operation_role) is OperationRole
        and type(row.statement) is str and bool(row.statement)
        and type(row.missing_obligations) is tuple
        and all(type(item) is str and item for item in row.missing_obligations)
    )


@lru_cache(maxsize=1)
def build_typed_import_registry() -> TypedImportRegistry:
    sources = build_source_refs()
    evidence = build_evidence_records()
    views = build_view_nodes()
    comparisons = build_comparison_records()
    audit = build_scope_audit()
    result = _seal(TypedImportRegistry(
        WORK131_IDENTIFIER + "/registry", sources, evidence, views,
        comparisons, audit, "",
    ))
    if not _registry_valid(result, replay_sources=False):
        raise AssertionError("the typed import registry failed construction replay")
    return result


def _registry_valid(registry: object, *, replay_sources: bool) -> bool:
    if type(registry) is not TypedImportRegistry or not _seal_valid(
        registry, TypedImportRegistry
    ):
        return False
    sources = registry.source_refs
    evidence = registry.evidence
    views = registry.views
    comparisons = registry.comparisons
    source_ids = {row.identifier for row in sources}
    evidence_ids = {row.identifier for row in evidence}
    view_lookup = {row.identifier: row for row in views}
    expected_audit = build_scope_audit()
    return (
        registry.identifier == WORK131_IDENTIFIER + "/registry"
        and sources == build_source_refs()
        and len(source_ids) == len(sources) == 63
        and all(row.verifies(replay_bytes=replay_sources) for row in sources)
        and evidence == build_evidence_records()
        and len(evidence_ids) == len(evidence)
        and all(_record_valid(row, source_ids) for row in evidence)
        and views == build_view_nodes()
        and len(view_lookup) == len(views)
        and all(_seal_valid(row, ViewNode) for row in views)
        and comparisons == build_comparison_records()
        and all(
            _seal_valid(row, ComparisonRecord)
            and row.source_view in view_lookup and row.target_view in view_lookup
            and all(identifier in evidence_ids for identifier in row.evidence_ids)
            for row in comparisons
        )
        and registry.audit == expected_audit
        and _seal_valid(registry.audit, ScopeAudit)
        and registry.audit.local_source_count == 13
        and registry.audit.work2_source_count == 50
        and registry.audit.positive_cross_component_arrows == 0
        and registry.audit.deliberate_incomparabilities == 3
        and registry.audit.work2_17_wording_anomaly_retained is True
        and registry.audit.integral_graded_merger_absent is True
        and registry.audit.primary_work2_realization_absent is True
    )


@lru_cache(maxsize=1)
def build_typed_virtual_complex_report() -> Work131TypedVirtualComplexReport:
    registry = build_typed_import_registry()
    result = _seal(Work131TypedVirtualComplexReport(
        WORK131_IDENTIFIER,
        registry,
        (
            "mode-indexed typed anchors and views",
            "literal evidence scope, disposition, rank, equality, and operation roles",
            "explicit common-source, obstruction, and incomparability comparisons",
        ),
        (
            "no primary-to-Work2 realization",
            "no integral-to-graded Work2 chain map",
            "no EML-to-direct5 target syntax arrow",
            "no face-word-to-carrier lift from Work 130",
        ),
        (
            "TV1 scalar/domain/directional-jet pilot",
            "TV1-G exact face-word column and carrier screen",
        ),
        "",
    ))
    return result


def verify_typed_virtual_complex_report(
    report: object,
    *,
    replay_sources: bool = True,
    enforce_release_digest: bool = True,
) -> bool:
    return _fails_closed(lambda: (
        type(report) is Work131TypedVirtualComplexReport
        and _seal_valid(report, Work131TypedVirtualComplexReport)
        and report.identifier == WORK131_IDENTIFIER
        and _registry_valid(report.registry, replay_sources=replay_sources)
        and report == build_typed_virtual_complex_report()
        and type(report.promoted_mechanisms) is tuple
        and type(report.retained_absences) is tuple
        and type(report.next_lanes) is tuple
        and all(type(item) is str and item for group in (
            report.promoted_mechanisms, report.retained_absences, report.next_lanes
        ) for item in group)
        and (
            not enforce_release_digest
            or (
                EXPECTED_CHILD_DIGESTS
                == (
                    report.registry.digest,
                    report.registry.audit.digest,
                    *(row.digest for row in report.registry.evidence),
                    *(row.digest for row in report.registry.views),
                    *(row.digest for row in report.registry.comparisons),
                )
                and report.digest == EXPECTED_REPORT_DIGEST
            )
        )
    ))


def self_check() -> bool:
    return verify_typed_virtual_complex_report(
        build_typed_virtual_complex_report(), replay_sources=True
    )
