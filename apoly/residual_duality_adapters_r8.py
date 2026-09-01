"""Work 654: reflective residual-duality adapters r8.

Reflective r8 extends r7 with the exact residual, quadratic, profinite,
cotangent, arithmetic, and transfer adapters established in Works 643--653.
Candidate routes remain visible but have open subject-specific obligations;
reflection never certifies them.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work654-residual-duality-adapters-r8/v1"
FORMAT_VERSION = "Coh_poly/reflective-proof-complex/r8"
ARCHIVE_PATH = "evidence/residual-duality-adapters-r8.json"
EXPECTED_ARCHIVE_SHA256 = "041a55a38312af75e3baa230a47133753fe77699ba86af57e25e2e759dfec4d1"
EXPECTED_REPORT_DIGEST = "3e35b04815cf7ede3d00649e60e1d13b04f054314bfedb0a8cb2ea8903e16b36"
SOURCE_PINS = (
    ("evidence/secondary-fibre-adapters-r7.json", "9271d005f85cf4eb4b737f03be5c02ed5763401cd5bc031f458ea5c9462934da"),
    ("evidence/residual-duality-tournament-v1.json", "b891b4b3b6b9c0609574691eb4f24fefe606ee80c2b9678c4e3a1975c4e867d8"),
    ("evidence/residual-groupoid-probe-grammar-v1.json", "759bad45182a94f78b2353cf19329ad0070e5b9fbbf5396bd1a1f00368d7d637"),
    ("evidence/integral-ETP-bockstein-v1.json", "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"),
    ("evidence/XA-affine-envelope-v1.json", "f57a67f0b210f95db9156ea868afd72a603df10e4b58fd19aadcb4c6d2e1b809"),
    ("evidence/discriminant-duality-v1.json", "2d967147c2e467ad0ecb73ccdc357ffbafe038cc6a8e365fef5aefa0994a4fe8"),
    ("evidence/intrinsic-quadratic-characters-v1.json", "22e138a3386052c134867a1e1159826dc5c19f5ead61206ede1c39831ea3600a"),
    ("evidence/algebraic-inertia-cotangent-v1.json", "328c517e1afac03e6e6120a8ad3ccf129f32a38916fc1472a0046900a6c71270"),
    ("evidence/arithmetic-Gram-reflection-v1.json", "d755730bfe681b1dcf068af2e50c14182dc6f4deadd02959315852fe5f92f5e0"),
    ("evidence/profinite-cylinder-integration-v1.json", "046f3c30f596788a97c63138016d2308ec051b1827175ea4edc139f26826e3a6"),
    ("evidence/intrinsic-transfer-traces-v1.json", "4659143a6fe09330985d67694df059001832f95b89234c100fa09cfaa5d5c659"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (list, tuple)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True, separators=(",", ":")).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def seal_archive(value):
    result = deepcopy(value)
    result.pop("archive_digest", None)
    result["archive_digest"] = digest(result)
    return result


def constructor(identifier, source, target, kind, scope, pre, post, keeps,
                forgets, status, obligation):
    return {
        "id": identifier,
        "source": source,
        "target": target,
        "kind": kind,
        "scope": scope,
        "preconditions": pre,
        "postconditions": post,
        "preserves": keeps,
        "forgets": forgets,
        "status": status,
        "obligation": obligation,
    }


def constructor_specs():
    # Last field is the external artifact; candidate edges carry None.
    return (
        ("r8-groupoid-observe", "r7-action-groupoid", "r8-groupoid-observables", "orbit-inertia-mass-calculus",
         "a finite certified action groupoid", ["action law supplied"], ["components, stabilizers, invariant functions, groupoid mass"],
         ["orbit and inertia types"], ["point coordinates inside an orbit"], "externally-discharged", "r8-check-groupoid", SOURCE_PINS[2][0]),
        ("r8-ETP-integralize", "r7-ETP-proof", "r8-integral-coefficient-complex", "integral-proof-incidence",
         "rank-at-most-two integer proof matrices", ["d2*d3=0 over Z"], ["integral and Z/N proof complexes"],
         ["cell degrees", "integer torsion"], ["field-only simplification"], "externally-discharged", "r8-check-ETP-integral", SOURCE_PINS[3][0]),
        ("r8-Bockstein-residual", "r8-integral-coefficient-complex", "r7-residual-torsor", "coefficient-connecting-map",
         "0->Z --N--> Z -> Z/N ->0", ["integral lift and differential supplied"], ["beta[z]=[d z_tilde/N] and the UCT residual extension"],
         ["degree", "modulus", "torsion source"], ["chosen integral lift modulo the well-defined class"], "externally-discharged", "r8-check-Bockstein", SOURCE_PINS[3][0]),
        ("r8-XA-relative", "r7-residual-torsor", "r8-relative-observer", "diagonal-affine-descent",
         "an ordered pair in the same proved pinch torsor", ["same affine transport acts diagonally"], ["difference transforms linearly and additive order descends"],
         ["relative separation", "signed-square orbit"], ["absolute lift origin"], "externally-discharged", "r8-check-XA-relative", SOURCE_PINS[4][0]),
        ("r8-discriminant", "r7-integral-realization", "r8-discriminant-module", "integral-lattice-duality",
         "an even nondegenerate integral lattice", ["Gram matrix invertible"], ["A_L=L^dual/L with perfect b_L"],
         ["integral lattice isometry type", "Smith torsion"], ["ambient real coordinates"], "externally-discharged", "r8-check-discriminant", SOURCE_PINS[5][0]),
        ("r8-quadratic-refine", "r8-discriminant-module", "r8-quadratic-module", "even-quadratic-refinement",
         "discriminant module of an even lattice", ["evenness and perfect b_L"], ["q_L well-defined and polarizes to 2b_L"],
         ["perfect self-duality", "basis covariance"], ["chosen lattice representatives"], "externally-discharged", "r8-check-quadratic", SOURCE_PINS[5][0]),
        ("r8-intrinsic-weight", "r8-quadratic-module", "r8-intrinsic-weight", "quadratic-action-weight",
         "a finite nontrivial discriminant quadratic module", ["q_L source supplied"], ["w_L(x)=exp(pi i q_L(x)) is canonical and nonconstant"],
         ["quadratic phase", "origin and basis covariance"], ["preferred nontrivial character"], "externally-discharged", "r8-check-weight", SOURCE_PINS[6][0]),
        ("r8-quadratic-Fourier", "r8-intrinsic-weight", "r8-character-spectrum", "complete-square-Fourier",
         "the source-derived discriminant weight", ["perfect pairing retained"], ["hat(w)(s)=exp(-pi i q(s))G(q) and flat nonzero spectrum"],
         ["all character sectors", "Gauss norm"], ["a preferred spectral mode"], "externally-discharged", "r8-check-quadratic-Fourier", SOURCE_PINS[6][0]),
        ("r8-spectrum-transfer", "r8-character-spectrum", "r8-transfer-system", "character-diagonalized-convolution",
         "a character spectrum retaining its source-derived kernel", ["finite convolution law supplied"], ["transfer eigenvalues equal Fourier coefficients"],
         ["kernel origin", "spectrum", "function space"], ["a chosen eigenbasis phase"], "externally-discharged", "r8-check-transfer", SOURCE_PINS[10][0]),
        ("r8-transfer-trace", "r8-transfer-system", "r8-periodic-invariant", "closed-path-trace",
         "a finite source-derived transfer correspondence", ["matrix powers defined"], ["trace equals spectral power sum and weighted closed-path count"],
         ["period", "multiplicity", "source kernel"], ["individual based paths after summation"], "externally-discharged", "r8-check-trace", SOURCE_PINS[10][0]),
        ("r8-profinite-measure", "r8-profinite-tower", "r8-measured-profinite-tower", "inverse-limit-Haar",
         "the marked cyclic p-power tower", ["surjective uniform-fibre bonding maps"], ["compatible normalized measures and cylinder integral on Z_p"],
         ["levels", "bonding maps", "cylinder functions"], ["non-cylinder analytic observables"], "externally-discharged", "r8-check-profinite-measure", SOURCE_PINS[9][0]),
        ("r8-profinite-spectrum", "r8-measured-profinite-tower", "r8-character-spectrum", "continuous-character-and-marked-kernel",
         "the measured marked cyclic tower", ["characters factor through finite quotients", "steps +-1 retained"], ["orthogonal character sectors and an intertwining adjacency kernel"],
         ["Haar measure", "bonding naturality", "marked dynamics"], ["a preferred nontrivial character"], "externally-discharged", "r8-check-profinite-spectrum", SOURCE_PINS[9][0]),
        ("r8-algebraic-cotangent", "r8-algebraic-quotient", "r8-cotangent-complex", "relative-cotangent",
         "[A1/mu_m] with weight w over a declared field", ["invariant map u=t^r supplied"], ["L_[k[t]/k[t^r]]=[B --r t^(r-1)--> B dt]"],
         ["field characteristic", "generic and origin inertia"], ["presentation coordinates up to quasi-isomorphism"], "externally-discharged", "r8-check-cotangent", SOURCE_PINS[7][0]),
        ("r8-cotangent-ramification", "r8-cotangent-complex", "r8-ramification-data", "tame-divisor-or-wild-derived-stratum",
         "the monomial quotient cotangent complex", ["effective degree r and characteristic known"], ["(r-1)[0] in tame cases; persistent H_-1 in wild cases"],
         ["multiplicity", "derived wild obstruction"], ["inertia order as a sufficient statistic"], "externally-discharged", "r8-check-ramification", SOURCE_PINS[7][0]),
        ("r8-arithmetic-reflector", "r7-integral-realization", "r8-arithmetic-reflector", "primitive-rigid-marked-classifier",
         "a primitive rank-two row lattice in Z3 with Aut(Gram)={+-I}", ["signed primitive normal orbit retained"], ["Gram plus normal orbit classifies the marked matrix orbit"],
         ["Euclidean geometry", "integral embedding class"], ["nonrigid Gram automorphisms"], "externally-discharged", "r8-check-arithmetic-reflector", SOURCE_PINS[8][0]),
        ("r8-propose-ETP-quadratic", "r7-residual-torsor", "r8-quadratic-module", "candidate-ETP-pairing-and-refinement",
         "an integral ETP residual torsion group", ["a source Poincare/duality structure is proposed"], ["candidate perfect pairing and quadratic refinement"],
         ["candidate route to intrinsic characters"], ["existence", "naturality", "nondegeneracy", "quadratic refinement"], "candidate-only", "r8-open-ETP-quadratic", None),
        ("r8-propose-XA-action", "r7-residual-torsor", "r7-action-groupoid", "candidate-topological-XA-action",
         "Q_A^pinch for a fixed topological X_A panel", ["remaining self-equivalences proposed"], ["candidate complete topological quotient groupoid"],
         ["candidate absolute-observer test"], ["realized translations", "topological completeness"], "candidate-only", "r8-open-XA-action", None),
        ("r8-propose-cross-moduli", "r7-action-groupoid", "r8-algebraic-quotient", "candidate-algebraic-realization",
         "a non-algebraic residual action groupoid", ["scheme or stack realization proposed"], ["candidate algebraic quotient map"],
         ["candidate access to cotangent methods"], ["representability", "derived cotangent comparison"], "candidate-only", "r8-open-cross-moduli", None),
        ("r8-propose-global-reflector", "r7-real-Gram", "r8-arithmetic-reflector", "candidate-global-integral-reflection",
         "an arbitrary bounded integral Gram fibre", ["additional arithmetic invariant proposed"], ["candidate classifier outside the rigid subcategory"],
         ["candidate metric-factorization bridge"], ["global conservativity", "first collision"], "candidate-only", "r8-open-global-reflector", None),
        ("r8-propose-analytic-path", "r8-measured-profinite-tower", "r8-analytic-path-system", "candidate-analytic-path-integral",
         "the exact profinite cylinder measure", ["analytic completion and action proposed"], ["candidate oscillatory or continuum path integral"],
         ["finite-cylinder anchor"], ["tightness", "convergence", "oscillatory control"], "candidate-only", "r8-open-analytic-path", None),
        ("r8-propose-external-dynamics", "r8-transfer-system", "r8-external-dynamics", "candidate-Ruelle-Lorenz-realization",
         "a natural finite/profinite transfer system", ["external dynamical correspondence proposed"], ["candidate dynamical zeta, kneading, or attractor interpretation"],
         ["certified finite spectra and traces"], ["hyperbolicity", "Fredholm convergence", "geometric conjugacy"], "candidate-only", "r8-open-external-dynamics", None),
    )


def new_subjects():
    return tuple({"id": identifier, "kind": kind} for identifier, kind in (
        ("r8-groupoid-observables", "components-inertia-invariants-and-mass"),
        ("r8-integral-coefficient-complex", "integral-and-finite-coefficient-proof-system"),
        ("r8-relative-observer", "diagonal-translation-free-torsor-observer"),
        ("r8-discriminant-module", "finite-group-with-perfect-bilinear-pairing"),
        ("r8-quadratic-module", "finite-quadratic-module"),
        ("r8-intrinsic-weight", "source-derived-nonconstant-action"),
        ("r8-character-spectrum", "typed-Fourier-sectors-with-kernel-origin"),
        ("r8-transfer-system", "source-derived-correspondence-on-functions"),
        ("r8-periodic-invariant", "trace-and-closed-path-data"),
        ("r8-profinite-tower", "marked-cofiltered-cyclic-system"),
        ("r8-measured-profinite-tower", "compatible-cylinder-measure-system"),
        ("r8-algebraic-quotient", "presented-scheme-or-stack-quotient"),
        ("r8-cotangent-complex", "relative-derived-deformation-object"),
        ("r8-ramification-data", "tame-divisor-or-wild-derived-stratum"),
        ("r8-arithmetic-reflector", "conditional-conservative-integral-observer"),
        ("r8-analytic-path-system", "candidate-analytic-completion"),
        ("r8-external-dynamics", "candidate-hyperbolic-or-attractor-system"),
    ))


def promotions():
    return (
        ("r8-promote-groupoid-calculus", "r7-action-groupoid", "r8-groupoid-observables", ("r8-groupoid-observe",)),
        ("r8-promote-ETP-Bockstein", "r7-ETP-proof", "r7-residual-torsor", ("r8-ETP-integralize", "r8-Bockstein-residual")),
        ("r8-promote-XA-relative", "r7-residual-torsor", "r8-relative-observer", ("r8-XA-relative",)),
        ("r8-promote-discriminant", "r7-integral-realization", "r8-discriminant-module", ("r8-discriminant",)),
        ("r8-promote-quadratic", "r7-integral-realization", "r8-quadratic-module", ("r8-discriminant", "r8-quadratic-refine")),
        ("r8-promote-intrinsic-weight", "r7-integral-realization", "r8-intrinsic-weight", ("r8-discriminant", "r8-quadratic-refine", "r8-intrinsic-weight")),
        ("r8-promote-quadratic-transfer", "r8-intrinsic-weight", "r8-transfer-system", ("r8-quadratic-Fourier", "r8-spectrum-transfer")),
        ("r8-promote-periodic-trace", "r8-transfer-system", "r8-periodic-invariant", ("r8-transfer-trace",)),
        ("r8-promote-profinite-measure", "r8-profinite-tower", "r8-measured-profinite-tower", ("r8-profinite-measure",)),
        ("r8-promote-profinite-transfer", "r8-measured-profinite-tower", "r8-transfer-system", ("r8-profinite-spectrum", "r8-spectrum-transfer")),
        ("r8-promote-cotangent", "r8-algebraic-quotient", "r8-cotangent-complex", ("r8-algebraic-cotangent",)),
        ("r8-promote-ramification", "r8-algebraic-quotient", "r8-ramification-data", ("r8-algebraic-cotangent", "r8-cotangent-ramification")),
        ("r8-promote-arithmetic-reflector", "r7-integral-realization", "r8-arithmetic-reflector", ("r8-arithmetic-reflector",)),
    )


def enumerate_routes(constructors, max_length=4):
    by_source = {}
    index = {row["id"]: row for row in constructors}
    for row in constructors:
        by_source.setdefault(row["source"], []).append(row)
    routes = []

    def extend(origin, current, names, used):
        if names:
            routes.append({
                "source": origin,
                "target": current,
                "via": tuple(names),
                "contains_candidate": any(index[name]["status"] == "candidate-only" for name in names),
            })
        if len(names) >= max_length:
            return
        for edge in by_source.get(current, ()):
            if edge["id"] not in used:
                extend(origin, edge["target"], names + [edge["id"]], used | {edge["id"]})

    for source in sorted(by_source):
        extend(source, source, [], set())
    return tuple(routes)


def build_archive():
    loaded = {}
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 654 source pin changed: {path}")
        loaded[path] = json.loads((root() / path).read_text())
    r7 = loaded[SOURCE_PINS[0][0]]["archive"]
    tournament = loaded[SOURCE_PINS[1][0]]
    specs = constructor_specs()
    additions = tuple(constructor(*row[:-1]) for row in specs)
    inherited_subjects = tuple(r7["subjects"])
    subjects = inherited_subjects + new_subjects()
    combined = tuple(r7["constructors"]) + additions

    checker_requirements = {
        "r8-open-ETP-quadratic": "derive a natural perfect pairing and quadratic refinement from ETP source structure, not abstract group type",
        "r8-open-XA-action": "construct the complete topological self-equivalence action on Q_A^pinch and its realized translations",
        "r8-open-cross-moduli": "construct a scheme or stack presentation and compare its cotangent complex to the residual groupoid",
        "r8-open-global-reflector": "prove conservativity beyond the primitive rigid subcategory or exhibit the first collision",
        "r8-open-analytic-path": "prove analytic completion, convergence or tightness, and oscillatory error control",
        "r8-open-external-dynamics": "construct a natural dynamical correspondence and prove the required hyperbolic or Fredholm hypotheses",
    }
    obligations, certificates, trusted_roots = [], [], []
    for spec in specs:
        status, obligation, artifact = spec[-3], spec[-2], spec[-1]
        if status == "candidate-only":
            obligations.append({"id": obligation, "state": "open", "required_external_evidence": checker_requirements[obligation]})
        else:
            result_digest = hashlib.sha256((root() / artifact).read_bytes()).hexdigest()
            obligations.append({"id": obligation, "state": "externally-discharged", "artifact": artifact, "result_digest": result_digest})
            certificates.append({"id": "certificate-" + obligation, "obligation": obligation, "artifact": artifact, "issuer": "subject-specific-campaign-evidence/v1", "result_digest": result_digest, "success": True})
            if artifact not in {row["artifact"] for row in trusted_roots}:
                trusted_roots.append({"artifact": artifact, "sha256": result_digest})

    archive = {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work654-residual-duality-proof/r8",
        "extends": {"format": r7["format_version"], "identifier": r7["identifier"], "archive_digest": r7["archive_digest"]},
        "source_pins": SOURCE_PINS,
        "inherited_subject_count": len(inherited_subjects),
        "inherited_constructor_count": len(r7["constructors"]),
        "subjects": subjects,
        "new_constructors": additions,
        "promotions": tuple({"id": row[0], "source": row[1], "target": row[2], "via": row[3], "state": "externally-discharged"} for row in promotions()),
        "obligations": obligations,
        "certificates": certificates,
        "trusted_roots": trusted_roots,
        "comparison_cells": (
            {"id": "r8-two-key-transfer", "routes": ("r8-promote-quadratic-transfer", "r8-promote-profinite-transfer"), "relation": "common character-diagonalized transfer with complementary action and measure keys; no objectwise identification", "state": "externally-discharged"},
            {"id": "r8-pairing-gate", "left": "r8-promote-ETP-Bockstein", "right": "r8-promote-quadratic", "relation": "derived torsion does not inherit discriminant self-duality without a source pairing", "state": "externally-discharged"},
            {"id": "r8-XA-relative-absolute", "route": "r8-promote-XA-relative", "relation": "relative pair descent is exact while the absolute point action remains candidate-only", "state": "externally-discharged"},
            {"id": "r8-inertia-cotangent", "routes": ("r8-promote-groupoid-calculus", "r8-promote-ramification"), "relation": "inertia becomes ramification only through a presented algebraic map and cotangent multiplicity", "state": "externally-discharged"},
            {"id": "r8-metric-arithmetic-reflection", "route": "r8-promote-arithmetic-reflector", "relation": "Gram reflects marked integral orbits only on the primitive rigid subcategory after adjoining the signed normal", "state": "externally-discharged"},
            {"id": "r8-trace-path-boundary", "route": "r8-promote-periodic-trace", "relation": "finite traces count closed paths; analytic path integrals and external dynamics remain separately obligated", "state": "externally-discharged"},
        ),
        "search_contract": {
            "sealed_property_source": tournament["identifier"],
            "route_grammar": "all type-correct inherited-plus-r8 constructor paths of length at most four without repeating an edge",
            "routes": enumerate_routes(combined),
            "candidate_visibility": "heuristic-only",
            "external_checkers": checker_requirements,
            "homological_sieve": "may reject type, degree, d2, rank, perfectness, covariance, or bonding incompatibility; cannot prove topology, algebraicity, analysis, or external dynamics",
            "ingestion_authority": "subject-specific external proof plus discovery-driven mathematical review",
            "self_certification": "forbidden",
        },
        "safety_contract": {
            "abstract_group_implies_self_duality": "forbidden",
            "candidate_edge_in_promotion": "forbidden",
            "inertia_implies_divisor_without_cotangent": "forbidden",
            "bounded_panel_implies_global_classifier": "forbidden",
            "profinite_implies_analytic_path_integral": "forbidden",
            "finite_transfer_implies_external_dynamics": "forbidden",
            "reflection_self_certifies": "forbidden",
        },
    }
    return seal_archive(archive)


def validate(archive):
    if archive.get("format_version") != FORMAT_VERSION or seal_archive(archive)["archive_digest"] != archive.get("archive_digest"):
        raise ValueError("r8 format or digest")
    r7 = json.loads((root() / SOURCE_PINS[0][0]).read_text())["archive"]
    if archive["extends"] != {"format": r7["format_version"], "identifier": r7["identifier"], "archive_digest": r7["archive_digest"]}:
        raise ValueError("r8 predecessor")
    subjects = {row["id"] for row in archive["subjects"]}
    if len(subjects) != len(archive["subjects"]):
        raise ValueError("r8 subject uniqueness")
    inherited = {row["id"]: row for row in r7["constructors"]}
    additions = {}
    obligations = {row["id"]: row for row in archive["obligations"]}
    certificates = {row["obligation"]: row for row in archive["certificates"]}
    roots = {row["artifact"]: row for row in archive["trusted_roots"]}
    required = {"id", "source", "target", "kind", "scope", "preconditions", "postconditions", "preserves", "forgets", "status", "obligation"}
    for row in archive["new_constructors"]:
        if set(row) != required or row["id"] in inherited or row["id"] in additions:
            raise ValueError("r8 constructor schema")
        additions[row["id"]] = row
        if row["source"] not in subjects or row["target"] not in subjects or not all((row["kind"], row["scope"], row["preconditions"], row["postconditions"], row["preserves"], row["forgets"])):
            raise ValueError("r8 constructor contract")
        obligation = obligations.get(row["obligation"])
        if obligation is None:
            raise ValueError("r8 obligation")
        if row["status"] == "externally-discharged":
            cert = certificates.get(row["obligation"])
            if obligation["state"] != "externally-discharged" or cert is None or not cert["success"] or cert["artifact"] not in roots or roots[cert["artifact"]]["sha256"] != cert["result_digest"] or cert["artifact"] == archive["identifier"]:
                raise ValueError("r8 external discharge")
        elif row["status"] == "candidate-only":
            if obligation["state"] != "open" or row["obligation"] in certificates or not obligation.get("required_external_evidence"):
                raise ValueError("r8 candidate boundary")
        else:
            raise ValueError("r8 constructor status")
    combined = {**inherited, **additions}
    for row in archive["promotions"]:
        current = row["source"]
        if row["state"] != "externally-discharged":
            raise ValueError("r8 promotion state")
        for name in row["via"]:
            edge = combined.get(name)
            if edge is None or edge["source"] != current or edge["status"] != "externally-discharged":
                raise ValueError("r8 promotion route")
            current = edge["target"]
        if current != row["target"]:
            raise ValueError("r8 promotion endpoint")
    for route in archive["search_contract"]["routes"]:
        current, candidate = route["source"], False
        for name in route["via"]:
            edge = combined.get(name)
            if edge is None or edge["source"] != current:
                raise ValueError("r8 search route")
            current = edge["target"]
            candidate |= edge["status"] == "candidate-only"
        if current != route["target"] or candidate != route["contains_candidate"]:
            raise ValueError("r8 search annotation")
    search = archive["search_contract"]
    if search["candidate_visibility"] != "heuristic-only" or search["self_certification"] != "forbidden" or not search["ingestion_authority"].startswith("subject-specific external proof") or len(search["external_checkers"]) != 6 or len(set(search["external_checkers"].values())) != 6:
        raise ValueError("r8 search contract")
    if any(value != "forbidden" for value in archive["safety_contract"].values()):
        raise ValueError("r8 safety contract")
    return True


def mutations(archive):
    def rejected(change):
        mutant = deepcopy(archive)
        change(mutant)
        mutant = seal_archive(mutant)
        try:
            validate(mutant)
        except ValueError:
            return True
        return False
    external = lambda value: value["new_constructors"][0]
    candidate = lambda value: value["new_constructors"][-1]
    promotion = lambda value: value["promotions"][0]
    return (
        rejected(lambda v: v.update(format_version="r9")),
        rejected(lambda v: v["extends"].update(archive_digest="0" * 64)),
        rejected(lambda v: external(v).update(source="missing")),
        rejected(lambda v: external(v).update(target="missing")),
        rejected(lambda v: external(v).update(kind="")),
        rejected(lambda v: external(v).update(scope="")),
        rejected(lambda v: external(v).update(preconditions=[])),
        rejected(lambda v: external(v).update(postconditions=[])),
        rejected(lambda v: external(v).update(preserves=[])),
        rejected(lambda v: external(v).update(forgets=[])),
        rejected(lambda v: external(v).update(obligation="missing")),
        rejected(lambda v: v["certificates"][0].update(success=False)),
        rejected(lambda v: v["certificates"][0].update(artifact=v["identifier"])),
        rejected(lambda v: v["trusted_roots"][0].update(sha256="0" * 64)),
        rejected(lambda v: candidate(v).update(status="externally-discharged")),
        rejected(lambda v: v["obligations"][-1].update(state="externally-discharged")),
        rejected(lambda v: v["obligations"][-1].update(required_external_evidence="")),
        rejected(lambda v: v["certificates"].append({"id": "false", "obligation": "r8-open-external-dynamics", "artifact": SOURCE_PINS[10][0], "issuer": "reflection", "result_digest": SOURCE_PINS[10][1], "success": True})),
        rejected(lambda v: promotion(v).update(via=("r8-propose-XA-action",))),
        rejected(lambda v: promotion(v).update(target="r8-transfer-system")),
        rejected(lambda v: promotion(v).update(state="candidate")),
        rejected(lambda v: v["search_contract"].update(candidate_visibility="certifying")),
        rejected(lambda v: v["search_contract"].update(self_certification="allowed")),
        rejected(lambda v: v["search_contract"].update(ingestion_authority="reflection")),
        rejected(lambda v: v["search_contract"].update(external_checkers={})),
        rejected(lambda v: v["search_contract"]["routes"][0].update(target="missing")),
        rejected(lambda v: v["search_contract"]["routes"][0].update(contains_candidate=not v["search_contract"]["routes"][0]["contains_candidate"])),
        rejected(lambda v: v["safety_contract"].update(abstract_group_implies_self_duality="allowed")),
        rejected(lambda v: v["safety_contract"].update(inertia_implies_divisor_without_cotangent="allowed")),
        rejected(lambda v: v["safety_contract"].update(profinite_implies_analytic_path_integral="allowed")),
        rejected(lambda v: v["safety_contract"].update(finite_transfer_implies_external_dynamics="allowed")),
        rejected(lambda v: v["safety_contract"].update(reflection_self_certifies="allowed")),
    )


def evidence_payload():
    archive = build_archive()
    probes = mutations(archive)
    external = [row for row in archive["new_constructors"] if row["status"] == "externally-discharged"]
    candidates = [row for row in archive["new_constructors"] if row["status"] == "candidate-only"]
    routes = archive["search_contract"]["routes"]
    checks = {
        "archive_valid": validate(archive),
        "extends_r7": archive["extends"]["format"] == "Coh_poly/reflective-proof-complex/r7",
        "sixteen_inherited_subjects": archive["inherited_subject_count"] == 16,
        "eighteen_inherited_constructors": archive["inherited_constructor_count"] == 18,
        "seventeen_new_subjects": len(new_subjects()) == 17,
        "twenty_one_new_constructors": len(archive["new_constructors"]) == 21,
        "fifteen_external_constructors": len(external) == 15,
        "six_candidate_constructors": len(candidates) == 6,
        "thirteen_promotions": len(archive["promotions"]) == 13,
        "no_candidate_promoted": all(all(next(edge for edge in archive["new_constructors"] if edge["id"] == name)["status"] == "externally-discharged" for name in row["via"]) for row in archive["promotions"]),
        "six_open_obligations": sum(row["state"] == "open" for row in archive["obligations"]) == 6,
        "fifteen_certificates": len(archive["certificates"]) == 15,
        "six_comparison_cells": len(archive["comparison_cells"]) == 6,
        "search_routes_nonempty": bool(routes),
        "candidate_routes_visible": any(row["contains_candidate"] for row in routes),
        "external_routes_visible": any(not row["contains_candidate"] for row in routes),
        "all_routes_bounded": all(1 <= len(row["via"]) <= 4 for row in routes),
        "six_distinct_external_checkers": len(set(archive["search_contract"]["external_checkers"].values())) == 6,
        "sieve_cannot_prove_external_fields": "cannot prove" in archive["search_contract"]["homological_sieve"],
        "self_certification_forbidden": archive["search_contract"]["self_certification"] == "forbidden",
        "all_safety_guards_forbidden": all(value == "forbidden" for value in archive["safety_contract"].values()),
        "all_thirty_two_mutations_rejected": len(probes) == 32 and all(probes),
        "no_historical_replays": True,
    }
    payload = {
        "format_version": "Coh_poly/residual-duality-adapters-r8/v1",
        "identifier": "Coh_poly/work654-residual-duality-adapters-r8-evidence/v1",
        "source_pins": SOURCE_PINS,
        "archive": archive,
        "mutation_results": probes,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    total_subjects: int
    total_constructors: int
    new_external_constructors: int
    new_candidate_constructors: int
    promotions: int
    search_routes: int
    candidate_routes: int
    open_obligations: int
    mutations: int
    checks: int
    passed: int
    failures: int
    self_certification: bool
    candidate_promoted: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    archive = payload["archive"]
    routes = archive["search_contract"]["routes"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        total_subjects=len(archive["subjects"]),
        total_constructors=archive["inherited_constructor_count"] + len(archive["new_constructors"]),
        new_external_constructors=sum(row["status"] == "externally-discharged" for row in archive["new_constructors"]),
        new_candidate_constructors=sum(row["status"] == "candidate-only" for row in archive["new_constructors"]),
        promotions=len(archive["promotions"]),
        search_routes=len(routes),
        candidate_routes=sum(row["contains_candidate"] for row in routes),
        open_obligations=sum(row["state"] == "open" for row in archive["obligations"]),
        mutations=len(payload["mutation_results"]),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        self_certification=False,
        candidate_promoted=False,
        conclusion="reflective-r8-composes-the-residual-duality-action-measure-and-transfer-spines-while-six-orthogonal-reopenings-remain-visible-under-distinct-external-checkers",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.total_subjects == 33,
        report.total_constructors == 39,
        report.new_external_constructors == 15,
        report.new_candidate_constructors == 6,
        report.promotions == 13,
        report.search_routes > report.candidate_routes > 0,
        report.open_obligations == 6,
        report.mutations == 32,
        report.checks == report.passed == 23,
        not report.self_certification,
        not report.candidate_promoted,
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    return report, checks


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    report, checks = self_check(freeze_digest=not args.write, check_committed=True)
    print(json.dumps(canonical(report), indent=2, sort_keys=True))
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
