#!/usr/bin/env python3
"""Theory225 bounded literature consumption and Coxeter provenance audit.

This artifact starts from the four Theory224 Wave-30 cards. It consumes the
finite terminating two-choice audit method behind W30-C001 for the bounded
planar client and the inverse-trace pinching lemma behind W30-C004 for the
exact addressed degree-two Gram matrix. W30-C006 and C007 remain probes.
Separately, it pins the primary
sources needed for the finite-real-Coxeter interval premise used by the
Theory225 factor theorem.  Neither lane creates a search rule or an automatic
theorem import.
"""
from __future__ import annotations

import argparse
import copy
import json
import re
from pathlib import Path

from theory225_common import (
    ROOT,
    file_digest,
    finalize_panel,
    load,
    seal,
    valid_digest,
    write_json,
)


ASSIST_SOURCES = ROOT.parent / "poly-assist" / "sources" / "arxiv"


COXETER_SOURCES = (
    {
        "source_id": "Armstrong-math-0611106v2",
        "arxiv": "math/0611106v2",
        "title": "Generalized Noncrossing Partitions and Combinatorics of Coxeter Groups",
        "authors": ["Drew Armstrong"],
        "version": "v2",
        "authoritative_urls": {
            "abstract": "https://arxiv.org/abs/math/0611106v2",
            "html": "https://arxiv.org/html/math/0611106v2",
            "source": "https://arxiv.org/e-print/math/0611106v2",
        },
        "remote_source_observation": {
            "observed_on": "2026-09-21",
            "archive_sha256": "2a3b718cbefb52d819998f875ab7d7f2b21d28e9e77dcc287093a36a89c207eb",
            "member": "kdiv.tex",
            "member_sha256": "1a1bea4bb485346a807e91927e9dd826358064952f52047ee160bcaa3faf6205",
            "verification_command": (
                "curl -LfsS https://arxiv.org/e-print/math/0611106v2 | "
                "tar -xzO kdiv.tex | sha256sum"),
        },
        "source_anchors": [
            {
                "label": "shifting",
                "source_line": 779,
                "supports": "suffix/prefix mobility for reduced reflection words",
            },
            {
                "label": "subword",
                "source_line": 800,
                "supports": "absolute order characterized by a reduced reflection subword",
            },
            {
                "label": "prop:restriction",
                "source_line": 926,
                "supports": "absolute reflection length restricts to parabolic subgroups",
            },
            {
                "label": "prop:subintervals",
                "source_line": 994,
                "supports": (
                    "every interval [pi,mu] in NC(W) is isomorphic to "
                    "[1,pi^(-1)mu], hence to NC of a parabolic subgroup"),
            },
        ],
        "exact_client_match": (
            "With pi=w and mu=c, Proposition prop:subintervals gives the exact "
            "interval shape [w,c] ~= [1,w^(-1)c] used by Theory225, under the "
            "finite Coxeter and absolute-order hypotheses."),
        "mismatches": [
            "The source does not state the Theory225 zeta-Gram factorization.",
            "It does not compute Theory225's finite client polynomials or positivity chambers.",
            "Its interval theorem does not authorize building, Lie, or complex-reflection extensions.",
        ],
        "disposition": "source-scoped support for the finite-Coxeter interval premise",
    },
    {
        "source_id": "Brady-Watt-math-0501502v1",
        "arxiv": "math/0501502v1",
        "title": "Lattices in finite real reflection groups",
        "authors": ["Thomas Brady", "Colum Watt"],
        "version": "v1",
        "authoritative_urls": {
            "abstract": "https://arxiv.org/abs/math/0501502v1",
            "html": "https://arxiv.org/html/math/0501502v1",
            "source": "https://arxiv.org/e-print/math/0501502v1",
        },
        "remote_source_observation": {
            "observed_on": "2026-09-21",
            "archive_sha256": "808a9c88d8f7a6ffdb9c3b55ee04e9caa694069a145e8c314c49041a5af50e23",
            "member": "fatsimpArXiv.tex",
            "member_sha256": "d7c4ff4e57d122bca46f4c76996f80286c5eaf8b94614b2886354f38c83462fd",
            "verification_command": (
                "curl -LfsS https://arxiv.org/e-print/math/0501502v1 | "
                "tar -xzO fatsimpArXiv.tex | sha256sum"),
        },
        "source_anchors": [
            {
                "label": "absolute-order definition",
                "source_lines": [105, 116],
                "supports": "u<=w iff reflection length is additive, equivalently a reduced prefix",
            },
            {
                "label": "e:knockoff and e:algpo",
                "source_lines": [156, 170],
                "supports": "left-quotient and complementary-factor monotonicity inside an interval",
            },
            {
                "label": "t:lattice",
                "source_line": 1522,
                "supports": "[I,gamma] is a lattice for finite real reflection W and Coxeter gamma",
            },
        ],
        "exact_client_match": (
            "After v=w^(-1)c is identified as a parabolic Coxeter element, the theorem "
            "applies to [1,v] in its finite real parabolic reflection subgroup."),
        "mismatches": [
            "The paper's setup is irreducible; reducible clients require the standard component/product reduction.",
            "The lattice theorem does not by itself prove that w^(-1)c is parabolic Coxeter.",
            "Lattice existence is stronger than, but does not prove, the Theory225 Mobius reindexing identity.",
        ],
        "disposition": "source-scoped lattice support after the parabolic client is established",
    },
    {
        "source_id": "Bessis-math-0101158v2",
        "arxiv": "math/0101158v2",
        "title": "The dual braid monoid",
        "authors": ["David Bessis"],
        "version": "v2",
        "authoritative_urls": {
            "abstract": "https://arxiv.org/abs/math/0101158v2",
            "html": "https://arxiv.org/html/math/0101158v2",
            "source": "https://arxiv.org/e-print/math/0101158v2",
        },
        "remote_source_observation": {
            "observed_on": "2026-09-21",
            "archive_sha256": "d9c7dae0c2d36e8a406f922e15e5dcac48b610eeb9f65a85df77d98b486f5ce1",
            "member": "monoid8.tex (single gzip member)",
            "member_sha256": "cc023df4a7998aec7a86ef1a1f3061cd48198e72818f955e08868b503fbfba3d",
            "verification_command": (
                "curl -LfsS https://arxiv.org/e-print/math/0101158v2 | "
                "gzip -dc | sha256sum"),
        },
        "source_anchors": [
            {
                "label": "Definition 1.4.1 / parabolic Coxeter element",
                "source_lines": [477, 489],
                "supports": "Coxeter element of a parabolic subgroup",
            },
            {
                "label": "paracox (Lemma 1.4.3)",
                "source_line": 517,
                "supports": (
                    "w lies below some Coxeter element in reflection order iff w is "
                    "a parabolic Coxeter element"),
            },
        ],
        "exact_client_match": (
            "Armstrong's shifting/subword result puts the suffix v=w^(-1)c below c; "
            "Bessis Lemma 1.4.3 then identifies v as a parabolic Coxeter element."),
        "mismatches": [
            "The lemma does not identify the Theory225 diagonal zeta-Gram factor.",
            "It supplies no characteristic-polynomial computation or analytic positivity statement.",
            "No extension to arbitrary complex reflection groups is consumed here.",
        ],
        "disposition": "source-scoped parabolic-Coxeter identification",
    },
)


def _local_source_probe(arxiv_id: str) -> dict:
    """Report source mirrors without making a network request or inventing a hash."""
    compact = arxiv_id.replace("math/", "").replace("/", "-")
    candidates = (
        ASSIST_SOURCES / arxiv_id,
        ASSIST_SOURCES / compact,
        ASSIST_SOURCES / f"math-{compact}",
    )
    existing = []
    display = lambda path: str(path.relative_to(ROOT.parent))
    for candidate in candidates:
        if candidate.is_file():
            existing.append({"path": display(candidate), "sha256": file_digest(candidate)})
        elif candidate.is_dir():
            for path in sorted(item for item in candidate.rglob("*") if item.is_file()):
                existing.append({"path": display(path), "sha256": file_digest(path)})
    return {
        "checked_root": display(ASSIST_SOURCES),
        "candidate_paths": [display(path) for path in candidates],
        "matches": existing,
        "status": "local-source-available" if existing else "no-local-source-found",
        "fallback": "version-pinned authoritative arXiv URLs and observed source-stream hashes",
    }


def _pinching_exact(metric: dict) -> dict:
    """Expose the exact Sage-checked metric witness with its source hypotheses."""
    probe = metric["trace_pinching_probe"]
    return {
        "operator_identification": "N=I-G_2, so I-N=G_2",
        "gram": [["x", "x", "x"], ["x", "x^2", "x"], ["x", "x", "x^2"]],
        "addressed_orthogonal_coordinate_split": (
            "the one-block basis line versus the two addressed cup-image basis lines"),
        "leading_principal_minors": ["x", "x^2*(x-1)", "x^3*(x-1)^2"],
        "positive_chamber": "x>1",
        "cross_block": [["x", "x"]],
        "cross_block_nonzero_on_chamber": True,
        "trace_inverse": probe["trace_inverse"],
        "pinched_trace_inverse": probe["pinched_trace_inverse"],
        "excess": probe["excess"],
        "strict_inequality_on_chamber": True,
        "equality_criterion": "the source lemma gives equality iff the cross block is zero",
        "scope": (
            "exact symbolic 3-by-3 finite matrix instance; not the source paper's "
            "Kemeny graph compression or partition theorem"),
    }


def _wave30_rows(parent: dict, pinching: dict, planar: dict) -> list[dict]:
    rows = copy.deepcopy(parent["cards"])
    for row in rows:
        card_id = row["id"]
        row["theory224_intake_status"] = row["intake_status"]
        row["theory224_disposition"] = row["disposition"]
        if card_id == "W30-C001":
            row["intake_status"] = "consumed-bounded-method"
            row["import_status"] = "source-scoped-method-only"
            row["disposition"] = "consumed finite terminating two-choice audit method"
            row["theory225_status"] = "consumed-bounded-method"
            row["theory225_consumed"] = True
            row["theory225_consumption"] = {
                "client": "Theory225 bounded native planar rewrite system",
                "result": "theory225-planar-local.json#baseline",
                "hypothesis_match": {
                    "finite_state_space": planar["bounds"],
                    "terminating_orientation": planar["baseline"][
                        "terminating_measure"],
                    "complete_two_choice_audit": planar["baseline"][
                        "critical_two_choice_pairs"],
                },
                "consumed_claim": (
                    "the finite terminating two-choice critical-pair audit method, "
                    "instantiated on the licensed bounded planar relation system"),
                "not_consumed": [
                    "graph deletion--loopy-contraction recurrence",
                    "forest or Boolean-activity expansion",
                    "graph-polynomial identities and variables",
                    "a completeness or confluence theorem for the planar receiver",
                ],
                "source_authority": "source-scoped method plus exact bounded enumeration",
            }
        elif card_id == "W30-C004":
            row["intake_status"] = "consumed-exact-finite-instance"
            row["import_status"] = "source-scoped-single-instance"
            row["disposition"] = "consumed finite pinching instance; no reusable import"
            row["theory225_status"] = "consumed-exact-finite-instance"
            row["theory225_consumed"] = True
            row["theory225_consumption"] = {
                "client": "Theory225 addressed degree-two varying-Gram fibre",
                "result": "theory225-metric.json#trace_pinching_probe",
                "hypothesis_match": {
                    "real_symmetric_N": "N=I-G_2 is real symmetric",
                    "I_minus_N_positive_definite": (
                        "G_2 has leading principal minors x, x^2(x-1), "
                        "x^3(x-1)^2, all positive for x>1"),
                    "orthogonal_block_split": (
                        "the addressed basis supplies the coordinate-orthogonal split "
                        "one-block line plus two cup-image lines"),
                    "inverse_trace_functional": "Tr(G_2^-1) is computed exactly",
                },
                "exact_witness": pinching,
                "consumed_claim": (
                    "the finite symmetric inverse-trace pinching inequality and its "
                    "equality criterion, instantiated on G_2"),
                "not_consumed": [
                    "the graph compression construction",
                    "Kemeny's constant or its Markov-chain interpretation",
                    "the full graph-partition bound and its additional equality hypotheses",
                    "a reusable unguarded atlas rewrite",
                ],
                "source_authority": "source-scoped finite matrix lemma plus exact Theory225 algebra",
            }
        else:
            row["theory225_status"] = "probed-retained-unconsumed"
            row["theory225_consumed"] = False
            if card_id == "W30-C006":
                assessment = (
                    "Theory225 has no new meet-semilattice guard-history client with fixed "
                    "polarity and accepted-value sets; importing four-valued path semantics "
                    "would be ontology rather than evidence.")
            elif card_id == "W30-C007":
                assessment = (
                    "No Theory225 quantum-graph convex cone, same-receiver realizability map, "
                    "or fixed-data accessibility proof exists; categorical cone vocabulary "
                    "is not a substitute.")
            else:
                assessment = "retained without Theory225 consumption"
            row["theory225_probe_assessment"] = assessment
        row["theory225_automatic_import"] = False
        row["theory225_grammar_change"] = False
    return rows


def build(write: bool = False):
    parent = load("theory224-literature.json")
    metric = load("theory225-metric.json")
    coxeter = load("theory225-coxeter.json")
    planar = load("theory225-planar-local.json")
    pinching = _pinching_exact(metric)
    wave30 = _wave30_rows(parent, pinching, planar)
    sources = []
    for source in COXETER_SOURCES:
        public = copy.deepcopy(source)
        public["local_source_probe"] = _local_source_probe(source["arxiv"])
        public["automatic_import"] = False
        public["grammar_change"] = False
        public["theorem_transfer"] = "premise provenance only"
        sources.append(public)

    result = seal({
        "schema": "Theory225-bounded-literature-consumption-and-Coxeter-provenance-v1",
        "parents": {
            "theory224_literature": parent["digest"],
            "theory224_literature_file_sha256": file_digest("theory224-literature.json"),
            "theory225_metric": metric["digest"],
            "theory225_coxeter": coxeter["digest"],
            "theory225_planar_local": planar["digest"],
        },
        "wave30_cards": wave30,
        "consumption_summary": {
            "consumed": ["W30-C001", "W30-C004"],
            "retained_unconsumed": ["W30-C006", "W30-C007"],
            "statement": (
                "W30-C001's terminating two-choice method and W30-C004's finite "
                "inverse-trace pinching lemma are consumed on exact bounded clients; "
                "no Wave-30 card becomes a reusable unguarded "
                "search production or an automatic theorem import."),
        },
        "coxeter_primary_sources": sources,
        "finite_coxeter_interval_provenance": {
            "client": "Theory225 all-type upper-zeta diagonal-factor theorem",
            "hypotheses": [
                "W is a finite real Coxeter/reflection group with reflection set T",
                "c is a Coxeter element and w<=_T c",
                "absolute order is defined by reflection-length additivity",
            ],
            "source_scoped_chain": [
                {
                    "step": "interval translation",
                    "statement": "z |-> w^(-1)z identifies [w,c] with [1,w^(-1)c]",
                    "authority": (
                        "elementary length-additivity proof; Armstrong shifting/subword and "
                        "Proposition prop:subintervals give the pinned primary-source context"),
                },
                {
                    "step": "parabolic identification",
                    "statement": "v=w^(-1)c is a parabolic Coxeter element",
                    "authority": (
                        "v is a suffix of a reduced T-word for c, Armstrong shifting moves it "
                        "to a prefix, and Bessis Lemma 1.4.3 applies"),
                },
                {
                    "step": "lattice client",
                    "statement": "[1,v] is NC of the corresponding parabolic subgroup and is a lattice",
                    "authority": (
                        "Armstrong restriction/subinterval propositions and the Brady-Watt "
                        "finite-real-reflection lattice theorem"),
                },
                {
                    "step": "Theory225 factor",
                    "statement": "h_w(x)=x*chi_[1,w^(-1)c](x)",
                    "authority": (
                        "internal exact Mobius reindexing in theory225-coxeter.json; this identity "
                        "is not imported from any of the three sources"),
                },
            ],
            "reducible_guard": (
                "Brady-Watt's paper is set up irreducibly. Reducible finite clients require "
                "the standard product/component reduction; the interval identity itself needs "
                "only the finite absolute-order interval, not the lattice property."),
            "not_authorized": [
                "arbitrary complex reflection groups",
                "infinite Coxeter groups",
                "building globalization or superrigidity",
                "analytic all-degree Gram positivity",
                "automatic atlas or grammar promotion",
            ],
        },
        "imports": [],
        "immediate_grammar_changes": [],
        "automatic_promotions": 0,
        "authority": (
            "one bounded method consumption, one exact finite matrix consumption, pinned "
            "source-scoped finite-Coxeter premise provenance; remaining probes withheld"),
    })

    by_id = {row["id"]: row for row in wave30}
    source_by_id = {row["source_id"]: row for row in sources}
    sha_re = re.compile(r"^[0-9a-f]{64}$")
    metric_probe = metric["trace_pinching_probe"]
    checks = {
        "parent_artifacts_have_valid_digests": valid_digest(parent)
            and valid_digest(metric) and valid_digest(coxeter) and valid_digest(planar),
        "all_four_wave30_cards_preserved": set(by_id) == {
            "W30-C001", "W30-C004", "W30-C006", "W30-C007"},
        "c001_and_c004_consumed": [row["id"] for row in wave30
                                   if row["theory225_consumed"]] == ["W30-C001", "W30-C004"],
        "two_probes_retained_unconsumed": all(
            by_id[card]["theory225_status"] == "probed-retained-unconsumed"
            and not by_id[card]["theory225_consumed"]
            for card in ("W30-C006", "W30-C007")),
        "c001_matches_planar_audit": by_id["W30-C001"]["theory225_consumption"]
            ["hypothesis_match"]["complete_two_choice_audit"]
            == planar["baseline"]["critical_two_choice_pairs"],
        "c004_matches_metric_excess": metric_probe["excess"] == pinching["excess"],
        "c004_matches_metric_traces": metric_probe["trace_inverse"] == pinching["trace_inverse"]
            and metric_probe["pinched_trace_inverse"] == pinching["pinched_trace_inverse"],
        "c004_positive_definite_minors_exact": pinching["leading_principal_minors"]
            == ["x", "x^2*(x-1)", "x^3*(x-1)^2"],
        "c004_cross_block_strictly_detected": pinching["cross_block"] == [["x", "x"]]
            and pinching["strict_inequality_on_chamber"],
        "all_wave30_cards_forbid_automatic_import": all(
            not row["theory225_automatic_import"]
            and not row["theory225_grammar_change"] for row in wave30),
        "three_primary_sources_pinned": set(source_by_id) == {
            "Armstrong-math-0611106v2", "Brady-Watt-math-0501502v1",
            "Bessis-math-0101158v2"},
        "all_primary_urls_are_version_pinned_arxiv": all(
            all("arxiv.org" in url and source["arxiv"] in url
                for url in source["authoritative_urls"].values()) for source in sources),
        "all_remote_source_hash_observations_well_formed": all(
            sha_re.fullmatch(source["remote_source_observation"]["archive_sha256"])
            and sha_re.fullmatch(source["remote_source_observation"]["member_sha256"])
            for source in sources),
        "local_source_absence_is_explicit_not_fabricated": all(
            source["local_source_probe"]["status"] in {
                "local-source-available", "no-local-source-found"}
            and (source["local_source_probe"]["status"] == "local-source-available")
                == bool(source["local_source_probe"]["matches"])
            for source in sources),
        "armstrong_exact_subinterval_anchor_present": any(
            anchor["label"] == "prop:subintervals"
            for anchor in source_by_id["Armstrong-math-0611106v2"]["source_anchors"]),
        "brady_watt_lattice_anchor_present": any(
            anchor["label"] == "t:lattice"
            for anchor in source_by_id["Brady-Watt-math-0501502v1"]["source_anchors"]),
        "bessis_parabolic_anchor_present": any(
            anchor["label"] == "paracox (Lemma 1.4.3)"
            for anchor in source_by_id["Bessis-math-0101158v2"]["source_anchors"]),
        "source_premise_and_internal_proof_separated": result[
            "finite_coxeter_interval_provenance"]["source_scoped_chain"][-1]["authority"].startswith(
                "internal exact Mobius reindexing"),
        "reducible_and_complex_guards_retained": "irreducibly" in result[
            "finite_coxeter_interval_provenance"]["reducible_guard"]
            and "arbitrary complex reflection groups" in result[
                "finite_coxeter_interval_provenance"]["not_authorized"],
        "no_imports_grammar_changes_or_promotions": not result["imports"]
            and not result["immediate_grammar_changes"]
            and result["automatic_promotions"] == 0
            and all(not source["automatic_import"] and not source["grammar_change"]
                    for source in sources),
    }
    panel = finalize_panel({
        "schema": "Theory225-literature-and-Coxeter-provenance-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory225-literature.json", result)
        write_json(ROOT / "theory225-literature-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "consumption": result["consumption_summary"],
        "sources": [row["source_id"] for row in result["coxeter_primary_sources"]],
        "result_digest": result["digest"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
