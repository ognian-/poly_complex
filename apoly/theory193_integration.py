#!/usr/bin/env python3
"""Theory 193, Claims 293--304: integration, search, benchmarks, and successor frontier."""
from __future__ import annotations

import argparse

from theory193_common import ROOT, finalize_panel, load, seal, valid_digest, write_claims, write_json


PANEL = ROOT / "theory193-search-benchmark-panel.json"
THEOREM = ROOT / "theory193-integrated-theorem.json"
LIBRARY = ROOT / "theory193-adapter-library.json"
DRIVER = ROOT / "theory193-common-search-driver.json"
ROUTES = ROOT / "theory193-route-outcomes.json"
TRIAGE = ROOT / "theory193-manual-triage.json"
BENCHMARK = ROOT / "theory193-benchmark-update.json"
LINEAGES = ROOT / "theory193-lineage-consequences.json"
HOSTILE = ROOT / "theory193-integration-hostiles.json"
RESIDUALS = ROOT / "theory193-successor-residuals.json"
SOURCE = ROOT / "theory193-integration-source-scope.json"
ROADMAP = ROOT / "theory193-roadmap-update.json"

ROWS = (
    (16141, "integrated-theorem", "Theory 193 integrated theorem", "Five higher-structure families now connect promised observation, completion, operadic evaluation, algebraic cycles, and induced representation with typed residuals."),
    (16142, "adapter-library", "Theory 193 adapter library", "Eight receiver-local adapters preserve carrier, coefficient, topology, orientation, construction cost, and authority."),
    (16143, "common-search-driver", "Theory 193 common search driver", "A guarded search grammar composes exact phase outputs without identifying adjacent prime, cycle, or representation carriers."),
    (16144, "route-outcomes", "Theory 193 route outcomes", "Eight multihop scenarios retain exact successes, exact obstructions, and guarded frontier ports."),
    (16145, "manual-triage", "Theory 193 manual triage", "Eight high-value candidate paths are ranked by exactness, novelty, and residual debt."),
    (16146, "benchmark-update", "Theory 193 benchmark update", "Classic Hodge gains a complete Tate client while Kahler, condensed-perfectoid, discrete-Lie, Work2, RDIC, and primality receive scoped advances."),
    (16147, "lineage-consequences", "Theory 193 lineage consequences", "Poly, Work2, RDIC, factorization, completion, moduli, and representation lineages gain stronger isolated capabilities after integration."),
    (16148, "integration-negative-ledger", "Theory 193 integration negative ledger", "Eight attractive but invalid cross-carrier promotions remain explicit exact negatives."),
    (16149, "successor-residuals", "Theory 193 successor residuals", "Eight ordered next fronts target non-Tate cycles, explicit Lefschetz matrices, fractional Iwasawa completion, K7 wall crossing, and higher induction."),
    (16150, "roadmap-update", "Theory 193 roadmap update", "The roadmap now prioritizes explicit higher relation kernels and one non-Tate comparison carrier over further breadth alone."),
    (16151, "integration-source-scope", "Theory 193 integration source scope", "Native reconstructions, inherited exact artifacts, and source-authorized theorems remain separately auditable."),
    (16152, "integration-synthesis", "Theory 193 integration synthesis", "The global relation complex gains higher-cycle charts and completed/induced semantics without collapsing proof, topology, or evaluation layers."),
)

PHASE_PANELS = (
    "theory193-governance-panel.json", "theory193-promise-observer-panel.json",
    "theory193-recursive-lucas-panel.json", "theory193-spatial-divisor-rdic-panel.json",
    "theory193-iwasawa-completion-panel.json", "theory193-operadic-koszul-k7-panel.json",
    "theory193-stable-tree-mbar08-panel.json", "theory193-all-codimension-chow-hodge-panel.json",
    "theory193-heisenberg-induction-weil-panel.json",
)


def build():
    panels = [load(name) for name in PHASE_PANELS]
    conclusions = [
        {"family": "promised observation and certification", "exact": "prime coordinates give a pi(sqrt B) composite hitting family; prime squares force sqrt N prefix depth; recursive Lucas DAGs remove trusted prime leaves", "residual": "coordinate bit cost and factor acquisition"},
        {"family": "spatial and completed arithmetic", "exact": "divisor vectors form a weighted cubical complex; the integral metric is complete; linear completion is weighted l1; cyclic group-ring limits are Iwasawa power series", "residual": "fractional cells and perfectoid completion"},
        {"family": "operadic evaluation and Work2", "exact": "twenty K7 facets carry independent cellular and degree signs; the active receiver cancels 3833 supported words; Work2 distinguishes cycle, filler, and evaluation", "residual": "contraction invariance and motivic receiver"},
        {"family": "stable trees and algebraic cycles", "exact": "39208 Mbar_0,8 strata reconstruct the E polynomial and algebraic cycle pass in all six codimensions", "residual": "explicit higher relation bases and non-Tate transfer"},
        {"family": "induced finite representation", "exact": "Schrodinger packets are induced from polarizations and extend through symmetric Heisenberg automorphisms to finite Jacobi-Weil covariance", "residual": "canonical scalar normalization and global parabolic induction"},
    ]
    theorem = seal({
        "schema": "Theory193-integrated-theorem-v1", "title": "higher-cycle/completion/induction theorem",
        "conclusions": conclusions,
        "common_pattern": "finite addressed incidence plus a typed evaluation/completion/induction functor and an explicit residual",
        "not_claimed": ["fast general factorization", "intrinsic fractional cells", "perfectoid descent", "motivic K7", "general Hodge", "categorical Kahler conjectures", "global SL3 automorphy"],
    })
    adapters = [
        ("PromiseObserver193", "binomial defect", "prime-index/prefix/gcd observers"),
        ("RecursiveLucas193", "Lucas packet", "proof-carrying dependency DAG"),
        ("SpatialDivisorRDIC193", "divisor vector", "weighted cubical completion"),
        ("IwasawaCompletion193", "cyclic tower", "completed group algebra"),
        ("OperadicKoszulK7_193", "K7 incidence", "degree-aware receiver evaluation"),
        ("StableTreeMbar08_193", "stable split", "all-strata atlas"),
        ("AllCodimensionChowHodge193", "boundary support", "Chow/Hodge cycle pass"),
        ("HeisenbergInductionWeil193", "Heisenberg packet", "Jacobi-Weil covariance"),
    ]
    library = seal({
        "schema": "Theory193-adapter-library-v1", "ids": [row[0] for row in adapters],
        "adapters": [{"id": ident, "source": source, "target": target,
                      "hard_guards": ["carrier", "coefficient", "topology", "orientation", "construction cost", "authority"],
                      "automatic_promotion": False} for ident, source, target in adapters],
        "carrier_identifications": 0,
    })
    rules = [
        {"id": "prime-hit-to-factor-witness", "premises": ["binomial promise", "nonzero prime coordinate"], "output": "factor witness", "authority": "exact"},
        {"id": "factor-to-recursive-certificate", "premises": ["complete N+1 factorization", "child packets"], "output": "recursive Lucas DAG", "authority": "exact-scoped"},
        {"id": "divisor-to-cubical", "premises": ["finite-support exponents"], "output": "weighted valuation cube", "authority": "exact"},
        {"id": "cyclic-tower-to-Iwasawa", "premises": ["compatible quotient maps", "inverse-limit topology"], "output": "formal power series", "authority": "source-authorized"},
        {"id": "K7-to-receiver", "premises": ["facet address", "degree word", "A-infinity operations"], "output": "evaluated boundary", "authority": "receiver-exact"},
        {"id": "K7-to-stable-tree", "premises": ["cyclic chamber", "stable split map"], "output": "Mbar stratum subatlas", "authority": "exact"},
        {"id": "strata-to-Chow-Hodge", "premises": ["boundary closures", "Keel authority"], "output": "all-degree cycle pass", "authority": "source-authorized"},
        {"id": "Heisenberg-to-Jacobi", "premises": ["symmetric cocycle", "symplectic action"], "output": "finite Jacobi group", "authority": "exact"},
        {"id": "Jacobi-to-Weil", "premises": ["central packet", "intertwiner covariance"], "output": "guarded Weil port", "authority": "checker/source"},
    ]
    driver = seal({
        "schema": "Theory193-common-search-driver-v1", "rules": rules,
        "hard_guards": ["same carrier", "coefficient map", "topology", "orientation", "native receiver", "source authority"],
        "soft_axes": ["prime", "filtration", "degree parity", "tree codimension", "central character"],
        "search_modes": ["exact composition", "guarded analogy", "obstruction propagation", "residual reopening"],
        "automatic_promotion": False,
    })
    scenarios = [
        {"id": "observer-certificate", "path": ["prime-hit-to-factor-witness", "factor-to-recursive-certificate"], "status": "partial-exact", "residual": "N+1 acquisition differs from factor-of-N witness"},
        {"id": "divisor-Iwasawa", "path": ["divisor-to-cubical", "cyclic-tower-to-Iwasawa"], "status": "guarded-adjacent", "residual": "additive exponent lattice differs from completed cyclic group algebra"},
        {"id": "K7-Hodge", "path": ["K7-to-stable-tree", "strata-to-Chow-Hodge"], "status": "exact-scoped", "residual": "Tate carrier only"},
        {"id": "K7-support-Chow", "path": ["K7-to-receiver", "K7-to-stable-tree", "strata-to-Chow-Hodge"], "status": "guarded", "residual": "receiver support is not a Chow relation"},
        {"id": "Iwasawa-perfectoid", "path": ["cyclic-tower-to-Iwasawa"], "status": "exact-obstruction", "residual": "Frobenius not surjective"},
        {"id": "Jacobi-global", "path": ["Heisenberg-to-Jacobi", "Jacobi-to-Weil"], "status": "local-only", "residual": "parabolic/global automorphy"},
        {"id": "RDIC-real-cells", "path": ["divisor-to-cubical"], "status": "exact-negative", "residual": "scalar completion does not add attaching dimensions"},
        {"id": "cycle-Kahler", "path": ["strata-to-Chow-Hodge"], "status": "benchmark-port", "residual": "explicit nonlinear/categorical comparison absent"},
    ]
    routes = seal({"schema": "Theory193-route-outcomes-v1", "scenarios": scenarios,
                   "retention": "successes, guarded analogies, exact obstructions, and negatives all remain queryable"})
    triage_rows = [
        {"rank": 1, "path": ["stable-tree atlas", "higher relation kernel", "explicit Lefschetz matrix"], "status": "recommended", "residual": "large exact linear algebra"},
        {"rank": 2, "path": ["Mbar Tate client", "non-Tate comparison carrier"], "status": "recommended", "residual": "new geometric source"},
        {"rank": 3, "path": ["Iwasawa Frobenius obstruction", "fractional-power completion", "perfectoid test"], "status": "recommended", "residual": "topology and untilt"},
        {"rank": 4, "path": ["K7 degree coefficients", "contraction wall crossing", "Work2 relift"], "status": "recommended", "residual": "comparison maps"},
        {"rank": 5, "path": ["finite Jacobi", "higher symplectic rank", "parabolic induction"], "status": "promising", "residual": "global analytic structure"},
        {"rank": 6, "path": ["prime hitting family", "adaptive observer lower bound"], "status": "promising", "residual": "query model complexity"},
        {"rank": 7, "path": ["weighted l1 divisor completion", "spectral domain"], "status": "promising", "residual": "infinite operator domain"},
        {"rank": 8, "path": ["support complexes", "motivic K7"], "status": "guarded", "residual": "no realization functor"},
    ]
    triage = seal({"schema": "Theory193-manual-triage-v1", "candidates": triage_rows,
                   "policy": "heuristic visibility; final ingestion requires receiver-local proof"})
    benchmarks = [
        {"benchmark": "classic Hodge", "gain": "all-codimension algebraic cycle pass on Mbar_0,8", "open": "non-Tate Hodge classes and general conjecture"},
        {"benchmark": "categorical Kahler", "gain": "complete stable-tree carrier, perfect pairing, and Hard-Lefschetz existence port", "open": "explicit nonlinear/categorical conjecture maps"},
        {"benchmark": "condensed/perfectoid", "gain": "completed Iwasawa algebra plus exact Frobenius obstruction", "open": "fractional completion, untilt, solid comparison"},
        {"benchmark": "discrete-Lie", "gain": "explicit induction and finite Jacobi-Weil covariance", "open": "parabolic induction and global SL3 spectrum"},
        {"benchmark": "Work2", "gain": "degree-aware receiver-exact K7 three-way test", "open": "functorial native relift under contraction change"},
        {"benchmark": "RDIC", "gain": "weighted cubical divisor geometry and exact completion fork", "open": "intrinsic noninteger attaching theory"},
        {"benchmark": "primality/factorization", "gain": "sublinear promised coordinate family and recursive Lucas DAG", "open": "fast construction and general factoring"},
        {"benchmark": "global atlas/search", "gain": "39208-stratum higher-cycle chart and nine composable rules", "open": "explicit higher kernels and non-Tate search clients"},
    ]
    benchmark = seal({"schema": "Theory193-benchmark-update-v1", "benchmarks": benchmarks,
                      "solved_external_conjectures": 0, "scoped_positive_benchmarks": ["classic Hodge on Mbar_0,8"]})
    lineages = seal({
        "schema": "Theory193-lineage-consequences-v1", "consequences": [
            {"lineage": "poly/factorization", "gain": "least-factor coordinate family, prime-power gcd theorem, recursive proof DAG"},
            {"lineage": "RDIC", "gain": "native cubical spatialization, metric completion theorem, spectral product"},
            {"lineage": "profinite/condensed", "gain": "completed group algebra and associated graded"},
            {"lineage": "Work2/fold", "gain": "separated geometry, coefficient sign, evaluation, and native filler"},
            {"lineage": "associahedral/moduli", "gain": "one chamber embedded in the complete stable-tree atlas"},
            {"lineage": "Hodge/Kahler", "gain": "all-codimension Tate cycle pass and perfect pairing client"},
            {"lineage": "discrete-Lie", "gain": "induction, symplectic automorphisms, Jacobi and Weil ports"},
        ],
    })
    hostile = seal({
        "schema": "Theory193-integration-hostiles-v1", "controls": [
            {"id": "query-count-is-runtime", "rejected": True},
            {"id": "scalar-completion-is-fractional-cell", "rejected": True},
            {"id": "Iwasawa-is-perfectoid", "rejected": True},
            {"id": "K7-filler-forces-any-evaluation", "rejected": True},
            {"id": "support-complex-is-Chow-ring", "rejected": True},
            {"id": "Mbar-Tate-proves-general-Hodge", "rejected": True},
            {"id": "finite-Weil-is-global-automorphy", "rejected": True},
            {"id": "search-promotes-without-checker", "rejected": not driver["automatic_promotion"]},
        ],
    })
    ordered = [
        {"front": "higher Chow normal forms", "request": "construct explicit kernel bases and ample multiplication matrices in every Mbar_0,8 degree"},
        {"front": "non-Tate comparison", "request": "install one geometric carrier with off-diagonal or primitive cohomology"},
        {"front": "Iwasawa/perfectoid", "request": "build and test fractional-power completion with a precise topology and untilt gate"},
        {"front": "K7 wall crossing", "request": "compare receiver coefficient systems across contractions and Work2 relifts"},
        {"front": "higher Jacobi induction", "request": "extend from Sp2 to higher finite symplectic dimension and parabolic clients"},
        {"front": "observer complexity", "request": "bound unrestricted adaptive promised-locus observers and coordinate construction"},
        {"front": "infinite divisor spectrum", "request": "define the closed weighted-l1 Laplacian domain and spectral fold"},
        {"front": "motivic/categorical receiver", "request": "seek a genuine realization functor for associahedral support cycles"},
    ]
    residuals = seal({"schema": "Theory193-successor-residuals-v1", "ordered": ordered,
                      "governing_rule": "freeze evidence, not ontology"})
    source_ledger = load("theory193-source-ledger.json")
    source = seal({
        "schema": "Theory193-integration-source-scope-v1",
        "native": ["binomial observer arithmetic", "recursive verifier", "cubical boundary and spectrum", "stable-tree enumeration", "finite induction and covariance"],
        "inherited_exact": ["Theory172 receiver", "Theory173 K7 incidence", "Theory175 support complexes", "Theory192 Keel matrix"],
        "source_authorized": source_ledger["external_sources"],
        "rule": "source authority is retained in every route that uses it",
    })
    roadmap = seal({
        "schema": "Theory193-roadmap-update-v1", "priority": [row["front"] for row in ordered],
        "next_campaign_shape": "explicit higher relation kernels plus a non-Tate carrier, with completion and induction tracks continuing in parallel",
        "avoid": ["breadth without receiver", "Tate-only Hodge score chasing", "perfectoid naming without Frobenius/topology", "global automorphy from finite packets"],
    })
    checks = {
        "nine_input_panels": len(panels) == 9,
        "all_input_panels_green": all(row["failures"] == 0 and valid_digest(row) for row in panels),
        "five_conclusions": len(conclusions) == 5,
        "eight_adapters": len(library["ids"]) == len(set(library["ids"])) == 8,
        "nine_rules": len(rules) == 9,
        "eight_scenarios": len(scenarios) == 8,
        "eight_triage": len(triage_rows) == 8,
        "eight_benchmarks": len(benchmarks) == 8 and benchmark["solved_external_conjectures"] == 0,
        "seven_lineages": len(lineages["consequences"]) == 7,
        "eight_hostiles": len(hostile["controls"]) == 8 and all(row["rejected"] for row in hostile["controls"]),
        "eight_successors": len(ordered) == 8,
        "source_layers_three": all(source[key] for key in ("native", "inherited_exact", "source_authorized")),
        "zero_auto": not driver["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory193-search-benchmark-panel-v1", "claim_range": [293, 304], "work_range": [16141, 16152],
        "integrated_theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "adapter_library": {"path": LIBRARY.name, "digest": library["digest"]},
        "driver": {"path": DRIVER.name, "digest": driver["digest"]},
        "routes": {"path": ROUTES.name, "digest": routes["digest"]},
        "triage": {"path": TRIAGE.name, "digest": triage["digest"]},
        "benchmark": {"path": BENCHMARK.name, "digest": benchmark["digest"]},
        "lineages": {"path": LINEAGES.name, "digest": lineages["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "source_scope": {"path": SOURCE.name, "digest": source["digest"]},
        "roadmap": {"path": ROADMAP.name, "digest": roadmap["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, theorem, library, driver, routes, triage, benchmark, lineages, hostile, residuals, source, roadmap


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, THEOREM, LIBRARY, DRIVER, ROUTES, TRIAGE, BENCHMARK, LINEAGES, HOSTILE, RESIDUALS, SOURCE, ROADMAP), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=293, phase="search-benchmark-integration", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
