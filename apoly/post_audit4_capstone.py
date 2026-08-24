"""Post-Audit-4 successor campaign capstone (Work 108).

This module closes the exact Work-99--107 campaign without changing the
signed Audit-4 ancestry.  It binds three logically separate kinds of
evidence:

* the byte-exact predecessor baseline already frozen by Work 99;
* fresh canonical reports, successor theory/ledger surfaces, and two-lane
  local review records for Works 99--107; and
* sequential clean-cache execution of exp114 through exp122.

The replay runner deliberately uses one external cache tree per experiment.
It never nests or parallelizes the exhaustive Work-101 census.  A replay
certificate compares the parsed one-line summary and a deterministic
certificate digest against constants fixed before the capstone run.

The review bundle is candid about its independence boundary: two different
local evidence projections were used, but no external human signature is
asserted.  The capstone checks that statement rather than upgrading it.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
import hashlib
import importlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from typing import Callable


__all__ = [
    "AUDIT4_BASELINE_DIGEST",
    "CAMPAIGN_CONTRACT_DIGEST",
    "SUCCESSOR_PRESENTATION_IDENTIFIER",
    "SUCCESSOR_PRESENTATION_DIGEST",
    "THEORY2_SHA256",
    "LEDGER2_SHA256",
    "REVIEWS_SHA256",
    "StageSpec",
    "STAGE_SPECS",
    "AncestryAttestation",
    "ArtifactManifestAttestation",
    "SuccessorSurfaceAttestation",
    "ReviewBundleAttestation",
    "StageReportAttestation",
    "PostAudit4CapstoneStructure",
    "ReplayObservation",
    "ReplayCertificate",
    "PostAudit4Capstone",
    "build_ancestry_attestation",
    "build_artifact_manifest_attestation",
    "build_successor_surface_attestation",
    "build_review_bundle_attestation",
    "build_stage_report_attestations",
    "build_post_audit4_capstone_structure",
    "replay_predecessor_gates",
    "assemble_post_audit4_capstone",
    "build_post_audit4_capstone",
    "verify_shared_completion_surfaces",
    "forge_stage_digest",
    "forge_theory_hash",
    "forge_review_independence",
    "forge_replay_summary",
    "forge_campaign_completion",
]


ROOT = Path(__file__).resolve().parents[1]

AUDIT4_BASELINE_DIGEST = (
    "9734fa88100570df645cac14b1fe33969a5599178d8cfcc2a25c02617ef26317"
)
CAMPAIGN_CONTRACT_DIGEST = (
    "a8c6eccdb7b48d21bacd48568c4c89941b84687b048f7a8760c34909448c40a3"
)
SUCCESSOR_PRESENTATION_IDENTIFIER = (
    "M_total/post-audit4/tetra-zero/v2/candidate-0011"
)
SUCCESSOR_PRESENTATION_DIGEST = (
    "08c5ea34197f7db0c62c3142b412ed636c46dd532e120aed8be9ea8844b6eca1"
)
THEORY2_SHA256 = (
    "afcfdcb6eef1c508b46120490207d91dace2897de29486b71065170abf292588"
)
LEDGER2_SHA256 = (
    "31f30b7debfc7aca147acb71108984c0da5af7526043d16cbea6c07c6d891ee2"
)
REVIEWS_SHA256 = (
    "058de8a5187aeebf62973148b5deba90be4edf81197a0e21659d69176294facf"
)


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _file_sha256(path: str | Path) -> str:
    target = Path(path)
    if not target.is_absolute():
        target = ROOT / target
    return hashlib.sha256(target.read_bytes()).hexdigest()


def _valid_digest(value: object) -> bool:
    return (
        type(value) is str
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value)
    )


@dataclass(frozen=True, order=True)
class StageSpec:
    work: int
    experiment: int
    module: str
    builder: str
    digest_attribute: str
    production_path: str
    experiment_path: str
    work_log_path: str
    production_sha256: str
    experiment_sha256: str
    work_log_sha256: str
    report_digest: str
    expected_checks: int
    summary_sha256: str
    replay_certificate_digest: str

    @property
    def expected_summary(self) -> str:
        return f"SUMMARY: {self.expected_checks} PASS, 0 FAIL"

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.work,
            self.experiment,
            self.module,
            self.builder,
            self.digest_attribute,
            self.production_path,
            self.experiment_path,
            self.work_log_path,
            self.production_sha256,
            self.experiment_sha256,
            self.work_log_sha256,
            self.report_digest,
            self.expected_checks,
            self.summary_sha256,
            self.replay_certificate_digest,
        )

    def verifies(self) -> bool:
        try:
            summary_hash = hashlib.sha256(
                (self.expected_summary + "\n").encode("utf-8")
            ).hexdigest()
            replay_payload = (
                self.experiment,
                self.expected_summary,
                summary_hash,
                self.report_digest,
                self.production_sha256,
                self.experiment_sha256,
            )
            return (
                type(self.work) is int
                and 99 <= self.work <= 107
                and self.experiment == self.work + 15
                and self.module.startswith("apoly.")
                and all(
                    type(value) is str and value
                    for value in (
                        self.builder,
                        self.digest_attribute,
                        self.production_path,
                        self.experiment_path,
                        self.work_log_path,
                    )
                )
                and self.production_path
                == "apoly/" + self.module.removeprefix("apoly.") + ".py"
                and self.experiment_path.startswith(
                    f"experiments/exp{self.experiment}_"
                )
                and self.work_log_path == f"work-{self.work}.md"
                and all(
                    _valid_digest(value)
                    for value in (
                        self.production_sha256,
                        self.experiment_sha256,
                        self.work_log_sha256,
                        self.report_digest,
                        self.summary_sha256,
                        self.replay_certificate_digest,
                    )
                )
                and type(self.expected_checks) is int
                and self.expected_checks > 0
                and summary_hash == self.summary_sha256
                and _sha256(replay_payload) == self.replay_certificate_digest
            )
        except (TypeError, ValueError, AttributeError):
            return False

    def verifies_files(self) -> bool:
        try:
            return (
                self.verifies()
                and _file_sha256(self.production_path) == self.production_sha256
                and _file_sha256(self.experiment_path) == self.experiment_sha256
                and _file_sha256(self.work_log_path) == self.work_log_sha256
            )
        except OSError:
            return False


_STAGE_ROWS = (
    (99, 114, "apoly.post_audit4_contracts", "build_post_audit4_contract", "contract_digest", "apoly/post_audit4_contracts.py", "experiments/exp114_post_audit4_contracts.py", "work-99.md", "4782cd92a45b97b81b57412a8e0d217f717546397d00762f54c9f2906e4478f4", "1d5ef05b07cf75b6e68155143c5c03332579d18c0e63d547c2ce44edf2883ba6", "05efbd9a2412a33dcc71dc3b1afbf30e45ac29965620f334ebea9d576791786c", "a8c6eccdb7b48d21bacd48568c4c89941b84687b048f7a8760c34909448c40a3", 70, "d52f17913f3086d208a3e40134816a25d67037ef6cddb4e79e112afd89831e6d", "4fc280661a3aab045d9c8e6840ebf4536f1b1778338bc98a1f016b548d4a9500"),
    (100, 115, "apoly.tetra_generator_validation", "build_atomic_generator_validation", "report_digest", "apoly/tetra_generator_validation.py", "experiments/exp115_tetra_generator_validation.py", "work-100.md", "ad5e6ef5b62e5e16ae85703ba4ec31fc3f35658f5094c1a675ece74e3560a880", "9aa9adef421a66a9b51b5c405df5af293d27eec81836fea2157962c8f2640bd3", "c4db000fe47c0256fd0b1120a3a8d4d5a3206e970c11999c5181c41752217d9b", "d5fc7583ad17eced3a692b7ea8c302da65c4d2e3edee95eb243f34306d9637e3", 62, "1f2a3a445121835f669b067d8e875e97e9d4d90ae4948ed3e2b1539e2f445536", "5d6b46ea47cb0b8632374e8672c2a5593a2b6f5773f1fb1353f6a46f8594f0b5"),
    (101, 116, "apoly.minimal_generator_search", "build_minimal_generator_search", "report_digest", "apoly/minimal_generator_search.py", "experiments/exp116_minimal_generator_search.py", "work-101.md", "742b010a2728f1911ec03b720a0a976db4d6536241c65d0ac0f6e1b55803f4f0", "28a2200580fae4c613a9148982ef4a60f18254b3425ee9412e1e280f6a34071e", "1eb6d49249cc5cb12cdf0b70de821447bfc3c6af3af2db4481746f4b61cadcd5", "10cb5387f80680224cf6df2e7b081dd2d9acce03c934b259d6a0d08ee8671425", 56, "b4bc5938579aedc4e843453429aa0a0844786fb26189179a4831b7a5680ddd9c", "c1f00569900ca487a119389e36134dd14f8ebcef410768a64fb8a775052665f1"),
    (102, 117, "apoly.versioned_geometric_presentation", "build_versioned_presentation_report", "report_digest", "apoly/versioned_geometric_presentation.py", "experiments/exp117_versioned_geometric_presentation.py", "work-102.md", "ab281b689f158af72f943dada0db9ba8a9bf151f5a17c0787c41d51c775a5580", "3ea7d5e282d24d12cee00efa427ff6ffe4b9e2d0cb3c5e2409c75ce264660c09", "a9d8f42a9be73c92b57ba8a44410abefc2346898b40947e0a2813f442c199ecd", "05ae97166ca72370b358e429a05f3a7f7f606a0373c403000c6e313e54663eae", 71, "03dfd484b65df1c307be5f161321304e82960df32845c851bb4e22d3f7305057", "cf998bcdffb46f3aac17111819fc25b0ab912420e1fea3259cb91413d56a4318"),
    (103, 118, "apoly.versioned_geometric_normalization", "build_versioned_normalization_report", "report_digest", "apoly/versioned_geometric_normalization.py", "experiments/exp118_versioned_geometric_normalization.py", "work-103.md", "726376d00136806a202132b1837d4862c9065db9a19a8ff2ca5ef9e05dd4fad7", "3d1b52c7f110dcc557cb28b1943c932fbad3e65fe686a03a740f9627734344e4", "a6e332daeadcf08d234a759d58506bf7867dd4069ab6900854fe5280707c82df", "93ee69b8f9b475d521ae58520bad56e398416cf1813f823680d9b8333cde34e9", 68, "b4ab0cc2d4df745243183ab7378594bd2e6ba8d49699d0bcdc5bb352196dc73e", "30d3ab899a2c0701037e2265cb10522b642cdbe653a2d871d1f2928a76f70d1c"),
    (104, 119, "apoly.versioned_kernel_classification", "build_versioned_kernel_classification", "report_digest", "apoly/versioned_kernel_classification.py", "experiments/exp119_versioned_kernel_classification.py", "work-104.md", "ba32e484d6ed41d4d7782dbddcdfe07297300440643f25ae5fb5b6c3fed83aae", "e3c880d7785c4991862a4ae78db786585b6bc1d4549fa9f575561512153cbb9a", "16dbff3ab6c7a8f4104b60bf72031fa1b50b01a20465ece645573dc5c63e3110", "2cf6f0ec17d9c8da01156c7a16672dab84f923e36dfe19a97dfa71403ac078b8", 77, "f7175ca02664bb1ec4cefe31e9f92915588d10f7eb8255cfdaed05ecbf015d33", "6525f0d365a9fcd5971fdea937beddae0b6f3694aefd50e78e99a2fdbf90c4a3"),
    (105, 120, "apoly.versioned_kernel_paths", "build_versioned_kernel_path_report", "report_digest", "apoly/versioned_kernel_paths.py", "experiments/exp120_versioned_kernel_paths.py", "work-105.md", "6e9276bc408f61c1cf732124a09c0d59737486075fdc7c48f77e5b970e5a7b7b", "e799f757545bfee50bfdcf17487473158e110d3859aae20e47853ee29e15f8c6", "46f24f62c1e6215f28942e2fc127c3e7204a2fae181be74c049652058a3885a4", "8502c05183b1df2435f1afebbecbf0505b0a022e42f30ab423333d005687e6f0", 80, "b18d6c3275066da7dd0cc08f374e79d3f1ce2f9ff00c0e0cf6ed0ca2893a12fd", "effccb4685595625e7cd152fb624dae2a0cffefe113de37867746f540dc4cd2c"),
    (106, 121, "apoly.versioned_geometric_coherence", "build_versioned_geometric_coherence_report", "report_digest", "apoly/versioned_geometric_coherence.py", "experiments/exp121_versioned_geometric_coherence.py", "work-106.md", "54f9e813b99e91e9c215990166795f321acec77484a865669fe5dcfe57d6cb3b", "a90c1656380c1f2e89fcc1eb691878ffc6f992bc447b65d6b6afc68f57d64ea2", "ca83b853704addcd988e2b3169ca0b16a99b8c07246d6a2d83c080ce9e0820d9", "564b2f33badffe5e7cd027ccbbc6e00aa19de9fa436f3e95d9679036ef8cfca8", 94, "7510dadb866a4388536249bbb7b9ae23e14df2827020c1fea441ba2e585a3542", "0774d44362bda20eb7df43d05c028da887fbd1d3bc60ac48f1aad06a88362779"),
    (107, 122, "apoly.versioned_geometric_uapoly", "build_versioned_geometric_uapoly_report", "report_digest", "apoly/versioned_geometric_uapoly.py", "experiments/exp122_versioned_geometric_uapoly.py", "work-107.md", "56d66eb63cf040e84fa6d4a9607fcdcca0e3a493f31e68a2b1e88071c1fce14c", "a441f64ba4c8fd5d0bdc6a4a4083cdac67cf78374e953cb361ac76e608c48bb2", "b6e2496910c91a787fedf418a3dde635b1fc4c6e84a9b0f66a7402fde279d3b1", "9d13a884cadb707d40ad8648694364231e5d532fde846888d12bb560494235e1", 101, "992116998d08d6b77f969cf1540690ed6f255320ccdbac69c16680405f51e5f2", "637730fa1a0bf902b1b726caef5146f09ad4ced7dca24b59a4b90d9ec62d6c23"),
)

STAGE_SPECS = tuple(StageSpec(*row) for row in _STAGE_ROWS)


@dataclass(frozen=True)
class AncestryAttestation:
    commit: str
    presentation: str
    presentation_digest: str
    baseline_digest: str
    frozen_artifact_count: int
    exact_artifact_count: int
    prefix_artifact_count: int
    all_artifacts_verified: bool
    attestation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.commit,
            self.presentation,
            self.presentation_digest,
            self.baseline_digest,
            self.frozen_artifact_count,
            self.exact_artifact_count,
            self.prefix_artifact_count,
            self.all_artifacts_verified,
        )

    def verifies(self) -> bool:
        try:
            from . import post_audit4_contracts as pc

            baseline = pc.build_frozen_audit4_baseline()
            modes = tuple(row.mode.value for row in baseline.artifacts)
            return (
                baseline.verifies()
                and self.commit == baseline.commit == "e573d89"
                and self.presentation == baseline.accepted_presentation
                == "M_total/Work85/v1"
                and self.presentation_digest == baseline.work85_total_digest
                == "9c038e4f46702668735c22832a17e3d56844d2ab2ae570e46077dc1cd105eac8"
                and self.baseline_digest == baseline.baseline_digest
                == AUDIT4_BASELINE_DIGEST
                and self.frozen_artifact_count == len(baseline.artifacts) == 15
                and self.exact_artifact_count == modes.count("exact") == 13
                and self.prefix_artifact_count == modes.count("prefix") == 2
                and self.all_artifacts_verified is True
                and self.attestation_digest == _sha256(self.canonical_payload)
            )
        except (TypeError, ValueError, AssertionError, OSError, ImportError):
            return False


def build_ancestry_attestation() -> AncestryAttestation:
    from . import post_audit4_contracts as pc

    baseline = pc.build_frozen_audit4_baseline()
    if not baseline.verifies():
        raise AssertionError("the frozen Audit-4 ancestry no longer verifies")
    modes = tuple(row.mode.value for row in baseline.artifacts)
    provisional = AncestryAttestation(
        baseline.commit,
        baseline.accepted_presentation,
        baseline.work85_total_digest,
        baseline.baseline_digest,
        len(baseline.artifacts),
        modes.count("exact"),
        modes.count("prefix"),
        True,
        "",
    )
    result = replace(
        provisional, attestation_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the ancestry attestation failed self-verification")
    return result


@dataclass(frozen=True)
class ArtifactManifestAttestation:
    works: tuple[int, ...]
    production_hashes: tuple[str, ...]
    experiment_hashes: tuple[str, ...]
    work_log_hashes: tuple[str, ...]
    artifact_count: int
    manifest_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.works,
            self.production_hashes,
            self.experiment_hashes,
            self.work_log_hashes,
            self.artifact_count,
        )

    def verifies(self) -> bool:
        try:
            return (
                len(STAGE_SPECS) == 9
                and all(spec.verifies_files() for spec in STAGE_SPECS)
                and self.works == tuple(spec.work for spec in STAGE_SPECS)
                == tuple(range(99, 108))
                and self.production_hashes
                == tuple(spec.production_sha256 for spec in STAGE_SPECS)
                and self.experiment_hashes
                == tuple(spec.experiment_sha256 for spec in STAGE_SPECS)
                and self.work_log_hashes
                == tuple(spec.work_log_sha256 for spec in STAGE_SPECS)
                and self.artifact_count == 27
                and self.manifest_digest == _sha256(self.canonical_payload)
            )
        except OSError:
            return False


def build_artifact_manifest_attestation() -> ArtifactManifestAttestation:
    provisional = ArtifactManifestAttestation(
        tuple(spec.work for spec in STAGE_SPECS),
        tuple(spec.production_sha256 for spec in STAGE_SPECS),
        tuple(spec.experiment_sha256 for spec in STAGE_SPECS),
        tuple(spec.work_log_sha256 for spec in STAGE_SPECS),
        27,
        "",
    )
    result = replace(
        provisional, manifest_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-99--107 artifact manifest failed")
    return result


_LEDGER_ROWS = (
    ("audit5.finite-candidate-contract", 99, "computed", STAGE_SPECS[0].report_digest),
    ("audit5.atomic-generator-soundness", 100, "proved", STAGE_SPECS[1].report_digest),
    ("audit5.minimum-reconnecting-subset", 101, "proved", STAGE_SPECS[2].report_digest),
    ("geometry.mtotal-v2-selected", 102, "definition", STAGE_SPECS[3].report_digest),
    ("geometry.k0-normalization-v2", 103, "proved", STAGE_SPECS[4].report_digest),
    ("geometry.universal-normalization-v2", 103, "refuted", STAGE_SPECS[4].report_digest),
    ("geometry.semantic-kernel-v2", 104, "refuted", STAGE_SPECS[5].report_digest),
    ("geometry.k0-distance-v2", 105, "proved", STAGE_SPECS[6].report_digest),
    ("rewrite.double-coherence-v2", 106, "open", STAGE_SPECS[7].report_digest),
    ("rewrite.globular-coherence-v2", 106, "open", STAGE_SPECS[7].report_digest),
    ("rewrite.fdt-v2", 106, "open", STAGE_SPECS[7].report_digest),
    ("category.geometric-uapoly-v2", 107, "refuted", STAGE_SPECS[8].report_digest),
)

_THEORY_REQUIRED = (
    "M_total/post-audit4/tetra-zero/v2/candidate-0011",
    "The minimum successful cardinality in the frozen universe is two",
    "Exact K0 normalization is proved for `v2`",
    "negative-for-Mtotal-v2",
    "distance_Mtotal/v2(K0,G(empty))=2",
    "double coherence       OPEN",
    "globular coherence     OPEN",
    "finite derivation type OPEN",
    "surjective onto its implemented",
    "It does not make `theory-1.md` globally",
)


@dataclass(frozen=True)
class SuccessorSurfaceAttestation:
    theory_sha256: str
    ledger_sha256: str
    theory_required_fragments: tuple[str, ...]
    ledger_rows: tuple[tuple[str, int, str, str], ...]
    open_debts: tuple[str, ...]
    surface_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.theory_sha256,
            self.ledger_sha256,
            self.theory_required_fragments,
            self.ledger_rows,
            self.open_debts,
        )

    def verifies(self) -> bool:
        try:
            theory = (ROOT / "theory-2.md").read_text(encoding="utf-8")
            ledger = json.loads(
                (ROOT / "theorem-ledger-2.json").read_text(encoding="utf-8")
            )
            rows = tuple(
                (row["id"], row["work"], row["status"], row["report_digest"])
                for row in ledger["records"]
            )
            return (
                self.theory_sha256 == _file_sha256("theory-2.md")
                == THEORY2_SHA256
                and self.ledger_sha256 == _file_sha256("theorem-ledger-2.json")
                == LEDGER2_SHA256
                and self.theory_required_fragments == _THEORY_REQUIRED
                and all(fragment in theory for fragment in self.theory_required_fragments)
                and "globally complete for theory-1.md" not in theory
                and ledger["schema_version"] == 2
                and ledger["updated_after_work"] == 108
                and ledger["campaign"]
                == "post-audit4-minimal-generator-campaign/v1"
                and ledger["ancestry"]["commit"] == "e573d89"
                and ledger["ancestry"]["baseline_digest"]
                == AUDIT4_BASELINE_DIGEST
                and ledger["ancestry"]["mutation_permitted"] is False
                and ledger["successor"]["presentation"]
                == SUCCESSOR_PRESENTATION_IDENTIFIER
                and ledger["successor"]["presentation_digest"]
                == SUCCESSOR_PRESENTATION_DIGEST
                and rows == self.ledger_rows == _LEDGER_ROWS
                and self.open_debts == tuple(ledger["open_debts"])
                and len(self.open_debts) == 5
                and self.surface_digest == _sha256(self.canonical_payload)
            )
        except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError):
            return False


def build_successor_surface_attestation() -> SuccessorSurfaceAttestation:
    ledger = json.loads(
        (ROOT / "theorem-ledger-2.json").read_text(encoding="utf-8")
    )
    provisional = SuccessorSurfaceAttestation(
        _file_sha256("theory-2.md"),
        _file_sha256("theorem-ledger-2.json"),
        _THEORY_REQUIRED,
        tuple(
            (row["id"], row["work"], row["status"], row["report_digest"])
            for row in ledger["records"]
        ),
        tuple(ledger["open_debts"]),
        "",
    )
    result = replace(
        provisional, surface_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the successor theory/ledger surface failed")
    return result


@dataclass(frozen=True)
class ReviewBundleAttestation:
    raw_sha256: str
    review_kind: str
    external_human_signature_asserted: bool
    works: tuple[int, ...]
    lane_a_verdicts: tuple[str, ...]
    lane_b_verdicts: tuple[str, ...]
    semantic_digest: str
    attestation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.raw_sha256,
            self.review_kind,
            self.external_human_signature_asserted,
            self.works,
            self.lane_a_verdicts,
            self.lane_b_verdicts,
            self.semantic_digest,
        )

    def verifies(self) -> bool:
        try:
            payload = json.loads(
                (ROOT / "audit-5-reviews.json").read_text(encoding="utf-8")
            )
            model = payload["review_model"]
            records = payload["records"]
            semantic_digest = _sha256(payload)
            if len(records) != len(STAGE_SPECS):
                return False
            for record, spec in zip(records, STAGE_SPECS):
                if (
                    record["work"] != spec.work
                    or record["experiment"] != spec.experiment
                    or record["production"] != spec.production_path
                    or record["production_sha256"] != spec.production_sha256
                    or record["experiment_sha256"] != spec.experiment_sha256
                    or record["work_log_sha256"] != spec.work_log_sha256
                    or record["report_digest"] != spec.report_digest
                    or record["summary"] != spec.expected_summary
                    or record["summary_sha256"] != spec.summary_sha256
                    or not record["lane_a_verdict"].startswith("pass:")
                    or not record["lane_b_verdict"].startswith("pass:")
                ):
                    return False
            return (
                payload["schema_version"] == 1
                and payload["campaign"]
                == "post-audit4-minimal-generator-campaign/v1"
                and self.raw_sha256 == _file_sha256("audit-5-reviews.json")
                == REVIEWS_SHA256
                and self.review_kind == model["kind"]
                == "two-lane-independent-local-reconstruction"
                and self.external_human_signature_asserted
                is model["external_human_signature_asserted"]
                is False
                and "computational independence" in model["independence_boundary"]
                and "not organizational or external-human independence"
                in model["independence_boundary"]
                and self.works == tuple(record["work"] for record in records)
                == tuple(range(99, 108))
                and self.lane_a_verdicts
                == tuple(record["lane_a_verdict"] for record in records)
                and self.lane_b_verdicts
                == tuple(record["lane_b_verdict"] for record in records)
                and self.semantic_digest == semantic_digest
                and self.attestation_digest == _sha256(self.canonical_payload)
            )
        except (OSError, KeyError, TypeError, ValueError, json.JSONDecodeError):
            return False


def build_review_bundle_attestation() -> ReviewBundleAttestation:
    payload = json.loads(
        (ROOT / "audit-5-reviews.json").read_text(encoding="utf-8")
    )
    model = payload["review_model"]
    records = payload["records"]
    provisional = ReviewBundleAttestation(
        _file_sha256("audit-5-reviews.json"),
        model["kind"],
        model["external_human_signature_asserted"],
        tuple(record["work"] for record in records),
        tuple(record["lane_a_verdict"] for record in records),
        tuple(record["lane_b_verdict"] for record in records),
        _sha256(payload),
        "",
    )
    result = replace(
        provisional, attestation_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the two-lane review bundle failed")
    return result


@dataclass(frozen=True)
class StageReportAttestation:
    work: int
    experiment: int
    report_digest: str
    report_verifies: bool
    source_sha256: str
    attestation_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.work,
            self.experiment,
            self.report_digest,
            self.report_verifies,
            self.source_sha256,
        )

    def verifies(self) -> bool:
        try:
            spec = STAGE_SPECS[self.work - 99]
            return (
                spec.work == self.work
                and spec.experiment == self.experiment
                and self.report_digest == spec.report_digest
                and self.report_verifies is True
                and self.source_sha256 == spec.production_sha256
                == _file_sha256(spec.production_path)
                and self.attestation_digest == _sha256(self.canonical_payload)
            )
        except (IndexError, OSError):
            return False


def build_stage_report_attestations(
    progress: Callable[[str], None] | None = None,
) -> tuple[StageReportAttestation, ...]:
    rows: list[StageReportAttestation] = []
    for spec in STAGE_SPECS:
        if progress is not None:
            progress(f"[structure] rebuilding Work {spec.work} canonical report")
        module = importlib.import_module(spec.module)
        builder = getattr(module, spec.builder)
        report = builder()
        report_verifies = report.verifies()
        digest = getattr(report, spec.digest_attribute)
        provisional = StageReportAttestation(
            spec.work,
            spec.experiment,
            digest,
            report_verifies,
            _file_sha256(spec.production_path),
            "",
        )
        result = replace(
            provisional, attestation_digest=_sha256(provisional.canonical_payload)
        )
        if not result.verifies():
            raise AssertionError(
                f"the canonical Work-{spec.work} report did not match its commitment"
            )
        rows.append(result)
    return tuple(rows)


_NONCLAIMS = (
    "finite-universe minimality is not minimality over every finite local presentation",
    "K0 reconnection does not prove universal geometric normalization",
    "O0 nonconnectivity is a selected-v2 result, not an all-localities impossibility theorem",
    "finite computadicity does not prove convergence, double coherence, globular coherence, or FDT",
    "surjectivity onto im(Phi) does not imply component-map injectivity",
    "the frozen Audit-4 presentation, theorem ledger, reviews, and theory surface are unchanged",
    "the review bundle asserts computational lanes and no external human signature",
)


@dataclass(frozen=True)
class PostAudit4CapstoneStructure:
    ancestry: AncestryAttestation
    artifacts: ArtifactManifestAttestation
    surfaces: SuccessorSurfaceAttestation
    reviews: ReviewBundleAttestation
    stage_reports: tuple[StageReportAttestation, ...]
    presentation_identifier: str
    presentation_digest: str
    dispositions: tuple[tuple[str, str], ...]
    nonclaims: tuple[str, ...]
    structural_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.ancestry.attestation_digest,
            self.artifacts.manifest_digest,
            self.surfaces.surface_digest,
            self.reviews.attestation_digest,
            tuple(row.attestation_digest for row in self.stage_reports),
            self.presentation_identifier,
            self.presentation_digest,
            self.dispositions,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        return (
            self.ancestry.verifies()
            and self.artifacts.verifies()
            and self.surfaces.verifies()
            and self.reviews.verifies()
            and len(self.stage_reports) == 9
            and all(row.verifies() for row in self.stage_reports)
            and tuple(row.work for row in self.stage_reports)
            == tuple(range(99, 108))
            and self.presentation_identifier == SUCCESSOR_PRESENTATION_IDENTIFIER
            and self.presentation_digest == SUCCESSOR_PRESENTATION_DIGEST
            and self.dispositions == tuple(
                (identifier, status) for identifier, _, status, _ in _LEDGER_ROWS
            )
            and self.nonclaims == _NONCLAIMS
            and self.structural_digest == _sha256(self.canonical_payload)
        )


def build_post_audit4_capstone_structure(
    progress: Callable[[str], None] | None = None,
) -> PostAudit4CapstoneStructure:
    from . import post_audit4_contracts as pc

    contract = pc.build_post_audit4_contract()
    if (
        not contract.verifies()
        or contract.contract_digest != CAMPAIGN_CONTRACT_DIGEST
        or tuple(stage.work for stage in contract.stages) != tuple(range(99, 109))
    ):
        raise AssertionError("the governing Work-99 contract failed")
    provisional = PostAudit4CapstoneStructure(
        build_ancestry_attestation(),
        build_artifact_manifest_attestation(),
        build_successor_surface_attestation(),
        build_review_bundle_attestation(),
        build_stage_report_attestations(progress),
        SUCCESSOR_PRESENTATION_IDENTIFIER,
        SUCCESSOR_PRESENTATION_DIGEST,
        tuple((identifier, status) for identifier, _, status, _ in _LEDGER_ROWS),
        _NONCLAIMS,
        "",
    )
    result = replace(
        provisional, structural_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-108 structural capstone failed")
    return result


_REPLAY_ENVIRONMENT = (
    ("PYTHONDONTWRITEBYTECODE", "1"),
    ("PYTHONHASHSEED", "0"),
    ("PYTHONPYCACHEPREFIX", "unique-external-root/pycache"),
    ("TMPDIR", "unique-external-root/tmp"),
    ("XDG_CACHE_HOME", "unique-external-root/xdg"),
)


@dataclass(frozen=True)
class ReplayObservation:
    work: int
    experiment: int
    external_cache_token: str
    fresh_cache_created: bool
    returncode: int
    parsed_summary: str
    summary_sha256: str
    stdout_sha256: str
    stderr_sha256: str
    report_digest: str
    production_sha256: str
    experiment_sha256: str
    certificate_digest: str

    @property
    def certificate_payload(self) -> tuple[object, ...]:
        return (
            self.experiment,
            self.parsed_summary,
            self.summary_sha256,
            self.report_digest,
            self.production_sha256,
            self.experiment_sha256,
        )

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.work,
            self.experiment,
            self.external_cache_token,
            self.fresh_cache_created,
            self.returncode,
            self.parsed_summary,
            self.summary_sha256,
            self.stdout_sha256,
            self.stderr_sha256,
            self.report_digest,
            self.production_sha256,
            self.experiment_sha256,
            self.certificate_digest,
        )

    def verifies(self) -> bool:
        try:
            spec = STAGE_SPECS[self.work - 99]
            return (
                self.work == spec.work
                and self.experiment == spec.experiment
                and self.external_cache_token
                == f"external-clean-cache/exp{spec.experiment}"
                and self.fresh_cache_created is True
                and self.returncode == 0
                and self.parsed_summary == spec.expected_summary
                and self.summary_sha256 == spec.summary_sha256
                and _valid_digest(self.stdout_sha256)
                and _valid_digest(self.stderr_sha256)
                and self.report_digest == spec.report_digest
                and self.production_sha256 == spec.production_sha256
                == _file_sha256(spec.production_path)
                and self.experiment_sha256 == spec.experiment_sha256
                == _file_sha256(spec.experiment_path)
                and self.certificate_digest
                == _sha256(self.certificate_payload)
                == spec.replay_certificate_digest
            )
        except (IndexError, OSError):
            return False


@dataclass(frozen=True)
class ReplayCertificate:
    environment_contract: tuple[tuple[str, str], ...]
    observations: tuple[ReplayObservation, ...]
    sequential: bool
    distinct_external_cache_roots: bool
    expected_total_checks: int
    suite_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.environment_contract,
            tuple(row.canonical_payload for row in self.observations),
            self.sequential,
            self.distinct_external_cache_roots,
            self.expected_total_checks,
        )

    def verifies(self) -> bool:
        return (
            self.environment_contract == _REPLAY_ENVIRONMENT
            and len(self.observations) == len(STAGE_SPECS) == 9
            and all(row.verifies() for row in self.observations)
            and tuple(row.experiment for row in self.observations)
            == tuple(range(114, 123))
            and len({row.external_cache_token for row in self.observations}) == 9
            and self.sequential is True
            and self.distinct_external_cache_roots is True
            and self.expected_total_checks
            == sum(spec.expected_checks for spec in STAGE_SPECS)
            == 679
            and self.suite_digest == _sha256(self.canonical_payload)
        )


def _run_one_gate(spec: StageSpec, cache_root: Path) -> ReplayObservation:
    if any(cache_root.iterdir()):
        raise AssertionError("a replay cache root was not fresh")
    pycache = cache_root / "pycache"
    tmp = cache_root / "tmp"
    xdg = cache_root / "xdg"
    pycache.mkdir()
    tmp.mkdir()
    xdg.mkdir()
    environment = os.environ.copy()
    environment.update(
        {
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONHASHSEED": "0",
            "PYTHONPYCACHEPREFIX": str(pycache),
            "TMPDIR": str(tmp),
            "XDG_CACHE_HOME": str(xdg),
        }
    )
    completed = subprocess.run(
        [sys.executable, str(ROOT / spec.experiment_path)],
        cwd=ROOT,
        env=environment,
        text=True,
        capture_output=True,
        timeout=1800,
        check=False,
    )
    matches = re.findall(
        r"^SUMMARY: ([0-9]+) PASS, ([0-9]+) FAIL$",
        completed.stdout,
        flags=re.MULTILINE,
    )
    if completed.returncode != 0 or len(matches) != 1:
        tail = "\n".join((completed.stdout + completed.stderr).splitlines()[-30:])
        raise AssertionError(
            f"exp{spec.experiment} replay failed or had a nonunique summary:\n{tail}"
        )
    passed, failed = (int(value) for value in matches[0])
    parsed_summary = f"SUMMARY: {passed} PASS, {failed} FAIL"
    summary_sha256 = hashlib.sha256(
        (parsed_summary + "\n").encode("utf-8")
    ).hexdigest()
    certificate_payload = (
        spec.experiment,
        parsed_summary,
        summary_sha256,
        spec.report_digest,
        _file_sha256(spec.production_path),
        _file_sha256(spec.experiment_path),
    )
    result = ReplayObservation(
        spec.work,
        spec.experiment,
        f"external-clean-cache/exp{spec.experiment}",
        True,
        completed.returncode,
        parsed_summary,
        summary_sha256,
        hashlib.sha256(completed.stdout.encode("utf-8")).hexdigest(),
        hashlib.sha256(completed.stderr.encode("utf-8")).hexdigest(),
        spec.report_digest,
        _file_sha256(spec.production_path),
        _file_sha256(spec.experiment_path),
        _sha256(certificate_payload),
    )
    if not result.verifies():
        raise AssertionError(
            f"exp{spec.experiment} replay disagreed with its fixed certificate"
        )
    return result


def replay_predecessor_gates(
    progress: Callable[[str], None] | None = None,
) -> ReplayCertificate:
    observations: list[ReplayObservation] = []
    real_roots: list[str] = []
    for spec in STAGE_SPECS:
        if progress is not None:
            progress(
                f"[replay] exp{spec.experiment}: starting in a fresh external cache"
            )
        with tempfile.TemporaryDirectory(
            prefix=f"apoly-work108-exp{spec.experiment}-"
        ) as temporary:
            cache_root = Path(temporary)
            real_roots.append(str(cache_root.resolve()))
            observation = _run_one_gate(spec, cache_root)
        observations.append(observation)
        if progress is not None:
            progress(
                f"[replay] exp{spec.experiment}: {observation.parsed_summary}"
            )
    provisional = ReplayCertificate(
        _REPLAY_ENVIRONMENT,
        tuple(observations),
        True,
        len(set(real_roots)) == len(real_roots) == len(STAGE_SPECS),
        sum(spec.expected_checks for spec in STAGE_SPECS),
        "",
    )
    result = replace(
        provisional, suite_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the clean-cache replay certificate failed")
    return result


def verify_shared_completion_surfaces() -> bool:
    """Verify only non-circular final Work-108 prose commitments."""

    try:
        audit = (ROOT / "audit-5.md").read_text(encoding="utf-8")
        coverage = (ROOT / "audit-5-coverage.md").read_text(encoding="utf-8")
        work = (ROOT / "work-108.md").read_text(encoding="utf-8")
        return (
            "Status: complete through Work 108." in audit
            and "Status: complete through Work 108." in coverage
            and "| 108 | `exp123` | complete capstone" in coverage
            and "# Work 108" in work
            and "Status: complete." in work
            and "exp114" in work
            and "exp122" in work
            and "exp123" in work
            and "theory-2.md" in work
            and "theorem-ledger-2.json" in work
            and "audit-5-reviews.json" in work
            and "external human signature" in work
        )
    except OSError:
        return False


@dataclass(frozen=True)
class PostAudit4Capstone:
    structure: PostAudit4CapstoneStructure
    replay: ReplayCertificate
    shared_completion_surfaces_verified: bool
    campaign_complete: bool
    capstone_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.structure.structural_digest,
            self.replay.suite_digest,
            self.shared_completion_surfaces_verified,
            self.campaign_complete,
        )

    def verifies(self) -> bool:
        return (
            self.structure.verifies()
            and self.replay.verifies()
            and self.shared_completion_surfaces_verified is True
            and verify_shared_completion_surfaces()
            and self.campaign_complete is True
            and self.capstone_digest == _sha256(self.canonical_payload)
        )


def build_post_audit4_capstone(
    progress: Callable[[str], None] | None = None,
) -> PostAudit4Capstone:
    structure = build_post_audit4_capstone_structure(progress)
    replay = replay_predecessor_gates(progress)
    return assemble_post_audit4_capstone(structure, replay)


def assemble_post_audit4_capstone(
    structure: PostAudit4CapstoneStructure,
    replay: ReplayCertificate,
) -> PostAudit4Capstone:
    """Join already verified structural and replay certificates once."""

    if type(structure) is not PostAudit4CapstoneStructure or not structure.verifies():
        raise ValueError("a capstone needs the exact verified structure")
    if type(replay) is not ReplayCertificate or not replay.verifies():
        raise ValueError("a capstone needs the exact verified replay certificate")
    shared = verify_shared_completion_surfaces()
    provisional = PostAudit4Capstone(
        structure,
        replay,
        shared,
        bool(structure.verifies() and replay.verifies() and shared),
        "",
    )
    result = replace(
        provisional, capstone_digest=_sha256(provisional.canonical_payload)
    )
    if not result.verifies():
        raise AssertionError("the Work-108 capstone failed final verification")
    return result


def forge_stage_digest(
    value: PostAudit4CapstoneStructure,
) -> PostAudit4CapstoneStructure:
    rows = list(value.stage_reports)
    rows[0] = replace(rows[0], report_digest="0" * 64)
    return replace(value, stage_reports=tuple(rows))


def forge_theory_hash(
    value: PostAudit4CapstoneStructure,
) -> PostAudit4CapstoneStructure:
    return replace(
        value,
        surfaces=replace(value.surfaces, theory_sha256="0" * 64),
    )


def forge_review_independence(
    value: PostAudit4CapstoneStructure,
) -> PostAudit4CapstoneStructure:
    return replace(
        value,
        reviews=replace(
            value.reviews, external_human_signature_asserted=True
        ),
    )


def forge_replay_summary(value: ReplayCertificate) -> ReplayCertificate:
    rows = list(value.observations)
    rows[0] = replace(rows[0], parsed_summary="SUMMARY: 69 PASS, 0 FAIL")
    return replace(value, observations=tuple(rows))


def forge_campaign_completion(value: PostAudit4Capstone) -> PostAudit4Capstone:
    return replace(
        value,
        replay=replace(value.replay, observations=value.replay.observations[:-1]),
        campaign_complete=True,
    )
