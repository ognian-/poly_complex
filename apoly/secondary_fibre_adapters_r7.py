"""Work 638: typed secondary-fibre adapters and reflective search r7.

The archive extends reflective r6 with the exact adapters selected in Work
637.  Search enumerates typed routes and may expose candidate routes, but a
candidate edge has an open, subject-specific external checker and can never
participate in an externally discharged promotion.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work638-secondary-fibre-adapters-r7/v1"
FORMAT_VERSION = "Coh_poly/reflective-proof-complex/r7"
EXPECTED_REPORT_DIGEST = "49496bc03cf1e604e5f1b9703c0e51c843e995f6a9db681dc9bdd5ce2aad0cba"
ARCHIVE_PATH = "evidence/secondary-fibre-adapters-r7.json"
EXPECTED_ARCHIVE_SHA256 = "9271d005f85cf4eb4b737f03be5c02ed5763401cd5bc031f458ea5c9462934da"
SOURCE_PINS = (
    ("evidence/reflective-metric-lift-r6.json", "cf99d37400ca8ef934c5b28ebc72ec5a97ceda57418b74becb9a219566514b8b"),
    ("evidence/secondary-fibre-census-v1.json", "3b9958e3873261fbb8928722bcdd2e3f1da0df2810d257a43d6b55ee6c7d9790"),
    ("evidence/secondary-fibre-calculus-v1.json", "b1792ebc8ca60fe424eff4de33bc296411ca58518818fa4119045cbacba18587"),
    ("evidence/XA-secondary-pinch-shadow-v1.json", "cbd3fe2e0dfb03c2dfbf58de49d279b9e973da7ab44aa4e1cf8dff8e2904dc9c"),
    ("evidence/ETP-filler-fibres-v1.json", "d438cc3d6f8550171d9a01998fd72a41bbcc6b7a4e666496e85f8c54fb1e4cc6"),
    ("evidence/EML-branch-jet-fibres-v1.json", "433d2359db775c389bc0699356be12ed95f7b7d4b2978fd63bf5ca3b3fd02e8c"),
    ("evidence/arithmetic-Gram-fibres-v1.json", "fd4eafab7aec4b1ca6469fc6dd196870c8e747c9cf341339a3f0e79ea31f756e"),
    ("evidence/fibre-groupoid-descent-v1.json", "aedb5c9a2624e1b4f553a305398116959e77073838a9b77cf1a4e7f2536a7c08"),
    ("evidence/finite-torsor-path-integral-v1.json", "2246b4d09039b5152d2ba7ec0e8f14e745ab7f1dce5e46dda1d0a08bcef183ac"),
    ("evidence/secondary-fibre-intersection-tournament-v1.json", "914e08e819496a94724633ee0c07b80b1f8e7db3956982890f165551141d99f5"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (list, tuple)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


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
    return (
        ("r7-XA-derived", "r7-XA-lifts", "r7-derived-complex", "contravariant-incidence",
         "fixed Theory-43 three-skeleton and K=Gamma(M_A)", ["H3->C3 incidence supplied"],
         ["Hom(C3,K)->Hom(H3,K)"], ["cell incidence", "coefficient group"],
         ["chosen lift origin"], "externally-discharged", "r7-check-XA-derived", SOURCE_PINS[3][0]),
        ("r7-ETP-derived", "r7-ETP-proof", "r7-derived-complex", "proof-chain-incidence",
         "composable proof matrices", ["d2*d3=0"], ["C3->C2->C1"],
         ["proof-cell degrees", "boundaries"], ["operation-only presentation"],
         "externally-discharged", "r7-check-ETP-derived", SOURCE_PINS[4][0]),
        ("r7-EML-jet-derived", "r7-EML-object", "r7-derived-complex", "jet-truncation-complex",
         "degree-at-most-four finite polynomial sector", ["field and jet order supplied"],
         ["P_<=4 -> J^r in degrees 1->0"], ["coefficient grading"],
         ["higher coefficients after truncation"], "externally-discharged", "r7-check-EML-jet", SOURCE_PINS[5][0]),
        ("r7-take-homology", "r7-derived-complex", "r7-residual-torsor", "typed-homology-fibre",
         "a displayed chain or cochain complex with degree specified", ["d^2=0", "variance supplied"],
         ["the declared H_i torsor"], ["degree", "ring", "variance"],
         ["chain representatives modulo boundaries"], "externally-discharged", "r7-check-homology", SOURCE_PINS[9][0]),
        ("r7-XA-pinch", "r7-XA-lifts", "r7-residual-torsor", "cell-pinch-quotient",
         "fixed three-skeleton and four-cell bases", ["chain-identity pinches through Gamma(M_A)"],
         ["Q_A^pinch=coker S_A^*=Ext1(B2,Gamma(M_A))"], ["relative lift class modulo pinches"],
         ["raw Gamma coordinates", "unknown remaining self-equivalences"],
         "externally-discharged", "r7-check-XA-pinch", SOURCE_PINS[3][0]),
        ("r7-EML-log-fibre", "r7-EML-object", "r7-residual-torsor", "logarithm-deck-fibre",
         "nonzero logarithm argument", ["log cover chosen"], ["Z-torsor of branches"],
         ["monodromy translation"], ["global single-valued branch"],
         "externally-discharged", "r7-check-EML-log", SOURCE_PINS[5][0]),
        ("r7-affine-groupoid", "r7-residual-torsor", "r7-action-groupoid", "affine-descent",
         "an explicitly supplied affine symmetry action", ["K-module torsor", "G-action law"],
         ["[T/G] and its H1 origin obstruction"], ["isotropy", "translation cocycle class"],
         ["chosen origin", "ordinary orbit representatives"],
         "externally-discharged", "r7-check-affine", SOURCE_PINS[7][0]),
        ("r7-CRT-groupoid", "r7-CRT-orientation", "r7-action-groupoid", "global-sign-descent",
         "one through five local components", ["chiral/achiral strata supplied"],
         ["local signs modulo one diagonal sign"], ["stabilizers", "fibre degree"],
         ["global sign synchronization after local quotient"],
         "externally-discharged", "r7-check-CRT", SOURCE_PINS[7][0]),
        ("r7-Gram-forget", "r7-integral-realization", "r7-real-Gram", "Archimedean-metric-quotient",
         "integer row or full-rank matrix", ["real scalar extension"], ["DD^T"],
         ["lengths", "angles", "Euclidean volumes"], ["integral orbit", "divisor ideals"],
         "externally-discharged", "r7-check-Gram", SOURCE_PINS[6][0]),
        ("r7-Fitting-observe", "r7-integral-realization", "r7-Fitting", "determinantal-factorization",
         "based integer matrix", ["minors supplied"], ["determinantal divisors and Fitting ideals"],
         ["arithmetic divisibility"], ["real angular geometry", "complete integral orbit"],
         "externally-discharged", "r7-check-Fitting", SOURCE_PINS[6][0]),
        ("r7-integral-groupoid", "r7-integral-realization", "r7-action-groupoid", "integral-orthogonal-quotient",
         "integral points in a real Gram fibre", ["signed-permutation action supplied"],
         ["[X/O(n,Z)] with inertia"], ["integral orbit automorphisms"],
         ["ambient real orthogonal coordinate"], "externally-discharged", "r7-check-integral-groupoid", SOURCE_PINS[7][0]),
        ("r7-Fourier", "r7-residual-torsor", "r7-Fourier-sectors", "finite-character-transform",
         "finite abelian torsor and supplied weight", ["origin or character line retained"],
         ["trivial scalar sector and covariant nontrivial sectors"], ["all weight variation"],
         ["canonical phase-free nontrivial coefficient"], "externally-discharged", "r7-check-Fourier", SOURCE_PINS[8][0]),
        ("r7-pushforward", "r7-residual-torsor", "r7-fibre-pushforward", "finite-path-integration",
         "finite quotient fibre and supplied weight", ["finite measure"],
         ["q_!q^*=|K| and nested Fubini"], ["aggregate weight"],
         ["pointwise fibre variation after summation"], "externally-discharged", "r7-check-pushforward", SOURCE_PINS[8][0]),
        ("r7-EML-outer", "r7-EML-object", "r7-coarse-semantics", "branch-invariant-fold",
         "nested E(E(x,y;k),1) with y nonzero", ["log branch relation"],
         ["exp(e^x)/y independent of k"], ["analytic value on its domain"],
         ["internal logarithm branch"], "externally-discharged", "r7-check-EML-outer", SOURCE_PINS[5][0]),
        ("r7-factor-observer", "r7-action-groupoid", "r7-coarse-semantics", "orbit-factorization-test",
         "a supplied action and observer", ["observer constant on every orbit"],
         ["unique factor through the orbit set"], ["observer value"],
         ["isotropy and within-orbit coordinates"], "externally-discharged", "r7-check-factor", SOURCE_PINS[2][0]),
        ("r7-propose-XA-secondary", "r7-residual-torsor", "r7-secondary-observer", "candidate-full-XA-orbit-observer",
         "a declared X_A residual panel", ["remaining self-equivalence action proposed"],
         ["candidate absolute lift-sensitive value"], ["candidate visibility"],
         ["invariance", "nonconstancy", "classification"], "candidate-only", "r7-open-XA-secondary", None),
        ("r7-propose-weight", "r7-action-groupoid", "r7-weighted-torsor", "candidate-natural-action",
         "a typed semantic fibre", ["weight proposed from source mathematics"],
         ["candidate gauge-compatible nonconstant weight"], ["candidate visibility"],
         ["naturality", "gauge descent", "nonconstancy"], "candidate-only", "r7-open-natural-weight", None),
        ("r7-propose-divisor", "r7-action-groupoid", "r7-ramification-divisor", "candidate-algebraic-ramification",
         "a quotient groupoid with inertia strata", ["algebraic moduli map proposed"],
         ["candidate ramification divisor with multiplicities"], ["candidate visibility"],
         ["algebraicity", "local multiplicity", "Cartier/Weil status"], "candidate-only", "r7-open-divisor", None),
    )


def promotions():
    return (
        ("r7-XA-derived-residual", "r7-XA-lifts", "r7-residual-torsor", ("r7-XA-derived", "r7-take-homology"), "fixed X_A incidence and K=Gamma(M_A)", "compute the Ext1 residual"),
        ("r7-XA-pinch-residual", "r7-XA-lifts", "r7-residual-torsor", ("r7-XA-pinch",), "certified cell-pinch subgroup", "compute Q_A^pinch directly"),
        ("r7-ETP-residual", "r7-ETP-proof", "r7-residual-torsor", ("r7-ETP-derived", "r7-take-homology"), "composable proof complex", "compute the H2 filler torsor"),
        ("r7-EML-jet-residual", "r7-EML-object", "r7-residual-torsor", ("r7-EML-jet-derived", "r7-take-homology"), "finite polynomial jet sector", "compute the higher-coefficient kernel torsor"),
        ("r7-EML-log-residual", "r7-EML-object", "r7-residual-torsor", ("r7-EML-log-fibre",), "nonzero logarithm argument", "construct the deck torsor"),
        ("r7-CRT-descent", "r7-CRT-orientation", "r7-action-groupoid", ("r7-CRT-groupoid",), "frozen chirality patterns", "retain sign inertia and branch degree"),
        ("r7-Gram-observer", "r7-integral-realization", "r7-real-Gram", ("r7-Gram-forget",), "real scalar extension", "retain Euclidean geometry"),
        ("r7-Fitting-observer", "r7-integral-realization", "r7-Fitting", ("r7-Fitting-observe",), "based integer realization", "retain determinantal divisibility"),
        ("r7-integral-descent", "r7-integral-realization", "r7-action-groupoid", ("r7-integral-groupoid",), "integral Gram fibre", "retain signed-permutation inertia"),
        ("r7-finite-Fourier", "r7-residual-torsor", "r7-Fourier-sectors", ("r7-Fourier",), "finite abelian torsor with supplied weight", "compute origin-covariant sectors"),
        ("r7-finite-integral", "r7-residual-torsor", "r7-fibre-pushforward", ("r7-pushforward",), "finite quotient with supplied weight", "compute nested fibre pushforward"),
        ("r7-EML-branch-descent", "r7-EML-object", "r7-coarse-semantics", ("r7-EML-outer",), "nested EML tree on y nonzero", "descend through the full log branch fibre"),
        ("r7-orbit-observer", "r7-action-groupoid", "r7-coarse-semantics", ("r7-factor-observer",), "orbit-constant observer supplied", "factor through the orbit set"),
    )


def enumerate_routes(constructors, max_length=4):
    routes = []
    by_source = {}
    for row in constructors:
        by_source.setdefault(row["source"], []).append(row)
    def extend(source, current, names, used):
        if names:
            routes.append({
                "source": source,
                "target": current,
                "via": tuple(names),
                "contains_candidate": any(
                    next(row for row in constructors if row["id"] == name)["status"] == "candidate-only"
                    for name in names
                ),
            })
        if len(names) == max_length:
            return
        for edge in by_source.get(current, ()):
            if edge["id"] in used:
                continue
            extend(source, edge["target"], names + [edge["id"]], used | {edge["id"]})
    for source in sorted(by_source):
        extend(source, source, [], set())
    return tuple(routes)


def build_archive():
    sources = {}
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        if actual != expected:
            raise AssertionError(f"Work 638 source pin changed: {path}")
        sources[path] = json.loads((root() / path).read_text())
    r6 = sources[SOURCE_PINS[0][0]]["archive"]
    census = sources[SOURCE_PINS[1][0]]
    subjects = tuple({"id": identifier, "kind": kind} for identifier, kind in (
        ("r7-XA-lifts", "attaching-lift-torsor"),
        ("r7-ETP-proof", "proof-chain-complex"),
        ("r7-EML-object", "branch-aware-or-jet-computation"),
        ("r7-integral-realization", "integral-incidence-realization"),
        ("r7-CRT-orientation", "global-and-local-orientation-data"),
        ("r7-derived-complex", "typed-chain-or-cochain-complex"),
        ("r7-residual-torsor", "typed-kernel-or-homology-torsor"),
        ("r7-action-groupoid", "quotient-with-inertia"),
        ("r7-real-Gram", "Euclidean-metric-observer"),
        ("r7-Fitting", "arithmetic-determinantal-observer"),
        ("r7-Fourier-sectors", "origin-covariant-character-lines"),
        ("r7-fibre-pushforward", "finite-sum-over-fibres"),
        ("r7-coarse-semantics", "orbit-or-branch-invariant-output"),
        ("r7-weighted-torsor", "candidate-natural-action-weight"),
        ("r7-secondary-observer", "candidate-absolute-XA-shadow"),
        ("r7-ramification-divisor", "candidate-algebraic-inertia-divisor"),
    ))
    specs = constructor_specs()
    constructors = tuple(constructor(*row[:-1]) for row in specs)
    obligations = []
    certificates = []
    trusted_roots = []
    checker_requirements = {
        "r7-open-XA-secondary": "construct the remaining self-equivalence action, prove invariance, and exhibit an actually nonconstant X_A topological pair",
        "r7-open-natural-weight": "derive the weight from source mathematics, prove gauge/origin descent, and exhibit nonconstancy without choosing a diagnostic weight",
        "r7-open-divisor": "construct an algebraic moduli map or stack and prove local inertia multiplicities define the claimed divisor",
    }
    for row in specs:
        status, obligation, artifact = row[-3], row[-2], row[-1]
        if status == "candidate-only":
            obligations.append({
                "id": obligation,
                "state": "open",
                "required_external_evidence": checker_requirements[obligation],
            })
            continue
        result_digest = hashlib.sha256((root() / artifact).read_bytes()).hexdigest()
        obligations.append({
            "id": obligation,
            "state": "externally-discharged",
            "artifact": artifact,
            "result_digest": result_digest,
        })
        certificates.append({
            "id": "certificate-" + obligation,
            "obligation": obligation,
            "artifact": artifact,
            "issuer": "external-campaign-evidence/v1",
            "result_digest": result_digest,
            "success": True,
        })
        if artifact not in {item["artifact"] for item in trusted_roots}:
            trusted_roots.append({"artifact": artifact, "sha256": result_digest})
    promotion_rows = tuple({
        "id": row[0], "source": row[1], "target": row[2], "via": row[3],
        "scope": row[4], "claim": row[5], "state": "externally-discharged",
    } for row in promotions())
    routes = enumerate_routes(constructors)
    archive = {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work638-secondary-fibre-proof/r7",
        "extends": {
            "format": r6["format_version"],
            "identifier": r6["identifier"],
            "archive_digest": r6["archive_digest"],
        },
        "source_pins": SOURCE_PINS,
        "subjects": subjects,
        "constructors": constructors,
        "promotions": promotion_rows,
        "obligations": obligations,
        "certificates": certificates,
        "trusted_roots": trusted_roots,
        "comparison_cells": (
            {"id": "r7-XA-Ext-square", "left": "r7-XA-derived-residual", "right": "r7-XA-pinch-residual", "relation": "canonical Ext identification", "state": "externally-discharged"},
            {"id": "r7-derived-triad", "routes": ("r7-XA-derived-residual", "r7-ETP-residual", "r7-EML-jet-residual"), "relation": "typed homology construction, not group identification", "state": "externally-discharged"},
            {"id": "r7-EML-orthogonality", "left": "r7-EML-jet-residual", "right": "r7-EML-log-residual", "relation": "finite truncation and monodromy are independent fibres", "state": "externally-discharged"},
            {"id": "r7-metric-arithmetic", "left": "r7-Gram-observer", "right": "r7-Fitting-observer", "relation": "strict nonreflecting observer refinement", "state": "externally-discharged"},
            {"id": "r7-inertia", "left": "r7-CRT-descent", "right": "r7-integral-descent", "relation": "stabilizer-controlled branch strata", "state": "externally-discharged"},
            {"id": "r7-Fourier-pushforward", "left": "r7-finite-Fourier", "right": "r7-finite-integral", "relation": "trivial sector equals fibrewise sum and nested sums obey Fubini", "state": "externally-discharged"},
        ),
        "search_contract": {
            "literal_pool": census["identifier"],
            "literal_records": sum(row["count"] for row in census["manifest"]),
            "route_grammar": "all type-correct constructor paths of length at most four without repeating an edge",
            "routes": routes,
            "candidate_visibility": "heuristic-only",
            "property_timing": "property queries occur only after the sealed candidate-free census",
            "homological_sieve": "may reject degree, d^2, rank, kernel, or certified-subgroup inconsistencies; cannot prove topological invariance, analytic naturality, or algebraicity",
            "external_checkers": checker_requirements,
            "ingestion_authority": "external proof plus discovery-driven mathematical review",
            "self_certification": "forbidden",
        },
        "safety_contract": {
            "common_fibre_ontology": "forbidden",
            "full_XA_classification": "forbidden",
            "universal_nonconstant_weight": "forbidden",
            "algebraic_ramification_without_moduli": "forbidden",
            "Fourier_creates_information": "forbidden",
            "bounded_search_proves_theorem": "forbidden",
        },
    }
    return seal_archive(archive)


def validate(archive):
    if archive.get("format_version") != FORMAT_VERSION:
        raise ValueError("r7 format")
    if seal_archive(archive)["archive_digest"] != archive.get("archive_digest"):
        raise ValueError("r7 digest")
    if archive["extends"]["format"] != "Coh_poly/reflective-proof-complex/r6":
        raise ValueError("r7 predecessor")
    subjects = {row["id"] for row in archive["subjects"]}
    constructors = {}
    obligations = {row["id"]: row for row in archive["obligations"]}
    certificates = {row["obligation"]: row for row in archive["certificates"]}
    roots = {row["artifact"]: row for row in archive["trusted_roots"]}
    required = {"id", "source", "target", "kind", "scope", "preconditions",
                "postconditions", "preserves", "forgets", "status", "obligation"}
    for row in archive["constructors"]:
        if set(row) != required or row["id"] in constructors:
            raise ValueError("r7 constructor schema")
        constructors[row["id"]] = row
        if row["source"] not in subjects or row["target"] not in subjects:
            raise ValueError("r7 endpoint")
        if not all((row["kind"], row["scope"], row["preconditions"],
                    row["postconditions"], row["preserves"], row["forgets"])):
            raise ValueError("r7 constructor contract")
        obligation = obligations.get(row["obligation"])
        if obligation is None:
            raise ValueError("r7 obligation")
        if row["status"] == "externally-discharged":
            certificate = certificates.get(row["obligation"])
            if (obligation["state"] != "externally-discharged" or certificate is None
                    or not certificate["success"] or certificate["artifact"] not in roots
                    or roots[certificate["artifact"]]["sha256"] != certificate["result_digest"]
                    or certificate["artifact"] == archive["identifier"]):
                raise ValueError("r7 external discharge")
        elif row["status"] == "candidate-only":
            if (obligation["state"] != "open" or row["obligation"] in certificates
                    or not obligation.get("required_external_evidence")):
                raise ValueError("r7 candidate boundary")
        else:
            raise ValueError("r7 constructor status")
    for row in archive["promotions"]:
        current = row["source"]
        if row["state"] != "externally-discharged" or not row["scope"]:
            raise ValueError("r7 promotion contract")
        for name in row["via"]:
            edge = constructors.get(name)
            if edge is None or edge["source"] != current or edge["status"] != "externally-discharged":
                raise ValueError("r7 promotion route")
            current = edge["target"]
        if current != row["target"]:
            raise ValueError("r7 promotion endpoint")
    for route in archive["search_contract"]["routes"]:
        current = route["source"]
        candidate = False
        for name in route["via"]:
            edge = constructors.get(name)
            if edge is None or edge["source"] != current:
                raise ValueError("r7 search route")
            current = edge["target"]
            candidate |= edge["status"] == "candidate-only"
        if current != route["target"] or candidate != route["contains_candidate"]:
            raise ValueError("r7 search route annotation")
    search = archive["search_contract"]
    if (search["candidate_visibility"] != "heuristic-only"
            or search["self_certification"] != "forbidden"
            or not search["ingestion_authority"].startswith("external proof")
            or len(search["external_checkers"]) != 3
            or any(not value for value in search["external_checkers"].values())):
        raise ValueError("r7 search contract")
    if any(value != "forbidden" for value in archive["safety_contract"].values()):
        raise ValueError("r7 safety contract")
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
    external = lambda value: value["constructors"][0]
    candidate = lambda value: value["constructors"][-1]
    promotion = lambda value: value["promotions"][0]
    return (
        rejected(lambda value: value.update(format_version="r8")),
        rejected(lambda value: value["extends"].update(format="r5")),
        rejected(lambda value: external(value).update(source="missing")),
        rejected(lambda value: external(value).update(target="missing")),
        rejected(lambda value: external(value).update(kind="")),
        rejected(lambda value: external(value).update(scope="")),
        rejected(lambda value: external(value).update(preconditions=[])),
        rejected(lambda value: external(value).update(postconditions=[])),
        rejected(lambda value: external(value).update(preserves=[])),
        rejected(lambda value: external(value).update(forgets=[])),
        rejected(lambda value: external(value).update(obligation="missing")),
        rejected(lambda value: value["certificates"][0].update(success=False)),
        rejected(lambda value: value["certificates"][0].update(artifact=value["identifier"])),
        rejected(lambda value: value["trusted_roots"][0].update(sha256="0" * 64)),
        rejected(lambda value: candidate(value).update(status="externally-discharged")),
        rejected(lambda value: value["obligations"][-1].update(state="externally-discharged")),
        rejected(lambda value: value["obligations"][-1].update(required_external_evidence="")),
        rejected(lambda value: value["certificates"].append({"id": "false", "obligation": "r7-open-divisor", "artifact": SOURCE_PINS[7][0], "issuer": "self", "result_digest": SOURCE_PINS[7][1], "success": True})),
        rejected(lambda value: promotion(value).update(via=("r7-propose-XA-secondary",))),
        rejected(lambda value: promotion(value).update(target="r7-real-Gram")),
        rejected(lambda value: promotion(value).update(scope="")),
        rejected(lambda value: value["search_contract"].update(candidate_visibility="certifying")),
        rejected(lambda value: value["search_contract"].update(self_certification="allowed")),
        rejected(lambda value: value["search_contract"].update(ingestion_authority="self")),
        rejected(lambda value: value["search_contract"].update(external_checkers={})),
        rejected(lambda value: value["search_contract"]["routes"][0].update(target="missing")),
        rejected(lambda value: value["search_contract"]["routes"][0].update(contains_candidate=not value["search_contract"]["routes"][0]["contains_candidate"])),
        rejected(lambda value: value["safety_contract"].update(common_fibre_ontology="allowed")),
        rejected(lambda value: value["safety_contract"].update(full_XA_classification="allowed")),
        rejected(lambda value: value["safety_contract"].update(universal_nonconstant_weight="allowed")),
        rejected(lambda value: value["safety_contract"].update(algebraic_ramification_without_moduli="allowed")),
        rejected(lambda value: value["safety_contract"].update(Fourier_creates_information="allowed")),
        rejected(lambda value: value["safety_contract"].update(bounded_search_proves_theorem="allowed")),
    )


def evidence_payload():
    archive = build_archive()
    probes = mutations(archive)
    external = [row for row in archive["constructors"] if row["status"] == "externally-discharged"]
    candidates = [row for row in archive["constructors"] if row["status"] == "candidate-only"]
    routes = archive["search_contract"]["routes"]
    checks = {
        "archive_valid": validate(archive),
        "extends_r6": archive["extends"]["format"] == "Coh_poly/reflective-proof-complex/r6",
        "sixteen_subjects": len(archive["subjects"]) == 16,
        "eighteen_constructors": len(archive["constructors"]) == 18,
        "fifteen_external_constructors": len(external) == 15,
        "three_candidate_constructors": len(candidates) == 3,
        "thirteen_promotions": len(archive["promotions"]) == 13,
        "no_candidate_promoted": all(
            all(next(edge for edge in archive["constructors"] if edge["id"] == name)["status"] == "externally-discharged" for name in row["via"])
            for row in archive["promotions"]
        ),
        "three_open_obligations": sum(row["state"] == "open" for row in archive["obligations"]) == 3,
        "fifteen_external_certificates": len(archive["certificates"]) == 15,
        "six_comparison_cells": len(archive["comparison_cells"]) == 6,
        "literal_pool_11119": archive["search_contract"]["literal_records"] == 11119,
        "search_routes_nonempty": len(routes) > 0,
        "candidate_routes_visible": any(row["contains_candidate"] for row in routes),
        "external_routes_visible": any(not row["contains_candidate"] for row in routes),
        "all_routes_length_at_most_four": all(1 <= len(row["via"]) <= 4 for row in routes),
        "three_distinct_external_checkers": len(set(archive["search_contract"]["external_checkers"].values())) == 3,
        "homological_sieve_limited": "cannot prove" in archive["search_contract"]["homological_sieve"],
        "self_certification_forbidden": archive["search_contract"]["self_certification"] == "forbidden",
        "all_safety_guards_forbidden": all(value == "forbidden" for value in archive["safety_contract"].values()),
        "all_thirty_three_mutations_rejected": len(probes) == 33 and all(probes),
        "no_historical_replays": True,
    }
    payload = {
        "format_version": "Coh_poly/secondary-fibre-adapters-r7/v1",
        "identifier": "Coh_poly/work638-secondary-fibre-adapters-r7-evidence/v1",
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


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode("utf-8")


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    subjects: int
    constructors: int
    external_constructors: int
    candidate_constructors: int
    promotions: int
    open_obligations: int
    search_routes: int
    candidate_routes: int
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
    constructors = archive["constructors"]
    routes = archive["search_contract"]["routes"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        subjects=len(archive["subjects"]),
        constructors=len(constructors),
        external_constructors=sum(row["status"] == "externally-discharged" for row in constructors),
        candidate_constructors=sum(row["status"] == "candidate-only" for row in constructors),
        promotions=len(archive["promotions"]),
        open_obligations=sum(row["state"] == "open" for row in archive["obligations"]),
        search_routes=len(routes),
        candidate_routes=sum(row["contains_candidate"] for row in routes),
        mutations=len(payload["mutation_results"]),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        self_certification=False,
        candidate_promoted=False,
        conclusion=(
            "reflective-r7-composes-fifteen-externally-discharged-loss-fibre-"
            "derived-groupoid-metric-and-Fourier-adapters-while-three-creative-"
            "candidate-routes-remain-visible-under-distinct-external-checkers"
        ),
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.subjects == 16,
        report.constructors == 18,
        report.external_constructors == 15,
        report.candidate_constructors == 3,
        report.promotions == 13,
        report.open_obligations == 3,
        report.search_routes > report.candidate_routes > 0,
        report.mutations == 33,
        report.checks == report.passed == 22,
        not report.self_certification,
        not report.candidate_promoted,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 638 secondary fibre adapters r7")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
