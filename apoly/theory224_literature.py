#!/usr/bin/env python3
"""Audited Wave-30 primary-source method probes for Theory224.

The papers below are provenance-pinned, unconsumed probes.  They do not add
search rules, import theorem authority, or identify similarly named objects on
different carriers.  In particular, Boolean-interval reindexing is kept
separate from recursive confluence, matrix pinching keeps its positivity
hypotheses, a quantum-graph convex cone is not a categorical quotient/cone,
and four-valued path semantics is not an untyped guard algebra.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import tarfile
from pathlib import Path

from theory224_common import ROOT, file_digest, finalize_panel, seal, write_json


ASSIST = ROOT.parent / "poly-assist"
WAVE = ASSIST / "wave-30.md"
WAVE_SHA256 = "12d47473187debd1e51f4436bb040b6464ab9c8f3866438fc65bb2c3230eefe9"
CARD_LEDGER = ASSIST / "backlog/arxiv-candidates.jsonl"
PROBE_STATUS = "unconsumed-method-probe"


CARDS = (
    {
        "id": "W30-C001", "arxiv": "2609.07728v1",
        "title": "The Loopy Polynomial: from Tutte's Universal V-Function to Bizonotopal Geometry",
        "_source": ASSIST / "sources/arxiv/2609.07728v1/source/Loopy_upload.tex",
        "_archive": ASSIST / "sources/arxiv/2609.07728v1/source.tar",
        "_metadata": ASSIST / "sources/arxiv/2609.07728v1/metadata.md",
        "_source_sha256": "40d6b51d9a745f0d313edf6096afaab6c750c4126be2766ffc5e35ae6a731771",
        "_archive_sha256": "0d240a16c3af0e15155bf3a6fbd7c3f8e7af1612d248fe5f30056a89e0e0d971",
        "_metadata_sha256": "4687100a2eeca2fca826060fbd95fc0e490f36ad0394da2a83b06fa7812876d7",
        "_card_line": 55,
        "_card_sha256": "a58a5e7341cc82432204cd4ba5f6155202de8f71a2a7414a6dbf0187a1b49def",
        "source_member": "Loopy_upload.tex",
        "source_anchors": [
            {"label": "prop:well-def", "line": 543,
             "supports": "recursive choice-independence by two-choice diamonds, with parallel and nonparallel cases"},
            {"label": "thm:forests-sum", "line": 612,
             "supports": "forest expansion by deletion--loopy-contraction induction"},
            {"label": "lem:activity-intervals", "line": 702,
             "supports": "Boolean-lattice interval decomposition for subset-to-forest reindexing"},
            {"label": "thm:refined-extended-U", "line": 2329,
             "supports": "order-independence of the refined polynomial via the extended U-polynomial transform"},
        ],
        "anchor": (
            "recursive well-definedness by local two-choice diamonds; forest expansion by "
            "deletion--loopy-contraction; Boolean activity intervals for a separate reindexing argument"),
        "role": "method-probe",
        "contact": ["bounded planar critical pairs", "forest/subset reindexing", "deletion-loopy-contraction"],
        "proposal": (
            "Use the local two-choice diamond argument as a bounded hostile check for fold confluence. "
            "Use Boolean activity intervals only for subset-to-forest reindexing; they do not prove "
            "recursive confluence. Compare graph invariants only after an explicit variable adapter exists."),
        "debt": [
            "oriented local relation system and termination measure for the target fold",
            "epsilon/external-activity variable adapter only if graph invariants are compared",
        ],
        "source_scope": (
            "Finite undirected multigraph loopy-polynomial results. Recursive well-definedness, "
            "forest expansion, and Boolean-interval reindexing are distinct arguments."),
        "correction": (
            "Supersedes the Wave-30 card's conflation of Boolean intervals with the proof of "
            "recursive choice-independence."),
        "disposition": "unconsumed bounded method probe",
    },
    {
        "id": "W30-C004", "arxiv": "2609.17481v1",
        "title": "Kemeny's constant via matrix compression and eigenvalue interlacing",
        "_source": ASSIST / "sources/arxiv/2609.17481v1/source/main.tex",
        "_archive": ASSIST / "sources/arxiv/2609.17481v1/source.tar",
        "_metadata": ASSIST / "sources/arxiv/2609.17481v1/metadata.json",
        "_source_sha256": "35f0c50bacfcb80d5272586be9d73fe0e740ece4f9b00e001859765cfdd981ae",
        "_archive_sha256": "8804deb870d440eb3c92445d180f970fcb80ee4b16291f41cb81a1fd392e9c8a",
        "_metadata_sha256": "b8b088527d6290260bead2c7ea4267b92db47fc9f3b9f9b37cfedaccb5f5bea1",
        "_card_line": 58,
        "_card_sha256": "1a59fc6bef1262e52a5665c897547755b59cbdd809a120b2c9abe8ee552beeab",
        "source_member": "main.tex",
        "source_anchors": [
            {"label": "lem:pinching", "line": 323,
             "supports": "inverse-trace pinching for symmetric N with I-N positive definite; equality iff X=0"},
            {"label": "thm:partition-pinching", "line": 415,
             "supports": "graph partition bound whose full equality case has additional spectral conditions"},
        ],
        "anchor": (
            "inverse-trace pinching for real symmetric N with I-N positive definite, "
            "with equality iff the off-diagonal block vanishes"),
        "role": "losslessness-probe",
        "contact": ["finite positive Gram", "relative boundary", "off-diagonal response"],
        "proposal": (
            "After a matching positive-definite operator, orthogonal block decomposition, and "
            "inverse-trace functional are constructed, test a Schur-complement pinching excess. "
            "Do not treat the paper's graph compression or Kemeny functional as an atlas receiver."),
        "debt": [
            "positive-definite block operator A, equivalently symmetric N with I-N positive definite",
            "orthogonal block decomposition",
            "identified inverse-trace functional",
        ],
        "source_scope": (
            "Finite-dimensional real symmetric matrix lemma. N need not be positive; the full "
            "partition-bound equality additionally requires a scalar complementary block."),
        "correction": (
            "Replaces the stronger and inaccurate 'self-adjoint positive contraction' debt with "
            "the source's actual hypothesis I-N positive definite."),
        "disposition": "unconsumed operator probe",
    },
    {
        "id": "W30-C007", "arxiv": "2609.17623v1",
        "title": "Uniform High-Frequency Localization on Quantum Graphs",
        "_source": ASSIST / "sources/arxiv/2609.17623v1/source/main.tex",
        "_archive": ASSIST / "sources/arxiv/2609.17623v1/source.tar",
        "_metadata": ASSIST / "sources/arxiv/2609.17623v1/metadata.json",
        "_source_sha256": "70b3a256cb664502a82ceb2b58f69fedbb83aebbad09b6f5dc546e71582648cc",
        "_archive_sha256": "182c75a517ae60e2a1c633a968c714df1935f4a667c2482053b1624ef48d9a89",
        "_metadata_sha256": "d808091e947ce83155028d894538ff0bbd2aa5ebc6932940f697631f3c19fd4e",
        "_card_line": 61,
        "_card_sha256": "60db964029595e279a6b89231b96dba9258c366a249f709d1888d42f41e967bd",
        "source_member": "main.tex",
        "source_anchors": [
            {"label": "thm:intro-main-breakdown", "line": 337,
             "supports": "one fixed-metric high-frequency failure for a seven-edge cycle-rank-two graph with two Dirichlet leaves"},
            {"label": "def:singular-completion-cone", "line": 1770,
             "supports": "the boundary-aware convex cone generated by squared singular-sector kernels"},
            {"label": "prop:singular-dual-cone", "line": 1882,
             "supports": "sectorwise positive-semidefinite dual-cone certificate"},
            {"label": "cor:low-complexity-singular-sufficiency", "line": 3133,
             "supports": "positive inclusion for trees, unicyclic graphs, and closed cycle-rank-two graphs"},
            {"label": "thm:validated-scalar-secular-separation", "line": 4497,
             "supports": "Krawczyk-validated realizable scalar witness, not merely an abstract covariance"},
        ],
        "anchor": (
            "boundary-aware convex singular-completion cone; exact dual separator; "
            "Krawczyk-validated scalar witness; separate fixed-metric accessibility argument"),
        "role": "hostile-design-probe",
        "contact": ["boundary-aware hostile testing", "convex separation", "fixed-data accessibility"],
        "proposal": (
            "Retain a three-gate counterexample protocol: define the target convex cone and dual "
            "certificate, realize an outside witness in the same receiver, and prove fixed-data "
            "accessibility for any asymptotic claim. Do not identify this convex cone with a "
            "categorical quotient/cone shape or infer generic fixed-data failure."),
        "debt": [
            "target convex cone with typed sector generators",
            "realizable global witness in the same receiver",
            "fixed-data accessibility for any asymptotic claim",
        ],
        "source_scope": (
            "Quantum-graph spectral result for a specific graph, boundary conditions, metric, and "
            "observation functional. Completion also succeeds for closed cycle-rank-two graphs, so "
            "cycle rank alone is not the failure guard."),
        "correction": (
            "Distinguishes the paper's global convex cone from Theory224 quotient/cone vocabulary "
            "and retains scalar realizability and accessibility as separate obligations."),
        "disposition": "unconsumed hostile-design probe",
    },
    {
        "id": "W30-C006", "arxiv": "2609.11174v1",
        "title": (
            "A Four-Valued Graph Model for Conflict Resolution: Core Framework and a "
            "Machine-Checked Formalization in Lean 4"),
        "_source": ASSIST / "sources/arxiv/2609.11174v1/source/qcw_gmcr_arxiv__7_.tex",
        "_archive": ASSIST / "sources/arxiv/2609.11174v1/source.tar",
        "_metadata": ASSIST / "sources/arxiv/2609.11174v1/metadata.md",
        "_source_sha256": "48bf6df24f932946216eb452b696d3a7a5a057edd741172d6dfec74cc5c1eaa2",
        "_archive_sha256": "96c1c2468e0465c2b2995ff4caaeedfd9696bfb1504f8e1b97e5360cf9998165",
        "_metadata_sha256": "fb5edcc09e9eb04d98007b43cdeb1a536e2246c7d8fc74f21b12268008702915",
        "_card_line": 60,
        "_card_sha256": "dc16505367657bea9b6e68fb738bc50d065e674c94b0802c090c161f3b62c8d8",
        "source_member": "qcw_gmcr_arxiv__7_.tex",
        "source_anchors": [
            {"label": "rem:levels", "line": 379,
             "supports": "explicit nested warrant sets replace an invalid truth-order threshold"},
            {"label": "thm:decay", "line": 473,
             "supports": "path value defined by meet is non-increasing under concatenation"},
            {"label": "cor:depth", "line": 629,
             "supports": "two separately sufficient design barriers against a forbidden set"},
            {"label": "sec:lean", "line": 914,
             "supports": "machine-checking scope; the selected path-decay and safety results are listed later as not yet formalized"},
        ],
        "anchor": (
            "generic meet-valued path decay; explicit nested acceptance sets; "
            "two separately sufficient domain barriers"),
        "role": "orthogonal-meta-probe",
        "contact": ["typed guard composition", "history semantics", "search"],
        "proposal": (
            "Consider a generic meet-semilattice path aggregate only after guard polarity, the "
            "accepted-value sets, and path semantics are typed. The paper's four-valued meanings "
            "and its domain barriers are not atlas truth."),
        "debt": [
            "typed meet-semilattice and guard polarity",
            "explicit nested accepted-value sets",
            "receiver-independent path semantics",
        ],
        "source_scope": (
            "Pinned arXiv v1. Path decay is the elementary meet law; 'independent barriers' is a "
            "design-level sufficiency statement, not completeness. The selected path-decay and "
            "quasi-closed-world results are explicitly not yet Lean-formalized in v1."),
        "version_scope": (
            "v1 is intentionally pinned; arXiv v2 dated 2026-09-11 exists but is outside this "
            "artifact and must be separately pinned and reviewed before any consumption."),
        "correction": (
            "Restores the full title, records selected-result proof status, and elevates the "
            "paper's failed truth-order threshold as the directly applicable warning."),
        "disposition": "unconsumed grammar-design probe",
    },
)


def _relative(path: Path) -> str:
    return str(path.relative_to(ROOT.parent))


def _bytes_digest(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _archive_member_digest(path: Path, member: str) -> str:
    with tarfile.open(path, "r:*") as archive:
        stream = archive.extractfile(member)
        if stream is None:
            return ""
        return _bytes_digest(stream.read())


def _label_line(source_text: str, label: str) -> int | None:
    needle = f"\\label{{{label}}}"
    hits = [number for number, line in enumerate(source_text.splitlines(), 1)
            if needle in line]
    return hits[0] if len(hits) == 1 else None


def _ledger_rows(path: Path) -> dict[str, list[dict]]:
    rows: dict[str, list[dict]] = {}
    for line_number, raw in enumerate(path.read_text().splitlines(), 1):
        item = json.loads(raw)
        candidate = item.get("candidate_id")
        if candidate:
            rows.setdefault(candidate, []).append({
                "line": line_number,
                "sha256": _bytes_digest(raw.encode("utf-8")),
                "paper": item.get("paper"),
            })
    return rows


def build(write=False):
    ledger = _ledger_rows(CARD_LEDGER)
    rows = []
    verifications = []
    for card in CARDS:
        source = Path(card["_source"])
        archive = Path(card["_archive"])
        metadata = Path(card["_metadata"])
        source_sha256 = file_digest(source)
        archive_sha256 = file_digest(archive)
        metadata_sha256 = file_digest(metadata)
        member_sha256 = _archive_member_digest(archive, card["source_member"])
        source_text = source.read_text()
        metadata_text = metadata.read_text()
        anchor_lines = {anchor["label"]: _label_line(source_text, anchor["label"])
                        for anchor in card["source_anchors"]}
        selected_rows = ledger.get(card["id"], [])
        card_row = selected_rows[0] if len(selected_rows) == 1 else {
            "line": None, "sha256": None, "paper": None}

        public = {key: value for key, value in card.items() if not key.startswith("_")}
        public.update({
            "source_path": _relative(source),
            "source_sha256": source_sha256,
            "source_tar": {
                "path": _relative(archive),
                "sha256": archive_sha256,
                "member": card["source_member"],
                "member_sha256": member_sha256,
            },
            "metadata": {"path": _relative(metadata), "sha256": metadata_sha256},
            "candidate_card": {
                "path": _relative(CARD_LEDGER),
                "line": card_row["line"],
                "row_sha256": card_row["sha256"],
                "provenance_only": True,
            },
            "intake_status": PROBE_STATUS,
            "import_status": "not-imported",
            "consumed_by_search": False,
            "theorem_transfer": False,
            "automatic_promotion": False,
        })
        rows.append(public)
        verifications.append({
            "source_hash": source_sha256 == card["_source_sha256"],
            "archive_hash": archive_sha256 == card["_archive_sha256"],
            "archive_member": member_sha256 == source_sha256 == card["_source_sha256"],
            "metadata_hash": metadata_sha256 == card["_metadata_sha256"],
            "metadata_identity": card["arxiv"] in metadata_text
                and card["_archive_sha256"] in metadata_text,
            "one_card_row": len(selected_rows) == 1,
            "card_row": card_row["line"] == card["_card_line"]
                and card_row["sha256"] == card["_card_sha256"]
                and card_row["paper"] == card["arxiv"],
            "source_anchors": all(anchor_lines[anchor["label"]] == anchor["line"]
                                  for anchor in card["source_anchors"]),
        })

    result = seal({
        "schema": "Theory224-Wave30-literature-method-probes-v2",
        "wave_source": {"path": _relative(WAVE), "sha256": file_digest(WAVE)},
        "candidate_ledger": {
            "path": _relative(CARD_LEDGER),
            "anchor": "per-card SHA-256 of the UTF-8 JSONL row without its newline",
        },
        "cards": rows,
        "selection_policy": (
            "Retain source-scoped proof and hostile-test shapes only when their carrier, "
            "hypotheses, proof status, and missing receiver are explicit. Similar vocabulary "
            "does not create a theorem import."),
        "consumption_policy": (
            "All four entries are unconsumed method probes. This artifact creates no search "
            "dependency, grammar rule, theorem transfer, or automatic promotion."),
        "imports": [],
        "immediate_grammar_changes": [],
        "highest_value_successor": (
            "On the frozen bounded planar action kernel, orient only named local relations, "
            "enumerate every one-step critical overlap, test local diamonds, and compare the "
            "resulting normal-form partition with the existing receiver-action semantic classes."),
        "recommended_experiments": [
            "local-relation confluence audit on the frozen bounded planar action kernel",
            "pinching excess only after a positive-definite operator, orthogonal split, and inverse-trace functional exist",
            "convex-cone separation only with typed generators, a realizable witness, and any required fixed-data accessibility",
            "meet-valued guard histories only after guard polarity and explicit accepted-value sets are typed",
        ],
        "authority": "pinned primary-source method probes; unconsumed and not imported",
        "automatic_promotions": 0,
    })
    checks = {
        "four_cards": len(rows) == 4,
        "wave_hash_matches_pin": result["wave_source"]["sha256"] == WAVE_SHA256,
        "all_source_hashes_match_pins": all(row["source_hash"] for row in verifications),
        "all_archive_hashes_match_pins": all(row["archive_hash"] for row in verifications),
        "all_archive_members_match_sources": all(row["archive_member"] for row in verifications),
        "all_metadata_hashes_match_pins": all(row["metadata_hash"] for row in verifications),
        "all_metadata_identifies_archive_and_version": all(
            row["metadata_identity"] for row in verifications),
        "all_candidate_rows_unique_and_pinned": all(
            row["one_card_row"] and row["card_row"] for row in verifications),
        "all_source_labels_at_pinned_lines": all(
            row["source_anchors"] for row in verifications),
        "all_are_unconsumed_probes": all(
            row["intake_status"] == PROBE_STATUS
            and row["import_status"] == "not-imported"
            and not row["consumed_by_search"] for row in rows),
        "all_theorem_transfers_withheld": not any(row["theorem_transfer"] for row in rows),
        "c001_separates_diamonds_from_intervals": "do not prove recursive confluence"
            in next(row for row in rows if row["id"] == "W30-C001")["proposal"],
        "c004_retains_actual_positive_definite_hypothesis": "I-N positive definite"
            in next(row for row in rows if row["id"] == "W30-C004")["anchor"],
        "c007_retains_convex_cone_and_realizability_types": "target convex cone with typed sector generators"
            in next(row for row in rows if row["id"] == "W30-C007")["debt"]
            and "realizable global witness in the same receiver"
            in next(row for row in rows if row["id"] == "W30-C007")["debt"],
        "c006_retains_proof_status_and_acceptance_sets": "not yet Lean-formalized"
            in next(row for row in rows if row["id"] == "W30-C006")["source_scope"]
            and "explicit nested accepted-value sets"
            in next(row for row in rows if row["id"] == "W30-C006")["debt"],
        "no_imports_or_direct_grammar_ingestion": not result["imports"]
            and not result["immediate_grammar_changes"],
        "no_automatic_promotions": result["automatic_promotions"] == 0
            and not any(row["automatic_promotion"] for row in rows),
    }
    panel = finalize_panel({"schema": "Theory224-literature-method-probes-panel-v2",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-literature.json", result)
        write_json(ROOT / "theory224-literature-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "cards": [(row["id"], row["disposition"]) for row in result["cards"]],
                      "result_digest": result["digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
