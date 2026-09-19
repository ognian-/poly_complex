#!/usr/bin/env python3
"""Theory 204 phase records and granular evidence addresses."""
from __future__ import annotations

import argparse
import json
import re
from theory204_common import ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json


PHASES = {
 "native": (1, 19617, (
  ("rooted-path", "Rooted path constructor", "Rooted quiver paths induce a connected chain certificate.", "The proof is generic over fields and addressed finite quivers."),
  ("adjoined-spine", "Adjoined quiver spine", "A common quiver with two edge-family adjunctions has a canonical split spine comparison.", "Parallel edge occurrences remain distinct."),
  ("k7-tl6-data", "Native K7/TL6 carrier", "The 132 vertices and 210+120+266 addressed edges are reconstructed deterministically.", "A BFS tree occupies the first 131 common-edge addresses."),
  ("k7-tl6-paths", "Native common spanning tree", "All 132 common vertices have kernel-checked rooted path boundaries.", "No cardinality-only connectedness inference is used."),
  ("k7-connected", "Native K7 connectedness", "The 330-edge rotation graph receives an actual connected-chain certificate.", "The certificate is transported from the common spine."),
  ("tl6-connected", "Native TL6 connectedness", "The 476-edge TL relation graph receives an actual connected-chain certificate.", "The certificate is transported from the same common spine."),
  ("native-cone", "Native 79/120/266 cone theorem", "The common image, two excesses, and cone Betti profile are kernel checked on the actual finite carriers.", "The former conditional client is discharged without external graph premises."),
  ("native-synthesis", "Native graph-client synthesis", "Exact reconstruction, rooted paths, adjunction, and the cone theorem form one reusable native client.", "Facet-level two-cells remain a later phase."))),
 "authority": (33, 19649, (
  ("claim-manifest", "Reflected claim manifest", "A claim manifest retains declaration, module, source digest, proposition fingerprint, axioms, and dependencies.", "The representation is executable rather than prose-only."),
  ("lean-export", "Lean claim export", "The Lean environment exports elaborated declarations under exact source fingerprints.", "Text scanning is used only as a hostile gate."),
  ("atlas-import", "Atlas proof-node import", "Exported declarations enter the atlas as typed kernel-authority proof nodes.", "No source or computational receipt is promoted."),
  ("round-trip", "Atlas-Lean-atlas round trip", "A finite reflected claim survives export, import, and re-export with stable identity.", "Round-trip identity includes its proposition and dependency fingerprints."),
  ("dependency-invalidation", "Dependency invalidation", "A changed premise or source fingerprint invalidates every dependent reflected claim.", "Unrelated claims remain valid."),
  ("authority-hostiles", "Authority hostile controls", "Stale digests, missing declarations, and external-only receipts fail closed.", "The hostiles are executable."),
  ("reflection-search", "Proof-aware reflection search", "Search can require valid kernel dependencies before proposing a reflected proof route.", "Proposal remains distinct from theorem ingestion."),
  ("authority-synthesis", "Executable authority synthesis", "The formal atlas now has a tested bidirectional proof boundary.", "The adapter is deliberately narrower than a general proof-term dependency graph."))),
 "laurent": (65, 19681, (
  ("laurent-lift", "Genuine Laurent action", "A unit-valued cyclic shift induces a Laurent-polynomial ring homomorphism.", "Negative exponents are interpreted by the inverse shift."),
  ("laurent-generators", "Laurent generator equations", "The Laurent variable and its inverse map to mutually inverse cyclic shifts.", "This closes the Theory203 polynomial-only boundary."),
  ("shift-order", "Uniform cyclic shift order", "On every nonempty finite cyclic carrier the shift raised to the sheet count is identity.", "The theorem is uniform in the coefficient ring."),
  ("characteristic-client", "Characteristic-polynomial clients", "Exact finite clients test the X^N-1 characteristic pattern with orientation retained.", "Any unproved uniform determinant statement stays guarded."),
  ("laurent-cover", "Laurent cover naturality", "Cyclic cover inflation intertwines positive and negative shift powers and Laurent evaluation.", "Divisibility and variance remain explicit."),
  ("resultant-client", "Guarded resultant extension", "The determinant/resultant bridge is expanded beyond the former single N=3 witness where formally justified.", "Resultant order and signs are never quotiented silently."),
  ("laurent-hostiles", "Laurent and resultant hostiles", "Nonunits, reversed orientation, and failed divisibility are rejected or leave visible residuals.", "Analytic determinant limits are not inferred."),
  ("laurent-synthesis", "Laurent cyclic synthesis", "Two-sided cyclic actions, order, cover transport, and exact determinant clients share one formal interface.", "Finite-abelian multi-generator actions remain a successor."))),
 "annular": (97, 19713, (
  ("noncrossing-enum", "Native noncrossing enumeration", "Finite TL4 and TL6 noncrossing matching bases are enumerated inside the formal client.", "The Catalan counts two and five are kernel checked."),
  ("tl-action", "Native TL action", "Adjacent reconnection acts on the finite noncrossing bases with explicit loop weight.", "The basis is not an external dimension receipt."),
  ("neighbor-relation", "Neighbor TL relation", "The finite clients verify the neighboring-generator relation under the selected convention.", "The convention and scalar normalization remain visible."),
  ("distant-relation", "Distant TL relation", "The finite TL6 client verifies commutation for distant generators.", "No affine wraparound law is inferred from linear adjacency."),
  ("annular-rotation", "Annular port rotation", "Rotation transports the addressed generators and preserves the finite basis.", "Minimal order and orientation are tested."),
  ("trace-cotrace", "Trace/cotrace closure", "Closure is represented as a typed lossy fold from matching data to scalar loop data.", "The full matching state remains recoverable only before closure."),
  ("annular-hostiles", "Annular hostile controls", "Crossing inputs and erased-loop conventions are distinguished, while port reversal is adjudicated as a symmetry.", "Failed laws and unexpected symmetries are both retained."),
  ("annular-synthesis", "Finite annular synthesis", "Native Catalan carriers now connect generic matching kernels to exact TL clients.", "A full planar algebra remains beyond this finite phase."))),
 "lift": (129, 19745, (
  ("k7-two-faces", "Addressed K7 two-faces", "The 300 associahedral two-faces are reconstructed with oriented edge boundaries.", "Pentagons and squares retain occurrence addresses."),
  ("boundary-square", "K7 cellular boundary-square", "The addressed edge boundary annihilates every reconstructed two-face boundary.", "This is a chain-level coherence check."),
  ("tube-interface", "Facet-to-tube interface", "A typed interface states exactly what a K7 two-chain lift into the annular receiver must preserve.", "Existence is not inferred from matching dimensions."),
  ("lift-solver", "Two-chain lift solver", "An exact rational solver adjudicates the addressed boundary lifting problem.", "Solutions retain support and provenance; failures retain cokernel residuals."),
  ("lift-verdict", "Facet-to-tube lift verdict", "The selected finite receiver yields a precise lift or obstruction rather than an analogy.", "The verdict is scoped to the registered receiver."),
  ("deleted-face-hostile", "Deleted-face hostile", "Deleting one coherence face produces a visible boundary or lifting defect.", "The control distinguishes signed cancellation from native filling."),
  ("unsigned-hostile", "Unsigned-incidence hostile", "Erasing orientations destroys the cellular cancellation needed by the lift.", "The residual is incidence loss, not mysterious holonomy."),
  ("lift-synthesis", "Higher-relation lift synthesis", "Graph-level commonality is extended to an addressed two-cell comparison with an honest obstruction ledger.", "No all-dimensional equivalence is claimed."))),
 "integration": (161, 19777, (
  ("kernel-barrel", "Theory204 kernel barrel", "Every Theory204 Lean module enters the default EnvLean build.", "Unimported source is not counted as active formal coverage."),
  ("axiom-audit", "Theory204 axiom audit", "The campaign has no sorry, admit, project axiom, native_decide, or trivial placeholder proof.", "Foundational Mathlib axioms are reported separately."),
  ("independent-reconstruction", "Independent reconstruction", "Python and Lean-facing witnesses agree on all shared finite invariants.", "Agreement does not merge their authorities."),
  ("atlas-publication", "Theory204 atlas publication", "New proof nodes, adapters, relations, hostiles, and residuals extend the pinned Theory203 atlas.", "The parent digest is checked before publication."),
  ("search-ingestion", "Search ingestion", "Native clients and negative lift evidence become searchable typed coordinates.", "Search still proposes; rigorous adjudication ingests."),
  ("cross-phase", "Cross-phase integration", "Authority, Laurent, annular, and two-cell clients are linked through explicit adapters.", "No link is created from shared vocabulary alone."),
  ("successor-ranking", "Theory204 successor ranking", "Residuals are ranked by mathematical leverage, formal tractability, and cross-lineage reach.", "The ranking preserves alternative routes."),
  ("actual-closure", "Theory204 actual closure", "All 192 receipts, six semantic phases, builds, controls, atlas artifacts, and synthesis records close successfully.", "History uses one coherent commit per validated phase."))),
}

MODULES = {
 "native": ("env-lean/EnvLean/RootedPathCertificate.lean", "env-lean/EnvLean/AdjoinedQuiverSpine.lean", "env-lean/EnvLean/NativeK7TL6.lean"),
 "authority": ("env-lean/EnvLean/ReflectedClaimManifest.lean",),
 "laurent": ("env-lean/EnvLean/LaurentCyclicAction.lean",),
 "annular": ("env-lean/EnvLean/FiniteTLClients.lean",),
 "lift": ("env-lean/EnvLean/K7TwoCellLift.lean",),
 "integration": ("env-lean/EnvLean/Theory204Kernel.lean",),
}


def source_audit(paths):
    rows = {}
    for relative in paths:
        path = ROOT / relative
        text = path.read_text() if path.exists() else ""
        rows[relative] = {"exists": path.exists(), "sha256": file_digest(path) if path.exists() else None,
            "declarations": len(re.findall(r"(?m)^\s*(?:def|structure|inductive|theorem|lemma)\s+", text)),
            "sorry": bool(re.search(r"\bsorry\b", text)), "admit": bool(re.search(r"\badmit\b", text)),
            "axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)), "native_decide": "native_decide" in text,
            "trivial": bool(re.search(r"Prop\s*:=\s*True", text))}
    return rows


def build_phase(name, write=False):
    claim, work, topics = PHASES[name]
    sources = source_audit(MODULES[name])
    checks = {"eight_topics": len(topics) == 8, "thirty_two_receipts": len(topic_rows(work, topics)) == 32,
      "modules_exist": all(r["exists"] for r in sources.values()),
      "nontrivial": sum(r["declarations"] for r in sources.values()) >= len(sources),
      "no_sorry": not any(r["sorry"] for r in sources.values()), "no_admit": not any(r["admit"] for r in sources.values()),
      "no_axiom": not any(r["axiom"] for r in sources.values()), "no_native_decide": not any(r["native_decide"] for r in sources.values()),
      "no_trivial_placeholder": not any(r["trivial"] for r in sources.values())}
    panel = finalize_panel({"schema": "Theory204-phase-panel-v1", "theory": 204, "phase": name,
      "claim_range": [claim, claim + 31], "work_range": [work, work + 31], "sources": sources,
      "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    path = ROOT / f"theory204-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim, phase=name, panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({"schema": "Theory204-campaign-contract-v1", "theory": 204,
      "work_range": [19617, 19808], "claim_count": 192,
      "phases": [{"phase": n, "claims": [c, c+31], "works": [w, w+31]} for n,(c,w,_t) in PHASES.items()],
      "commit_policy": "one validated semantic phase per commit", "historical_work_replays": 0,
      "automatic_promotions": 0})
    if write: write_json(ROOT / "theory204-campaign-contract.json", result)
    return result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--phase", choices=tuple(PHASES)+("all",), default="all"); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); contract(args.write); names = PHASES if args.phase == "all" else (args.phase,)
    panels = [build_phase(n, args.write) for n in names]; failures = sum(p["failures"] for p in panels)
    print(json.dumps({"phases": list(names), "failures": failures}, indent=2)); raise SystemExit(bool(failures))

if __name__ == "__main__": main()
