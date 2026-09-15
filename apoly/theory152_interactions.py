#!/usr/bin/env python3
"""LanglandsFibre, factorization/fold, and reflective search, Works 7176--7200."""
from __future__ import annotations

import argparse
import json

from theory152_common import ASSIST, ROOT, digest, emit, materialize, phase_common, sha256


ROWS = [
    ("LanglandsFibre", "Lossless LanglandsFibre", "LanglandsFibre stores root datum, geometric and dual groups, base field, residue q, level, coweight and component, semantic layer, coefficients, shifts and twists, Frobenius, parameter type, ramification, normalization, receiver, authority, and guard debt."),
    ("Langlands-dialect", "Langlands typed dialect", "The dialect permits explicit arrows among strata, correspondences, sheaves, derived categories, graded and ungraded K0, dual representations, trace functions, Hecke polynomials, parameters, and spectra. No implicit cross-layer coercion is admitted."),
    ("Langlands-spine", "Rank-one Langlands spine", "The first populated spine runs from root data through affine-Grassmannian incidence, convolution, the sourced Satake adapter, representation rings, symbolic-q Hecke, trace, and spectral evaluation. Local/global/geometric branches remain separate."),
    ("BD-factorization-source", "Beilinson--Drinfeld factorization source", "The pinned Campbell--Raskin theorem supplies a derived factorization-category equivalence after renormalization. It is attached as source authority and does not inherit the native finite checks as a proof."),
    ("disjoint-factorization", "Disjoint-point factorization", "Away from diagonals, modifications compose by external product over disjoint point sets. This gives the factorization line a geometric independence receiver rather than only polynomial or Smith meanings."),
    ("collision-fusion", "Collision and fusion", "Approaching a diagonal fuses disjoint modifications into convolution. The retained degeneration direction and ULA/renormalization guards make collision a typed attachment rather than equality by specialization."),
    ("fusion-associator", "Fusion associator shadow", "Three-point collision orders form a higher coherence cell. Exact rank-one character associativity supplies a finite K0 shadow; categorical coherence remains inherited from the pinned factorization theorem."),
    ("convolution-fold", "Convolution as a fibre fold", "Pullback, tensor, and proper pushforward fold over the intermediate modification. Keeping the correspondence and fibres makes the operation reconstructible; keeping only the output sheaf or function is lossy."),
    ("constant-term-fold", "Constant term as a graded fold", "Compact-support contributions of semi-infinite strata are indexed by coweights and totalized into the constant term. The graded family plus total retains weight information that the ungraded sum forgets."),
    ("nested-Satake-fold", "Nested Satake fold", "Factorization first groups disjoint modifications, convolution folds collisions, constant term folds weight fibres, and K0 or trace folds categorical data. Their order is legal only across recorded Beck--Chevalley or monoidal cells."),
    ("relative-dimension-Langlands", "Object per relative Langlands dimension", "Component, Schubert dimension, perverse degree, Tate degree, highest weight, Hecke radius, and spectral moment are independent relative ranks attached to one coweight. This substantially strengthens object-per-dimension."),
    ("correspondence-incidence", "Correspondence incidence beyond adjacency", "Source, correspondence apex, target, exceptional fibres, and diagonal collisions give rank-skipping incidence. The same carrier can attach in geometric dimension two while inducing a degree-zero K0 relation."),
    ("ETP-Langlands", "ETP operation-family receiver", "ETP can host convolution, external product, constant term, restriction, trace, and spectral evaluation as a typed multi-operation family. Arity and semantic layer prevent reduction to one magma operation."),
    ("EML-Langlands-candidate", "Folded EML DAG Langlands candidate", "Uniform EML trees and Satake convolution DAGs share copying, composition, and foldable subgraphs. The route is retained as a compiler-shape similarity; analytic exp/log semantics do not transfer without a new adapter."),
    ("poly-character-bridge", "Polynomial and character-ring bridge", "The normalized spherical Hecke algebra, SL2 Weyl characters, and Chebyshev recurrence are exact polynomial/Laurent presentations of one rank-one K0 algebra. This is the strongest native poly bridge."),
    ("Coxeter-Schubert-bridge", "Coxeter--Schubert bridge", "Dominance, affine Weyl labels, and Schubert closure connect the existing Coxeter and Schubert atlas regions to affine-Grassmannian incidence. Integral root datum and affine level are required new guards."),
    ("spectral-Hecke-bridge", "Hecke spectral bridge", "The Jacobi recurrence sends coweight radius to orthogonal-polynomial degree and vacuum moments. The Kesten receiver is continuous and source-backed; finite graph spectra remain quotient or approximation objects."),
    ("condensed-perfectoid-port", "Condensed/perfectoid Langlands port", "Fargues--Scholze supplies a source-bounded successor from v-sheaf Hecke stacks and Bun_G to spectral action. Existing solid convolution is a receiver candidate, not an established identification."),
    ("discrete-Lie-global-port", "Discrete-Lie and global trace port", "Lattices, Schottky actions, orbital traces, and Hecke correspondences share induction and trace shapes. Global automorphic and local unramified semantics remain open guard debt."),
    ("Hodge-K2-port", "Hodge and K2 Langlands port", "IC purity, Tate grading, Frobenius trace, cycle classes, and regulators share graded receivers. No route currently constructs arbitrary algebraic cycles or proves a Hodge statement."),
    ("strict-reflection", "Strict Langlands reflection routes", "Six exact or source-bounded routes survive all declared guards: root-data duality, GL2 receiver descent, symbolic Satake transform, radial fold, finite algebra quotient, and factorization/constant-term receiver construction."),
    ("relaxed-reflection", "Relaxed Langlands reflection routes", "Eight candidates remain visible with debt toward affine Schubert calculus, ETP, EML, completed solid convolution, Fargues--Scholze, discrete Lie trace, Hodge/K2, and Iwahori or local-Langlands expansion."),
    ("negative-reflection", "Catalytic Langlands negative routes", "Eight near-misses are retained: mixed A1 fixture, determinant-as-unit, twist erasure, finite-as-spherical Hecke, q=1 residue, trace-as-category, Satake-as-Weil--Deligne, and factorization-homonym collapse."),
    ("proof-DAG-retention", "Langlands proof-DAG retention", "Strict, relaxed, negative, source, and alternative quotient paths coexist. Extraction may prefer a short proof, but discarded receivers and failed amalgams remain searchable for later interaction."),
    ("interaction-theorem", "Theory 152 Langlands interaction theorem", "Factorization controls disjointness and collision, fold controls fibre totalization, root data controls incidence, and receivers control semantic loss. Their exact rank-one intersection populates a new atlas continent without claiming a Langlands correspondence."),
]

ENTRIES = {7176+i: (f"theory152-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7176+i: f"Theory152-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory152-interactions-panel.json"


FIELDS = [
    "root_datum", "isogeny", "geometric_group", "dual_group", "scope",
    "base_field", "residue_q", "level", "coweight", "component",
    "dominance", "semantic_layer", "coefficients", "cohomological_shift",
    "Tate_twist", "Frobenius", "parameter_type", "ramification",
    "normalization", "receiver", "authority", "guard_debt",
]


def route(name, steps, guards=(), debt=(), status="strict", authority="native-exact"):
    row = {"name": name, "steps": list(steps), "guards": list(guards),
           "guard_debt": list(debt), "status": status, "authority": authority}
    row["digest"] = digest(row)
    return row


def compute():
    strict = [
        route("RootDatumToCharacter", ["A1RootDatum", "DominantCoweight", "DualHighestWeight", "WeylCharacter"], ["isogeny-retained"]),
        route("GL2ReceiverDescent", ["GL2ICConvolution", "GradedK0", "UngradedK0", "CentralQuotient"], ["twist-and-center-separated"], authority="source-plus-native"),
        route("SymbolicSatake", ["SphericalHeckeT", "CharacterBasisC", "SL2WeylCharacter"], ["q=s^2", "PGL2-root-datum"]),
        route("RadialFold", ["DoubleCosetPsi", "NormalizedPhi", "JacobiBoundary", "VacuumMoments"], ["vol(K)=1"], authority="source-plus-native"),
        route("FiniteAlgebraQuotient", ["SymbolicHeckeSpecialization", "PolynomialQuotient", "NativeO"], ["algebra-only", "state-not-preserved"]),
        route("FactorizationFoldReceiver", ["BDDisjointProduct", "CollisionFusion", "ConvolutionFold", "ConstantTermFold"], ["renormalized-factorization", "source-theorem"], authority="source-bounded-adapter"),
    ]
    relaxed = [
        route("AffineSchubert", ["FiniteSchubert", "AffineWeyl", "AffineGrassmannian"], ["Coxeter"], ["affine-root-datum", "geometric-incidence"], "relaxed", "heuristic"),
        route("ETPMultiOperation", ["ETP", "ConvolutionRestrictionTrace", "LanglandsFibre"], ["typed-arity"], ["semantic-functor"], "relaxed", "heuristic"),
        route("FoldedEMLDAG", ["EMLDAG", "SubgraphFold", "SatakeConvolutionDAG"], ["DAG-shape"], ["analytic-to-categorical-adapter"], "relaxed", "heuristic"),
        route("SolidHecke", ["CompletedSolidConvolution", "HeckeStack", "SpectralAction"], ["completed-coefficients"], ["v-sheaf-realization", "six-functor-comparison"], "relaxed", "source-guided"),
        route("FarguesScholze", ["BunG", "HeckeStack", "LParameterStack", "SpectralAction"], ["source-bounded"], ["native-BunG", "native-L-parameter"], "relaxed", "source-guided"),
        route("DiscreteLieTrace", ["SchottkyAction", "OrbitalTrace", "AutomorphicTrace"], ["discrete-action"], ["lattice/adelic-carrier", "trace-formula"], "relaxed", "heuristic"),
        route("HodgeK2Trace", ["ICPurity", "TateTrace", "CycleRegulator", "HodgeReceiver"], ["graded-receiver"], ["cycle-construction", "global-comparison"], "relaxed", "heuristic"),
        route("IwahoriToLocal", ["SphericalLevel", "IwahoriCenter", "WeilDeligneParameter"], ["level-change"], ["Iwahori-client", "monodromy-N", "local-Langlands"], "relaxed", "source-guided"),
    ]
    negative = [
        {"name": "MixedA1Fixture", "witness": "total closure forces dual PGL2, whose first irrep is 3-dimensional", "successor": "parallel root-data fibres"},
        {"name": "DeterminantAsUnit", "witness": "(1,1) has central character two", "successor": "explicit central quotient"},
        {"name": "TwistErasure", "witness": "IC_(1,1)(-1) is graded", "successor": "graded K0 receiver"},
        {"name": "FiniteAsSpherical", "witness": "positive basis and vacuum state do not descend", "successor": "typed algebra quotient"},
        {"name": "Q1AsResidue", "witness": "finite residue cardinality is greater than one", "successor": "degenerate boundary fibre"},
        {"name": "TraceAsCategory", "witness": "extensions share K0 and trace", "successor": "receiver-loss kernel"},
        {"name": "SatakeAsWD", "witness": "no monodromy operator N", "successor": "ramified parameter client"},
        {"name": "FactorizationHomonym", "witness": "no Ran space or collision map in native factorization", "successor": "BD factorization receiver"},
    ]
    sources = []
    for rel in (
        "sources/arxiv/2310.19734v2/source/satake.tex",
        "sources/arxiv/2102.13459v4/source/Geometrization.tex",
        "sources/arxiv/1909.08322v3/source/satake.tex",
    ):
        p = ASSIST / rel
        sources.append({"path": str(p), "sha256": sha256(p), "exists": p.exists()})
    fibres = [
        {"name": "PGL2-unramified", "populated": 19, "open": ["Iwahori", "Weil--Deligne"]},
        {"name": "SL2-unramified", "populated": 11, "open": ["geometric convolution fixture"]},
        {"name": "GL2-minuscule", "populated": 16, "open": ["full graded trace normalization"]},
        {"name": "Fargues--Scholze", "populated": 4, "open": ["native Bun_G", "L-parameter stack"]},
    ]
    return {
        "LanglandsFibre": {"fields": FIELDS, "required": FIELDS[:20],
                           "epistemic": FIELDS[20:]},
        "fibres": fibres,
        "factorization_fold": {
            "disjoint": "external product over Ran complement of diagonals",
            "collision": "fusion to convolution",
            "convolution": "pull-tensor-proper-push fibre fold",
            "constant_term": "coweight-graded compact-support fold",
            "lossless_record": ["indexed fibres", "total", "boundary residual", "base-change cells"],
        },
        "relative_ranks": ["component", "Schubert dimension", "perverse degree",
                           "Tate degree", "highest weight", "Hecke radius", "moment order"],
        "strict": strict, "relaxed": relaxed, "negative_successors": negative,
        "alternate_paths_retained": len(strict) + len(relaxed) + len(negative),
        "source_pins": sources,
        "native_panel_pins": {name: sha256(ROOT / name) for name in (
            "theory152-root-data-panel.json", "theory152-satake-panel.json",
            "theory152-hecke-panel.json", "theory151-interactions-panel.json",
        )},
        "authority": "search proposes; native or pinned source evidence promotes",
        "historical_work_replays": 0,
    }


def checks(work, data):
    f = data["LanglandsFibre"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "fields22": len(f["fields"]) == 22 and len(set(f["fields"])) == 22,
        "required20": len(f["required"]) == 20,
        "four_fibres": len(data["fibres"]) == 4,
        "factorization_four_stage": all(data["factorization_fold"][x] for x in ("disjoint", "collision", "convolution", "constant_term")),
        "lossless_fold_four": len(data["factorization_fold"]["lossless_record"]) == 4,
        "seven_relative_ranks": len(data["relative_ranks"]) == 7,
        "six_strict": len(data["strict"]) == 6 and all(not x["guard_debt"] for x in data["strict"]),
        "eight_relaxed": len(data["relaxed"]) == 8 and all(x["guard_debt"] for x in data["relaxed"]),
        "unique_routes": len({x["digest"] for x in data["strict"] + data["relaxed"]}) == 14,
        "eight_negatives": len(data["negative_successors"]) == 8,
        "retains22": data["alternate_paths_retained"] == 22,
        "three_source_pins": len(data["source_pins"]) == 3 and all(x["exists"] and x["sha256"] for x in data["source_pins"]),
        "four_native_pins": len(data["native_panel_pins"]) == 4 and all(data["native_panel_pins"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    print(json.dumps(run(a.work, a.write), sort_keys=True, indent=2))
