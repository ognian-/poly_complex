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
         "Positive analytic and derived signed receivers now share a formal polynomial envelope but remain distinct fibres.",
         "The theorem, clients, and counterexamples are independently addressable."),
    )),
    "graph": (65, 19425, (
        ("finite-quiver", "Addressed finite quiver chains",
         "Vertices and parallel directed edge occurrences generate finite free chain modules.",
         "The carrier is suitable for Work2 and typed relation graphs, not only simple graphs."),
        ("incidence-boundary", "Incidence boundary kernel",
         "Every addressed edge maps to target minus source and total augmentation vanishes.",
         "Loops and parallel occurrences retain their identities."),
        ("component-augmentation", "Component augmentation theorem",
         "A component certificate identifies the incidence range with the componentwise augmentation kernel.",
         "The certificate makes path choices explicit."),
        ("boundary-rank", "Finite graph boundary-rank theorem",
         "Boundary rank equals the number of vertices minus the number of certified components.",
         "The result is stated over a field and derived from explicit linear data."),
        ("cycle-rank", "Finite graph cycle-rank theorem",
         "Cycle rank equals edges minus vertices plus components.",
         "The connected formula is a corollary rather than a hidden assumption."),
        ("disconnected-hostile", "Disconnected graph hostile",
         "Dropping the component term falsifies the connected cycle-rank formula.",
         "The hostile prevents silent reuse across disconnected carriers."),
        ("parallel-edge-control", "Parallel-edge graph control",
         "Two addressed parallel edges create the expected independent cycle direction.",
         "This validates occurrence-sensitive rather than set-valued incidence."),
        ("graph-synthesis", "Finite graph kernel synthesis",
         "Graph homology counts used by the atlas now follow from a reusable incidence theorem.",
         "Large clients may supply compact path/component certificates instead of Gaussian elimination."),
    )),
    "cone": (97, 19457, (
        ("two-term-cone", "Two-term mapping-cone constructor",
         "A chain map between two-term complexes has an explicit signed mapping cone.",
         "The differential-square proof is kernel checked."),
        ("cone-h2-kernel", "Cone H2/kernel theorem",
         "Top cone homology is naturally the kernel of the induced first-homology map.",
         "The statement records all chain-map assumptions."),
        ("cone-h1-cokernel", "Cone H1/cokernel theorem",
         "When induced H0 is an equivalence, middle cone homology has the cokernel dimension of induced H1.",
         "The general exact-sequence boundary remains visible."),
        ("common-spine", "Common-spine comparison theorem",
         "A boundary-preserving retraction through a connected common spine has induced H1 image equal to the common image.",
         "Retraction and injectivity are explicit guards."),
        ("choice-independence", "Path-choice rank independence",
         "Different admissible path replacements yield the same primary cone Betti dimensions.",
         "The chain maps themselves need not be equal."),
        ("cone-hostiles", "Mapping-cone hostile family",
         "Identity, disconnected, nonretracting, and asymmetric-cycle controls separate the hypotheses.",
         "No numerical K7 fact is used to prove the general theorem."),
        ("k7-tl6-client", "K7/TL6 kernel client",
         "The 132-vertex common-spine data yield cycle ranks 199, 345, and 79 and cone Betti values 120, 266, and zero.",
         "Extension across K7 two-faces remains explicitly open."),
        ("cone-synthesis", "Mapping-cone kernel synthesis",
         "The Theory202 obstruction becomes a corollary of a reusable comparison theorem.",
         "The formal kernel exposes facet-level and spectral-cone successors."),
    )),
    "cyclic": (129, 19489, (
        ("cyclic-shift", "Cyclic shift representation",
         "The cyclic shift on an N-sheeted carrier has order N for positive N.",
         "The zero-sheet carrier is excluded by the type-level hypotheses."),
        ("polynomial-action", "Polynomial cyclic action",
         "Polynomial evaluation at the cyclic shift is a ring representation into endomorphisms.",
         "Multiplication becomes composition without finite-instance enumeration."),
        ("laurent-action", "Laurent cyclic action boundary",
         "Invertibility of the shift supports negative exponents and a Laurent representation where the library interface permits.",
         "Polynomial and Laurent claims remain separately typed."),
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
         "Finite cyclic covers now form a functorial algebraic receiver rather than a list of determinant experiments.",
         "Analytic limiting claims remain outside this phase."),
    )),
    "resultant": (161, 19521, (
        ("shift-characteristic", "Cyclic shift characteristic polynomial",
         "The shift characteristic polynomial is X^N minus one with the declared orientation convention.",
         "This fixes the sign conventions needed by the resultant theorem."),
        ("det-resultant", "Cyclic determinant/resultant theorem",
         "The determinant of polynomial evaluation at the cyclic shift equals the correctly ordered resultant.",
         "The theorem is exact rather than absolute-valued."),
        ("reverse-resultant-sign", "Reverse resultant sign theorem",
         "Reversing resultant order contributes the expected parity sign.",
         "Degree and cover cardinality remain visible in the exponent."),
        ("linear-two-sign", "N=3 linear-two sign hostile",
         "For p=X-2 on the three-cycle, the exact determinant is minus seven although its absolute receipt is seven.",
         "The example prevents accidental loss of orientation."),
        ("resultant-multiplicativity", "Resultant multiplicativity",
         "Product factorization is compatible with cyclic determinants and resultants.",
         "Irreducibility and integer primality are not inferred."),
        ("finite-cover-corollary", "Finite-cover determinant corollary",
         "The Theory202 cyclic resultant receipts follow from the formal algebraic theorem.",
         "Python remains an independent reconstruction client."),
        ("analytic-limit-guard", "Analytic determinant-limit guard",
         "Mahler convergence, Fuglede-Kadison determinants, and small-divisor estimates remain source or analytic obligations.",
         "The formal algebraic kernel does not promote those claims."),
        ("resultant-synthesis", "Resultant-kernel synthesis",
         "Cyclic actions, exact signs, factorization, and cover functoriality form one reusable kernel.",
         "Finite-abelian deck groups become a natural successor."),
    )),
    "annular": (193, 19553, (
        ("perfect-matching", "Perfect-matching formal carrier",
         "A perfect matching is represented by a fixed-point-free involution with addressed endpoints.",
         "The carrier is reusable for Brauer, chord, fold, and TL clients."),
        ("matching-reconnect", "Matching reconnection theorem",
         "Local reconnection preserves the perfect-matching laws and records loop production.",
         "Endpoint distinctness and partner cases remain explicit."),
        ("tl-relations", "Temperley-Lieb reconnection relations",
         "Weighted reconnection satisfies the universal quadratic relation on every perfect-matching basis state.",
         "Neighboring and distant relations are retained as explicit reconnection residuals rather than inferred from finite panels."),
        ("annular-rotation", "Annular rotation covariance",
         "Cyclic rotation has finite order and conjugates each generator to its successor.",
         "Orientation reversal is retained as a hostile convention."),
        ("noncrossing-stability", "Noncrossing stability theorem",
         "Noncrossing is invariant under order isomorphism, and the already-paired generator branch preserves it.",
         "General adjacent cyclic reconnection requires a cyclic-order and adjacency interface and remains open."),
        ("gram-balance", "Annular Gram balance",
         "Overlay components define a symmetric relabel-invariant Gram kernel, and an explicit three-clause surgery law implies generator self-adjointness.",
         "The surgery law for the concrete quotient statistic, matrix positivity, and completion remain separate obligations."),
        ("tl4-tl6-clients", "TL4/TL6 regression clients",
         "The two- and five-dimensional Theory202 panels remain independent finite regression clients for the generic kernel.",
         "Their native reflected enumeration and the remaining affine TL laws are successor obligations."),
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
         "Formal corollaries and exact Theory202 computational clients agree on every shared finite witness.",
         "Neither route invokes the other as proof."),
        ("proof-node-atlas", "Kernel-checked proof-node atlas",
         "Theorem names, statements, assumptions, imports, provenance, and axiom audits become typed atlas coordinates.",
         "Historical evidence retains its original authority."),
        ("formal-dependency-complex", "Formal dependency subcomplex",
         "Lean declarations and dependencies form a searchable proof-incidence layer.",
         "Near-theorems can be identified by missing premises rather than lexical similarity."),
        ("formal-search", "Proof-aware reflective search",
         "Relaxed search uses formal premises and authority boundaries to propose, but never auto-promote, adapters.",
         "All candidates receive manual verdicts or explicit residuals."),
        ("successor-cartography", "Exhaustive successor cartography",
         "Theory168-203 gaps, agent discoveries, library deficits, hostiles, and cross-lineage openings are ranked in one bounded catalog.",
         "Exhaustive means exhaustive over the declared repository corpus, not over mathematics."),
        ("actual-closure", "Theory203 actual closure",
         "All 256 receipts, eight semantic phases, formal builds, independent controls, atlas publications, and frontier records close together.",
         "Commit granularity follows mathematical states rather than receipt count."),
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
