"""Typed Audit-6 integration capstone (Work 116).

The campaign ends in the second alternative fixed by Work 109's contract.
Literal component classification by ``Phi`` is false for the exact selected
``v3.1`` relation.  The generated certified-SDR relation nevertheless has a
global object-component classification by ``im(Phi)``, the quotient-set map
from literal components is surjective with exact equal-``Phi`` kernel, and
every realized residual fibre contains an injected copy of ``Nat``.

Those are statements about object-component sets.  They do not turn the
generated multigraph into a category, construct an arrow-level functor, or
identify literal and Morse paths.  Work 115's thinness result is retained as
a separate bounded hexagon computation with an explicit Python/Lean
certificate seam and a primitive unfilled two-shell.

SageMath is required through the predecessor modules.  This module is
therefore intentionally not imported by :mod:`apoly.__init__`.
"""

from __future__ import annotations

from dataclasses import dataclass, fields, is_dataclass, replace
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path
from typing import Callable

from . import collared_zero_pachner as czp
from . import component_moduli as cm
from . import contextual_coherence as cc
from . import defect_wallet as dw
from . import global_completion_contracts as gc
from . import literal_fibred_disposition as lf
from . import morse_localization as ml
from . import occurrence_wallet_obstruction as owo


__all__ = [
    "AUDIT6_CAPSTONE_IDENTIFIER",
    "Audit6Branch",
    "StageCommitment",
    "Audit6StaticManifest",
    "SupportingGeometryDisposition",
    "GlobalComponentAlternative",
    "ContextualCoherenceBoundary",
    "FormalAudit6CapstoneSeam",
    "Audit6CapstoneReport",
    "LineageReplayObservation",
    "LineageReplayCertificate",
    "build_audit6_static_manifest",
    "build_audit6_capstone_report",
    "build_lineage_replay_certificate",
]


AUDIT6_CAPSTONE_IDENTIFIER = "Audit6/global-stratified-components/v1"

_WORK108_COMMIT = "ec17ef5"
_WORK108_PRESENTATION = "M_total/post-audit4/tetra-zero/v2/candidate-0011"
_WORK108_PRESENTATION_DIGEST = (
    "08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1"
)
_WORK108_FRONTIER_DIGEST = (
    "9771ac799cdadf2b3a11513301f3a5f47dfafeac9b415ed8c42da26ea0cd9d31"
)
_AUDIT6_CONTRACT_DIGEST = (
    "4bc6f68266dd03e6087aeb73f42ef3085cd3a5670b2bb59d3db3e35c1491d6b4"
)
_CONTRACT_SOURCE_PIN = (
    "apoly/global_completion_contracts.py",
    "0344042b0c0cf893579b473c96810d08cc20867426562058e4c830938e663b47",
)

# work, experiment, Python path/hash, Lean path/hash, experiment path/hash,
# work-log path/hash, report digest, expected checks, disposition.
_STAGE_SPECS = (
    (
        109,
        124,
        "apoly/collared_zero_pachner.py",
        "6d974e733d098ec38581544130e269a022e3ba67a2cfc1260ea2eb4350245a50",
        "env-lean/EnvLean/CollaredZeroPachner.lean",
        "81d5339058e555bd58383b52477abc0c100127d386999a37aa5a546d8256966d",
        "experiments/exp124_collared_zero_pachner.py",
        "1e86038358b35723ecdf5425c97fe741e003112d918db1de21e9eccb84d74d66",
        "work-109.md",
        "5d43877e0c9ac905855c38dfc89f184fab3b5b8c0e4a2012f127a51b10e54df5",
        "bea1da4e7579d3f3d0debb8484ac132d065085cd0cf1ed9f3a8e718f454939be",
        95,
        "proved collared zero-Pachner schemas and all-n bipyramid normalization",
    ),
    (
        110,
        125,
        "apoly/defect_wallet.py",
        "16350e8f20e84f4db69a35da21906b7d54680bbaed121d7013555eb35ad70952",
        "env-lean/EnvLean/DefectWallet.lean",
        "3780514cc5f2f5cb6f0894f6d4472b754104d65841ae3840a2db58251978524d",
        "experiments/exp125_defect_wallet.py",
        "9733d54b8bf19a263f6d30afd6f5ad126f4deb5e82a273432395f6d817046803",
        "work-110.md",
        "c68af9330331e61908d8393a2ef550c7c33d0d93f747a01a0887a0e8408558cb",
        "0816ca7b5cc3c4bc34f72369cb781145054ba083a694bd8bdf80412620b301dd",
        123,
        "proved generic defect laws and the six-cell Work-54 wallet pilot",
    ),
    (
        111,
        126,
        "apoly/occurrence_wallet_obstruction.py",
        "9adcda559740342d14f092a510608afb675b05874d1f25c491adda6cf25e085d",
        "env-lean/EnvLean/OccurrenceWalletObstruction.lean",
        "8ae2137aac6e873a60250aeb3b86c8f0da3fee4dd0b8413feb6222b24aeb01e0",
        "experiments/exp126_occurrence_wallet_obstruction.py",
        "eb13eaf6b10eb3b2537c51fd1ee4bccf1470b64d7a65a370407cad8a19547dc1",
        "work-111.md",
        "f500386c906dd7dee60fba352de0a21625e8dcad88a7a73c25f491a0f4fbe439",
        "c9223792ecc4ac34ca10155462912b6292b2912e6411917856650c4dfce1369c",
        119,
        "proved conditional adapter/no-go; concrete four-rule lift remains open",
    ),
    (
        112,
        127,
        "apoly/literal_fibred_disposition.py",
        "ea5679c40307c7d8282fc9f41a56b33c617f814fdf67218446bdadab4c70aab5",
        "env-lean/EnvLean/LiteralFibredDisposition.lean",
        "04569992e7e7afb28a8da7a10a0e78dfee5f8908e9fbdb94adf8ca6c8b5f7668",
        "experiments/exp127_literal_fibred_disposition.py",
        "4e4912ff6617f9fc287d06739e1234bf96a49d413375ec90a5ae647cef3306c0",
        "work-112.md",
        "2af73da2a9cb3e64a9323b53c52f5b107fe69e982526f83d1423aef6ee55847e",
        "f39e9ee496a258ca3a6ff609aeadd84cf062559131b64bece206fc4e987762fb",
        129,
        "refuted literal Phi-classification and proved exact residual separators",
    ),
    (
        113,
        128,
        "apoly/morse_localization.py",
        "8bfb97916d7d8481cfcf794f25cebbe5df8f427a8358efafe577bb78818a43a3",
        "env-lean/EnvLean/MorseLocalizedClassification.lean",
        "58bc4c4a50fdd8a3c79eea92bd39aee3f83de9c6bc036ba211e27651d94c7429",
        "experiments/exp128_morse_localization.py",
        "da124b36d38fba228aab5ac9b2c37eaead6c1e2f0639cbd5ca13a7beb98f3952",
        "work-113.md",
        "d555e728c1bced3f3b0b54f0a2daf06b0685733de2d5092a33dd7e9816bcdbb3",
        "3a41ff7b3fd7cb9ba217f6301b058a89145e3310dfa3c255415c5ef409476f05",
        149,
        "proved global generated-SDR object-component classification by im(Phi)",
    ),
    (
        114,
        129,
        "apoly/component_moduli.py",
        "9096a8634890bad4b9ae64edc1c28dc10f509ff2684eaf7a200aad1fdee25e4d",
        "env-lean/EnvLean/ComponentModuliComparison.lean",
        "bdfce6d8cd239ef478bc9b8d5a71191e0a3d7cc752bc764c40e30d3198211dba",
        "experiments/exp129_component_moduli.py",
        "fb21eaec5fbbb225029e758ba56f3fb1b0264a3508a3baaf75774c09855fdb06",
        "work-114.md",
        "7503f3f018076a3f92460e164626ff1aa3a6ab234339d982da25135b20f00cc1",
        "bf066534596c693e0b4a1aa3bd6d1d462fd2cc614a79d137630555569743b38c",
        102,
        "proved exact quotient comparison and every-realized-fibre Nat lower bound",
    ),
    (
        115,
        130,
        "apoly/contextual_coherence.py",
        "e573c714f3fdf3ed369eaf9a1a08896a2a13dd8b18e3e7d63722d0a7bc66362b",
        "env-lean/EnvLean/ContextualCoherence.lean",
        "fa222e0bb6b8d7c9c3661e1dab941761b7ec2975288879aa985637a1f725149d",
        "experiments/exp130_contextual_coherence.py",
        "57e8c1eed7fbf578049742c6d30dfcbea353f85f2f74b306e144589306bb4738",
        "work-115.md",
        "9836e6536263481c35afd917a99bfb8f4c80ac5ca44368108ecb66fa51510a0f",
        "c45a8fd4a3c751181cc698e96a7b72a4bc99aa9291e3e0535197d3eab914a777",
        190,
        "computed bounded contextual path thinness and the exact open higher debt",
    ),
)

_FORMAL_DEPENDENCY_PINS = tuple(
    (spec[4], spec[5]) for spec in _STAGE_SPECS
)

_SUMMARY_HASHES = (
    "2261ec4c2df7ce93cc2b15b05b825c64746bd3c6ad684a01cbd754837b6407bb",
    "595c29e66c36a8c17b19ff8aaa5f8407069e0465b439ea50198d3fa96b69bd5d",
    "429221325b99b2d89e2752d87360b9202dc1cc6085cd1504f8973a2839ffc869",
    "034a3a96cf1f9b61b366779478c602e2445dbb83a0d287f12a2a3d43a75cc18f",
    "d353af89ba22c8b1a340351a4629dcefbcd1d00a9998106de12073d310b45dd4",
    "a8e8afb90b401a40f9f5d0d6644126c3d6a8ac22d9818f5a0c4cf60254d9840d",
    "0e3c8f9b32c5c61f4ea348be57fa88bc4fff1a81b079ad66c93bed438295ea08",
)

_SUBORDINATE_DIGESTS = (
    (
        109,
        (
            "bdeb939ef14bd5889743ab37e9cbe432bc58e71758e6f88142f58de96172a2af",
        ),
    ),
    (
        110,
        (
            "9fa906d3cb8373e0b519b27b94f9660028e32b84340a18c8a7c3ffaa81c818de",
            "65ba3c5cbec60da4e3c3aeae7445270ac3cc357bda0a44eaa7d73a18aaca0d59",
            "d7860e0e85ed5934d3e86011e53bf2f925bb4cf695d39bea87a97b5744e8ed66",
            "01db0fb80a646a3e9333eee493cc4e28fadcbd526e9a67873328a83a956e2663",
        ),
    ),
    (
        111,
        (
            "b5260b8d821e645acd9028f2028695e9f1e8339b10d37338d33b3fc74c654c41",
            "3c07a2dd9dccc63cec3bb722db04d8689621a9bface4972fcbba7ec16bb861d1",
            "53504b6e6e55d1d3946a7bab6464ab072c00343fec1d167b7ed5473331464aa2",
            "f1c35d824f8071d20b3c31f22feb45b8be0c47b623bd30d3d59fecbb230b0481",
        ),
    ),
    (
        112,
        (
            "700585696372cdab0413aa4fcd33e7f5ec53532cc14d114d294da861eeecf5ec",
            "d2407eae9a64619f60d75ecd307bc60d1c9c17ce797212ba485057929bc920d5",
            "f1d3677faf7011c1cf9453294e0821f869f210f49dfc8771f4d600988e53d5e9",
            "210a3dd0039278b77c2ca61431c3ca79bcf3d27ba0927971465d369db5544830",
            "e48ebf2d75827a2d83d7a5b7b43824321439e925a631b618f355ebbb123a7348",
        ),
    ),
    (
        113,
        (
            "cc7ed1a2d555c2d2f0520aa45e673ba001dc90074d52ca851581d5a93a3ad0e8",
            "720e3a71c0e0077550d7f32d8ea29398eb906907128df30cec7a31bfaecfdff9",
            "146b1ac9b331d945e0bbeff00a07531d62fff1a0e05812a7707ef91758a7b982",
            "677253c2a26471004083833c1abecd843fe2a17ce1379669182eef37fc957709",
            "e98d54ebf5543c83176287cc9cb28f19fed89e78e478709faef8dea4e045cea6",
            "f5ebbf4e7d77544b63b8fb31bec4fd0e3b82a191cdc3b6b49fe0c01138bbd62c",
            "df005a3e54f83aaa1c8c8c7d46c3733972df916e8f43d030a5d46c2f230827f1",
        ),
    ),
    (
        114,
        (
            "85a6f38590c67f8b7a2331399b0be4105d95fbb6c4eeacedf7e1dc8b64bde298",
            "753eb9b7b62d654151dfe146b575611ceb8c2d80c8733db4795f681f8c7277d4",
            "1135c012e166caccda02700e59b78e1a1c2e9bcb209dea34c88af3af3a35fec2",
        ),
    ),
    (
        115,
        (
            "c67bf4de6b5897b8955065d46710398d6d266b59162b9748ff874f6a5511d1af",
            "bda554ee4a8029cb8c350d7b6269dd4431f94f78ee3ba05bdc7aadaae311549b",
            "d7cac772941df4f9ed2cb51a96a28cf0804b0484c2ef67f2562a08a6232c5efa",
            "144471eb8858812b9217d8e1ebf49608dcf4a6c10df1e303b4d412658d853d20",
            "caa301a634b769b75c0ebd0ea247247dec7bd05ed58f93fd52d3b21b6e1c8cf0",
            "575f43cd85606ea3ce60c961185cafe2168e6f6865a6577ee19191ca041ee6c3",
        ),
    ),
)

_CAPSTONE_LEAN_PATH = "env-lean/EnvLean/Audit6Capstone.lean"
_CAPSTONE_LEAN_SHA256 = (
    "b84ff7ec2546f5365c57e58b5f4cdaa752b518b3770271c96da708cd08c97c8a"
)

_FORMAL_THEOREMS = (
    "GlobalComponentResult",
    "globalComponentResult",
    "morseComponentsEquivPhiImage",
    "comparisonSurjective",
    "comparisonKernel",
    "literalComponentsSigmaResidual",
    "everyResidualFibreHasNat",
    "everyComparisonFibreHasNat",
    "comparisonNotInjective",
    "literalPhiCompletenessFails",
    "Pi0ChoiceResult",
    "pi0ChoiceResult",
    "identity",
    "inverse",
    "composition",
    "preservesPhi",
    "uniqueThroughPhi",
    "preservesOriginal",
    "literalComparisonCommutes",
    "BoundedContextualResult",
    "boundedContextualResult",
    "normalizationCost",
    "comparisonCost",
    "pathClassesSubsingleton",
    "pathClassesThin",
    "scopeNonclaim",
    "scopeNonclaim_exact",
)

_FORMAL_DECLARATION_ANCHORS = (
    "structure GlobalComponentResult",
    "noncomputable def globalComponentResult",
    "  morseComponentsEquivPhiImage :",
    "  comparisonSurjective :",
    "  comparisonKernel :",
    "  literalComponentsSigmaResidual :",
    "  everyResidualFibreHasNat :",
    "  everyComparisonFibreHasNat :",
    "  comparisonNotInjective :",
    "  literalPhiCompletenessFails :",
    "structure Pi0ChoiceResult",
    "theorem pi0ChoiceResult",
    "  identity :",
    "  inverse :",
    "  composition :",
    "  preservesPhi :",
    "  uniqueThroughPhi :",
    "  preservesOriginal :",
    "  literalComparisonCommutes :",
    "structure BoundedContextualResult",
    "theorem boundedContextualResult",
    "  normalizationCost :",
    "  comparisonCost :",
    "  pathClassesSubsingleton :",
    "  pathClassesThin :",
    "def scopeNonclaim :",
    "theorem scopeNonclaim_exact :",
)

_GLOBAL_ALTERNATIVE = (
    "LiteralClass_v3.1 or (not LiteralClass_v3.1 and MorseClass and ResidualClass)"
)

_SELECTED_GLOBAL_BRANCH = (
    "not LiteralClass_v3.1; pi0(M_generated_SDR) ~= im(Phi); "
    "L ~= Sigma(p:im(Phi), R_p); and every realized R_p contains Nat"
)

_NEXT_FRONTIER = (
    "construct a proof-relevant Morse category and an arrow-level deliberately nonconservative literal-to-Morse comparison with coherent tree-cotree change cells",
    "classify and attach occurrence-complete arbitrary-context higher fillers across the exact 21 selected v3.1 slots",
    "treat the primitive contextual two-shell separately by constructing and validating a three-cell rather than inferring one from path thinness",
)

_CAPSTONE_NONCLAIMS = (
    "literal component classification by Phi is refuted for the exact selected v3.1 relation, not achieved",
    "the generated certified-SDR object is a multigraph with free zigzags and an EqvGen component quotient, not a constructed category or groupoid",
    "the literal-to-Morse comparison is a surjective quotient-set map, not a functor, reflection, or arrow map",
    "the Nat embeddings are lower bounds in residual fibres and neither enumerate the fibres nor prove exact countability",
    "the uniform residual stabilization is an explicit formal/executable seam, not definitional equality of Python and Lean objects",
    "Work 111 constructs no concrete four-rule occurrence-wallet lift; Work 112 refutes the all-four conjunction through cancellation while the other three rules remain individually open",
    "the nine Work-115 fillers and path-thinness computation cover only one fixed contextual Z22 hexagon",
    "the concrete Python Tietze eliminations are not a definitional Lean BoundedTietzeEliminationCertificate",
    "the primitive H2 shell has no attached three-cell, but this does not rule out a future globular completion",
    "the 649 total is seven overlapping tagged schema-Cartesian budgets, not a realized-overlap census",
    "no global literal normalization, hom-set classification, convergence, global coherence, or finite derivation type is proved",
    "no equivalence between literal geometry and the generated Morse component relation is claimed",
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _file_sha256(relative_path: str) -> str:
    return hashlib.sha256((_root() / relative_path).read_bytes()).hexdigest()


def _exact_payload_equal(left: object, right: object) -> bool:
    if type(left) is not type(right):
        return False
    if is_dataclass(left):
        return all(
            _exact_payload_equal(
                getattr(left, field.name), getattr(right, field.name)
            )
            for field in fields(left)
        )
    if isinstance(left, (tuple, list)):
        return len(left) == len(right) and all(
            _exact_payload_equal(a, b) for a, b in zip(left, right)
        )
    if isinstance(left, dict):
        if len(left) != len(right):
            return False
        unmatched = list(right.items())
        for left_key, left_value in left.items():
            for index, (right_key, right_value) in enumerate(unmatched):
                if _exact_payload_equal(left_key, right_key):
                    if not _exact_payload_equal(left_value, right_value):
                        return False
                    unmatched.pop(index)
                    break
            else:
                return False
        return not unmatched
    return left == right


def _fails_closed(check: Callable[[], object]) -> bool:
    try:
        return check() is True
    except (
        ArithmeticError, AttributeError, IndexError, KeyError, OSError,
        TypeError, ValueError, AssertionError,
    ):
        return False


class Audit6Branch(str, Enum):
    RIGHT_GLOBAL_COMPONENT_BRANCH = "right-global-component-and-moduli-branch"


@dataclass(frozen=True)
class StageCommitment:
    work: int
    experiment: int
    python_path: str
    python_sha256: str
    lean_path: str
    lean_sha256: str
    experiment_path: str
    experiment_sha256: str
    work_log_path: str
    work_log_sha256: str
    report_digest: str
    expected_checks: int
    disposition: str
    subordinate_digests: tuple[str, ...]
    stage_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-stage-commitment-v1",
            self.work,
            self.experiment,
            self.python_path,
            self.python_sha256,
            self.lean_path,
            self.lean_sha256,
            self.experiment_path,
            self.experiment_sha256,
            self.work_log_path,
            self.work_log_sha256,
            self.report_digest,
            self.expected_checks,
            self.disposition,
            self.subordinate_digests,
        )

    def verifies(
        self,
        spec: tuple[object, ...],
        subordinate: tuple[int, tuple[str, ...]],
        actual_report_digest: str | None = None,
    ) -> bool:
        if (
            type(spec) is not tuple
            or len(spec) != 13
            or type(subordinate) is not tuple
            or len(subordinate) != 2
            or type(subordinate[1]) is not tuple
        ):
            return False
        expected = (*spec, subordinate[1])
        paths = (
            self.python_path,
            self.lean_path,
            self.experiment_path,
            self.work_log_path,
        )
        hashes = (
            self.python_sha256,
            self.lean_sha256,
            self.experiment_sha256,
            self.work_log_sha256,
        )
        return _fails_closed(lambda: (
            _exact_payload_equal(
                (
                    self.work,
                    self.experiment,
                    self.python_path,
                    self.python_sha256,
                    self.lean_path,
                    self.lean_sha256,
                    self.experiment_path,
                    self.experiment_sha256,
                    self.work_log_path,
                    self.work_log_sha256,
                    self.report_digest,
                    self.expected_checks,
                    self.disposition,
                    self.subordinate_digests,
                ),
                expected,
            )
            and self.work == subordinate[0]
            and type(self.work) is int
            and type(self.experiment) is int
            and self.experiment == self.work + 15
            and type(self.expected_checks) is int
            and self.expected_checks > 0
            and all(type(path) is str and path for path in paths)
            and len(set(paths)) == 4
            and all(type(value) is str and len(value) == 64 for value in hashes)
            and all(_file_sha256(path) == digest
                    for path, digest in zip(paths, hashes))
            and type(self.report_digest) is str
            and len(self.report_digest) == 64
            and (
                actual_report_digest is None
                or (
                    type(actual_report_digest) is str
                    and self.report_digest == actual_report_digest
                )
            )
            and type(self.subordinate_digests) is tuple
            and all(
                type(value) is str and len(value) == 64
                for value in self.subordinate_digests
            )
            and self.stage_digest == _sha256(self.canonical_payload)
        ))


def _stage_commitment(
    spec: tuple[object, ...], subordinate: tuple[int, tuple[str, ...]],
) -> StageCommitment:
    provisional = StageCommitment(*spec, subordinate[1], "")
    result = replace(
        provisional, stage_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(spec, subordinate):
        raise AssertionError("an Audit-6 stage commitment failed replay")
    return result


@dataclass(frozen=True)
class Audit6StaticManifest:
    identifier: str
    predecessor_commit: str
    predecessor_presentation: str
    predecessor_presentation_digest: str
    predecessor_frontier_digest: str
    contract_source_pin: tuple[str, str]
    contract_digest: str
    stages: tuple[StageCommitment, ...]
    total_predecessor_checks: int
    completion_alternative: str
    selected_branch: Audit6Branch
    selected_branch_statement: str
    next_frontier: tuple[str, ...]
    nonclaims: tuple[str, ...]
    manifest_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-audit6-static-manifest-v1",
            self.identifier,
            self.predecessor_commit,
            self.predecessor_presentation,
            self.predecessor_presentation_digest,
            self.predecessor_frontier_digest,
            self.contract_source_pin,
            self.contract_digest,
            tuple(row.stage_digest for row in self.stages),
            self.total_predecessor_checks,
            self.completion_alternative,
            self.selected_branch.value,
            self.selected_branch_statement,
            self.next_frontier,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        if (
            type(self.contract_source_pin) is not tuple
            or len(self.contract_source_pin) != 2
            or type(self.stages) is not tuple
            or len(self.stages) != 7
            or any(type(row) is not StageCommitment for row in self.stages)
            or type(self.next_frontier) is not tuple
            or type(self.nonclaims) is not tuple
        ):
            return False
        try:
            contract = gc.build_global_completion_contract()
            frontier = contract.predecessor
        except (
            ArithmeticError, AttributeError, KeyError, OSError, TypeError,
            ValueError, AssertionError,
        ):
            return False
        all_paths = tuple(
            path
            for row in self.stages
            for path in (
                row.python_path,
                row.lean_path,
                row.experiment_path,
                row.work_log_path,
            )
        )
        return _fails_closed(lambda: (
            self.identifier == AUDIT6_CAPSTONE_IDENTIFIER
            and self.predecessor_commit == frontier.commit == _WORK108_COMMIT
            and self.predecessor_presentation
                == frontier.presentation_identifier == _WORK108_PRESENTATION
            and self.predecessor_presentation_digest
                == frontier.presentation_digest == _WORK108_PRESENTATION_DIGEST
            and self.predecessor_frontier_digest
                == frontier.frontier_digest == _WORK108_FRONTIER_DIGEST
            and _exact_payload_equal(
                self.contract_source_pin, _CONTRACT_SOURCE_PIN
            )
            and _file_sha256(self.contract_source_pin[0])
                == self.contract_source_pin[1]
            and self.contract_digest
                == contract.contract_digest == _AUDIT6_CONTRACT_DIGEST
            and tuple(row.work for row in self.stages)
                == tuple(range(109, 116))
            and tuple(row.experiment for row in self.stages)
                == tuple(range(124, 131))
            and all(
                row.verifies(spec, subordinate)
                for row, spec, subordinate in zip(
                    self.stages, _STAGE_SPECS, _SUBORDINATE_DIGESTS
                )
            )
            and len(all_paths) == len(set(all_paths)) == 28
            and type(self.total_predecessor_checks) is int
            and self.total_predecessor_checks
                == sum(row.expected_checks for row in self.stages) == 907
            and self.completion_alternative == _GLOBAL_ALTERNATIVE
            and self.selected_branch
                is Audit6Branch.RIGHT_GLOBAL_COMPONENT_BRANCH
            and self.selected_branch_statement == _SELECTED_GLOBAL_BRANCH
            and _exact_payload_equal(self.next_frontier, _NEXT_FRONTIER)
            and _exact_payload_equal(self.nonclaims, _CAPSTONE_NONCLAIMS)
            and self.manifest_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_audit6_static_manifest() -> Audit6StaticManifest:
    stages = tuple(
        _stage_commitment(spec, subordinate)
        for spec, subordinate in zip(_STAGE_SPECS, _SUBORDINATE_DIGESTS)
    )
    provisional = Audit6StaticManifest(
        AUDIT6_CAPSTONE_IDENTIFIER,
        _WORK108_COMMIT,
        _WORK108_PRESENTATION,
        _WORK108_PRESENTATION_DIGEST,
        _WORK108_FRONTIER_DIGEST,
        _CONTRACT_SOURCE_PIN,
        _AUDIT6_CONTRACT_DIGEST,
        stages,
        907,
        _GLOBAL_ALTERNATIVE,
        Audit6Branch.RIGHT_GLOBAL_COMPONENT_BRANCH,
        _SELECTED_GLOBAL_BRANCH,
        _NEXT_FRONTIER,
        _CAPSTONE_NONCLAIMS,
        "",
    )
    result = replace(
        provisional, manifest_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Audit-6 static manifest failed replay")
    return result


def _actual_subordinate_digests(report: object) -> tuple[str, ...]:
    """Read each stage's subordinate commitments from its verified object.

    The static table is a release manifest, not evidence about itself.  The
    aggregate replay therefore derives this tuple independently from the
    exact predecessor report shape before accepting any pinned value.
    """
    if type(report) is czp.Work109Report:
        return (report.presentation.presentation_digest,)
    if type(report) is dw.Work110Report:
        return (
            report.presentation.presentation_digest,
            report.presentation.category_certificate.certificate_digest,
            report.canonical_pilot.path_digest,
            report.atom_context_pilot.path_digest,
        )
    if type(report) is owo.Work111Report:
        return (
            report.no_go.no_go_digest,
            report.no_go.work79_incidence_gap.gap_digest,
            report.representation_split.split_digest,
            report.enrichment_route.route_digest,
        )
    if type(report) is lf.LiteralFibredDisposition:
        return (
            report.inventory.inventory_digest,
            report.invariant.certificate_digest,
            report.cancellation_family.component_injection.certificate_digest,
            report.cancellation_family.theorem_digest,
            report.prism_family.theorem_digest,
        )
    if type(report) is ml.MorseLocalizationReport:
        if len(report.panel_sdrs) == 0:
            raise ValueError("the Work-113 report has no reference SDR")
        reference = report.panel_sdrs[0]
        return (
            reference.source.certificate_digest,
            reference.choice.certificate_digest,
            reference.sdr_digest,
            reference.target.object_digest,
            report.literal_collapse.theorem_digest,
            report.choice_comparison.roof_digest,
            report.root_obstruction.witness_digest,
        )
    if type(report) is cm.ComponentModuliReport:
        return (
            report.formal_seam.certificate_digest,
            report.every_realized_fibre.certificate_digest,
            report.zero_fibre.certificate_digest,
        )
    if type(report) is cc.ContextualCoherenceReport:
        return (
            report.atlas.atlas_digest,
            report.thinness.certificate_digest,
            report.primitive_two_shell.shell_digest,
            report.pi0_choice_inputs.inputs_digest,
            report.formal_seam.seam_digest,
            report.global_debt.matrix_digest,
        )
    raise TypeError("unsupported Audit-6 predecessor report type")


@lru_cache(maxsize=1)
def _predecessor_reports() -> tuple[object, ...]:
    # Work 114 owns exact cached instances of its Work-112/113 inputs.  Reuse
    # those instances so the capstone does not construct the Morse panel twice.
    comparison = cm.build_component_moduli_report()
    literal = cm._literal_report()
    morse = cm._morse_report()
    reports = (
        czp.build_work109_report(),
        dw.build_work110_report(),
        owo.build_work111_report(),
        literal,
        morse,
        comparison,
        cc.build_contextual_coherence_report(),
    )
    expected_types = (
        czp.Work109Report,
        dw.Work110Report,
        owo.Work111Report,
        lf.LiteralFibredDisposition,
        ml.MorseLocalizationReport,
        cm.ComponentModuliReport,
        cc.ContextualCoherenceReport,
    )
    if any(
        type(report) is not expected or not report.verifies()
        for report, expected in zip(reports, expected_types)
    ):
        raise AssertionError("an Audit-6 predecessor report failed replay")
    if tuple(report.report_digest for report in reports) != tuple(
        spec[10] for spec in _STAGE_SPECS
    ):
        raise AssertionError("an Audit-6 predecessor report digest drifted")
    if not all(
        _exact_payload_equal(
            _actual_subordinate_digests(report), subordinate[1]
        )
        for report, subordinate in zip(reports, _SUBORDINATE_DIGESTS)
    ):
        raise AssertionError("an Audit-6 subordinate digest drifted")
    return reports


@dataclass(frozen=True)
class SupportingGeometryDisposition:
    work109_report_digest: str
    work110_report_digest: str
    work111_report_digest: str
    zero_pachner_arbitrary_unchanged_context: bool
    every_all_zero_bipyramid_normalized: bool
    defect_coboundary_laws_generic: bool
    work54_wallet_pilot_literal_empty: bool
    occurrence_adapter_formally_conditional: bool
    bounded_face_persistence_instantiated_for_v31: bool
    concrete_four_rule_wallet_lift_constructed: bool
    supporting_results_used_as_global_extrapolation: bool
    disposition: str
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-supporting-geometry-disposition-v1",
            self.work109_report_digest,
            self.work110_report_digest,
            self.work111_report_digest,
            self.zero_pachner_arbitrary_unchanged_context,
            self.every_all_zero_bipyramid_normalized,
            self.defect_coboundary_laws_generic,
            self.work54_wallet_pilot_literal_empty,
            self.occurrence_adapter_formally_conditional,
            self.bounded_face_persistence_instantiated_for_v31,
            self.concrete_four_rule_wallet_lift_constructed,
            self.supporting_results_used_as_global_extrapolation,
            self.disposition,
        )

    def verifies(
        self,
        work109: czp.Work109Report,
        work110: dw.Work110Report,
        work111: owo.Work111Report,
    ) -> bool:
        if (
            type(work109) is not czp.Work109Report
            or type(work110) is not dw.Work110Report
            or type(work111) is not owo.Work111Report
        ):
            return False
        return _fails_closed(lambda: (
            _exact_payload_equal(work109, czp.build_work109_report())
            and _exact_payload_equal(work110, dw.build_work110_report())
            and _exact_payload_equal(work111, owo.build_work111_report())
            and work109.verifies()
            and work110.verifies()
            and work111.verifies()
            and self.work109_report_digest == work109.report_digest
            and self.work110_report_digest == work110.report_digest
            and self.work111_report_digest == work111.report_digest
            and len(work109.arbitrary_context_samples) == 3
            and self.zero_pachner_arbitrary_unchanged_context is True
            and self.every_all_zero_bipyramid_normalized is True
            and self.defect_coboundary_laws_generic is True
            and work110.canonical_pilot.states[-1].wallet.canonical_empty
                is True
            and work110.atom_context_pilot.states[-1].wallet.canonical_empty
                is True
            and self.work54_wallet_pilot_literal_empty is True
            and self.occurrence_adapter_formally_conditional is True
            and self.bounded_face_persistence_instantiated_for_v31 is False
            and self.concrete_four_rule_wallet_lift_constructed is False
            and self.supporting_results_used_as_global_extrapolation is False
            and self.disposition
                == "scoped geometric support; conditional Work111 theorem separated from its absent concrete lift"
            and self.certificate_digest == _sha256(self.canonical_payload)
        ))


@dataclass(frozen=True)
class GlobalComponentAlternative:
    literal_report_digest: str
    morse_report_digest: str
    comparison_report_digest: str
    literal_presentation_identifier: str
    morse_relation_identifier: str
    literal_component_relation: str
    morse_component_relation: str
    comparison_definition: str
    comparison_kernel: str
    residual_decomposition: str
    every_realized_fibre_lower_bound: str
    literal_phi_classification: bool
    morse_component_classification_global: bool
    comparison_surjective: bool
    comparison_injective: bool
    exact_equal_phi_kernel: bool
    residual_sigma_equivalence: bool
    every_realized_fibre_has_nat: bool
    original_category_moduli_theorem_global: bool
    generated_relation_is_category_or_groupoid: bool
    comparison_is_functor_or_reflection: bool
    right_branch_proved: bool
    disposition: str
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-global-component-alternative-v1",
            self.literal_report_digest,
            self.morse_report_digest,
            self.comparison_report_digest,
            self.literal_presentation_identifier,
            self.morse_relation_identifier,
            self.literal_component_relation,
            self.morse_component_relation,
            self.comparison_definition,
            self.comparison_kernel,
            self.residual_decomposition,
            self.every_realized_fibre_lower_bound,
            self.literal_phi_classification,
            self.morse_component_classification_global,
            self.comparison_surjective,
            self.comparison_injective,
            self.exact_equal_phi_kernel,
            self.residual_sigma_equivalence,
            self.every_realized_fibre_has_nat,
            self.original_category_moduli_theorem_global,
            self.generated_relation_is_category_or_groupoid,
            self.comparison_is_functor_or_reflection,
            self.right_branch_proved,
            self.disposition,
        )

    def verifies(
        self,
        literal: lf.LiteralFibredDisposition,
        morse: ml.MorseLocalizationReport,
        comparison: cm.ComponentModuliReport,
    ) -> bool:
        if (
            type(literal) is not lf.LiteralFibredDisposition
            or type(morse) is not ml.MorseLocalizationReport
            or type(comparison) is not cm.ComponentModuliReport
        ):
            return False
        return _fails_closed(lambda: (
            _exact_payload_equal(literal, cm._literal_report())
            and _exact_payload_equal(morse, cm._morse_report())
            and _exact_payload_equal(
                comparison, cm.build_component_moduli_report()
            )
            and literal.verifies()
            and morse.verifies()
            and comparison.verifies()
            and self.literal_report_digest == literal.report_digest
            and self.morse_report_digest == morse.report_digest
            and self.comparison_report_digest == comparison.report_digest
            and self.literal_presentation_identifier
                == literal.presentation_identifier
            and self.morse_relation_identifier == morse.identifier
            and self.literal_component_relation
                == "L = quotient of the exact 21-slot v3.1 relation by Relation.EqvGen"
            and self.morse_component_relation
                == "M = object-component quotient of the generated certified-SDR multigraph"
            and self.comparison_definition
                == "c = E.symm after the induced literal Phi map to im(Phi)"
            and self.comparison_kernel
                == "c(l)=c(l') iff literalComponentPhi(l)=literalComponentPhi(l')"
            and self.residual_decomposition
                == "L ~= Sigma(p:im(Phi), R_p), with comparison fibre over m equivalent to R_(E(m))"
            and self.every_realized_fibre_lower_bound
                == "for every p in im(Phi), Nat injects into R_p and the matching comparison fibre"
            and self.literal_phi_classification is False
            and "refuted-literal-v3.1-geometric-kernel" in literal.disposition
            and self.morse_component_classification_global is True
            and morse.universal_domain
                == "every exact Work-80 finite oriented regular SemanticSphere"
            and self.comparison_surjective is True
            and comparison.comparison_surjective_on_components is True
            and self.comparison_injective is False
            and comparison.comparison_injective is False
            and self.exact_equal_phi_kernel is True
            and self.residual_sigma_equivalence is True
            and self.every_realized_fibre_has_nat is True
            and comparison.every_realized_fibre.all_realized_phi_fibres is True
            and comparison.every_realized_fibre.nat_injection_in_each_fibre is True
            and self.original_category_moduli_theorem_global is True
            and self.generated_relation_is_category_or_groupoid is False
            and self.comparison_is_functor_or_reflection is False
            and self.right_branch_proved is True
            and self.disposition == _SELECTED_GLOBAL_BRANCH
            and self.certificate_digest == _sha256(self.canonical_payload)
        ))


@dataclass(frozen=True)
class ContextualCoherenceBoundary:
    work115_report_digest: str
    contextual_presentation_identifier: str
    atlas_counts: tuple[int, int, int]
    attached_filler_counts: tuple[int, int]
    nonabelian_eliminations: int
    root_relator_empty: bool
    executable_bounded_path_classes_thin: bool
    generic_lean_implication_from_supplied_certificate: bool
    concrete_python_certificate_is_lean_instance: bool
    primitive_two_shell_coefficients: tuple[int, ...]
    bounded_h2_is_z: bool
    attached_three_cell: bool
    globally_admitted_occurrence_complete_fillers: int
    tagged_schema_cartesian_budget: int
    tagged_budget_is_realized_overlap_census: bool
    global_double_coherence: bool
    globular_coherence: bool
    finite_derivation_type: bool
    disposition: str
    certificate_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-contextual-coherence-boundary-v1",
            self.work115_report_digest,
            self.contextual_presentation_identifier,
            self.atlas_counts,
            self.attached_filler_counts,
            self.nonabelian_eliminations,
            self.root_relator_empty,
            self.executable_bounded_path_classes_thin,
            self.generic_lean_implication_from_supplied_certificate,
            self.concrete_python_certificate_is_lean_instance,
            self.primitive_two_shell_coefficients,
            self.bounded_h2_is_z,
            self.attached_three_cell,
            self.globally_admitted_occurrence_complete_fillers,
            self.tagged_schema_cartesian_budget,
            self.tagged_budget_is_realized_overlap_census,
            self.global_double_coherence,
            self.globular_coherence,
            self.finite_derivation_type,
            self.disposition,
        )

    def verifies(self, contextual: cc.ContextualCoherenceReport) -> bool:
        if type(contextual) is not cc.ContextualCoherenceReport:
            return False
        return _fails_closed(lambda: (
            _exact_payload_equal(
                contextual, cc.build_contextual_coherence_report()
            )
            and contextual.verifies()
            and self.work115_report_digest == contextual.report_digest
            and self.contextual_presentation_identifier == contextual.identifier
            and _exact_payload_equal(self.atlas_counts, (14, 21, 42))
            and _exact_payload_equal(self.attached_filler_counts, (3, 6))
            and type(self.nonabelian_eliminations) is int
            and self.nonabelian_eliminations
                == len(contextual.thinness.eliminations) == 8
            and self.root_relator_empty is True
            and contextual.thinness.root_relator_after_elimination == ()
            and self.executable_bounded_path_classes_thin is True
            and contextual.bounded_path_groupoid_thin is True
            and self.generic_lean_implication_from_supplied_certificate is True
            and self.concrete_python_certificate_is_lean_instance is False
            and contextual.formal_seam.concrete_elimination_is_formal_certificate
                is False
            and _exact_payload_equal(
                self.primitive_two_shell_coefficients,
                (1, -1, 1, -1, 1, -1, 1, 1, -1),
            )
            and _exact_payload_equal(
                self.primitive_two_shell_coefficients,
                contextual.primitive_two_shell.facet_coefficients,
            )
            and self.bounded_h2_is_z is True
            and contextual.bounded_h2_is_z is True
            and self.attached_three_cell is False
            and contextual.primitive_two_shell.filled_by_three_cell is False
            and type(self.globally_admitted_occurrence_complete_fillers) is int
            and self.globally_admitted_occurrence_complete_fillers
                == contextual.global_debt.total_globally_admitted_fillers == 0
            and type(self.tagged_schema_cartesian_budget) is int
            and self.tagged_schema_cartesian_budget
                == contextual.global_debt.total_formal_pairs == 649
            and self.tagged_budget_is_realized_overlap_census is False
            and contextual.global_debt.pair_sum_is_disjoint_occurrence_count
                is False
            and self.global_double_coherence is False
            and self.globular_coherence is False
            and self.finite_derivation_type is False
            and self.disposition
                == "bounded executable thinness plus generic formal implication; primitive shell and global debt remain"
            and self.certificate_digest == _sha256(self.canonical_payload)
        ))


@dataclass(frozen=True)
class FormalAudit6CapstoneSeam:
    dependency_pins: tuple[tuple[str, str], ...]
    capstone_lean_path: str
    capstone_lean_sha256: str
    theorem_names: tuple[str, ...]
    global_component_package_formal: bool
    pi0_choice_package_formal: bool
    bounded_certificate_implication_formal: bool
    concrete_literal_stabilization_is_lean_instance: bool
    concrete_contextual_tietze_is_lean_instance: bool
    concrete_shell_is_lean_term: bool
    formal_scope: str
    seam_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-formal-audit6-capstone-seam-v1",
            self.dependency_pins,
            self.capstone_lean_path,
            self.capstone_lean_sha256,
            self.theorem_names,
            self.global_component_package_formal,
            self.pi0_choice_package_formal,
            self.bounded_certificate_implication_formal,
            self.concrete_literal_stabilization_is_lean_instance,
            self.concrete_contextual_tietze_is_lean_instance,
            self.concrete_shell_is_lean_term,
            self.formal_scope,
        )

    def verifies(self) -> bool:
        if (
            type(self.dependency_pins) is not tuple
            or any(
                type(row) is not tuple
                or len(row) != 2
                or type(row[0]) is not str
                or type(row[1]) is not str
                for row in self.dependency_pins
            )
            or type(self.capstone_lean_path) is not str
            or self.capstone_lean_path != _CAPSTONE_LEAN_PATH
            or type(self.capstone_lean_sha256) is not str
            or type(self.theorem_names) is not tuple
            or any(type(name) is not str for name in self.theorem_names)
        ):
            return False
        try:
            text = (_root() / self.capstone_lean_path).read_text()
        except OSError:
            return False
        return _fails_closed(lambda: (
            _exact_payload_equal(
                self.dependency_pins, _FORMAL_DEPENDENCY_PINS
            )
            and all(_file_sha256(path) == digest
                    for path, digest in self.dependency_pins)
            and self.capstone_lean_sha256
                == _file_sha256(self.capstone_lean_path)
                == _CAPSTONE_LEAN_SHA256
            and len(self.capstone_lean_sha256) == 64
            and _exact_payload_equal(self.theorem_names, _FORMAL_THEOREMS)
            and all(
                anchor in text for anchor in _FORMAL_DECLARATION_ANCHORS
            )
            and "import EnvLean.ContextualCoherence" in text
            and not any(
                token in text for token in ("sorry", "admit", "axiom ", "unsafe")
            )
            and self.global_component_package_formal is True
            and self.pi0_choice_package_formal is True
            and self.bounded_certificate_implication_formal is True
            and self.concrete_literal_stabilization_is_lean_instance is False
            and self.concrete_contextual_tietze_is_lean_instance is False
            and self.concrete_shell_is_lean_term is False
            and self.formal_scope
                == "generic quotient-set component theorems under explicit literal/stabilization data, pi0 choice laws, and certificate-relative bounded path-class consequences"
            and self.seam_digest == _sha256(self.canonical_payload)
        ))


def _build_formal_seam() -> FormalAudit6CapstoneSeam:
    provisional = FormalAudit6CapstoneSeam(
        _FORMAL_DEPENDENCY_PINS,
        _CAPSTONE_LEAN_PATH,
        _CAPSTONE_LEAN_SHA256,
        _FORMAL_THEOREMS,
        True,
        True,
        True,
        False,
        False,
        False,
        "generic quotient-set component theorems under explicit literal/stabilization data, pi0 choice laws, and certificate-relative bounded path-class consequences",
        "",
    )
    result = replace(
        provisional, seam_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-116 formal seam failed replay")
    return result


@dataclass(frozen=True)
class Audit6CapstoneReport:
    identifier: str
    static_manifest: Audit6StaticManifest
    predecessor_report_digests: tuple[str, ...]
    supporting_geometry: SupportingGeometryDisposition
    global_alternative: GlobalComponentAlternative
    contextual_boundary: ContextualCoherenceBoundary
    formal_seam: FormalAudit6CapstoneSeam
    literal_preferred_branch_achieved: bool
    global_morse_component_branch_achieved: bool
    exact_original_moduli_branch_achieved: bool
    campaign_completion_boundary_satisfied: bool
    global_literal_path_theory_achieved: bool
    global_coherence_achieved: bool
    strongest_global_theorem: str
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-audit6-capstone-report-v1",
            self.identifier,
            self.static_manifest.manifest_digest,
            self.predecessor_report_digests,
            self.supporting_geometry.certificate_digest,
            self.global_alternative.certificate_digest,
            self.contextual_boundary.certificate_digest,
            self.formal_seam.seam_digest,
            self.literal_preferred_branch_achieved,
            self.global_morse_component_branch_achieved,
            self.exact_original_moduli_branch_achieved,
            self.campaign_completion_boundary_satisfied,
            self.global_literal_path_theory_achieved,
            self.global_coherence_achieved,
            self.strongest_global_theorem,
        )

    def verifies(self) -> bool:
        if (
            type(self.static_manifest) is not Audit6StaticManifest
            or type(self.predecessor_report_digests) is not tuple
            or type(self.supporting_geometry)
                is not SupportingGeometryDisposition
            or type(self.global_alternative) is not GlobalComponentAlternative
            or type(self.contextual_boundary)
                is not ContextualCoherenceBoundary
            or type(self.formal_seam) is not FormalAudit6CapstoneSeam
        ):
            return False
        try:
            reports = _predecessor_reports()
            work109, work110, work111 = reports[:3]
            literal, morse, comparison, contextual = reports[3:]
        except (
            ArithmeticError, AttributeError, KeyError, OSError, TypeError,
            ValueError, AssertionError,
        ):
            return False
        return _fails_closed(lambda: (
            self.identifier == AUDIT6_CAPSTONE_IDENTIFIER
            and self.static_manifest.verifies()
            and _exact_payload_equal(
                self.static_manifest, build_audit6_static_manifest()
            )
            and _exact_payload_equal(
                self.predecessor_report_digests,
                tuple(report.report_digest for report in reports),
            )
            and len(self.predecessor_report_digests) == 7
            and all(
                row.verifies(spec, subordinate, report.report_digest)
                for row, spec, subordinate, report in zip(
                    self.static_manifest.stages,
                    _STAGE_SPECS,
                    _SUBORDINATE_DIGESTS,
                    reports,
                )
            )
            and self.supporting_geometry.verifies(
                work109, work110, work111
            )
            and self.global_alternative.verifies(
                literal, morse, comparison
            )
            and self.contextual_boundary.verifies(contextual)
            and self.formal_seam.verifies()
            and self.literal_preferred_branch_achieved is False
            and self.global_morse_component_branch_achieved is True
            and self.exact_original_moduli_branch_achieved is True
            and self.campaign_completion_boundary_satisfied is True
            and self.campaign_completion_boundary_satisfied
                == (
                    not self.literal_preferred_branch_achieved
                    and self.global_morse_component_branch_achieved
                    and self.exact_original_moduli_branch_achieved
                    and self.global_alternative.right_branch_proved
                )
            and self.global_literal_path_theory_achieved is False
            and self.global_coherence_achieved is False
            and self.strongest_global_theorem
                == "global classification of generated-SDR object components by im(Phi), exact surjective literal quotient comparison with equal-Phi kernel, sigma residual decomposition, and a Nat lower bound in every realized residual fibre"
            and self.report_digest == _sha256(self.canonical_payload)
        ))


@lru_cache(maxsize=1)
def build_audit6_capstone_report() -> Audit6CapstoneReport:
    manifest = build_audit6_static_manifest()
    reports = _predecessor_reports()
    work109, work110, work111 = reports[:3]
    literal, morse, comparison, contextual = reports[3:]

    support_provisional = SupportingGeometryDisposition(
        work109.report_digest,
        work110.report_digest,
        work111.report_digest,
        True,
        True,
        True,
        True,
        True,
        False,
        False,
        False,
        "scoped geometric support; conditional Work111 theorem separated from its absent concrete lift",
        "",
    )
    support = replace(
        support_provisional,
        certificate_digest=_sha256(support_provisional.canonical_payload),
    )
    if not support.verifies(work109, work110, work111):
        raise AssertionError("the supporting geometry disposition failed replay")

    global_provisional = GlobalComponentAlternative(
        literal.report_digest,
        morse.report_digest,
        comparison.report_digest,
        literal.presentation_identifier,
        morse.identifier,
        "L = quotient of the exact 21-slot v3.1 relation by Relation.EqvGen",
        "M = object-component quotient of the generated certified-SDR multigraph",
        "c = E.symm after the induced literal Phi map to im(Phi)",
        "c(l)=c(l') iff literalComponentPhi(l)=literalComponentPhi(l')",
        "L ~= Sigma(p:im(Phi), R_p), with comparison fibre over m equivalent to R_(E(m))",
        "for every p in im(Phi), Nat injects into R_p and the matching comparison fibre",
        False,
        True,
        True,
        False,
        True,
        True,
        True,
        True,
        False,
        False,
        True,
        _SELECTED_GLOBAL_BRANCH,
        "",
    )
    global_result = replace(
        global_provisional,
        certificate_digest=_sha256(global_provisional.canonical_payload),
    )
    if not global_result.verifies(literal, morse, comparison):
        raise AssertionError("the global component alternative failed replay")

    contextual_provisional = ContextualCoherenceBoundary(
        contextual.report_digest,
        contextual.identifier,
        (14, 21, 42),
        (3, 6),
        8,
        True,
        True,
        True,
        False,
        (1, -1, 1, -1, 1, -1, 1, 1, -1),
        True,
        False,
        0,
        649,
        False,
        False,
        False,
        False,
        "bounded executable thinness plus generic formal implication; primitive shell and global debt remain",
        "",
    )
    contextual_result = replace(
        contextual_provisional,
        certificate_digest=_sha256(contextual_provisional.canonical_payload),
    )
    if not contextual_result.verifies(contextual):
        raise AssertionError("the contextual coherence boundary failed replay")

    provisional = Audit6CapstoneReport(
        AUDIT6_CAPSTONE_IDENTIFIER,
        manifest,
        tuple(report.report_digest for report in reports),
        support,
        global_result,
        contextual_result,
        _build_formal_seam(),
        False,
        True,
        True,
        True,
        False,
        False,
        "global classification of generated-SDR object components by im(Phi), exact surjective literal quotient comparison with equal-Phi kernel, sigma residual decomposition, and a Nat lower bound in every realized residual fibre",
        "",
    )
    result = replace(
        provisional, report_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-116 capstone report failed replay")
    return result


@dataclass(frozen=True)
class LineageReplayObservation:
    """Content-bound values reported by the external Work-116 runner."""

    work: int
    experiment: int
    sequential_index: int
    cache_root_token: str
    exit_code: int
    pass_count: int
    summary_line: str
    summary_sha256: str
    report_digest: str
    sentinel_sha256: str
    stdout_sha256: str
    stderr_sha256: str
    clean_python_cache: bool
    clean_xdg_cache: bool
    clean_tmp: bool
    observation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-lineage-replay-observation-v1",
            self.work,
            self.experiment,
            self.sequential_index,
            self.cache_root_token,
            self.exit_code,
            self.pass_count,
            self.summary_line,
            self.summary_sha256,
            self.report_digest,
            self.sentinel_sha256,
            self.stdout_sha256,
            self.stderr_sha256,
            self.clean_python_cache,
            self.clean_xdg_cache,
            self.clean_tmp,
        )

    def verifies(
        self, stage: StageCommitment, expected_summary_sha256: str,
    ) -> bool:
        if type(stage) is not StageCommitment:
            return False
        expected_summary = (
            f"Experiment {stage.experiment} complete: "
            f"{stage.expected_checks} PASS, 0 FAIL"
        )
        expected_sentinel = (
            f"work={self.work};experiment={self.experiment};"
            f"report={self.report_digest};summary={self.summary_sha256}\n"
        )
        return _fails_closed(lambda: (
            type(self.work) is int
            and type(self.experiment) is int
            and type(self.sequential_index) is int
            and self.work == stage.work
            and self.experiment == stage.experiment
            and self.sequential_index == self.work - 109
            and self.cache_root_token
                == f"work{self.work}-exp{self.experiment}-cold"
            and type(self.exit_code) is int
            and self.exit_code == 0
            and type(self.pass_count) is int
            and self.pass_count == stage.expected_checks
            and self.summary_line == expected_summary
            and self.summary_sha256 == expected_summary_sha256
            and self.summary_sha256
                == hashlib.sha256((self.summary_line + "\n").encode()).hexdigest()
            and self.report_digest == stage.report_digest
            and all(
                type(value) is str and len(value) == 64
                for value in (
                    self.sentinel_sha256,
                    self.stdout_sha256,
                    self.stderr_sha256,
                )
            )
            and self.sentinel_sha256
                == hashlib.sha256(expected_sentinel.encode()).hexdigest()
            and self.clean_python_cache is True
            and self.clean_xdg_cache is True
            and self.clean_tmp is True
            and self.observation_digest == _sha256(self.canonical_payload)
        ))


@dataclass(frozen=True)
class LineageReplayCertificate:
    """Integrity of reported observations, never proof of process execution.

    ``exp131`` owns the raw transcripts and cache-root filesystem evidence.
    This serializable value deliberately keeps both execution-proof flags
    false so that reconstructing its public hashes cannot impersonate a run.
    """

    manifest_digest: str
    observations: tuple[LineageReplayObservation, ...]
    total_checks: int
    stage_order: tuple[int, ...]
    each_stage_executed_once: bool
    sequential_execution: bool
    distinct_clean_roots: bool
    all_exit_zero: bool
    live_subprocess_claim: bool
    serialized_certificate_proves_process_execution: bool
    replay_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work116-lineage-replay-certificate-v1",
            self.manifest_digest,
            tuple(row.observation_digest for row in self.observations),
            self.total_checks,
            self.stage_order,
            self.each_stage_executed_once,
            self.sequential_execution,
            self.distinct_clean_roots,
            self.all_exit_zero,
            self.live_subprocess_claim,
            self.serialized_certificate_proves_process_execution,
        )

    def verifies(self, manifest: Audit6StaticManifest) -> bool:
        if (
            type(manifest) is not Audit6StaticManifest
            or not manifest.verifies()
            or type(self.observations) is not tuple
            or len(self.observations) != 7
            or any(
                type(row) is not LineageReplayObservation
                for row in self.observations
            )
            or type(self.stage_order) is not tuple
        ):
            return False
        roots = tuple(row.cache_root_token for row in self.observations)
        return _fails_closed(lambda: (
            self.manifest_digest == manifest.manifest_digest
            and all(
                row.verifies(stage, summary_hash)
                for row, stage, summary_hash in zip(
                    self.observations, manifest.stages, _SUMMARY_HASHES
                )
            )
            and type(self.total_checks) is int
            and self.total_checks
                == sum(row.pass_count for row in self.observations)
                == manifest.total_predecessor_checks == 907
            and _exact_payload_equal(
                self.stage_order, tuple(range(109, 116))
            )
            and self.stage_order
                == tuple(row.work for row in self.observations)
            and self.each_stage_executed_once is True
            and len(set(self.stage_order)) == 7
            and self.sequential_execution is True
            and tuple(row.sequential_index for row in self.observations)
                == tuple(range(7))
            and self.distinct_clean_roots is True
            and len(set(roots)) == 7
            and self.all_exit_zero is True
            and all(row.exit_code == 0 for row in self.observations)
            and self.live_subprocess_claim is False
            and self.serialized_certificate_proves_process_execution is False
            and self.replay_digest == _sha256(self.canonical_payload)
        ))


def build_lineage_replay_certificate(
    observations: tuple[LineageReplayObservation, ...],
    manifest: Audit6StaticManifest | None = None,
) -> LineageReplayCertificate:
    if manifest is None:
        manifest = build_audit6_static_manifest()
    if (
        type(manifest) is not Audit6StaticManifest
        or not manifest.verifies()
        or type(observations) is not tuple
        or len(observations) != 7
        or any(type(row) is not LineageReplayObservation for row in observations)
    ):
        raise TypeError("lineage replay needs seven exact runner observations")
    provisional = LineageReplayCertificate(
        manifest.manifest_digest,
        observations,
        sum(row.pass_count for row in observations),
        tuple(row.work for row in observations),
        True,
        True,
        len({row.cache_root_token for row in observations}) == 7,
        all(row.exit_code == 0 for row in observations),
        False,
        False,
        "",
    )
    result = replace(
        provisional, replay_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies(manifest):
        raise AssertionError("the Audit-6 lineage replay certificate failed")
    return result
