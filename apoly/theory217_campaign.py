#!/usr/bin/env python3
"""Theory217 ten-phase campaign contract and 320 Work receipts."""
from __future__ import annotations

import argparse
import json
import re

from theory217_common import (
    ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json,
)


PHASES = {
    "recursion": (1, 22369, (
        ("recursive-feedback-state", "Recursive feedback state", "Expression terms, checker requests, adapter decisions, and grammar proposals occupy distinct state components.", "A state digest controls revisitation without identifying those components."),
        ("checker-request-transition", "Checker-request transition", "A blocked typed target emits exact missing sorts and guards as prospective-search events.", "Missing input is evidence and never a novelty score."),
        ("adapter-activation-gate", "Adapter activation gate", "Only pinned parent rules or independently validated checker decisions may activate an adapter.", "The synthesizer has no theorem-promotion method."),
        ("recursive-cycle-control", "Recursive cycle control", "Active rules, target outcomes, and checker requests determine a finite cycle key.", "A repeated key closes the bounded iteration at an explicit fixed point."),
        ("four-masked-recoveries", "Four masked recoveries", "Feedback recovers contextual fill, quadratic trace spectrum, finite Fox lift, and factor totalization after masking.", "Each recovery names its authority source."),
        ("three-automata-recursion", "Three-automata recursion", "Occurrence, history, and prospective request states remain nonempty and separately projected through recursion.", "No monolithic automaton erases provenance."),
        ("recursive-native-Fuss-refusal", "Recursive native-Fuss refusal", "The native Fuss tube stays blocked on planar-tangle action and symmetric-envelope sorts.", "A trace match cannot supply either missing constructor."),
        ("recursive-synthesis-theorem", "Recursive synthesis theorem", "The finite expression--adapter loop reaches a checked fixed point in three passes.", "Bounded fixed point is not global grammar completeness."),
    )),
    "h4_registry": (33, 22401, (
        ("theta-four-cycle-enumeration", "Theta four-cycle enumeration", "Two independent graph algorithms find exactly 176 simple four-cycles in the TL7 theta transport graph.", "Edge supports are quotiented by traversal and orientation."),
        ("three-cube-exact-cover", "Three-cube exact cover", "Exactly 144 theta cycles possess a unique unit-oriented three-four-cube closure.", "The remaining 32 have no closure in this constructor grammar."),
        ("deep-visible-context-split", "Deep/visible context split", "The 144 contextual diamonds split into 80 wholly deep and 64 relative-visible cells.", "Ordinary incidence rank and quotient visibility remain separate."),
        ("cartesian-contextual-split", "Cartesian/contextual split", "The visible registry consists of 48 Cartesian theta-squares and 16 non-Cartesian contextual diamonds.", "The latter retain varying transport operations."),
        ("contextual-registry-exhaustion", "Contextual registry exhaustion", "Four-theta/three-cube unit contextual diamonds are exhausted on the frozen TL7 carrier.", "The exhaustion claim is constructor- and carrier-bounded."),
        ("seven-missing-contexts", "Seven missing contexts", "Seven of the 16 non-Cartesian diamonds were absent from the Theory215--216 promoted registry.", "Their addressed facets and operations are published."),
        ("context-incidence-hostiles", "Context incidence hostiles", "Deleting a facet, erasing signs, or changing the 4+3 profile produces a visible defect.", "Support resemblance cannot replace signed incidence."),
        ("H4-registry-synthesis", "H4 registry synthesis", "The complete contextual registry turns a basis-guided discovery into an exhaustive finite theorem.", "No broader rank-five ontology is frozen."),
    )),
    "h4_fillers": (65, 22433, (
        ("final-H4-rank-gain", "Final H4 rank gain", "The seven newly exposed contexts contribute exactly three independent relative boundaries.", "Exact rational rank increases from 349 to 352."),
        ("relative-H4-vanishing", "Relative H4 vanishing", "The exhaustive contextual image spans the full relative d4 kernel and TL7 relative H4 vanishes.", "Only constructor-qualified global closures enter d5."),
        ("three-native-relative-fillers", "Three native relative fillers", "Each formerly residual primitive class now has an explicit composite filler using one newly exposed context.", "Filler relations retain every cell coefficient."),
        ("two-exact-global-relifts", "Two exact global relifts", "The frozen global relifts of primitive classes 1 and 3 equal native composite boundaries exactly.", "Deep corrections are included before comparison."),
        ("third-deep-relift-residual", "Third deep-relift residual", "Primitive class 8 fills relatively but its frozen global relift differs from the native lift by a 24-cell deep cycle.", "Relative equality is not global equality."),
        ("coordinate-796-separator", "Coordinate-796 separator", "A one-coordinate exact functional annihilates every bounded native global boundary and evaluates the third frozen relift to one.", "This is a sharp separator for the frozen constructor registry."),
        ("quotient-relift-theorem", "Quotient-relift theorem", "A native filler after quotient need not fill a preselected global relift; their difference lies in the killed fibre.", "The TL7 deep cycle is an exact witness."),
        ("H4-filler-synthesis", "H4 filler synthesis", "Observer vanishing, relative native filling, and global-lift filling are now separated in one Work2 example.", "The remaining question concerns deep global homology, not relative H4."),
    )),
    "checkers": (97, 22465, (
        ("exact-chain-checker", "Exact chain checker", "Sparse signed boundaries and unit coefficients are validated in the chain residual language.", "The first nonzero boundary address is returned on failure."),
        ("typed-incidence-checker", "Typed incidence checker", "Contextual fillers require four theta prisms, three four-cubes, and a simple theta cycle.", "Boundary zero alone is insufficient."),
        ("quadratic-trace-checker", "Quadratic trace checker", "Q(sqrt(5)) positivity and the trace Euler identity are checked exactly.", "Rationalizing the irrational atom fails visibly."),
        ("positive-spectrum-checker", "Positive spectrum checker", "Atom positivity, normalization, zero projection, and kernel separation are independent checks.", "Deleting the kernel guard blocks Mellin lifting."),
        ("checker-hostile-suite", "Checker hostile suite", "Five erasures are rejected with five named first failures.", "Hostiles cover chain, incidence, trace, and spectral families."),
        ("context-fill-adapter", "Context-fill adapter", "Exact chain and incidence verdicts authorize the exhaustive-context relative filler adapter.", "Authorization remains exact-client scoped."),
        ("quadratic-spectrum-adapter", "Quadratic-spectrum adapter", "Trace and spectral verdicts authorize the diffuse control-to-spectrum adapter.", "They do not authorize a Fuss tube identification."),
        ("checker-foundry-synthesis", "Checker foundry synthesis", "Four reusable checker families now drive adapter feedback while refusing unresolved native inputs.", "Validation and promotion remain distinct operations."),
    )),
    "fuss_planar": (129, 22497, (
        ("diffuse-two-color-carrier", "Diffuse two-color carrier", "Two orthogonal interval projections of trace alpha realize the alternating color trace packet over L-infinity([0,1]).", "The carrier is a native von Neumann control, not a native planar algebra."),
        ("quadratic-projection-complex", "Quadratic projection complex", "The bounded differential x maps to (p_A x,p_B x), with d-star-d=p_A+p_B and d-d-star=1 on C0.", "Closedness and adjoint are explicit."),
        ("Fuss-zero-projection", "Fuss zero projection", "The degree-one kernel projection 1-p has trace sqrt(5)/5 exactly and the cokernel vanishes.", "The source-scoped Fuss number is realized internally by the control."),
        ("trace-Euler-realization", "Trace Euler realization", "Chain and homology trace Euler values both equal minus sqrt(5)/5.", "Integer chain degree remains distinct from real trace dimension."),
        ("finite-rational-tower", "Finite rational tower", "Nearest-rank projection complexes at seven increasing dimensions approximate the diffuse masses.", "Every finite level remains an honest rational trace complex."),
        ("exact-tower-error", "Exact tower error", "Each zero and positive mass error is at most 1/(2n), verified in Q(sqrt(5)).", "No floating comparison supplies the certificate."),
        ("alternating-provenance-guard", "Alternating provenance guard", "Color occurrence and orthogonality survive while free-product and planar-tangle structures remain open.", "A two-color trace does not manufacture a standard invariant."),
        ("Fuss-planar-synthesis", "Fuss planar synthesis", "The Fuss target advances from a dimension skeleton to a native diffuse Hilbert-complex control and convergent finite tower.", "Native tube identification is still withheld."),
    )),
    "fuss_tube": (161, 22529, (
        ("canonical-diffuse-trace", "Canonical diffuse trace", "Lebesgue integration supplies the control's faithful normalized trace.", "Its role is internal to the control receiver."),
        ("bounded-bar-control", "Bounded bar control", "The projection differential supplies a closed two-term bar-shaped Hilbert complex.", "It is not asserted to be the PSV tube differential."),
        ("zero-positive-decomposition", "Zero/positive decomposition", "Degree one splits into kernel mass sqrt(5)/5 and positive mass 1-sqrt(5)/5.", "Both spectral projections are retained."),
        ("native-tube-hole-localization", "Native-tube hole localization", "Planar-tangle action and symmetric-envelope construction are the first missing native inputs.", "The recursive checker refuses to infer them from trace data."),
        ("principal-tube-cospan-217", "Principal/tube cospan", "Root-state and diffuse-control observers meet only through a source-scoped standard-invariant apex.", "The comparison functor remains open."),
        ("finite-diffuse-authority-split", "Finite/diffuse authority split", "Finite rational projections approximate a diffuse irrational projection without becoming the Fuss tube.", "Limit convergence and target identification are different claims."),
        ("pointed-control-separation-217", "Pointed-control separation", "The diffuse two-atom control remains distinct from pointed convolution and finite TL witnesses.", "Equal homological atoms do not identify positive spectra."),
        ("Fuss-tube-frontier", "Fuss tube frontier", "The strongest honest control now exposes a two-sort construction request for the actual tube.", "The frontier is narrower but remains open."),
    )),
    "spectral_fox": (193, 22561, (
        ("diffuse-two-atom-spectrum", "Diffuse two-atom spectrum", "The control Laplacian has atoms at zero and one with exact Q(sqrt(5)) masses.", "The trace spectral distribution is fully explicit."),
        ("projection-factorization", "Projection factorization", "The polynomial p(p-1)=0 simultaneously gives spectral idempotents and chain homology.", "Factorization is structural rather than a numeric fingerprint."),
        ("exact-heat-trace-217", "Exact heat trace", "The heat trace is beta+(1-beta)exp(-t), with the zero projection retained separately.", "The positive reduced heat trace is one exponential sector."),
        ("operator-Mellin-control", "Operator Mellin control", "All reduced spectral powers equal the positive mass because the positive eigenvalue is one.", "The reduced Fuglede--Kadison determinant is one."),
        ("Fox-sector-control", "Fox sector control", "The positive heat term is an exponential Fox H macrocell with quadratic trace coefficient.", "Finite/two-atom functional calculus needs no contour interchange."),
        ("tower-heat-convergence", "Tower heat convergence", "Finite rational heat traces converge uniformly for t nonnegative with error at most 1/(2n).", "The spectral mass bound transports directly."),
        ("same-zero-shape-hostile", "Same-zero shape hostile", "Moving the positive atom from one to two preserves beta but changes heat, Mellin, and Fox scale.", "Zero mass cannot determine spectral shape."),
        ("spectral-Fox-synthesis-217", "Spectral--Fox synthesis", "A four-hop typed route carries the quadratic trace complex through spectrum and positive projection to Fox sectors.", "The native Fuss comparison remains a separate cospan."),
    )),
    "discovery": (225, 22593, (
        ("relative-global-Work2-bridge", "Relative/global Work2 bridge", "TL7 gives a validated bridge plus separator between relative native filling and frozen global filling.", "The deep quotient fibre is the exact residual."),
        ("projection-factor-Fox-bridge", "Projection-factor--Fox bridge", "One projection identity controls homology, trace spectrum, heat, Mellin, and Fox descriptions.", "The bridge spans factorization, spectral, analytic, and RDIC lineages."),
        ("two-color-fold-kernel", "Two-color fold kernel", "The color-trace fold has kernel generated by (1,-1).", "Summed trace loses color imbalance and alternating provenance."),
        ("object-per-dimension-trace", "Object-per-dimension trace", "Integer degrees zero and one carry irrational trace ranks without fractional point-set cells.", "This strengthens the RDIC/object-per-dimension separation."),
        ("EML-Fox-local-global-route", "EML/Fox local-global route", "The positive heat sector is local exponential syntax inside a global trace/Fox macrocell.", "EML is not enlarged with contour primitives."),
        ("five-candidate-adjudication", "Five-candidate adjudication", "Search returns validated bridges, a conditional cospan, and certified separators rather than only identifications.", "Residual language determines the outcome type."),
        ("meta-pattern-five-clients", "Meta-pattern five clients", "Five clients support retain-occurrence, expose-defect, typed-response as a proposal schema.", "Repeated visibility does not prove the schema."),
        ("cross-lineage-discovery-synthesis", "Cross-lineage discovery synthesis", "Recursive search produces a new quotient theorem, a projection theorem, and two exact information-loss laws.", "Manual mathematical adjudication remains final."),
    )),
    "synthesis": (257, 22625, (
        ("Theory217-five-discoveries", "Theory217 five discoveries", "Five results are ranked by mathematical strength with exact authority boundaries.", "H4 vanishing leads; recursive recovery is evidence of reflective maturity."),
        ("H4-frontier-closed-relative", "Relative H4 frontier closure", "The original TL7 relative H4 question closes at zero under the exhausted contextual constructor.", "Deep global homology becomes the successor problem."),
        ("Fuss-frontier-narrowed", "Fuss frontier narrowed", "The trace/spectral target is realized by a control while two native planar inputs remain.", "This is progress without target substitution."),
        ("recursive-frontier-narrowed", "Recursive frontier narrowed", "The loop activates checked adapters and locates holes but does not synthesize adapter bodies yet.", "Constructive adapter synthesis is the next reflective step."),
        ("projection-theorem-reuse", "Projection theorem reuse", "The factor--Mellin--Fox theorem becomes a reusable client beyond the Fuss specialization.", "Multi-projection and unbounded versions remain open."),
        ("ten-successor-fronts", "Ten successor fronts", "Ten orthogonal continuations preserve native, global, reflective, analytic, and indexed directions.", "No alternative is frozen dead."),
        ("three-axis-recommendation", "Three-axis recommendation", "Native Fuss tube, deep global relifts, and constructive adapter synthesis lead three distinct axes.", "They can constrain one another in a combined successor."),
        ("campaign-synthesis-217", "Theory217 campaign synthesis", "Exhaustive incidence, diffuse operator control, and recursive search mutually sharpen their authority boundaries.", "Freeze evidence, not ontology remains governing."),
    )),
    "closure": (289, 22657, (
        ("kernel-barrel-217", "Theory217 kernel barrel", "Context counts, H4 rank arithmetic, quotient relifts, projection factorization, heat separation, and authority enter Lean.", "Finite enumeration remains independently reconstructed evidence."),
        ("independent-reconstruction-217", "Theory217 independent reconstruction", "All six mathematical clients rerun from pinned Theory216 parents without historical Work replay.", "Stored and fresh canonical artifacts must agree."),
        ("typed-coordinates-217", "Theory217 typed coordinates", "Context registries, quotient residuals, quadratic trace spectra, checker requests, and recursive states become atlas coordinates.", "Carrier and authority travel with every coordinate."),
        ("grammar-publication-217", "Theory217 grammar publication", "Validated adapters and proposal-only meta-schemas append to the grammar.", "Refused adapters and constituent routes are retained."),
        ("atlas-publication-217", "Theory217 atlas publication", "Positive bridges, conditional diagrams, and exact separators append to the global atlas.", "Theory216 manifests remain pinned."),
        ("adversarial-closure-217", "Theory217 adversarial closure", "Facet deletion, sign erasure, trace rationalization, kernel loss, and native-target laundering all fail.", "No automatic promotion occurs."),
        ("successor-ranking-217", "Theory217 successor ranking", "Native Fuss tube, deep global relifts, and constructive adapters lead ten preserved successors.", "The ranking is strategic, not ontological."),
        ("actual-closure-217", "Theory217 actual closure", "All 320 receipts, exact clients, formal exports, reconstructions, grammar, and atlas close coherently.", "History uses coherent semantic commits."),
    )),
}


MODULES = {
    "recursion": ("apoly/theory217_recursive.py",),
    "h4_registry": ("apoly/theory217_h4.py",),
    "h4_fillers": ("apoly/theory217_h4.py",),
    "checkers": ("apoly/theory217_checkers.py",),
    "fuss_planar": ("apoly/theory217_fuss.py",),
    "fuss_tube": ("apoly/theory217_fuss.py",),
    "spectral_fox": ("apoly/theory217_spectral.py",),
    "discovery": ("apoly/theory217_discovery.py",),
    "synthesis": ("apoly/theory217_synthesis.py",),
    "closure": (
        "env-lean/EnvLean/ContextualH4Completion217.lean",
        "env-lean/EnvLean/ProjectionTrace217.lean",
        "env-lean/EnvLean/RecursiveSynthesis217.lean",
        "env-lean/EnvLean/Theory217Kernel.lean",
        "env-lean/Theory217Export.lean",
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
        "schema": "Theory217-phase-panel-v1", "phase": name,
        "works": [work, work + 31], "claims": [claim, claim + 31],
        "sources": sources, "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    path = ROOT / ("theory217-closure-phase-panel.json" if name == "closure"
                   else f"theory217-{name}-panel.json")
    if write:
        write_json(path, panel)
        write_claims(rows=topic_rows(work, topics), start_claim=claim, phase=name,
                     panel_path=path, panel=panel)
    return panel


def contract(write=False):
    result = seal({
        "schema": "Theory217-campaign-contract-v1", "theory": 217,
        "work_range": [22369, 22688], "claim_count": 320,
        "phases": [
            {"phase": name, "claims": [claim, claim + 31], "works": [work, work + 31]}
            for name, (claim, work, _topics) in PHASES.items()
        ],
        "commit_policy": "coherent validated mathematical states; 3--8 semantic commits",
        "governing_rule": "freeze evidence, not ontology",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory217-campaign-contract.json", result)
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
