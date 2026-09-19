#!/usr/bin/env python3
"""Authority-safe, transactional publication for Theory203.

The final publication boundary is deliberately stricter than the individual
phase generators. A declaration is called kernel-checked only when it is
present in a successful Lean environment export for the exact source digest.
The exporter, not a source regex, supplies fully qualified names, elaborated
types, owning modules, and axiom dependencies.

All durable bytes are computed and validated before installation. Existing
published bytes are immutable: a differing tracked target is always rejected;
an explicit ``--replace-draft`` flag can replace only untracked draft output.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory203_campaign import MODULES, PHASES
from theory203_common import ROOT, file_digest, finalize_panel, seal, valid_digest


DIRECTORY = ROOT / "atlas-deltas/theory203"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory202/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory202/atlas/manifest.json"
CAMPAIGN_CONTRACT = "theory203-campaign-contract.json"
LEAN_EXPORTER = "env-lean/Theory203Export.lean"
PANEL = ROOT / "theory203-publication-panel.json"

# Frozen campaign-start values; publication never learns its parent pin from
# the live parent and then compares the value with itself.
PINNED = {
    "campaign_contract_sha256": "3891b5a783d6733beafb808a821fc7f0f987b0b4413b80f69d320537358d9467",
    "campaign_contract_digest": "10be3140035a16c51cc278cfee624a94d9f6bd2c8d74b867b5b34a49b327c08b",
    "grammar_manifest_sha256": "85399fcc4bb800b8fcc2f34e96e48dab2bc6008fdadcc9a1efb8e03847cdc4f3",
    "grammar_target_digest": "2cbde520fe2e301499553867bcba645bbbd81e88daa30a5907dfbdf9c7a688d0",
    "atlas_manifest_sha256": "c9926f8c87044297b90592da80171ae9ed462d3d19f6d17be6d59bf4d70e51be",
    "atlas_target_digest": "f5574b24e11d5a9fdf6aeda59f63ca815c9377594dceb159f053d3fe0f87029a",
}

COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
PHASE_ORDER = tuple(PHASES)
MODULE_PATHS = tuple(dict.fromkeys(path for phase in PHASE_ORDER for path in MODULES[phase]))
MODULE_BY_FQ = {"EnvLean." + Path(path).stem: path for path in MODULE_PATHS}
STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

GUARDS = (
    "carrier retained",
    "coefficient ring retained",
    "degree and parity retained",
    "orientation and resultant order retained",
    "finite-dimensional hypotheses retained",
    "formal premise versus finite receipt retained",
    "kernel/external/source/proposal authority retained",
    "search proposes only",
    "zero automatic promotion",
)

SCHEMAS = (
    ("RegisterKernelClaim", 2, "KernelClaim"),
    ("AnnotateExternalReceipt", 2, "ExternalExactReceipt"),
    ("ReflectDecidableClaim", 2, "KernelClaim"),
    ("BuildFiniteQuiverChain", 2, "TwoTermChain"),
    ("CertifyConnectedChain", 2, "ConnectedChainCertificate"),
    ("ComputeCycleRank", 2, "FormalDimensionEquality"),
    ("BuildTwoTermCone", 2, "MappingCone"),
    ("RegisterCommonSpine", 3, "SpineComparison"),
    ("TransportConeProfile", 3, "FormalConeProfile"),
    ("BuildCyclicShift", 2, "CyclicRepresentation"),
    ("InflateCyclicCover", 3, "Intertwiner"),
    ("ComputeCyclicResultant", 3, "FormalDeterminantEquality"),
    ("BuildPerfectMatching", 2, "PerfectMatching"),
    ("ReconnectMatching", 3, "WeightedMatchingState"),
    ("RotateAnnularSector", 2, "AnnularMatching"),
    ("RestrictNoncrossing", 2, "CatalanModule"),
    ("TakeOverlayGram", 2, "GramPairing"),
    ("RegisterProofDependency", 2, "ProofIncidence"),
    ("RunProofAwareSearch", 3, "ProposalClaim"),
    ("AdjudicateFormalCandidate", 2, "ScopedVerdict"),
)


class PublicationError(RuntimeError):
    """A pre-publication authority or integrity gate failed."""


def load(path: str | Path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    return json.loads(path.read_text())


def json_bytes(value) -> bytes:
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def expected(work: int) -> str:
    """Return the final evidence link in a Work record, or fail closed."""
    path = ROOT / f"work-{work}.md"
    if not path.exists():
        raise PublicationError(f"missing work record {work}")
    matches = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
    if not matches:
        raise PublicationError(f"missing evidence link for Work {work}")
    evidence = matches[-1]
    if not (ROOT / evidence).exists():
        raise PublicationError(f"missing evidence target for Work {work}: {evidence}")
    return evidence


def phase_bounds():
    for name, (claim_start, work_start, topics) in PHASES.items():
        yield name, claim_start, work_start, work_start + 4 * len(topics) - 1


def source_audit(text: str) -> dict:
    """Static hostile scan. This is a gate, never a declaration inventory."""
    return {
        "sorry": bool(re.search(r"(?m)^\s*sorry\b|:=\s*by\s+sorry\b", text)),
        "admit": bool(re.search(r"(?m)^\s*admit\b", text)),
        "project_axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)),
        "trivial_open_prop": bool(re.search(r"Prop\s*:=\s*True", text)),
        "native_decide": bool(re.search(r"\bnative_decide\b", text)),
        "unsafe": bool(re.search(r"(?m)^\s*unsafe\s+", text)),
    }


def anchored_imports(text: str) -> list[str]:
    return re.findall(r"(?m)^import\s+([^\s]+)\s*$", text)


def source_records() -> list[dict]:
    records = []
    for path_string in MODULE_PATHS:
        path = ROOT / path_string
        text = path.read_text()
        records.append({
            "module": "EnvLean." + path.stem,
            "short_module": path.stem,
            "path": path_string,
            "sha256": file_digest(path),
            "imports": anchored_imports(text),
            "audit": source_audit(text),
        })
    return records


def run_checked(command: list[str]) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(command, cwd=ROOT, text=True, capture_output=True, timeout=600)
    if result.returncode:
        raise PublicationError(
            f"command failed ({result.returncode}): {' '.join(command)}\n"
            + result.stdout[-4000:] + result.stderr[-4000:]
        )
    return result


def parse_export(output: str) -> tuple[list[dict], dict]:
    entries, summaries = [], []
    starts = 0
    for line in output.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        if row.get("record") == "theory203_export_start":
            starts += 1
        elif row.get("record") == "declaration":
            entries.append(row)
        elif row.get("record") == "theory203_export_end":
            summaries.append(row)
    if starts != 1 or not entries or len(summaries) != 1:
        raise PublicationError(
            f"Lean exporter emitted {starts} starts, {len(entries)} declarations, "
            f"and {len(summaries)} summaries"
        )
    entries.sort(key=lambda row: row["name"])
    names = [row["name"] for row in entries]
    if len(names) != len(set(names)):
        raise PublicationError("Lean exporter emitted duplicate fully qualified names")
    if summaries[0]["declaration_count"] != len(entries):
        raise PublicationError("Lean exporter summary count mismatch")
    if summaries[0]["module_count"] != len(MODULE_BY_FQ):
        raise PublicationError("Lean exporter summary module count mismatch")
    required = {"record", "name", "module", "kind", "type", "signature", "axioms"}
    if any(not required <= set(row) for row in entries):
        raise PublicationError("Lean exporter declaration schema mismatch")
    if any("⋯" in row["type"] or "⋯" in row["signature"] for row in entries):
        raise PublicationError("Lean exporter emitted a truncated declaration type")
    return entries, summaries[0]


def lean_build_receipt(records: list[dict]) -> dict:
    root_path = ROOT / "env-lean/EnvLean.lean"
    barrel_path = ROOT / "env-lean/EnvLean/Theory203Kernel.lean"
    exporter_path = ROOT / LEAN_EXPORTER
    if not exporter_path.exists():
        raise PublicationError(f"missing Lean exporter: {LEAN_EXPORTER}")
    exporter_audit = source_audit(exporter_path.read_text())
    if any(exporter_audit.values()):
        raise PublicationError(f"Lean exporter failed hostile source audit: {exporter_audit}")

    root_imports = anchored_imports(root_path.read_text())
    barrel_imports = anchored_imports(barrel_path.read_text())
    expected_barrel_imports = {
        "EnvLean." + Path(path).stem
        for path in MODULE_PATHS
        if Path(path).stem != "Theory203Kernel"
    }
    if "EnvLean.Theory203Kernel" not in root_imports:
        raise PublicationError("default root does not import the Theory203 barrel")
    missing_barrel = sorted(expected_barrel_imports - set(barrel_imports))
    if missing_barrel:
        raise PublicationError(f"barrel misses imports: {missing_barrel}")

    build = run_checked(["./lean-env.sh", "build", "EnvLean"])
    export = run_checked(["./lean-env.sh", "lake", "env", "lean", "Theory203Export.lean"])
    status = run_checked(["./lean-env.sh", "status"])
    entries, summary = parse_export(export.stdout + "\n" + export.stderr)

    exported_modules = {row["module"] for row in entries}
    missing_modules = sorted(set(MODULE_BY_FQ) - exported_modules)
    if missing_modules:
        raise PublicationError(f"Lean environment export misses modules: {missing_modules}")
    wrong_modules = sorted(exported_modules - set(MODULE_BY_FQ))
    if wrong_modules:
        raise PublicationError(f"Lean environment export has unexpected modules: {wrong_modules}")

    unexpected_axioms = sorted({
        axiom
        for row in entries
        for axiom in row.get("axioms", [])
        if axiom not in STANDARD_AXIOMS
    })
    if unexpected_axioms:
        raise PublicationError(f"unexpected Lean axioms: {unexpected_axioms}")

    toolchain_paths = (
        "env-lean/lake-manifest.json",
        "env-lean/lakefile.toml",
        "env-lean/lean-toolchain",
        "lean-env.sh",
    )
    lake_manifest = load("env-lean/lake-manifest.json")
    mathlib = next(package for package in lake_manifest["packages"]
                   if package["name"] == "mathlib")

    return seal({
        "schema": "Theory203-Lean-environment-build-receipt-v2",
        "toolchain_status": status.stdout.strip(),
        "commands": [
            {"argv": ["./lean-env.sh", "build", "EnvLean"], "exit_code": build.returncode},
            {"argv": ["./lean-env.sh", "lake", "env", "lean", "Theory203Export.lean"],
             "exit_code": export.returncode},
        ],
        "root": {"path": "env-lean/EnvLean.lean", "sha256": file_digest(root_path),
                 "imports": root_imports},
        "barrel": {"path": "env-lean/EnvLean/Theory203Kernel.lean",
                   "sha256": file_digest(barrel_path), "imports": barrel_imports},
        "exporter": {"path": LEAN_EXPORTER, "sha256": file_digest(exporter_path),
                     "audit": exporter_audit},
        "toolchain_files": {path: file_digest(ROOT / path) for path in toolchain_paths},
        "mathlib_revision": mathlib["rev"],
        "source_digests": {row["path"]: row["sha256"] for row in records},
        "declarations": entries,
        "declaration_count": len(entries),
        "export_summary": summary,
        "accepted_foundational_axioms": sorted(STANDARD_AXIOMS),
        "unexpected_axioms": unexpected_axioms,
        "authority": "successful pinned Lean build plus elaborated environment inventory",
    })


def formal_manifest(records: list[dict], build_receipt: dict) -> dict:
    by_module: dict[str, list[dict]] = {name: [] for name in MODULE_BY_FQ}
    for entry in build_receipt["declarations"]:
        item = dict(entry)
        item["authority"] = "kernel-checked"
        item["source_path"] = MODULE_BY_FQ[entry["module"]]
        item["declaration_id"] = "t203-decl-" + hashlib.sha256(
            entry["name"].encode()
        ).hexdigest()[:20]
        by_module[entry["module"]].append(item)

    modules = []
    for record in records:
        audit_clean = not any(record["audit"].values())
        declarations = by_module[record["module"]]
        if not audit_clean or not declarations:
            raise PublicationError(f"module authority gate failed: {record['module']}")
        modules.append({
            **record,
            "declarations": declarations,
            "declaration_count": len(declarations),
            "authority": "kernel-checked",
            "authority_receipt_digest": build_receipt["digest"],
        })
    return seal({
        "schema": "Theory203-formal-kernel-manifest-v2",
        "lean_version": "4.33.0",
        "mathlib_version": "4.33.0",
        "root_import": "env-lean/EnvLean.lean",
        "barrel": "env-lean/EnvLean/Theory203Kernel.lean",
        "build_receipt": "theory203-lean-build-receipt.json",
        "build_receipt_digest": build_receipt["digest"],
        "modules": modules,
        "module_count": len(modules),
        "declaration_count": sum(row["declaration_count"] for row in modules),
        "authority_rule": (
            "fully qualified names, types, modules, and axioms come from the successful "
            "Lean environment export; source scans are hostile gates only"
        ),
    })


def theorem_kind(kind: str) -> bool:
    return kind.lower() in {"theorem", "thm", "thminfo"}


def proof_dependency_complex(manifest: dict) -> dict:
    nodes, edges = [], []
    module_ids = {}
    for module in manifest["modules"]:
        module_id = "t203-module-" + module["short_module"].lower()
        module_ids[module["module"]] = module_id
        nodes.append({"id": module_id, "kind": "lean-module", "rank": 1,
                      "label": module["module"], "path": module["path"],
                      "authority": module["authority"], "source_sha256": module["sha256"]})
        for declaration in module["declarations"]:
            nodes.append({
                "id": declaration["declaration_id"], "kind": "lean-declaration", "rank": 0,
                "label": declaration["name"], "declaration_kind": declaration["kind"],
                "module": declaration["module"], "type": declaration["type"],
                "axioms": declaration.get("axioms", []), "authority": "kernel-checked",
            })
            edges.append({
                "id": "contains-" + declaration["declaration_id"],
                "source": declaration["declaration_id"], "target": module_id,
                "kind": "declared-in",
                "guard": "exact source digest and Lean environment build receipt",
            })
    for module in manifest["modules"]:
        target = module_ids[module["module"]]
        for imported in module["imports"]:
            if imported in module_ids:
                edges.append({
                    "id": f"imports-{module['short_module'].lower()}-{imported.rsplit('.', 1)[-1].lower()}",
                    "source": module_ids[imported], "target": target,
                    "kind": "import-dependency",
                    "guard": "anchored source import; theorem-level use may be finer",
                })
    node_ids = {row["id"] for row in nodes}
    if len(node_ids) != len(nodes):
        raise PublicationError("duplicate proof dependency node")
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in edges):
        raise PublicationError("dangling proof dependency edge")
    return seal({
        "schema": "Theory203-formal-dependency-complex-v2",
        "nodes": nodes, "edges": edges, "node_count": len(nodes), "edge_count": len(edges),
        "interpretation": (
            "rank-0 elaborated declarations attach to rank-1 modules; import arrows orient "
            "module prerequisites toward clients; this is not a theorem proof-term dependency graph"
        ),
        "dependency_resolution": "declaration ownership plus anchored module imports only",
        "theorem_level_dependencies": "not exported",
    })


def declaration_index(build_receipt: dict) -> dict[str, dict]:
    return {row["name"]: row for row in build_receipt["declarations"]}


def require_declaration(index: dict[str, dict], name: str,
                        patterns: tuple[str, ...] = ()) -> dict:
    if name not in index:
        raise PublicationError(f"unresolved Lean declaration: {name}")
    row = index[name]
    missing = [pattern for pattern in patterns
               if re.search(pattern, row["type"], re.MULTILINE) is None]
    if missing:
        raise PublicationError(f"declaration {name} misses decoded type tokens {missing}")
    return row


def comparison_result(formal, external, comparison: str) -> bool:
    if comparison == "exact":
        return formal == external
    if comparison == "absolute-value":
        return abs(formal) == external
    raise PublicationError(f"unknown comparison map: {comparison}")


def external_packet(path: str) -> tuple[dict, dict]:
    artifact = load(path)
    return artifact, {
        "path": path, "file_sha256": file_digest(ROOT / path),
        "internal_digest": artifact.get("digest"), "internal_digest_valid": valid_digest(artifact),
    }


def cross_language_reconstruction(build_receipt: dict) -> dict:
    index = declaration_index(build_receipt)
    trace, trace_meta = external_packet("theory202-trace-completion-separation.json")
    k7, k7_meta = external_packet("theory202-k7-tl-mapping-cone.json")
    cyclic, cyclic_meta = external_packet("theory202-laurent-linear-two.json")
    tl4, tl4_meta = external_packet("theory202-annular-tl4-delta2.json")
    tl6, tl6_meta = external_packet("theory202-annular-tl6-delta2.json")
    artifacts = [trace_meta, k7_meta, cyclic_meta, tl4_meta, tl6_meta]
    if not all(row["internal_digest_valid"] for row in artifacts):
        raise PublicationError("cross-language input has an invalid internal digest")

    trace_decls = [
        require_declaration(index,
            "EnvLean.TraceSupertraceSeparation.twoDegreeIdentity_totalTrace", (r"\b2\s*$",)),
        require_declaration(index,
            "EnvLean.TraceSupertraceSeparation.twoDegreeIdentity_supertrace", (r"\b0\s*$",)),
        require_declaration(index,
            "EnvLean.TraceSupertraceSeparation.threeEigenvalueCancellation_totalTrace", (r"\b8\s*$",)),
        require_declaration(index,
            "EnvLean.TraceSupertraceSeparation.threeEigenvalueCancellation_supertrace", (r"\b0\s*$",)),
    ]
    formal_trace = [[2, 0], [8, 0]]
    external_trace = [
        [row["positive_total_trace"], row["supertrace"]]
        for row in trace["counterexamples"]
    ]
    k7_decl = require_declaration(
        index, "EnvLean.Theory202K7TL6.cone_profile_of_graph_certificates",
        (r"\b79\b", r"\b120\b", r"\b266\b", r"\b0\s*$"),
    )
    formal_k7 = {"H0": 0, "H1": 266, "H2": 120}
    external_k7 = k7["mapping_cone_homology"]
    cyclic_decl = require_declaration(
        index, "EnvLean.CyclicResultant.cyclic_three_X_sub_two_det", (r"\(-7\)\s*$",)
    )
    external_n3 = next(row for row in cyclic["cover_rows"] if row["N"] == 3)
    annular_decls = [
        require_declaration(index, "EnvLean.AnnularTLAction.generator_quadratic"),
        require_declaration(
            index, "EnvLean.AnnularTLRotation.RotationSystem.generator_rotate"
        ),
        require_declaration(index, "EnvLean.AnnularTLGram.LoopStatistic.gram_symmetric"),
    ]

    witnesses = [
        {
            "id": "trace-two-and-eight",
            "formal_declarations": [row["name"] for row in trace_decls],
            "formal_types": [row["type"] for row in trace_decls],
            "formal_value": formal_trace, "external_artifacts": [trace_meta],
            "external_value": external_trace, "comparison": "exact",
            "status": "exact" if formal_trace == external_trace else "mismatch",
        },
        {
            "id": "k7-tl6-cone", "formal_declarations": [k7_decl["name"]],
            "formal_types": [k7_decl["type"]], "formal_value": formal_k7,
            "external_artifacts": [k7_meta], "external_value": external_k7,
            "comparison": "conditional-conclusion-value",
            "status": "conditional-schema-match" if formal_k7 == external_k7 else "mismatch",
            "guard": (
                "formal theorem is conditional on native finite graph certificates; the external "
                "receipt matches its conclusion but does not discharge those Lean premises"
            ),
        },
        {
            "id": "cyclic-three-orientation", "formal_declarations": [cyclic_decl["name"]],
            "formal_types": [cyclic_decl["type"]], "formal_value": -7,
            "external_artifacts": [cyclic_meta], "external_value": external_n3["determinant"],
            "comparison": "absolute-value",
            "status": "mapped" if comparison_result(-7, external_n3["determinant"],
                                                       "absolute-value") else "mismatch",
            "guard": "the external receipt discarded orientation; forward Lean determinant is -7",
        },
        {
            "id": "annular-tl4-tl6-external-clients",
            "formal_declarations": [row["name"] for row in annular_decls],
            "formal_types": [row["type"] for row in annular_decls], "formal_value": None,
            "external_artifacts": [tl4_meta, tl6_meta],
            "external_value": {"TL4": tl4["dimension"], "TL6": tl6["dimension"]},
            "comparison": "not-yet-shared", "status": "external-only-scoped",
            "guard": (
                "generic Lean matching laws exist, but native TL4/TL6 enumeration and full affine "
                "relations are not formalized"
            ),
        },
    ]
    if any(row["status"] == "mismatch" for row in witnesses):
        raise PublicationError("cross-language witness mismatch")
    return seal({
        "schema": "Theory203-cross-language-reconstruction-v2",
        "witnesses": witnesses, "artifacts": artifacts,
        "shared_witness_statuses": ["exact", "conditional-schema-match", "mapped"],
        "scoped_external_only_witnesses": 1,
        "all_input_digests_valid": True, "all_declarations_resolved": True,
        "automatic_promotions": 0,
    })


def campaign_completeness() -> dict:
    phase_rows, receipt_rows = [], []
    seen_evidence = set()
    for phase, _claim_start, first, last in phase_bounds():
        panel_path = ROOT / f"theory203-{phase}-panel.json"
        panel = load(panel_path)
        if not valid_digest(panel) or panel.get("failures") != 0:
            raise PublicationError(f"invalid phase panel: {panel_path.name}")
        phase_rows.append({
            "phase": phase, "path": panel_path.name, "sha256": file_digest(panel_path),
            "digest": panel["digest"], "works": [first, last],
        })
        for work in range(first, last + 1):
            evidence = expected(work)
            if evidence in seen_evidence:
                raise PublicationError(f"duplicate receipt address: {evidence}")
            seen_evidence.add(evidence)
            receipt_path = ROOT / evidence
            receipt = load(receipt_path)
            if receipt.get("work") != work or receipt.get("phase") != phase:
                raise PublicationError(f"receipt scope mismatch: {evidence}")
            if receipt.get("phase_failures") != 0 or receipt.get("automatic_promotions") != 0:
                raise PublicationError(f"failed or promoted receipt: {evidence}")
            if receipt.get("panel") != panel_path.name or receipt.get("panel_digest") != panel["digest"]:
                raise PublicationError(f"receipt/panel mismatch: {evidence}")
            document = receipt.get("document")
            if not isinstance(document, str) or not (ROOT / document).is_file():
                raise PublicationError(f"receipt document missing: {evidence}")
            work_path = ROOT / f"work-{work}.md"
            work_text = work_path.read_text()
            if f"[{document}]({document})" not in work_text or f"({evidence})" not in work_text:
                raise PublicationError(f"work/document/evidence mismatch: Work {work}")
            receipt_rows.append({
                "work": work, "phase": phase, "path": evidence,
                "file_sha256": file_digest(receipt_path),
                "document": document,
                "document_sha256": file_digest(ROOT / document),
                "work_record": f"work-{work}.md",
                "work_record_sha256": file_digest(work_path),
                "self_digest_present": valid_digest(receipt),
                "integrity": "external-sha256-indexed", "panel_digest": panel["digest"],
            })
    return seal({
        "schema": "Theory203-campaign-completeness-v3",
        "phase_panels": phase_rows, "receipts": receipt_rows,
        "phase_count": len(phase_rows), "receipt_count": len(receipt_rows),
        "work_range": [19361, 19616],
        "legacy_receipt_policy": (
            "phase receipts are preserved byte-for-byte; each receipt, claim document, and Work "
            "record is bound by this sealed SHA-256 index without retroactive receipt rewriting"
        ),
        "historical_work_replays": 0, "automatic_promotions": 0,
    })


def pins_match(actual: dict, expected_pins: dict = PINNED) -> bool:
    return actual == expected_pins


def parent_pins() -> dict:
    contract = load(CAMPAIGN_CONTRACT)
    grammar = reconstruct_grammar(PARENT_GRAMMAR)
    atlas = fast_materialize(PARENT_ATLAS)
    actual = {
        "campaign_contract_sha256": file_digest(ROOT / CAMPAIGN_CONTRACT),
        "campaign_contract_digest": contract.get("digest"),
        "grammar_manifest_sha256": file_digest(ROOT / PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(grammar),
        "atlas_manifest_sha256": file_digest(ROOT / PARENT_ATLAS),
        "atlas_target_digest": digest_value(atlas),
    }
    if not pins_match(actual):
        raise PublicationError(f"parent pin mismatch: {actual}")
    return seal({
        "schema": "Theory203-parent-pins-v1", "campaign_contract": CAMPAIGN_CONTRACT,
        "grammar_manifest": PARENT_GRAMMAR, "atlas_manifest": PARENT_ATLAS, "pins": actual,
    })


def search_candidates() -> dict:
    candidates = [
        ("roots-of-unity-trace", "trace polynomial + cyclic action", "promising",
         "formalize evaluation on all roots of unity and compare character traces"),
        ("finite-abelian-resultant", "cyclic resultant + deck functoriality", "high-priority",
         "replace Z/N by finite abelian deck groups and multivariate group determinants"),
        ("k7-facet-cone", "common-spine cone + Work2 K7 boundary", "high-priority",
         "construct the missing two-cell/facet chain map; graph ranks alone do not fill it"),
        ("tl-positive-derived-separator", "annular Gram + trace/supertrace", "promising",
         "build a graded TL complex before comparing categorical and positive traces"),
        ("cone-k0-additivity", "two-term cone + categorification", "high-priority",
         "lift the dimension identity to an exact-category or derived K0 theorem"),
        ("path-choice-torsor", "common-spine choice independence + fold residual", "promising",
         "classify maps, not only their primary Betti ranks, under path changes"),
        ("annular-tube-lift", "formal TL matching + Theory202 tube", "high-priority",
         "construct non-pointed tube sectors, closure, and Markov trace"),
        ("proof-aware-adapter-foundry", "ClaimAuthority + dependency complex", "ready",
         "search missing formal premises without weakening authority"),
        ("eml-fold-formal-client", "folded EML DAG + graph chains", "exploratory",
         "give sharing/recomputation a typed chain-level semantics"),
        ("rdic-formal-rank-client", "finite graph ranks + real trace rank", "exploratory",
         "separate integer chain degree from von Neumann dimension in Lean"),
        ("hodge-trace-envelope", "trace polynomial + Hodge grading", "guarded",
         "requires actual Hodge structures; numerical palindromy is insufficient"),
        ("spectral-cone-sequence", "mapping cone + Laplacian search", "exploratory",
         "formalize finite Hilbert complexes before invoking analytic spectra"),
    ]
    return seal({
        "schema": "Theory203-authority-aware-candidate-scaffold-v3",
        "candidates": [
            {"id": cid, "inputs": inputs, "verdict": verdict, "missing": missing,
             "origin": "manually authored from reviewed formal premises",
             "authority": "manual proposal", "automatic_promotion": False}
            for cid, inputs, verdict, missing in candidates
        ],
        "candidate_count": len(candidates),
        "search_executor": None,
        "generated_by_relaxed_engine": False,
        "automatic_promotions": 0,
    })


def grammar_rows():
    rows = []
    for _phase, _claim_start, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory203Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory203-receipt",
                "status": "receipt-address", "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a Lean proof", "evidence": expected(work),
                "work": work,
            })
    for phase, _claim_start, _first, last in phase_bounds():
        rows.append({
            "name": "Theory203Phase" + "".join(piece.title() for piece in phase.split("-")),
            "arity": 1, "input_sorts": ["KernelOrScopedClaimFamily"],
            "output_sort": "FormalPhasePacket", "guards": list(GUARDS),
            "lane": "theory203-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority stays declaration-local", "evidence": expected(last),
            "work": last,
        })
    for name, arity, output in SCHEMAS:
        rows.append({
            "name": "T203" + name, "arity": arity,
            "input_sorts": ["TypedFormalPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory203-formal-schema",
            "status": "proposal-only" if "Search" in name else "kernel-gated-schema",
            "semantic_executable": False, "executor": None,
            "residual": "no executable adapter is registered; client-specific premises remain explicit",
            "evidence": expected(19615), "work": 19615,
        })
    return rows


def grammar_bundle() -> tuple[list, list, bytes, dict]:
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(
        atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
        for index, row in enumerate(rows)
    ).encode("ascii")
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": PINNED["grammar_manifest_sha256"],
        "parent_length": len(parent), "parent_target_digest": PINNED["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory203/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def fibre(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "retained", "degree": "retained",
        "orientation": "retained", "authority": "scoped", "proof_status": "retained",
        "provenance": "digest-addressed", "residual": "retained",
    }
    return {**base, **updates}


def atlas_additions(manifest: dict, dependency: dict, search: dict):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append({
        "id": "t203-theory", "name": "Theory203 formal-kernel recovery", "rank": 119,
        "lineage": "theory203", "status": "kernel-plus-scoped-synthesis",
        "carrier": "formal dependency complex", "fiber": fibre(receiver="formal-campaign"),
    })
    edges.append({
        "id": "t203-e-parent", "source": "t202-theory", "target": "t203-theory",
        "kind": "formal-kernel-recovery", "strength": "append-only", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": list(GUARDS),
        "evidence": expected(19616),
    })
    for phase, _claim_start, first, last in phase_bounds():
        phase_id = "t203-phase-" + phase
        nodes.append({
            "id": phase_id, "name": phase, "rank": 10, "lineage": "theory203-phase",
            "status": "panel-backed", "carrier": f"theory203-{phase}-panel.json",
            "fiber": fibre(receiver="formal-phase"),
        })
        edges.append({
            "id": "t203-e-phase-" + phase, "source": phase_id, "target": "t203-theory",
            "kind": "phase-to-synthesis", "strength": "validated", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": list(GUARDS),
            "evidence": expected(last),
        })
        for work in range(first, last + 1):
            work_id = f"t203-work-{work}"
            nodes.append({
                "id": work_id, "name": f"Work {work}", "rank": 0,
                "lineage": "theory203-work", "status": "receipt-address",
                "carrier": expected(work),
                "fiber": fibre(receiver="claim-receipt", authority="receipt-scoped"),
            })
            edges.append({
                "id": f"t203-e-work-{work}", "source": work_id, "target": phase_id,
                "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                "evidence": expected(work),
            })
    for module in manifest["modules"]:
        module_id = "t203-formal-" + module["short_module"].lower()
        nodes.append({
            "id": module_id, "name": module["module"], "rank": 2,
            "lineage": "theory203-formal-module", "status": module["authority"],
            "carrier": module["path"],
            "features": [row["name"] for row in module["declarations"]],
            "fiber": fibre(receiver="Lean-kernel", authority=module["authority"],
                             source_sha256=module["sha256"]),
        })
        edges.append({
            "id": "t203-e-formal-" + module["short_module"].lower(),
            "source": module_id, "target": "t203-theory", "kind": "formal-module-of-campaign",
            "strength": "kernel-checked-build", "lossy": False, "open_frontier": False,
            "reflects": True, "guards": list(GUARDS),
            "evidence": "theory203-formal-kernel-manifest.json",
        })
        for declaration in module["declarations"]:
            if not theorem_kind(declaration["kind"]):
                continue
            declaration_id = "t203-theorem-" + declaration["declaration_id"].removeprefix(
                "t203-decl-"
            )
            nodes.append({
                "id": declaration_id, "name": declaration["name"], "rank": 1,
                "lineage": "theory203-kernel-theorem", "status": "kernel-checked",
                "carrier": module["path"],
                "features": [module["module"], declaration["kind"], declaration["type"]],
                "fiber": fibre(receiver="Lean-theorem", authority="kernel-checked",
                                 axioms=declaration.get("axioms", [])),
            })
            edges.append({
                "id": "t203-e-" + declaration_id, "source": declaration_id,
                "target": module_id, "kind": "theorem-in-module",
                "strength": "environment-exported", "lossy": False,
                "open_frontier": False, "reflects": True, "guards": list(GUARDS),
                "evidence": "theory203-lean-build-receipt.json",
            })
    structural = (
        ("authority-proof-boundary", ("t203-formal-claimauthority", "t203-theory"), "exact"),
        ("trace-polynomial-square", ("t203-formal-tracesupertraceseparation", "t203-formal-cycliclaurentrepresentation"), "new-opening"),
        ("common-spine-cone", ("t203-formal-finitegraphchain", "t203-formal-twotermmappingcone", "t203-formal-commonspinecomparison", "t203-formal-theory202k7tl6"), "exact-conditional-client"),
        ("cyclic-resultant-cover", ("t203-formal-cycliclaurentrepresentation", "t203-formal-cycliccovernaturality", "t203-formal-cyclicresultant"), "exact"),
        ("annular-tl-stack", ("t203-formal-perfectmatching", "t203-formal-annulartlaction", "t203-formal-annulartlrotation", "t203-formal-annulartlnoncrossing", "t203-formal-annulartlgram"), "partial-kernel"),
        ("proof-aware-reflection", ("t203-formal-claimauthority", "t203-theory"), "proposal-gated"),
    )
    for name, incidence, status in structural:
        cells.append({
            "id": "t203-cell-" + name, "name": name, "rank": len(incidence),
            "status": status, "incidence": list(incidence),
            "fiber": fibre(receiver="formal-relation"),
        })
    for node in dependency["nodes"]:
        if node["kind"] == "lean-declaration" and theorem_kind(node["declaration_kind"]):
            routes.append({
                "id": "T203-ROUTE-" + node["id"].upper(), "role": "kernel-proof-address",
                "status": "kernel-checked", "evidence": "theory203-formal-dependency-complex.json",
                "route": [node["module"], node["label"]], "authority": "Lean environment export",
                "residual": "statement remains scoped by explicit parameters and typeclasses",
            })
    for index, candidate in enumerate(search["candidates"], 1):
        routes.append({
                "id": f"T203-SEARCH-{index:02d}", "role": "authority-aware-manual-candidate",
            "status": candidate["verdict"], "evidence": "theory203-formal-search-candidates.json",
            "route": [candidate["id"]], "authority": "manual proposal",
            "residual": candidate["missing"],
        })
        residuals.append({
            "id": f"T203-RESIDUAL-{index:02d}", "carrier": "t203-theory",
            "observer": "formal-premise gap", "kernel": candidate["id"],
            "zero_means": "the listed missing adapter or theorem has been discharged",
            "status": "open", "guards": list(GUARDS),
            "fiber": fibre(authority="proposal", missing=candidate["missing"]),
        })
    return out


def atlas_bundle(manifest: dict, dependency: dict, search: dict):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(manifest, dependency, search)
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {name: len(parent[name]) + len(rows) for name, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory203-formal-kernel-atlas/v2",
        "work": 19616, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory203/grammar-manifest.json",
        "global_counts": counts, "new_counts": {name: len(rows) for name, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": (
            "typed formal kernels preserve proof authority while connecting trace, graph-cone, "
            "cyclic-resultant, and annular TL receivers"
        ),
        "authority": (
            "Lean proof nodes are environment-exported and kernel-gated; computations and search "
            "retain their original authority"
        ),
    })
    target = dict(overlay)
    target.update({name: parent[name] + rows for name, rows in new.items()})
    collections, deltas, raw_by_name = {}, {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        raw = "".join(
            atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
            for index, row in enumerate(rows)
        ).encode("ascii")
        raw_by_name[name] = raw
        collections[name] = {
            "parent_length": start, "delta_length": len(rows),
            "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {
            "path": f"atlas-deltas/theory203/atlas/{name}.jsonl",
            "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows),
        }
    atlas_manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": PINNED["atlas_manifest_sha256"],
        "parent_semantic_digest": PINNED["atlas_target_digest"],
        "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    return parent, new, target, raw_by_name, atlas_manifest


def validate_grammar(parent: list, rows: list, manifest: dict) -> None:
    parent_ids = {row.get("id") for row in parent if row.get("id") is not None}
    ids = [row["id"] for row in rows]
    if len(ids) != len(set(ids)) or parent_ids.intersection(ids):
        raise PublicationError("grammar production ID collision")
    if any(row.get("semantic_executable") and not row.get("executor") for row in rows):
        raise PublicationError("grammar claims executability without an executor")
    if any(not row.get("evidence") or not (ROOT / row["evidence"]).exists() for row in rows):
        raise PublicationError("grammar has a missing evidence address")
    if manifest["target_length"] != len(parent) + len(rows):
        raise PublicationError("grammar target length mismatch")
    if manifest["target_digest"] != digest_value(parent + rows):
        raise PublicationError("grammar target digest mismatch")


def validate_atlas(parent: dict, new: dict, target: dict, proposed_paths: set[str]) -> None:
    for name in COLLECTIONS:
        parent_ids = {row["id"] for row in parent[name]}
        new_ids = [row["id"] for row in new[name]]
        target_ids = [row["id"] for row in target[name]]
        if len(new_ids) != len(set(new_ids)) or parent_ids.intersection(new_ids):
            raise PublicationError(f"{name}: new ID collision")
        if len(target_ids) != len(set(target_ids)):
            raise PublicationError(f"{name}: target IDs not unique")
    node_ids = {row["id"] for row in target["nodes"]}
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {
        row["id"] for row in target["higher_cells"]
    }
    for edge in new["edges"]:
        if edge["source"] not in node_ids or edge["target"] not in node_ids:
            raise PublicationError(f"dangling atlas edge: {edge['id']}")
    for cell in new["higher_cells"]:
        if any(target_id not in relation_ids for target_id in cell.get("incidence", [])):
            raise PublicationError(f"dangling atlas incidence: {cell['id']}")
    for residual in new["residual_signatures"]:
        if residual["carrier"] not in node_ids:
            raise PublicationError(f"dangling residual carrier: {residual['id']}")
    residual_ids = {row["id"] for row in target["residual_signatures"]}
    for frontier in target.get("global_frontiers", []):
        if frontier.startswith("T203-") and frontier not in residual_ids:
            raise PublicationError(f"dangling Theory203 frontier: {frontier}")
    for collection in COLLECTIONS:
        for row in new[collection]:
            evidence = row.get("evidence")
            values = evidence if isinstance(evidence, list) else [evidence] if evidence else []
            for value in values:
                if value not in proposed_paths and not (ROOT / value).exists():
                    raise PublicationError(
                        f"missing atlas evidence: {collection}/{row['id']}: {value}"
                    )
    expected_counts = {name: len(target[name]) for name in COLLECTIONS}
    if target["global_counts"] != expected_counts:
        raise PublicationError("atlas global counts mismatch")


def staged_adapter_validation(grammar_raw: bytes, grammar_manifest: dict,
                              atlas_raw: dict[str, bytes],
                              atlas_manifest: dict) -> tuple[bool, bool]:
    with tempfile.TemporaryDirectory(prefix=".theory203-stage-", dir=ROOT) as temporary:
        stage = Path(temporary)
        relative = stage.relative_to(ROOT)
        grammar_path = stage / "grammar.jsonl"
        grammar_path.write_bytes(grammar_raw)
        shadow_grammar = dict(grammar_manifest)
        shadow_grammar["delta_path"] = str(relative / "grammar.jsonl")
        grammar_manifest_path = stage / "grammar-manifest.json"
        grammar_manifest_path.write_bytes(json_bytes(shadow_grammar))
        grammar_ok = digest_value(
            reconstruct_grammar(str(grammar_manifest_path.relative_to(ROOT)))
        ) == grammar_manifest["target_digest"]

        atlas_stage = stage / "atlas"
        atlas_stage.mkdir()
        shadow_atlas = json.loads(json.dumps(atlas_manifest))
        for name, raw in atlas_raw.items():
            path = atlas_stage / f"{name}.jsonl"
            path.write_bytes(raw)
            shadow_atlas["deltas"][name]["path"] = str(path.relative_to(ROOT))
        atlas_manifest_path = atlas_stage / "manifest.json"
        atlas_manifest_path.write_bytes(json_bytes(shadow_atlas))
        atlas_ok = digest_value(
            fast_materialize(str(atlas_manifest_path.relative_to(ROOT)))
        ) == atlas_manifest["target_semantic_digest"]
    return grammar_ok, atlas_ok


def path_is_tracked(path: Path) -> bool:
    result = subprocess.run(
        ["git", "ls-files", "--error-unmatch", str(path.relative_to(ROOT))],
        cwd=ROOT, text=True, capture_output=True,
    )
    return result.returncode == 0


def replacement_allowed(*, exists: bool, identical: bool, tracked: bool,
                        replace_draft: bool) -> bool:
    if not exists or identical:
        return True
    return replace_draft and not tracked


def install_outputs(outputs: dict[Path, bytes], *, replace_draft: bool) -> None:
    decisions = []
    for path, data in outputs.items():
        exists = path.exists()
        identical = exists and path.read_bytes() == data
        tracked = exists and path_is_tracked(path)
        if not replacement_allowed(exists=exists, identical=identical, tracked=tracked,
                                   replace_draft=replace_draft):
            raise PublicationError(
                f"immutable publication target differs: {path.relative_to(ROOT)}"
            )
        decisions.append((path, data, identical))
    # Every check above runs before the first durable byte changes. Each
    # individual installation is an atomic same-directory rename.
    for path, data, identical in decisions:
        if identical:
            continue
        path.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(prefix=".theory203-install-", dir=path.parent)
        try:
            with os.fdopen(descriptor, "wb") as handle:
                handle.write(data)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, path)
        finally:
            if os.path.exists(temporary):
                os.unlink(temporary)


def build(write: bool = False, *, replace_draft: bool = False):
    pins = parent_pins()
    completeness = campaign_completeness()
    records = source_records()
    build_receipt = lean_build_receipt(records)
    formal = formal_manifest(records, build_receipt)
    dependency = proof_dependency_complex(formal)
    reconstruction = cross_language_reconstruction(build_receipt)
    search = search_candidates()
    grammar_parent, grammar_rows_, grammar_raw, grammar_manifest = grammar_bundle()
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        formal, dependency, search
    )

    proposed_paths = {
        "theory203-formal-kernel-manifest.json",
        "theory203-lean-build-receipt.json",
        "theory203-formal-dependency-complex.json",
        "theory203-cross-language-reconstruction.json",
        "theory203-formal-search-candidates.json",
        "theory203-campaign-completeness.json",
        "theory203-parent-pins.json",
    }
    validate_grammar(grammar_parent, grammar_rows_, grammar_manifest)
    validate_atlas(atlas_parent, atlas_new, atlas_target, proposed_paths)
    grammar_staged, atlas_staged = staged_adapter_validation(
        grammar_raw, grammar_manifest, atlas_raw, atlas_manifest
    )

    checks = {
        "parent_pins_match_campaign_contract": valid_digest(pins),
        "all_eight_phase_panels_and_256_receipts_indexed": (
            completeness["phase_count"] == 8 and completeness["receipt_count"] == 256
        ),
        "all_modules_static_audit_clean": all(
            not any(row["audit"].values()) for row in formal["modules"]
        ),
        "default_root_imports_barrel": (
            "EnvLean.Theory203Kernel" in build_receipt["root"]["imports"]
        ),
        "barrel_imports_every_campaign_module": set(
            build_receipt["barrel"]["imports"]
        ) == set(MODULE_BY_FQ) - {"EnvLean.Theory203Kernel"},
        "lean_build_and_environment_export_green": (
            build_receipt["declaration_count"] == formal["declaration_count"]
            and not build_receipt["unexpected_axioms"]
        ),
        "fully_qualified_declarations_unique": len({
            row["name"] for row in build_receipt["declarations"]
        }) == build_receipt["declaration_count"],
        "cross_language_values_and_digests_checked": (
            reconstruction["all_input_digests_valid"]
            and reconstruction["all_declarations_resolved"]
            and all(row["status"] != "mismatch" for row in reconstruction["witnesses"])
        ),
        "search_proposal_only": search["automatic_promotions"] == 0,
        "grammar_in_memory_and_staged_reconstruction": (
            grammar_staged and grammar_manifest["target_digest"] ==
            digest_value(grammar_parent + grammar_rows_)
        ),
        "atlas_in_memory_and_staged_reconstruction": (
            atlas_staged and atlas_manifest["target_semantic_digest"] == digest_value(atlas_target)
        ),
        "grammar_executability_fail_closed": all(
            not row["semantic_executable"] and row["executor"] is None
            for row in grammar_rows_
        ),
        "atlas_referential_integrity": True,
        "historical_work_replays_zero": completeness["historical_work_replays"] == 0,
        "automatic_promotions_zero": reconstruction["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory203-formal-publication-panel-v2", "theory": 203,
        "build_receipt_digest": build_receipt["digest"],
        "formal_manifest_digest": formal["digest"], "dependency_digest": dependency["digest"],
        "reconstruction_digest": reconstruction["digest"], "search_digest": search["digest"],
        "completeness_digest": completeness["digest"], "parent_pins_digest": pins["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication checks failed: {panel['checks']}")

    outputs = {
        ROOT / "theory203-lean-build-receipt.json": json_bytes(build_receipt),
        ROOT / "theory203-formal-kernel-manifest.json": json_bytes(formal),
        ROOT / "theory203-formal-dependency-complex.json": json_bytes(dependency),
        ROOT / "theory203-cross-language-reconstruction.json": json_bytes(reconstruction),
        ROOT / "theory203-formal-search-candidates.json": json_bytes(search),
        ROOT / "theory203-campaign-completeness.json": json_bytes(completeness),
        ROOT / "theory203-parent-pins.json": json_bytes(pins),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    # The success marker is deliberately installed after all data and
    # manifests, making crash recovery fail closed.
    outputs[PANEL] = json_bytes(panel)
    if write:
        install_outputs(outputs, replace_draft=replace_draft)
        if digest_value(reconstruct_grammar("atlas-deltas/theory203/grammar-manifest.json")) \
                != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar failed reconstruction")
        if digest_value(fast_materialize("atlas-deltas/theory203/atlas/manifest.json")) \
                != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas failed reconstruction")
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument(
        "--replace-draft", action="store_true",
        help="replace only differing untracked draft artifacts; tracked publications stay immutable",
    )
    args = parser.parse_args()
    if args.replace_draft and not args.write:
        parser.error("--replace-draft requires --write")
    panel = build(args.write, replace_draft=args.replace_draft)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"]}, indent=2))


if __name__ == "__main__":
    main()
