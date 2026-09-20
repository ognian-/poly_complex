#!/usr/bin/env python3
"""Theory218 twelve-phase campaign contract and 384 Work receipts."""
from __future__ import annotations

import argparse
import json
import re

from theory218_common import (
    ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json,
)


PHASES = {
    "language": (1, 22689, (
        ("complete-bounded-language", "Complete bounded language", "Eleven diagram shapes cover direct, latent, residual, cone, fibre, fold, trace, totalizer, square, and higher constructions.", "The language is finite and extensible rather than ontologically complete."),
        ("typed-port-universe", "Typed port universe", "Eighty-five typed ports retain coefficients, interfaces, gradings, and receivers.", "Exact port equality is a hard composition gate."),
        ("parameter-domain-language", "Parameter domain language", "Finite exact domains represent powers, branches, contours, multiplicities, slopes, and trace coefficients.", "Bound exhaustion means unknown, never false."),
        ("three-synthesis-levels", "Three synthesis levels", "Expression, adapter, and meta-rule synthesis are explicit distinct levels.", "A meta-rule cannot erase its constituent routes."),
        ("six-axis-Pareto-loss", "Six-axis Pareto loss", "Type, guard, boundary, observer, native, and complexity defects form a partial objective.", "No scalar score is interpreted as probability of truth."),
        ("residual-language-separation", "Residual language separation", "Additive, group, chain, fold, descent, Fox, and factor residuals remain typed.", "Superficial numerical agreement cannot coerce residual languages."),
        ("virtual-indexed-construction", "Virtual indexed construction", "Indexed families remain symbolic until a checker or backend requests materialization.", "The schema avoids unconditional microscopic expansion."),
        ("language-phase-synthesis", "Language phase synthesis", "The original construction-synthesis proposal now has a complete bounded syntax.", "The authority firewall is part of the syntax contract."),
    )),
    "parameters": (33, 22721, (
        ("power-jet-inversion", "Power jet inversion", "The value, first jet, and second jet of z to the minus s at one recover s and its consistency law exactly.", "Six masked rational cases close."),
        ("power-jet-hostile", "Power jet hostile", "A correct first jet with an inconsistent second jet is rejected.", "Pointwise value agreement cannot fit a power law."),
        ("gamma-pole-spacing", "Gamma pole spacing", "Arithmetic pole lattices recover gamma slope, shift, sign, and multiplicity.", "Ordered occurrences and roles remain explicit."),
        ("Fox-parameter-recovery", "Fox parameter recovery", "Four masked Fox-related packets recover their bounded parameter data.", "Recovered parameters do not by themselves prove contour admissibility."),
        ("multiplicity-erasure-hostile", "Multiplicity erasure hostile", "Erasing a repeated gamma occurrence changes residue jet order and is rejected.", "Set support cannot replace a multiset."),
        ("branch-contour-hostiles", "Branch and contour hostiles", "Missing branches and contours on poles fail with named defects.", "Analytic guards are not optional decorations."),
        ("exact-parameter-certificates", "Exact parameter certificates", "Every accepted fit carries an exact rational or symbolic certificate.", "Numerical regression is not used as authority."),
        ("parameter-phase-synthesis", "Parameter phase synthesis", "Local EML jets and global Fox pole geometry now participate in one fitting layer.", "Their semantic roles remain distinct."),
    )),
    "adapters": (65, 22753, (
        ("constructive-backward-synthesis", "Constructive backward synthesis", "Adapter bodies are assembled backwards from primitive typed productions.", "Named high-level adapters are not supplied as terminals."),
        ("deep-relift-body", "Deep relift body", "A six-step body constructs the deep filler from operation enumeration, commutation, orientation, selection, and solving.", "Every intermediate sort is exposed."),
        ("EML-Fox-body", "EML--Fox body", "Pole fitting, contour choice, and branch choice assemble a Fox parameter packet.", "Multiplicity and occurrence guards must discharge."),
        ("planar-insertion-body", "Planar insertion body", "Alternating colouring followed by typed insertion constructs the bounded planar insertion action.", "This is not a full planar tangle action."),
        ("native-Fuss-hole-report", "Native Fuss hole report", "The open target reports cap/cup, annular rotation, trace compatibility, and von Neumann completion.", "Open inputs are retained rather than hallucinated."),
        ("virtual-schema-body", "Virtual schema body", "A symbolic indexed family refines to a virtual construction without materialization.", "Runtime scheduling remains downstream."),
        ("Pareto-body-pruning", "Pareto body pruning", "Dominance pruning preserves routes incomparable in debt, authority, and complexity.", "Visibility ranking never promotes a route."),
        ("adapter-phase-synthesis", "Adapter phase synthesis", "The atlas can now ask for executable construction bodies rather than only path names.", "Depth and width exhaustion remain unknown."),
    )),
    "checkers": (97, 22785, (
        ("deep-chain-checker-218", "Deep chain checker", "The proposed six-cell chain is checked against the 24-cell target exactly.", "The first nonzero residual address is returned on failure."),
        ("parameter-checker-218", "Parameter checker", "Power jets and pole lattices are reconstructed independently from proposed parameters.", "Wrong Hessians and irregular lattices fail."),
        ("operad-checker-218", "Operad checker", "Nested associativity and disjoint interchange are checked on the bounded coloured ternary basis.", "The finite bound is recorded."),
        ("native-Fuss-refusal-218", "Native Fuss refusal", "The checker refuses a tube construction missing four native inputs.", "Observer matches cannot substitute for constructors."),
        ("failure-language-registry", "Failure language registry", "Chain, type, guard, branch, multiplicity, and native defects have separate counterexample packets.", "Counterexamples retain their semantic language."),
        ("five-CEGIS-clients", "Five CEGIS clients", "Five construction requests execute counterexample-guided refinement.", "Four close and the native Fuss request remains honestly open."),
        ("checker-promotion-firewall", "Checker promotion firewall", "Checker success authorizes only its scoped adapter body.", "No theorem-promotion API exists."),
        ("checker-phase-synthesis", "Checker phase synthesis", "Exact feedback now drives synthesis rather than merely auditing after search.", "Human mathematical ingestion remains final."),
    )),
    "automata": (129, 22817, (
        ("occurrence-automaton-218", "Occurrence automaton", "Expression, factor, cell, and colour occurrences remain addressed through four iterations.", "Folding never erases multiplicity silently."),
        ("history-automaton-218", "History automaton", "Branch, contour, derivation, and checker histories occupy an independent state projection.", "Equal outputs may retain different histories."),
        ("prospective-automaton-218", "Prospective automaton", "Missing sorts and counterexamples drive future construction requests.", "Search requests are not claims."),
        ("coupled-automata-state", "Coupled automata state", "The three projections are coupled by shared event identifiers without being collapsed.", "All three have four nontrivial states."),
        ("counterexample-minimization", "Counterexample minimization", "Failures are shrunk while retaining the first semantic defect.", "Minimality is bounded by the checker language."),
        ("four-masked-body-recoveries", "Four masked body recoveries", "Deep relift, Fox parameters, planar insertion, and virtual indexing are reconstructed after masking.", "Recovery uses primitives rather than a direct shortcut."),
        ("semantic-fixed-point-218", "Semantic fixed point", "The bounded loop stops when candidate, history, and request state cease changing.", "A fixed point is not global completeness."),
        ("automata-phase-synthesis", "Automata phase synthesis", "The three previously separate automata now operate as one feedback system.", "Their projections remain independently inspectable."),
    )),
    "meta_grammar": (161, 22849, (
        ("role-normalization", "Role normalization", "Checked construction traces normalize to semantic roles before anti-unification.", "Rule names alone do not define a pattern."),
        ("structural-anti-unification", "Structural anti-unification", "Successful ASTs expose shared typed holes and retained subtrees.", "Constituent routes remain present."),
        ("typed-transform-schema", "Typed transform schema", "A transform--check--discharge pattern is proposed across exact clients.", "It remains quarantined pending external clients."),
        ("CEGIS-schema", "CEGIS schema", "Counterexample--refine--recheck is recovered as a candidate rule schema.", "The proposal describes process, not truth."),
        ("relative-completion-schema", "Relative completion schema", "A separator--extension--completion pattern is exposed by the deep relift correction.", "It is not generalized beyond checked receivers."),
        ("rule-schema-operations", "Rule-schema operations", "Compose, abstract, specialize, orient, guard, and retain operations act on productions.", "No operation mutates the live grammar automatically."),
        ("meta-grammar-authority", "Meta-grammar authority", "Repeated usefulness controls visibility but leaves authority at proposal.", "Learned weights are not mathematical confidence."),
        ("meta-phase-synthesis", "Meta phase synthesis", "Meta-search can now propose interpretable macro-rules with exact adoption obligations.", "The grammar remains append-only and human-reviewed."),
    )),
    "atlas_search": (193, 22881, (
        ("full-atlas-interface-index", "Full-atlas interface index", "All 25,581 Theory217 nodes are scanned and 2,002 receive heuristic typed interfaces.", "Token-derived interfaces remain low authority."),
        ("strict-disconnected-search", "Strict disconnected search", "Typed pairs with no path of length at most two yield 2,230 strict construction candidates.", "A diverse portfolio prevents one rule from monopolizing review."),
        ("recursive-multihop-search", "Recursive multihop search", "Quarantined candidate outputs feed bounded depth-three production search.", "Virtual outputs never become atlas facts."),
        ("two-axis-relaxation", "Two-axis relaxation", "Representation-family and receiver-analogue widening yields 3,683 quarantined candidates.", "Every relaxed row carries explicit debt."),
        ("branch-route-candidate", "Branch route candidate", "Folded EML and branch routing meet as a conditional occurrence-level descent question.", "One global branch choice is insufficient."),
        ("Mellin-Fox-hole-candidate", "Mellin--Fox hole candidate", "Relaxed search exposes gamma factorization and contour chamber as missing adapters.", "Mellin packets do not coerce directly to gamma parameters."),
        ("relaxation-separators", "Relaxation separators", "Jet-as-branch and token-derived gamma proposals are rejected or demoted.", "Negative triage improves future structural indexing."),
        ("atlas-search-synthesis", "Atlas search synthesis", "Strict, recursive, and relaxed search run over the actual parent atlas with no automatic promotions.", "Manual adjudication remains mandatory."),
    )),
    "global_relift": (225, 22913, (
        ("global-five-cell-enumeration", "Global five-cell enumeration", "The frozen TL7 carrier has 488 five-cubes and 92 theta-squares.", "The registry is constructor-qualified."),
        ("deep-five-cell-enumeration", "Deep five-cell enumeration", "Exactly 204 enumerated five-cells are wholly deep.", "Deepness is evaluated before quotienting."),
        ("global-rank-ledger", "Global rank ledger", "The global registry has C4 2121, C5 580, ranks 1565 and 524, and bounded H4/H5 32/56.", "All ranks are exact over the frozen rational chain model."),
        ("deep-rank-ledger", "Deep rank ledger", "The deep registry has C4 724, C5 204, ranks 520 and 184, and bounded H4/H5 20/20.", "No claim is made beyond the constructor class."),
        ("six-cube-filler", "Six-cube filler", "Six addressed fully deep five-cubes with alternating signs fill the 24-cell relift difference exactly.", "The full signed chain is published."),
        ("coordinate-796-scope-correction", "Coordinate 796 scope correction", "The old functional fails on four newly admitted deep columns.", "Theory217 remains valid on its smaller stated registry."),
        ("separator-stability-law", "Separator stability law", "A functional is an extension-stable obstruction only if it annihilates every added boundary column.", "Lean formalizes the generic implication."),
        ("global-relift-synthesis", "Global relift synthesis", "Deep completion turns a former residual into a native bounded filler and demonstrates freeze-evidence discipline.", "The result invites a registry-stability tower."),
    )),
    "fuss_planar": (257, 22945, (
        ("ternary-Fuss-basis", "Ternary Fuss basis", "Full ternary trees reproduce the Fuss--Catalan prefix 1,1,3,12,55,273.", "The basis is nonsymmetric and bounded."),
        ("alternating-colour-typing", "Alternating colour typing", "Root colour determines the opposite colour at every child depth.", "Colour is provenance, not a scalar dimension."),
        ("typed-insertion-action", "Typed insertion action", "Insertion is allowed only when slot and root colours match.", "The action records every addressed occurrence."),
        ("nested-associativity-exhaustion", "Nested associativity exhaustion", "All 5,208 bounded nested associativity checks pass.", "The total internal-node bound is four."),
        ("disjoint-interchange-exhaustion", "Disjoint interchange exhaustion", "All 6,312 bounded disjoint interchange checks pass.", "No full planar coherence is inferred."),
        ("colour-fold-residual", "Colour fold residual", "Forgetting colour loses root type and alternating provenance.", "The uncoloured Fuss count survives but the action does not."),
        ("native-planar-input-frontier", "Native planar input frontier", "Cap/cup, annular rotation, and trace compatibility are the exact missing planar generators.", "Von Neumann completion remains separately missing."),
        ("fuss-phase-synthesis", "Fuss phase synthesis", "The target advances from a dimension skeleton to a genuine bounded two-colour operad action.", "It still does not claim a Bisch--Jones standard invariant."),
    )),
    "spectral_fox": (289, 22977, (
        ("atomic-trace-packets", "Atomic trace packets", "Two exact probability trace measures share zero mass one sixth and positive mass five sixths.", "Their positive spectra differ."),
        ("local-EML-spectral-factor", "Local EML spectral factor", "Each lambda to the minus s is represented as exp of minus s times a named logarithm branch.", "Branch transport remains visible."),
        ("global-Fox-heat-sector", "Global Fox heat sector", "Each positive heat atom is a scaled exponential Fox H macrocell.", "Finite sums are not collapsed into one arbitrary packet."),
        ("Mellin-factor-bridge", "Mellin factor bridge", "Mellin sends each heat sector to Gamma(s) times lambda to the minus s.", "Zero modes are removed first."),
        ("L2-coordinate-bridge", "L2 coordinate bridge", "The control zero mass equals the PSL2Z L2 Betti coordinate one sixth exactly.", "No native PSL2Z spectral identification is claimed."),
        ("spectral-hostile-moments", "Spectral hostile moments", "Equal zero and positive masses fail to determine power moments and zeta values.", "Lean checks the rational witnesses."),
        ("determinant-hostile", "Determinant hostile", "The same coarse masses yield different formal positive log moments.", "Determinant class remains a required analytic guard."),
        ("spectral-Fox-synthesis-218", "Spectral--Fox synthesis", "EML, Fox H, factorization, fold, Work2, spectral, and L2 coordinates meet in one exact finite client.", "General measures remain a successor frontier."),
    )),
    "discovery": (321, 23009, (
        ("ten-candidate-adjudication", "Ten-candidate adjudication", "Ten representative proposals populate five distinct outcome classes.", "The classes include bounded-result correction."),
        ("four-validated-bridges", "Four validated bridges", "Deep relift, parameter recovery, coloured insertion, and finite spectral Fox decomposition validate.", "Each has a separate checker and scope."),
        ("three-conditional-bridges", "Three conditional bridges", "Native Fuss, folded EML branch descent, and Mellin gamma factorization remain conditional.", "Every condition is named."),
        ("observer-analogy-rejection", "Observer analogy rejection", "A token-level gamma analogy is retained without becoming an adapter.", "This motivates structural coordinates."),
        ("jet-branch-separator", "Jet/branch separator", "Finite jets do not choose a logarithm deck sheet.", "The relaxed family match is rejected by semantic type."),
        ("new-construction-yield", "New construction yield", "Synthesis exposes the exact six-cell deep filler rather than merely reconstructing known paths.", "Its body is built from generic primitives."),
        ("search-scale-yield", "Search scale yield", "Strict and relaxed searches expose thousands of candidates while review remains diverse and bounded.", "Candidate volume is not counted as discovery."),
        ("discovery-phase-synthesis", "Discovery phase synthesis", "The bounded engine has graduated from path recovery to exact construction plus principled negative triage.", "Human rigorous work remains the source of truth."),
    )),
    "closure": (353, 23041, (
        ("Theory218-Lean-kernel", "Theory218 Lean kernel", "Five Lean modules formalize stable synthesis, relift, EML/Fox, operad, and campaign kernels.", "No sorry, admit, project axiom, native decide, or trivial proposition is introduced."),
        ("independent-reconstruction-218", "Theory218 independent reconstruction", "Every mathematical artifact rebuilds from pinned parents and matches its stored canonical form.", "Historical Work files are not replayed."),
        ("typed-coordinate-publication-218", "Typed coordinate publication", "Language, search, relift, planar, spectral, and outcome coordinates append to the atlas.", "Carrier, guard, and authority accompany each coordinate."),
        ("grammar-publication-218", "Grammar publication", "Validated primitives append while three meta-rule proposals remain quarantined.", "The parent grammar manifest remains pinned."),
        ("atlas-publication-218", "Atlas publication", "Exact bridges, conditional diagrams, separators, and the scope correction enter the relation complex.", "No result replaces its historical predecessor."),
        ("adversarial-closure-218", "Adversarial closure", "Wrong jets, irregular poles, erased multiplicity, missing branches, bad contours, signs, and native inputs fail visibly.", "The hostile suite spans all live clients."),
        ("successor-ranking-218", "Theory218 successor ranking", "Six frontiers prioritize native Fuss completion, structural indexing, stability towers, non-atomic spectra, external meta-validation, and richer Pareto search.", "The ranking is strategic, not ontological."),
        ("actual-closure-218", "Theory218 actual closure", "All 384 receipts, artifacts, formal exports, reconstructions, grammar, and atlas close coherently.", "History uses coherent semantic commits."),
    )),
}


MODULES = {
    "language": ("apoly/theory218_language.py",),
    "parameters": ("apoly/theory218_parameters.py",),
    "adapters": ("apoly/theory218_adapter.py",),
    "checkers": ("apoly/theory218_checkers.py",),
    "automata": ("apoly/theory218_automata.py",),
    "meta_grammar": ("apoly/theory218_meta.py",),
    "atlas_search": ("apoly/theory218_atlas_search.py",),
    "global_relift": ("apoly/theory218_relift.py",),
    "fuss_planar": ("apoly/theory218_fuss.py",),
    "spectral_fox": ("apoly/theory218_spectral.py",),
    "discovery": ("apoly/theory218_discovery.py", "apoly/theory218_synthesis.py"),
    "closure": (
        "env-lean/EnvLean/ConstructionSynthesis218.lean",
        "env-lean/EnvLean/DeepRelift218.lean",
        "env-lean/EnvLean/EMLFoxFit218.lean",
        "env-lean/EnvLean/FussOperad218.lean",
        "env-lean/EnvLean/Theory218Kernel.lean",
        "env-lean/Theory218Export.lean",
    ),
}


def source_audit(paths):
    rows = {}
    for relative in paths:
        path = ROOT / relative
        text = path.read_text() if path.exists() else ""
        rows[relative] = {
            "exists": path.exists(),
            "sha256": file_digest(path) if path.exists() else None,
            "declarations": len(re.findall(
                r"(?m)^\s*(?:def|class|structure|inductive|theorem|lemma)\s+", text)),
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
        "nontrivial_sources": sum(row["declarations"] for row in sources.values()) >= len(sources),
        "no_sorry": not any(row["sorry"] for row in sources.values()),
        "no_admit": not any(row["admit"] for row in sources.values()),
        "no_project_axiom": not any(row["axiom"] for row in sources.values()),
        "no_native_decide": not any(row["native_decide"] for row in sources.values()),
        "no_trivial_placeholder": not any(row["trivial"] for row in sources.values()),
    }
    panel = finalize_panel({
        "schema": "Theory218-phase-panel-v1", "phase": name,
        "works": [work, work + 31], "claims": [claim, claim + 31],
        "sources": sources, "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    path = ROOT / ("theory218-closure-phase-panel.json" if name == "closure"
                   else f"theory218-{name}-panel.json")
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim, phase=name,
                     panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory218-campaign-contract-v1", "theory": 218,
        "work_range": [22689, 23072], "claim_count": 384,
        "phases": [
            {"phase": name, "claims": [claim, claim + 31], "works": [work, work + 31]}
            for name, (claim, work, _topics) in PHASES.items()
        ],
        "commit_policy": "coherent validated mathematical states; 3--8 semantic commits",
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory218-campaign-contract.json", result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=tuple(PHASES) + ("all",), default="all")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); contract(args.write)
    names = tuple(PHASES) if args.phase == "all" else (args.phase,)
    panels = [build_phase(name, args.write) for name in names]
    failures = sum(panel["failures"] for panel in panels)
    print(json.dumps({"phases": list(names), "failures": failures}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
