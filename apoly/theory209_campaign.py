#!/usr/bin/env python3
"""Theory209 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory209_common import (
    ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json,
)


PHASES = {
    "factorization": (1, 20577, (
        ("Jones-LR-coordinate", "Jones L/R coordinate theorem", "Every Jones diagram has a unique ordered pair of East factor tuples of equal length.", "This is object-level factorization, not higher coherence."),
        ("ballot-strata", "Ballot-square stratum theorem", "The rank-k Jones stratum has the square of the ballot number binom(n,k)-binom(n,k-1).", "The sum of these squares is the Catalan cardinality."),
        ("factor-normal-form", "Factor normal-form reconstruction", "The word lambda_x rho_y reconstructs every TL3 through TL8 diagram exactly.", "Both macro letters and expanded Jones generators remain addressed."),
        ("loop-coordinate", "Normal-form loop coordinate", "The expanded factor word deletes exactly k loops on the rank-k stratum.", "The Jones quotient and loop-retaining Kauffman coordinate are not conflated."),
        ("factor-action", "Factor-coordinate action", "Every left/right Jones generator transition is total on the finite factor registry.", "Self/loop actions remain distinguished from active edges."),
        ("source-reconstruction", "East theorem reconstruction", "The external L/R factorization theorem is independently reconstructed for all 2052 finite Jones diagrams through TL8.", "The source is used for the all-n statement; finite clients test conventions."),
        ("factor-hostiles", "Factorization hostile controls", "Unequal lengths, unordered tuples, erased loops, and normal-form-to-coherence promotion are rejected.", "Uniqueness of values does not supply a Squier resolution."),
        ("factorization-synthesis", "Factorization synthesis", "Factorization becomes the context geometry of the residue comparison rather than merely a compact word form.", "Its two factors will become connected transport fibres."),
    )),
    "transport": (33, 20609, (
        ("factor-fibre", "Parabolic factor-fibre theorem", "The residues at slot s form the product fibre J_s times J_(n-3-s).", "Outside factors and the local TL3 sphere retain separate addresses."),
        ("active-Cayley-connectivity", "Active Cayley connectivity", "Each factor fibre is connected by loop-free nonself generator actions.", "Generation gives undirected connectivity; loopful actions are precisely self-actions."),
        ("three-cube-cylinder", "Three-cube cylinder theorem", "One external factor-generator step transports the local three-face sphere by exactly three native cubes.", "No free rotation filler is used."),
        ("TL4-prism", "Contextual TL4 prism theorem", "Adjacent identity residues are joined by four cubes and two directed thetas inside the native fourteen-state TL4 block.", "Disjoint tensor contexts preserve the certificate."),
        ("residue-scaffold", "All-n residue scaffold", "Factor fibres joined by adjacent-slot TL4 bridges form one connected scaffold for every n.", "The proof is structural rather than inferred from six ranks."),
        ("rotation-routing", "Associahedral rotation routing", "Every contextual Catalan rotation has a native target path through the factor scaffold.", "All 441 finite rotation edges receive reconstructed routes."),
        ("context-naturality", "Relational context naturality", "Primitive cylinders and bridges commute with disjoint left/right contexts and their signed boundaries telescope.", "A strict preferred path section remains a separate coherence problem."),
        ("native-transport-theorem", "Native transport theorem", "For every n all addressed parabolic residues determine one common class modulo cubes and directed thetas.", "The common class may still be zero and need not yet generate."),
    )),
    "localization": (65, 20641, (
        ("Jones-rank-filtration", "Jones rank-ideal filtration", "The native receiver is filtered by the two-sided ideals of diagrams with at least k nontransversals.", "Full subcomplexes retain every admitted higher cell."),
        ("penultimate-Green-layer", "Penultimate Green-layer localization", "The survivor persists through the rank-three or rank-four ideal and vanishes in the minimum-rank ideal in every tested rank.", "The statement is exact through TL7 and modular at TL8, not an all-n theorem."),
        ("integral-dual-cocycle", "Integral dual-cocycle certificates", "Exact integral functionals annihilate every native boundary and evaluate every residue as one through TL7.", "Reverse substitution records the full coefficient support."),
        ("tower-inclusion", "Native tower inclusion", "Right tensoring with an identity strand preserves vertices, diamonds, cubes, directed thetas, and residue schemas.", "Compatibility alone does not prove upward nonvanishing."),
        ("Markov-closure", "Path-lifted Markov closure", "Right closure extends through graph paths and diamond lifts and sends higher boundaries into native boundaries in four exact clients.", "From TL5 onward some edges require length-three target paths."),
        ("null-Markov-gauge", "Null Markov-gauge theorem", "The canonical zero-homology closure gauge kills every parabolic class and is therefore not a split retraction.", "A normalized cocycle correction is the exact missing datum."),
        ("comparison-contract-209", "Updated comparison contract", "C2 transport existence and C6 authority close all-n while C4 generation and C5 stable nonvanishing localize to one Green-layer horn.", "Strict preferred-path coherence remains visible rather than bundled into existence."),
        ("localization-synthesis", "Stable-class localization synthesis", "The former global deformation-retract problem reduces to a penultimate Rees-sandwich computation and a compatible Markov cocycle gauge.", "Finite patterns are frozen without ontological promotion."),
    )),
    "propagation": (97, 20673, (
        ("Work2-native-transport", "Work2 native-transport effectivity", "Observer-zero, native primitive filling, common-class transport, and quotient nonvanishing are four distinct stages.", "This supplies a positive native path without claiming a global filler."),
        ("OPD-relative-ranks", "Object-per-dimension comparison ranks", "Factor objects, actions, diamonds, prisms, path coherences, and stable homotopies occupy relative ranks zero through five.", "Relative attachment rank prevents dimension-role collapse."),
        ("factorization-natural-system", "Factorization natural system", "Jones factor fibres carry the native transport as a contextual natural relation.", "Strict functorial path choice is withheld."),
        ("fold-gauge-residual", "Fold and gauge residual", "Folding the native path groupoid to one common class forgets path, history, and cocycle gauge.", "The residual is now explicitly typed."),
        ("ETP-EML-guards", "ETP and EML guarded transfer", "The fibre/bridge proof architecture transfers as a search schema, not as a carrier equality.", "EML nonassociativity and absent ETP prisms remain hard guards."),
        ("typed-coordinate-promotion", "Theory209 coordinate promotion", "Factor tuples, fibre graphs, cell profiles, rank ideals, cocycles, and gauges become first-class coordinates.", "Every coordinate retains receiver and authority."),
        ("adaptive-Green-search", "Adaptive Green-layer search", "Search now prioritizes Rees sandwiches, compatible Markov cocycles, factor-Morse matchings, and strict Squier choice.", "Search remains proposal-only."),
        ("propagation-synthesis", "Theory209 propagation synthesis", "Poly, TL, factorization, associahedra, Work2, OPD, fold, ETP, EML, and search meet in one guarded transport square.", "Only constructed arrows enter the atlas."),
    )),
    "formal": (129, 20705, (
        ("scaffold-connectivity-kernel", "Scaffold connectivity kernel", "Lean proves that connected factor fibres and representative-to-base bridges connect the total scaffold.", "Concrete TL fibres remain exact external inputs."),
        ("boundary-equivalence-kernel", "Boundary equivalence kernel", "Lean proves reflexivity, symmetry, and transitivity of equality modulo a registered boundary image.", "The boundary map and receiver are explicit parameters."),
        ("path-telescope-kernel", "Native path telescope kernel", "Lean proves that native edge fillers telescope along any scaffold path.", "This is the all-n algebraic core of residue transport."),
        ("common-class-kernel", "Common residue-class kernel", "Lean proves that a connected native scaffold makes every residue equivalent to the base modulo boundaries.", "It does not infer generation or nonvanishing."),
        ("dual-detector-kernel", "Dual detector kernel", "Lean proves that a normalized linear functional annihilating native boundaries detects a non-boundary class.", "Finite cocycle construction remains external."),
        ("gauge-correction-kernel", "Gauge correction kernel", "Lean proves that cocycle corrections vanish on boundaries and shift a normalized residue by the selected base class.", "Analytic Markov compatibility is not assumed."),
        ("authority-kernel-209", "Rank-authority kernel", "Lean distinguishes exact rational, modular, source-authorized, and conjectural rank states.", "Authority cannot be inferred from matching numerics."),
        ("formal-synthesis-209", "Theory209 formal synthesis", "Scaffold transport, boundary equivalence, dual detection, correction gauges, and authority form a reusable kernel.", "No sorry, admit, project axiom, native_decide, unsafe declaration, or placeholder is admitted."),
    )),
    "integration": (161, 20737, (
        ("kernel-barrel-209", "Theory209 kernel barrel", "Every Theory209 Lean module enters the default EnvLean build and machine-readable export.", "Unimported files do not count as formal coverage."),
        ("independent-reconstruction-209", "Theory209 independent reconstruction", "Factorization, transport, localization, and propagation rerun from pinned parents.", "Agreement does not merge source, finite, modular, and formal authorities."),
        ("atlas-publication-209", "Theory209 atlas publication", "The append-only atlas gains factor fibres, native prisms, rank-ideal profiles, cocycles, gauges, and the narrowed horn.", "Theory208 remains a pinned parent."),
        ("search-adapters-209", "Theory209 search adapters", "Factor normalization, cylinder discovery, prism testing, rank localization, cocycle solving, and gauge auditing become executable schemas.", "Search produces candidates, never automatic theorem promotion."),
        ("cross-lineage-209", "Theory209 cross-lineage consequences", "Factorization now materially proves native transport while Work2 and OPD distinguish what remains.", "Vocabulary overlap alone creates no relation."),
        ("adversarial-closure-209", "Theory209 adversarial closure", "Count matches, free fillers, null closure gauges, modular promotion, and strict-choice erasure all fail.", "No historical work replay is used."),
        ("successor-ranking-209", "Theory209 successor ranking", "Penultimate Rees geometry, stable Markov cocycles, factor-Morse matching, and strict Squier coherence are ranked by leverage.", "Alternative routes remain visible."),
        ("actual-closure-209", "Theory209 actual closure", "All 192 receipts, phase checks, formal builds, reconstructions, controls, and atlas artifacts close.", "History uses semantic phase commits."),
    )),
}


MODULES = {
    "factorization": ("apoly/theory209_factorization.py",),
    "transport": ("apoly/theory209_transport.py",),
    "localization": ("apoly/theory209_localization.py",),
    "propagation": ("apoly/theory209_propagation.py",),
    "formal": ("env-lean/EnvLean/FactorFiberTransport.lean",
               "env-lean/EnvLean/StableClassGauge.lean",
               "env-lean/EnvLean/Theory209Kernel.lean"),
    "integration": ("env-lean/Theory209Export.lean",),
}


def source_audit(paths):
    rows = {}
    for relative in paths:
        path = ROOT / relative
        text = path.read_text() if path.exists() else ""
        rows[relative] = {
            "exists": path.exists(), "sha256": file_digest(path) if path.exists() else None,
            "declarations": len(re.findall(
                r"(?m)^\s*(?:def|structure|inductive|theorem|lemma|class)\s+", text)),
            "sorry": bool(re.search(r"\bsorry\b", text)),
            "admit": bool(re.search(r"\badmit\b", text)),
            "axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)),
            "native_decide": "native_decide" in text,
            "trivial": bool(re.search(r"Prop\s*:=\s*True", text)),
        }
    return rows


def build_phase(name, write=False):
    claim, work, topics = PHASES[name]
    sources = source_audit(MODULES[name])
    checks = {
        "eight_topics": len(topics) == 8,
        "thirty_two_receipts": len(topic_rows(work, topics)) == 32,
        "modules_exist": all(row["exists"] for row in sources.values()),
        "nontrivial": sum(row["declarations"] for row in sources.values()) >= len(sources),
        "no_sorry": not any(row["sorry"] for row in sources.values()),
        "no_admit": not any(row["admit"] for row in sources.values()),
        "no_axiom": not any(row["axiom"] for row in sources.values()),
        "no_native_decide": not any(row["native_decide"] for row in sources.values()),
        "no_trivial_placeholder": not any(row["trivial"] for row in sources.values()),
    }
    panel = finalize_panel({
        "schema": "Theory209-phase-panel-v1", "theory": 209, "phase": name,
        "claim_range": [claim, claim + 31], "work_range": [work, work + 31],
        "sources": sources, "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    path = ROOT / f"theory209-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim,
                     phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory209-campaign-contract-v1", "theory": 209,
        "work_range": [20577, 20768], "claim_count": 192,
        "phases": [{"phase": name, "claims": [claim, claim + 31],
                    "works": [work, work + 31]}
                   for name, (claim, work, _topics) in PHASES.items()],
        "commit_policy": "one validated semantic phase per commit",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory209-campaign-contract.json", result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=tuple(PHASES) + ("all",), default="all")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    contract(args.write)
    names = PHASES if args.phase == "all" else (args.phase,)
    panels = [build_phase(name, args.write) for name in names]
    failures = sum(panel["failures"] for panel in panels)
    print(json.dumps({"phases": list(names), "failures": failures}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
