#!/usr/bin/env python3
"""Theory 203 formal-kernel phases and granular evidence records."""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from theory203_common import (
    ROOT, file_digest, finalize_panel, seal, topic_rows, write_claims, write_json,
)


PHASES = {
    "authority": (1, 19361, (
        ("campaign-contract", "Theory203 campaign contract",
         "Theory203 restores a reusable Lean kernel while retaining receiver-local authority.",
         "Works remain granular; Git commits occur only at independently validated phase boundaries."),
        ("semantic-commit-policy", "Semantic phase commit policy",
         "A Work receipt is an evidence address, whereas a commit is a coherent validated mathematical state.",
         "Existing history and content digests remain immutable."),
        ("pinned-toolchain", "Pinned Lean toolchain",
         "Lean and Mathlib 4.33.0 build reproducibly on the musl host through the declared wrapper.",
         "The wrapper retains normal elan and PATH-based operation on other hosts."),
        ("default-import-policy", "Default formal-kernel import policy",
         "Every new formal kernel must enter the default EnvLean build graph.",
         "A source file outside the root import graph does not count as active proof coverage."),
        ("claim-authority", "Typed claim authority",
         "Kernel, external exact, finite exhaustive, numerical, source, and proposal authorities are distinct types.",
         "The classification is intentionally not forced into a total order."),
        ("no-metadata-promotion", "No metadata promotion theorem",
         "Source, proposal, numerical, and external receipts carry no eliminator to their annotated proposition.",
         "Only a kernel proof or a separately proved sound checker yields the proposition."),
        ("formal-provenance", "Formal provenance schema",
         "Kernel claims retain stable carrier, convention, artifact, and digest provenance.",
         "Formalization adds an authority node without rewriting historical receipts."),
        ("authority-synthesis", "Authority-kernel synthesis",
         "The proof boundary is now represented inside the formal language and the campaign evidence model.",
         "Later lanes reuse this boundary rather than inventing campaign-local authority enums."),
    )),
    "trace": (33, 19393, (
        ("signed-graded-trace", "Signed graded trace envelope",
         "A finite graded trace retains degree, component values, total trace, and supertrace.",
         "The envelope preserves the parity data erased by either scalar observer."),
        ("trace-polynomial", "Trace polynomial specialization",
         "Evaluation at one gives total trace and evaluation at minus one gives supertrace.",
         "This exposes root-of-unity trace evaluations as a future formal family."),
        ("linear-trace-client", "Finite-dimensional linear trace client",
         "Component values arise from genuine finite-dimensional linear-map traces.",
         "The two-degree identity client reconstructs total trace two and supertrace zero."),
        ("positive-unit", "Faithful positive unit theorem",
         "A faithful positive real-valued trace on a nontrivial unital star ring is strictly positive on one.",
         "Nonnegativity without faithfulness is retained as a hostile boundary."),
        ("trace-separation", "Positive/supertrace separation theorem",
         "A positive trace nonzero on one cannot equal a signed trace that annihilates one.",
         "This formalizes the Theory202 completion separator without asserting a Lefschetz theorem."),
        ("characteristic-two-hostile", "Characteristic-two parity hostile",
         "Parity signs collapse in characteristic two, so the ordered-real separator does not transfer unchanged.",
         "The coefficient guard is mathematical rather than bureaucratic."),
        ("zero-trace-hostile", "Zero-trace faithfulness hostile",
         "The zero functional is nonnegative but can coincide with a zero supertrace because it is not faithful.",
         "The hostile proves the necessity of the strict-unit hypothesis."),
        ("trace-synthesis", "Trace-kernel synthesis",
         "Faithful-positive algebraic and finite signed receivers now share a formal polynomial envelope but remain distinct fibres.",
         "The theorem, clients, and counterexamples are independently addressable."),
    )),
    "graph": (65, 19425, (
        ("finite-quiver", "Addressed finite quiver chains",
         "Addressed vertex and directed edge occurrence types generate free Finsupp chain modules.",
         "Under explicit Fintype hypotheses they are finite-dimensional; parallel occurrences remain distinct."),
        ("incidence-boundary", "Incidence boundary kernel",
         "Every addressed edge maps to target minus source and total augmentation vanishes.",
         "Loops and parallel occurrences retain their identities."),
        ("component-augmentation", "Connected augmentation theorem",
         "A connected-chain certificate identifies the incidence range with the global augmentation kernel.",
         "The certificate supplies an explicit linear lift of augmentation-zero chains; a multi-component certificate is not yet formalized."),
        ("boundary-rank", "Connected boundary-rank corollary",
         "For a certified connected finite quiver, the augmentation-kernel and rank-nullity identities determine boundary rank.",
         "The result is stated over a field; no disconnected component formula is claimed."),
        ("cycle-rank", "Connected finite graph cycle-rank theorem",
         "For a certified connected finite quiver, cycle rank satisfies the additive identity beta-one plus vertices equals edges plus one.",
         "The usual edges-minus-vertices-plus-one formula is a finite-cardinality corollary."),
        ("disconnected-hostile", "Disconnected graph scope guard",
         "The connected certificate is intentionally insufficient for disconnected carriers.",
         "A componentwise augmentation theorem and native disconnected hostile client remain successor obligations."),
        ("parallel-edge-control", "Parallel-edge carrier guard",
         "The edge index is an occurrence type, so parallel edges remain distinct basis elements.",
         "No dedicated two-parallel-edge regression theorem is promoted by this phase."),
        ("graph-synthesis", "Finite graph kernel synthesis",
         "Connected graph homology counts follow conditionally from a reusable incidence theorem and a native connected-chain certificate.",
         "Historical large clients remain external until their finite carriers and certificates are reflected into Lean."),
    )),
    "cone": (97, 19457, (
        ("two-term-cone", "Two-term mapping-cone constructor",
         "A chain map between two-term complexes has an explicit signed mapping cone.",
         "The differential-square proof is kernel checked."),
        ("cone-h2-kernel", "Cone H2/kernel theorem",
         "Top cone homology is naturally the kernel of the induced first-homology map.",
         "The statement records all chain-map assumptions."),
        ("cone-h1-cokernel", "Cone H1/cokernel theorem",
         "For a finite common-spine comparison satisfying the explicit cycle-balance identity, middle cone homology has the induced-H1 cokernel dimension.",
         "The general two-term cone theorem instead records surjectivity and equal degree-zero dimension hypotheses."),
        ("common-spine", "Common-spine comparison theorem",
         "A linear common-spine datum satisfying explicit retraction and target-injectivity guards has induced H1 image equal to the common image.",
         "No graph connectedness predicate is built into the SpineComparison structure."),
        ("choice-independence", "Path-choice rank independence",
         "Different admissible path replacements yield the same primary cone Betti dimensions.",
         "The chain maps themselves need not be equal."),
        ("cone-hostiles", "Mapping-cone hostile family",
         "A zero-map control shows that factorization without the retraction hypothesis need not preserve the common image.",
         "Identity, disconnected, and asymmetric-cycle controls remain proposed clients; no numerical K7 fact proves the general theorem."),
        ("k7-tl6-client", "K7/TL6 kernel client",
         "Actual finite quivers, connected certificates, cardinality equalities, and a SpineComparison imply cycle ranks 199, 345, and 79 and cone Betti values 120, 266, and zero.",
         "The present Python data are external exact premises; native reflection and extension across K7 two-faces remain open."),
        ("cone-synthesis", "Mapping-cone kernel synthesis",
         "The Theory202 numerical profile becomes a conditional formal corollary of a reusable comparison theorem.",
         "A native finite certificate and the facet-level or spectral-cone lifts remain successor obligations."),
    )),
    "cyclic": (129, 19489, (
        ("cyclic-shift", "Cyclic shift representation",
         "The cyclic predecessor permutation defines an invertible matrix action on a nonempty N-sheeted carrier.",
         "The matrix action is explicit, but its Nth-power identity is not proved in this phase."),
        ("polynomial-action", "Polynomial cyclic action",
         "Polynomial evaluation at the cyclic shift is a ring representation into endomorphisms.",
         "Multiplication becomes composition without finite-instance enumeration."),
        ("laurent-action", "Laurent cyclic action boundary",
         "Bundling the shift as a matrix unit makes a future Laurent extension well typed.",
         "The current representation is polynomial only: no Laurent homomorphism or negative-power theorem is claimed."),
        ("action-multiplicativity", "Cyclic action multiplicativity",
         "The action of a product equals the composite action and determinants multiply over commutative coefficients.",
         "This is the exact algebraic factorization spine."),
        ("cover-inflation", "Finite cyclic cover inflation",
         "For M dividing N, functions on the M-cycle inflate canonically to the N-cycle.",
         "Variance and divisibility witnesses remain explicit."),
        ("cover-intertwining", "Cyclic cover intertwining",
         "Inflation intertwines shifts and therefore every polynomial cyclic action.",
         "The theorem formalizes actual finite-cover functoriality."),
        ("cover-tower", "Cyclic cover tower law",
         "Inflation along L dividing M dividing N composes to direct inflation.",
         "The 2-6-12 tower is retained as a concrete control."),
        ("cyclic-synthesis", "Cyclic formal-kernel synthesis",
         "Finite cyclic inflation maps satisfy shift and polynomial intertwining together with tower composition.",
         "No category-valued functor object or analytic limiting claim is supplied by this phase."),
    )),
    "resultant": (161, 19521, (
        ("shift-characteristic", "Cyclic shift characteristic polynomial",
         "The three-sheet integer cyclic shift has characteristic polynomial X cubed minus one.",
         "For general N the identity X^N minus one is an explicit premise, not a theorem of this phase."),
        ("det-resultant", "Cyclic determinant/resultant theorem",
         "For the linear polynomial X-a, a cyclic characteristic-polynomial certificate implies the correctly ordered determinant/resultant equality.",
         "The theorem is exact rather than absolute-valued; arbitrary polynomial resultants remain open."),
        ("reverse-resultant-sign", "Reverse resultant sign theorem",
         "For the linear polynomial X-a under the cyclic characteristic-polynomial premise, reversing resultant order contributes the expected parity sign.",
         "The cover cardinality remains visible in the exponent; no arbitrary-polynomial reversal theorem is claimed."),
        ("linear-two-sign", "N=3 linear-two sign hostile",
         "For p=X-2 on the three-cycle, the exact determinant is minus seven although its absolute receipt is seven.",
         "The example prevents accidental loss of orientation."),
        ("resultant-multiplicativity", "Resultant multiplicativity",
         "Polynomial evaluation and matrix determinant prove multiplicativity of cyclic determinants.",
         "No arbitrary resultant-multiplicativity bridge, irreducibility theorem, or integer primality claim is inferred."),
        ("finite-cover-corollary", "Finite-cover determinant corollary",
         "The signed N=3 linear determinant/resultant witness follows natively and compares to the Theory202 absolute-value receipt through an explicit map.",
         "General cover receipts remain conditional on uniform characteristic polynomials and a broader determinant/resultant bridge."),
        ("analytic-limit-guard", "Analytic determinant-limit guard",
         "Mahler convergence, Fuglede-Kadison determinants, and small-divisor estimates remain source or analytic obligations.",
         "The formal algebraic kernel does not promote those claims."),
        ("resultant-synthesis", "Resultant-kernel synthesis",
         "Polynomial cyclic actions, exact signs in the guarded linear resultant sector, determinant factorization, and cover intertwining form one reusable kernel.",
         "Uniform characteristic polynomials, arbitrary resultants, and finite-abelian deck groups remain successors."),
    )),
    "annular": (193, 19553, (
        ("perfect-matching", "Perfect-matching formal carrier",
         "A perfect matching is represented by a fixed-point-free involution with addressed endpoints.",
         "The carrier is reusable for Brauer, chord, fold, and TL clients."),
        ("matching-reconnect", "Matching reconnection theorem",
         "Local reconnection preserves the perfect-matching laws, pairs distinct selected endpoints, and is idempotent.",
         "Loop production is not proved here; delta is the action convention on the already-paired branch."),
        ("tl-relations", "Temperley-Lieb reconnection relations",
         "Weighted reconnection satisfies the universal quadratic relation on every perfect-matching basis state.",
         "Neighboring and distant relations are retained as explicit reconnection residuals rather than inferred from finite panels."),
        ("annular-rotation", "Annular rotation covariance",
         "A supplied positive-period rotation system acts trivially after that period and transports a generator together with both ports.",
         "Minimal order, successor-generator indexing, and orientation-reversal hostiles require a separate cyclic-port interface."),
        ("noncrossing-stability", "Noncrossing stability theorem",
         "Noncrossing is invariant under order isomorphism, and the already-paired generator branch preserves it.",
         "General adjacent cyclic reconnection requires a cyclic-order and adjacency interface and remains open."),
        ("gram-balance", "Annular Gram balance",
         "Overlay components define a symmetric relabel-invariant Gram kernel, and an explicit three-clause surgery law implies generator self-adjointness.",
         "The surgery law for the concrete quotient statistic, matrix positivity, and completion remain separate obligations."),
        ("tl4-tl6-clients", "TL4/TL6 regression clients",
         "The two- and five-dimensional Theory202 panels remain external-only finite regression witnesses adjacent to the generic kernel.",
         "They are not instantiated Lean matching clients; native enumeration and the remaining affine TL laws are successor obligations."),
        ("annular-synthesis", "Annular formal-kernel synthesis",
         "Matching, quadratic TL action, rotation covariance, noncrossing guards, and overlay Gram structure become reusable constructors.",
         "Cyclic noncrossing closure, full affine TL relations, non-pointed TLJ tubes, and Markov closure remain successor fronts."),
    )),
    "integration": (225, 19585, (
        ("formal-kernel-barrel", "Theory203 formal-kernel barrel",
         "Every Theory203 module enters the default EnvLean build graph through one explicit barrel.",
         "Unimported source files are not counted as active coverage."),
        ("axiom-audit", "Theory203 axiom and placeholder audit",
         "New modules contain no sorry, admit, project-local axioms, or trivial open propositions counted as proofs.",
         "Declared Mathlib foundational axioms are recorded separately."),
        ("cross-language-reconstruction", "Lean/Python independent reconstruction",
         "Shared trace witnesses agree exactly and the N=3 cyclic witness agrees through an explicit orientation-forgetting map; the K7/TL6 value matches only a conditional conclusion schema.",
         "The K7/TL6 graph certificates are not natively discharged, and TL4/TL6 dimensions remain scoped external regression clients pending Lean enumeration."),
        ("proof-node-atlas", "Kernel-checked proof-node atlas",
         "Theorem names, statements, assumptions, imports, provenance, and axiom audits become typed atlas coordinates.",
         "Historical evidence retains its original authority."),
        ("formal-dependency-complex", "Formal dependency subcomplex",
         "Lean declarations attach to owning modules, and anchored module imports form a searchable proof-incidence layer.",
         "The present export is not a theorem proof-term dependency graph; finer premise mining remains open."),
        ("formal-search", "Proof-aware reflective search",
         "An authority-aware proposal and adjudication scaffold records twelve manually authored formal candidates without auto-promotion.",
         "No claim is made that these candidates were generated by a relaxed search executor."),
        ("successor-cartography", "Curated successor cartography",
         "Theory168-203 gaps, agent discoveries, library deficits, hostiles, and cross-lineage openings are ranked in one bounded catalog.",
         "The catalog is broad and repository-bounded, but it is not a mechanically proved exhaustive inventory."),
        ("actual-closure", "Theory203 actual closure",
         "All 256 receipts, eight semantic phases, formal builds, independent controls, atlas publications, and frontier records close under the authority-safe publication panel.",
         "Commit granularity follows mathematical states rather than receipt count; legacy receipts are hash-indexed without historical rewriting."),
    )),
}


MODULES = {
    "authority": ("env-lean/EnvLean/ClaimAuthority.lean",),
    "trace": ("env-lean/EnvLean/TraceSupertraceSeparation.lean",),
    "graph": ("env-lean/EnvLean/FiniteGraphChain.lean",),
    "cone": ("env-lean/EnvLean/TwoTermMappingCone.lean",
             "env-lean/EnvLean/CommonSpineComparison.lean",
             "env-lean/EnvLean/Theory202K7TL6.lean"),
    "cyclic": ("env-lean/EnvLean/CyclicLaurentRepresentation.lean",
               "env-lean/EnvLean/CyclicCoverNaturality.lean"),
    "resultant": ("env-lean/EnvLean/CyclicResultant.lean",),
    "annular": ("env-lean/EnvLean/PerfectMatching.lean",
                "env-lean/EnvLean/AnnularTLAction.lean",
                "env-lean/EnvLean/AnnularTLRotation.lean",
                "env-lean/EnvLean/AnnularTLNoncrossing.lean",
                "env-lean/EnvLean/AnnularTLGram.lean"),
    "integration": ("env-lean/EnvLean/Theory203Kernel.lean",),
}


def source_audit(paths):
    sources = {}
    for relative in paths:
        path = ROOT / relative
        text = path.read_text() if path.exists() else ""
        sources[relative] = {
            "exists": path.exists(),
            "sha256": file_digest(path) if path.exists() else None,
            "theorems": len(re.findall(r"(?m)^\s*(?:theorem|lemma)\s+", text)),
            "definitions": len(re.findall(r"(?m)^\s*(?:def|structure|inductive)\s+", text)),
            "sorry": bool(re.search(r"(?m)^\s*sorry\b|:=\s*by\s+sorry\b", text)),
            "admit": bool(re.search(r"(?m)^\s*admit\b", text)),
            "axiom": bool(re.search(r"(?m)^\s*axiom\s+", text)),
            "trivial_open_prop": bool(re.search(r"Prop\s*:=\s*True", text)),
        }
    return sources


def build_phase(name, write=False):
    claim_start, work_start, topics = PHASES[name]
    paths = MODULES[name]
    sources = source_audit(paths)
    checks = {
        "eight_topics": len(topics) == 8,
        "thirty_two_receipts": len(topic_rows(work_start, topics)) == 32,
        "all_modules_exist": all(row["exists"] for row in sources.values()),
        "nontrivial_declarations": sum(row["theorems"] + row["definitions"]
                                       for row in sources.values()) >= len(paths),
        "no_sorry": not any(row["sorry"] for row in sources.values()),
        "no_admit": not any(row["admit"] for row in sources.values()),
        "no_project_axiom": not any(row["axiom"] for row in sources.values()),
        "no_trivial_open_prop": not any(row["trivial_open_prop"] for row in sources.values()),
    }
    panel = finalize_panel({
        "schema": "Theory203-formal-phase-panel-v1",
        "theory": 203,
        "phase": name,
        "claim_range": [claim_start, claim_start + 31],
        "work_range": [work_start, work_start + 31],
        "commit_policy": "one independently validated semantic phase per commit",
        "sources": sources,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }, checks)
    panel_path = ROOT / f"theory203-{name}-panel.json"
    if write:
        write_json(panel_path, panel)
        write_claims(rows=topic_rows(work_start, topics), start_claim=claim_start,
                     phase=name, panel_path=panel_path, panel=panel)
    return panel


def contract(write=False):
    phases = []
    for name, (claim, work, _topics) in PHASES.items():
        phases.append({"phase": name, "claims": [claim, claim + 31],
                       "works": [work, work + 31]})
    value = seal({
        "schema": "Theory203-campaign-contract-v1",
        "theory": 203,
        "work_range": [19361, 19616],
        "claim_count": 256,
        "phases": phases,
        "commit_policy": {
            "unit": "validated semantic phase",
            "expected_commits": 8,
            "per_work_commits": False,
            "historical_rewrite": False,
        },
        "authority_policy": "kernel proof, exact computation, numerical evidence, source scope, and proposals remain distinct",
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory203-campaign-contract.json", value)
    return value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--phase", choices=tuple(PHASES) + ("all",), default="all")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    contract(args.write)
    names = PHASES if args.phase == "all" else (args.phase,)
    panels = [build_phase(name, args.write) for name in names]
    failures = sum(panel["failures"] for panel in panels)
    print({"phases": list(names), "failures": failures})
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
