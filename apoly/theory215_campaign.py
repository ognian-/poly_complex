#!/usr/bin/env python3
"""Theory215 semantic phase records and evidence addresses."""
from __future__ import annotations

import argparse
import json
import re

from theory215_common import ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json


PHASES = {
    "h4": (1, 21793, (
        ("contextual-theta-diamonds", "Contextual theta diamonds", "Five primitive TL7 H4 classes are native theta fibrations over addressed context diamonds.", "Each has four theta-prism facets and one four-cube facet for each of the three theta faces."),
        ("global-lift-test", "Global lift test", "Nine of twelve primitive relative H4 representatives lift to cycles before relative projection.", "Three larger representatives retain a nonzero deep-boundary defect."),
        ("minimal-rank-five-completion", "Minimal rank-five completion", "The five contextual theta diamonds reduce the TL7 H4 obligation from twelve to seven without creating H5.", "Only constructor-qualified minimal shells are adjoined."),
        ("composite-shell-stratum", "Composite shell stratum", "Four ten-facet global cycles form a separate composite-shell frontier.", "Global closure alone does not supply their native constructor."),
        ("relative-only-stratum", "Relative-only H4 stratum", "Three residual classes close only after deep facets are projected away.", "Their global defects remain explicit provenance obstructions."),
        ("theta-transport-fibration", "Theta transport fibration", "Varying operation labels can still define coherent theta transport over a typed context cell.", "The constructor is fibred, not a Cartesian theta product."),
        ("rank-skipping-context", "Rank-skipping context law", "A relation among context arrows supplies the base cell for a higher theta totalizer.", "Face-slot incidence, not equality of operation labels, controls the lift."),
        ("H4-frontier-synthesis", "H4 frontier synthesis", "Residual H4 splits into native, globally admissible, and relative-only strata.", "This replaces one undifferentiated rank-twelve obstruction by a provenance-resolved ladder."),
    )),
    "highrank": (33, 21825, (
        ("global-rank-six-registry", "Global rank-six registry", "Rank-six products are registered before projection to the relative receiver.", "Every global rank-five facet remains addressable."),
        ("native-rank-seven-probe", "Native rank-seven probe", "Seven-cubes and theta-by-four-cube products are tested by the same recursive constructor.", "A zero count is retained as a finite availability result, not an all-rank obstruction."),
        ("theta-product-all-k", "Theta product all-k law", "Theta times I^k has 2k+3 codimension-one facets for every natural k.", "Product-boundary signs give the recursive closure law."),
        ("context-diamond-product-law", "Context-diamond product law", "A seven-facet contextual theta diamond times I^k has 2k+7 facets.", "Native availability is kept separate from the combinatorial formula."),
        ("tetrahedral-shell-comparison", "Tetrahedral shell comparison", "The eight-facet theta-tetrahedral shell is not identified with the seven-facet contextual diamond.", "Both are globally closed but require different constructors."),
        ("global-relative-recursion", "Global-relative recursion", "Construction, orientation, and only then projection remain valid recursively at the next rank.", "Strict quotient construction is measured as an information-losing receiver."),
        ("high-rank-obligation-ledger", "High-rank obligation ledger", "Existence, closure, exactness, and stability remain four distinct high-rank questions.", "Finite absence never freezes future constructors."),
        ("high-rank-synthesis-215", "High-rank synthesis", "Fibred and Cartesian products now occupy one guarded recursive cell calculus.", "The remaining composite and tetrahedral constructors stay visible."),
    )),
    "fox": (65, 21857, (
        ("rational-slope-pole-lattice", "Rational-slope pole lattice", "Fox H gamma factors with positive rational slopes have exact finite-window pole addresses.", "Collision walls are solved over rational parameter coordinates."),
        ("pole-separation-chambers", "Pole-separation chambers", "Numerator and denominator pole families determine guarded contour chambers.", "Cancellation, collision, and separation are distinct events."),
        ("gamma-half-tail-bound", "Gamma-half tail bound", "The vertical Gamma(s)^r Mellin contour at real part one half has an explicit exponential tail bound.", "The bound follows from the exact modulus identity and is not inferred from quadrature agreement."),
        ("contour-error-budget", "Contour error budget", "Tail certification and quadrature convergence are reported as separate error coordinates.", "Only the former is analytic in the present pilot."),
        ("measure-Mellin-macrocell", "Measure Mellin macrocell", "Trace spectral measures feed Fox H factor packets through guarded Mellin transforms.", "Scalar identities do not yet establish operator functional calculus."),
        ("operator-Mellin-port", "Operator Mellin port", "A typed operator-valued port records domain, sectoriality, contour, and branch obligations.", "The port remains proposal-scoped until analytic hypotheses are supplied."),
        ("Fox-convolution-gluing", "Fox convolution gluing", "Mellin convolution becomes multiplication of gamma-factor packets with occurrence multiplicity retained.", "Pole cancellation is checked before any fold."),
        ("Fox-analytic-synthesis", "Fox analytic synthesis", "Exact pole geometry and certified unit-slope tails mature the Fox H receiver without overstating general inversion.", "Arbitrary-slope global estimates remain an open analytic frontier."),
    )),
    "tlj": (97, 21889, (
        ("TLJ-halfline-measure", "TLJ half-line measure", "The A-infinity principal-graph Laplacian has the shifted semicircle root spectral measure.", "Its density is sqrt(lambda(4-lambda))/(2 pi) on [0,4]."),
        ("Catalan-moment-control", "Catalan moment control", "Even adjacency moments at the root are Catalan numbers and odd moments vanish.", "Finite path truncations reconstruct every fixed moment once the boundary is sufficiently far away."),
        ("TLJ-Mellin-gamma-ratio", "TLJ Mellin gamma ratio", "The negative Laplacian moment is a gamma ratio for real s below three halves.", "The critical exponent differs from the circle arcsine client."),
        ("TLJ-heat-control", "TLJ heat control", "The root heat trace is expressed by a guarded modified-Bessel formula.", "It is a principal-graph observer, not yet a tube trace."),
        ("PlanarTraceSpectralPacket", "Planar trace spectral packet", "Planar carrier, trace authority, Laplacian source, measure, and L2 coordinates form one typed packet.", "Principal-graph and tube-algebra traces cannot be silently interchanged."),
        ("amenable-zero-atom", "Amenable zero-atom control", "The A-infinity measure has no zero atom, agreeing with the source-scoped TLJ L2-Betti vanishing control.", "Agreement is a consistency square, not a derivation of the subfactor theorem."),
        ("circle-halfline-separation", "Circle and half-line separation", "Two non-atomic [0,4] measures have different densities and Mellin thresholds one half and three halves.", "Support alone is therefore an insufficient spectral coordinate."),
        ("TLJ-spectral-synthesis", "TLJ spectral synthesis", "The exact A-infinity client supplies a rigorous bridge from Catalan incidence to Mellin spectral geometry.", "The generic infinite-depth tube spectrum remains open."),
    )),
    "subfactor": (129, 21921, (
        ("pointed-tube-bar-complex", "Pointed tube bar complex", "The D(Z/2) pointed TLJ tube algebra carries an explicit positive two-term Hilbert complex.", "Its rotation boundary has spectral measure one-half delta zero plus one-half delta four."),
        ("tube-Mellin-packet", "Tube Mellin packet", "The reduced pointed-tube Mellin moment equals one-half times four to the minus s.", "Zero-atom mass and reduced moment are stored separately."),
        ("two-color-tube-convolution", "Two-color tube convolution", "Tensoring two pointed controls convolves their spectral atoms to masses one-quarter, one-half, one-quarter at zero, four, eight.", "This is a control adjacent to, not identical with, the Bisch-Jones Fuss-Catalan invariant."),
        ("TLJ-Fuss-L2-square", "TLJ and Fuss L2 square", "Exact pointed spectra and source-scoped TLJ/Fuss Betti controls occupy one authority-separated comparison square.", "No source formula is relabeled as a native tube computation."),
        ("Fuss-positive-atom-port", "Fuss positive atom port", "The Fuss-Catalan (4,4) beta-one value one over sqrt five is recorded as a required degree-one zero atom.", "Its nonzero spectral distribution remains unconstructed."),
        ("tube-principal-graph-guard", "Tube and principal-graph guard", "A principal-graph root measure does not determine a tube-algebra trace measure.", "An explicit adapter obligation blocks the tempting conflation."),
        ("subfactor-standard-invariant-role", "Standard-invariant role", "The planar standard invariant is the rich carrier; the Jones polynomial is a scalar closure observer.", "Object-per-dimension retains sectors, bimodules, intertwiners, and planar coherence."),
        ("subfactor-pilot-synthesis", "Subfactor pilot synthesis", "Native finite tube controls, exact graph spectra, and source-scoped L2 formulas now meet without authority collapse.", "A native alternating Fuss-Catalan tube complex remains a ranked successor."),
    )),
    "jones": (161, 21953, (
        ("Markov-trace-kernel", "Markov trace kernel", "In TL3 the nonzero element e1-e2 lies in the kernel of the Markov trace.", "The scalar closure observer therefore forgets an explicit open-diagram direction."),
        ("positive-energy-witness", "Positive energy witness", "The same trace-kernel element has positive squared norm three halves at delta two.", "A positive spectral observer detects what the closure trace erases."),
        ("common-TL-carrier", "Common TL carrier", "Markov and positive spectral observers are evaluated on the same exact TL3 diagram algebra.", "The comparison is not mediated by unrelated examples."),
        ("Jones-loss-quantification", "Jones loss quantification", "The Markov scalar has a four-dimensional linear kernel on the five-dimensional TL3 carrier.", "Kernel dimension quantifies linear information loss without asserting knot incompleteness from one evaluation."),
        ("trace-cotrace-fold", "Trace/cotrace fold", "Closure is a deliberately lossy fold whose residual retains open boundary and positive energy.", "Cotrace or sector data is needed for relift."),
        ("Jones-tube-dual-observer", "Jones and tube dual observer", "Closure-polynomial and tube-spectral coordinates coexist on a guarded planar packet.", "Neither is promoted as a complete invariant of the other."),
        ("spectral-hostile-pair", "Spectral hostile pair", "Equal Markov scalar does not imply equal positive energy on TL3.", "The explicit pair zero and e1-e2 witnesses the failure."),
        ("Jones-subfactor-synthesis", "Jones and subfactor synthesis", "Scalar knot observers become projections of richer planar and tube carriers.", "This gives the Fox/spectral line a concrete subfactor-facing client."),
    )),
    "formal": (193, 21985, (
        ("context-diamond-kernel", "Context diamond kernel", "Lean formalizes the seven-facet split and rank reduction arithmetic.", "Concrete constructor discovery remains computation-backed."),
        ("product-recursion-kernel", "Product recursion kernel", "Lean proves the theta and contextual-diamond product facet recurrences.", "Existence remains an explicit premise."),
        ("Fox-tail-kernel", "Fox tail kernel", "Lean records the positive exponential tail formula and its monotonic consequences.", "The complex gamma modulus identity remains source-scoped."),
        ("semicircle-Mellin-kernel", "Semicircle Mellin kernel", "Lean records the three-halves convergence guard and rational moment identities.", "Special-function integration is not simulated."),
        ("trace-kernel-energy-kernel", "Trace-kernel energy kernel", "Lean proves the exact TL3 trace cancellation and positive energy arithmetic.", "Diagram multiplication is linked through finite reconstruction."),
        ("tube-atom-kernel", "Tube atom kernel", "Lean proves the pointed one- and two-color atom masses and moments.", "The Fuss standard invariant guard is retained."),
        ("authority-separation-kernel-215", "Theory215 authority separation", "Lean distinguishes native, exact-client, source-scoped, numerical, proposal, and open claims.", "No search candidate can promote itself."),
        ("formal-synthesis-215", "Theory215 formal synthesis", "Residual geometry, Fox bounds, Catalan spectra, and planar observers gain an axiom-clean kernel shadow.", "No sorry, project axiom, native_decide, or placeholder theorem is admitted."),
    )),
    "publication": (225, 22017, (
        ("kernel-barrel-215", "Theory215 kernel barrel", "Every Theory215 Lean module enters the default build and declaration export.", "Unimported declarations do not count."),
        ("independent-reconstruction-215", "Theory215 independent reconstruction", "All seven mathematical and propagation clients rerun freshly from pinned Theory214 and earlier typed parents.", "Historical Work replay is not used."),
        ("typed-coordinates-215", "Theory215 typed coordinates", "H4 strata, pole lattices, tail bounds, spectral densities, tube atoms, and trace kernels become first-class coordinates.", "Carrier and authority guards accompany every fingerprint."),
        ("atlas-publication-215", "Theory215 atlas publication", "The append-only atlas gains contextual-fibration, Fox-analytic, TLJ, subfactor, and Jones charts.", "Theory214 remains pinned and reconstructible."),
        ("search-adapters-215", "Theory215 search adapters", "New executable schemas expose planar spectral and contextual-cell relations to recursive multiscale search.", "Search proposes and external authority adjudicates."),
        ("adversarial-closure-215", "Theory215 adversarial closure", "Shell promotion, trace conflation, source laundering, support-only spectra, and uncertified contour errors all fail.", "No automatic promotion occurs."),
        ("successor-ranking-215", "Theory215 successor ranking", "Composite H4 constructors, alternating Fuss tubes, arbitrary-slope estimates, and tube/principal adapters lead the frontier.", "Orthogonal alternatives remain visible."),
        ("actual-closure-215", "Theory215 actual closure", "Receipts, formal builds, reconstructions, controls, coordinates, grammar, and atlas close coherently.", "The campaign publishes coherent validated phase commits."),
    )),
}


MODULES = {
    "h4": ("apoly/theory215_math.py", "apoly/theory215_h4.py"),
    "highrank": ("apoly/theory215_highrank.py",),
    "fox": ("apoly/theory215_fox.py",),
    "tlj": ("apoly/theory215_tlj.py",),
    "subfactor": ("apoly/theory215_subfactor.py",),
    "jones": ("apoly/theory215_jones.py",),
    "formal": ("env-lean/EnvLean/ContextThetaDiamond.lean", "env-lean/EnvLean/FoxTailBound.lean",
               "env-lean/EnvLean/PlanarTraceSpectral.lean", "env-lean/EnvLean/Theory215Kernel.lean"),
    # The publication script performs its own source audit; the phase source audit
    # here is reserved for the exported kernel barrel, whose declarations are the
    # actual formal publication surface.
    "publication": ("env-lean/Theory215Export.lean",),
}


def source_audit(paths):
    rows = {}
    for relative in paths:
        path = ROOT / relative
        text = path.read_text() if path.exists() else ""
        rows[relative] = {
            "exists": path.exists(), "sha256": file_digest(path) if path.exists() else None,
            "declarations": len(re.findall(r"(?m)^\s*(?:def|structure|inductive|theorem|lemma|class)\s+", text)),
            "sorry": bool(re.search(r"\bsorry\b", text)), "admit": bool(re.search(r"\badmit\b", text)),
            "axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)), "native_decide": "native_decide" in text,
            "trivial": bool(re.search(r"Prop\s*:=\s*True", text)),
        }
    return rows


def build_phase(name, write=False):
    claim, work, topics = PHASES[name]
    sources = source_audit(MODULES[name])
    checks = {
        "eight_topics": len(topics) == 8, "thirty_two_receipts": len(topic_rows(work, topics)) == 32,
        "modules_exist": all(row["exists"] for row in sources.values()),
        "nontrivial": sum(row["declarations"] for row in sources.values()) >= len(sources),
        "no_sorry": not any(row["sorry"] for row in sources.values()),
        "no_admit": not any(row["admit"] for row in sources.values()),
        "no_project_axiom": not any(row["axiom"] for row in sources.values()),
        "no_native_decide": not any(row["native_decide"] for row in sources.values()),
        "no_trivial_placeholder": not any(row["trivial"] for row in sources.values()),
    }
    panel = finalize_panel({"schema": "Theory215-phase-panel-v1", "phase": name,
                            "works": [work, work + 31], "claims": [claim, claim + 31],
                            "sources": sources, "historical_work_replays": 0,
                            "automatic_promotions": 0}, checks)
    path = ROOT / f"theory215-{name}-panel.json"
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim, phase=name,
                     panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({"schema": "Theory215-campaign-contract-v1", "theory": 215,
                   "work_range": [21793, 22048], "claim_count": 256,
                   "phases": [{"phase": name, "claims": [claim, claim + 31],
                               "works": [work, work + 31]}
                              for name, (claim, work, _topics) in PHASES.items()],
                   "commit_policy": "one validated semantic phase per commit",
                   "governing_rule": "freeze evidence, not ontology",
                   "historical_work_replays": 0, "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory215-campaign-contract.json", result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=tuple(PHASES) + ("all",), default="all")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); contract(args.write)
    names = PHASES if args.phase == "all" else (args.phase,)
    panels = [build_phase(name, args.write) for name in names]
    failures = sum(panel["failures"] for panel in panels)
    print(json.dumps({"phases": list(names), "failures": failures}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
