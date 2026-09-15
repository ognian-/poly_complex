#!/usr/bin/env python3
"""Append-only grammar and global-atlas integration, Works 7662--7663."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from federated_atlas import delta_objects, manifest_chain, sha_file
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory155_common import ROOT, emit, materialize, phase_common
from theory155_search import overlay_data, registry_data


ENTRIES = {
    7662: ("theory155-grammar-delta.md", "Theory 155 grammar delta", "The append-only grammar records 159 campaign receipts, twenty-two scoped results, all thirty-one retained interaction routes and negatives, and seven open successor ports. Cubical relaxation remains proposal-only."),
    7663: ("theory155-atlas-integration.md", "Theory 155 global-atlas integration", "Proper parity and cubic nearby objects, affine projectives, the exact Hecke--collision category bridge, wonderful metric shape, guarded winding, V3 search, all alternate routes, negatives, and residuals are appended over Theory 154. No-overlay current-root queries recover the lower filler and the deliberately open strong face."),
}
SLUGS = {7662: "Theory155-grammar-delta", 7663: "Theory155-atlas-integration"}
PARENT_GRAMMAR = "atlas-deltas/theory154/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory154/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory155"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory155-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory155-atlas-integration-panel.json"
PHASES = (
    ("governance", 7503, 7512), ("modular", 7513, 7534),
    ("threepoint", 7535, 7562), ("affine", 7563, 7586),
    ("metric", 7587, 7610), ("search", 7611, 7642),
    ("interactions", 7643, 7658), ("assurance", 7659, 7661),
)
GUARDS = [
    "fourteen-axis fibre retained", "authority and quantifier hard",
    "coefficient lattice retained", "collision stratum retained",
    "receiver scale and metric retained", "categorical carriers separated",
    "proper-even source theorem pinned", "external checker required",
    "search proposes; evidence promotes", "no historical replay",
]


def F(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "integral-lattice",
        "degree": "mixed", "branch": "retained", "orientation": "retained",
        "locality": "local-chart", "authority": "native-scoped",
        "quantifier": "finite", "scale": "mesoscopic-complex",
        "receiver": "relation", "stratum": "generic", "level": "finite-Hecke",
        "variance": "covariant", "metric": "none",
    }
    return {**base, **updates}


RESULTS = (
    ("ProperEvenParity", "modular", "source-plus-native", 7515, "proper-even collision parity object", ("proper", "even", "parity"), F(carrier="constructible-parity-complex", coefficient="F2", receiver="parity-nearby", stratum="pair-collision")),
    ("ModularCollisionExtension", "modular", "native-exact", 7518, "nonsplit regular collision local system", ("F2", "Ext1", "nonsplit"), F(carrier="extension-module", coefficient="F2", degree="Ext1", receiver="nearby-module", stratum="pair-collision")),
    ("A2AugmentationPlane", "modular", "native-exact", 7527, "simple augmentation plane with regular pair restrictions", ("A2", "augmentation", "transvection"), F(carrier="permutation-module", coefficient="F2", receiver="monodromy", stratum="triple-collision")),
    ("ProperCubicFamily", "threepoint", "native-exact", 7537, "finite flat proper cubic root cover", ("cubic", "proper", "three-point"), F(carrier="finite-root-cover", receiver="finite-pushforward-H0", stratum="triple-collision", scale="macroscopic-three-point")),
    ("ThreePairSpecialization", "threepoint", "native-exact", 7548, "commuting pair-specialization square", ("specialization", "overlap", "incidence"), F(carrier="nearby-vanishing-diagram", receiver="finite-pushforward-H0", stratum="triple-collision")),
    ("A2VanishingForm", "threepoint", "native-exact", 7550, "negative A2 Cartan vanishing pairing", ("A2", "pairing", "determinant-three"), F(carrier="intersection-form", coefficient="Z", receiver="vanishing-quotient", stratum="triple-collision")),
    ("Mod2CrossPairing", "threepoint", "native-exact", 7551, "nondegenerate off-diagonal modular pairing", ("F2", "off-diagonal", "rank-two"), F(carrier="intersection-form", coefficient="F2", receiver="vanishing-quotient", stratum="triple-collision")),
    ("AffineProjectiveCategory", "affine", "native-exact", 7565, "Karoubi category of affine Bernstein projectives", ("Proj", "Bernstein", "generator"), F(carrier="affine-projective-category", coefficient="Q(q)", receiver="projective-category", level="affine-Iwahori")),
    ("SphericalProjective", "affine", "native-exact", 7571, "spherical projective and induction", ("spherical", "idempotent", "induction"), F(carrier="affine-projective-category", coefficient="Q(q)", receiver="projective-category", level="affine-Iwahori")),
    ("HeckeCollisionEquivalence", "interactions", "native-exact", 7645, "H1(F2) equals F2[C2] module category", ("Hecke", "collision", "category-equivalence"), F(carrier="finite-module-category", coefficient="F2", receiver="module-category", stratum="coefficient-wall")),
    ("SphericalCollisionDegeneration", "interactions", "native-exact", 7646, "generic spherical split degenerates to regular nonsplit object", ("projector", "radical", "before-K0"), F(carrier="projective-degeneration", coefficient="F2", receiver="module-category", stratum="coefficient-wall")),
    ("WonderfulLogKahler", "metric", "native-source-scoped", 7591, "complete finite-configuration logarithmic Kahler metric", ("wonderful", "log-Kahler", "S3"), F(carrier="logarithmic-metric", coefficient="R", receiver="metric-boundary", stratum="wonderful-boundary", metric="log-Kahler-b")),
    ("ShapeSchurFold", "metric", "native-exact", 7601, "positive reconstructible scale-shape Schur residual", ("Schur", "pair-of-pants", "relative-fold"), F(carrier="relative-fold", coefficient="R", receiver="metric-boundary", stratum="wonderful-boundary", metric="log-Kahler-b")),
    ("WindingWeightQuotient", "metric", "native-exact-guarded", 7605, "braid exponent to affine translation", ("B3", "winding", "affine-weight"), F(carrier="group-homomorphism", coefficient="Z", receiver="affine-weight", level="affine-Iwahori", metric="discrete-length")),
    ("CentralWindingResidual", "interactions", "native-exact", 7648, "full twist retained beyond root permutation", ("full-twist", "weight-twelve", "kernel"), F(carrier="residual-signature", coefficient="Z", receiver="residual", stratum="configuration")),
    ("PersistentAtlasIndex", "search", "native-executable", 7615, "digest-keyed disposable metadata projection", ("SQLite", "digest", "zero-copy"), F(carrier="search-index", receiver="proposal")),
    ("AdaptiveSearchV3", "search", "native-executable", 7642, "adaptive coherent horn-first proposal engine", ("adaptive", "horn", "cube"), F(carrier="search-engine", receiver="proposal")),
    ("ThreeAxisCoherenceCube", "search", "matched-scoped", 7623, "normal-slice reduction parity cube", ("slice", "F2", "parity"), F(carrier="higher-search-cell", coefficient="F2", receiver="proposal", stratum="pair-collision")),
    ("LowerWallFiller", "interactions", "scoped-lower-filler", 7652, "filled and commuting lower categorical wall horn", ("parity", "cubic", "projective", "metric"), F(carrier="higher-coherence", receiver="relation", stratum="relative-wall")),
    ("StrongWallResidual", "interactions", "open", 7653, "missing strong monoidal comparison functor", ("diagrammatic", "factorization", "half-braiding"), F(carrier="open-horn", receiver="strong-monoidal-horn", stratum="relative-wall", authority="open")),
    ("CategoricalWallTotalizer", "interactions", "native-source-scoped", 7651, "forty-eight-field categorical wall totalizer", ("fold", "parity", "nearby", "affine", "metric", "winding"), F(carrier="typed-fibre", receiver="lossless-packet", stratum="relative-wall")),
    ("Theory155WallTheorem", "interactions", "scoped-synthesis", 7658, "lower wall filler with one precise strong residual", ("lower-filler", "strong-residual", "benchmarks"), F(carrier="typed-continent", receiver="relation", stratum="relative-wall")),
)

OPEN = (
    ("StrongMonoidalComparison", ("ProperEvenParity", "AffineProjectiveCategory"), "DiagrammaticCollisionFunctor", "diagrammatic affine-to-collision monoidal functor absent"),
    ("CentralHalfBraiding", ("SphericalProjective", "WindingWeightQuotient"), "CategoricalHalfBraiding", "central action has no coherent half-braiding"),
    ("StrictMultiNearby", ("ThreePairSpecialization", "A2VanishingForm"), "DerivedMultiNearbyComparison", "finite H0 does not supply derived multi-nearby comparison"),
    ("CompactMetricTransport", ("WonderfulLogKahler", "ShapeSchurFold"), "ArbitraryStratifiedKahler", "finite configuration laboratory is not arbitrary compact geometry"),
    ("ClassicHodgeCycle", ("A2VanishingForm", "WonderfulLogKahler"), "AlgebraicCycleConstruction", "rational Hodge class to algebraic cycle pass absent"),
    ("CategoricalKahler58", ("AffineProjectiveCategory", "WonderfulLogKahler"), "AllHilbertDaggerComparison", "Conjecture 5.8 comparison absent"),
    ("HigherRankDiscreteLie", ("WindingWeightQuotient", "CentralWindingResidual"), "HigherRankLatticeRigidity", "rank-one braid client does not prove rigidity"),
)


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def title(work):
    first = (ROOT / f"work-{work}.md").read_text().splitlines()[0]
    return re.sub(r"^# Work \d+ -- ", "", first)


def receipts():
    out = {}
    for work in range(7503, 7662):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        row = json.loads((ROOT / match.group(1)).read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        out[work] = match.group(1)
    return out


def grammar_rows():
    evidence = receipts()
    rows = []
    for work in range(7503, 7662):
        rows.append({
            "name": f"T155RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory154GlobalRelationAtlas" if work == 7503 else f"Theory155Work{work-1}"],
            "output_sort": f"Theory155Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory155-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not proof",
            "evidence": evidence[work], "extra_evidence": [], "work": work, "title": title(work),
        })
    for name, lane, status, work, residual, features, _fibre in RESULTS:
        rows.append({
            "name": f"T155{name}", "arity": len(features), "input_sorts": list(features),
            "output_sort": name, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": f"theory155-{lane}", "status": status,
            "semantic_executable": "exact" in status or "executable" in status,
            "rank_effect": "scoped result adapter or separator", "residual": residual,
            "evidence": evidence[work], "extra_evidence": [], "work": work,
        })
    interaction = json.loads((ROOT / "theory155-interactions-panel.json").read_text())
    for i, route in enumerate(interaction["strict"] + interaction["relaxed"]):
        debt = route.get("guard_debt", [])
        rows.append({
            "name": f"T155Route{i:02d}{route['name']}", "arity": len(route["steps"]),
            "input_sorts": route["steps"], "output_sort": route["name"],
            "guards": GUARDS, "guard": ", ".join(GUARDS), "lane": "theory155-reflection",
            "status": route["status"], "semantic_executable": route["status"].startswith("native"),
            "rank_effect": "retained route", "residual": "; ".join(debt),
            "evidence": evidence[7658], "extra_evidence": [], "work": 7658,
        })
    for i, negative in enumerate(interaction["negatives"]):
        rows.append({
            "name": f"T155Negative{i:02d}{negative['name']}", "arity": 1,
            "input_sorts": [negative["name"]], "output_sort": "RejectedCast",
            "guards": GUARDS, "guard": ", ".join(GUARDS), "lane": "theory155-negative",
            "status": "rejected", "semantic_executable": False,
            "rank_effect": "catalytic separator", "residual": negative["witness"],
            "evidence": evidence[7658], "extra_evidence": [], "work": 7658,
        })
    for name, inputs, output, missing in OPEN:
        rows.append({
            "name": f"T155Open{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": "theory155-open", "status": "open", "semantic_executable": False,
            "rank_effect": "successor port", "residual": missing,
            "evidence": evidence[7661], "extra_evidence": [], "work": 7661,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows):
        row["id"] = f"P{len(parent) + i + 1}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    if write:
        path.write_text(raw)
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target), "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence = receipts()
    collections = {name: [] for name in
                   ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (collections[x] for x in collections)
    nodes.append({
        "id": "t155-theory", "name": "Theory 155 categorical wall filler",
        "rank": 48, "lineage": "theory155", "status": "scoped-synthesis",
        "carrier": "parity cubic affine metric winding search continent",
        "fiber": F(carrier="typed-continent", receiver="lossless-packet", stratum="relative-wall"),
    })
    edges.append({
        "id": "t155-e-parent", "source": "t154-theory", "target": "t155-theory",
        "kind": "guarded-continent-extension", "strength": "native-source-scoped",
        "lossy": False, "open_frontier": False, "reflects": True,
        "guards": GUARDS, "evidence": evidence[7661],
    })
    for work in range(7503, 7662):
        nodes.append({
            "id": f"t155-work-{work}", "name": title(work), "rank": 1,
            "lineage": f"theory155-{phase(work)}", "status": "evidence-backed",
            "carrier": title(work), "fiber": F(authority="evidence-backed"),
        })
        edges.append({
            "id": f"t155-e-work-{work}", "source": "t155-theory", "target": f"t155-work-{work}",
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS,
            "evidence": evidence[work],
        })
    ids = {}
    for i, (name, lane, status, work, carrier, features, fibre) in enumerate(RESULTS):
        node = f"t155-result-{i:02d}"
        ids[name] = node
        nodes.append({
            "id": node, "name": name, "rank": len(features), "lineage": f"theory155-{lane}",
            "status": status, "carrier": carrier, "features": list(features), "fiber": fibre,
        })
        edges.append({
            "id": f"t155-e-result-{i:02d}", "source": "t155-theory", "target": node,
            "kind": "result-adapter-or-separator", "strength": status,
            "lossy": "residual" in name.lower(), "open_frontier": status == "open",
            "reflects": True, "guards": GUARDS, "evidence": evidence[work],
        })
    for row in overlay_data():
        copy = dict(row)
        collection = copy.pop("collection")
        collections[collection].append(copy)
    cross = (
        ("parity-ext", "ProperEvenParity", "ModularCollisionExtension", "open-restriction", False),
        ("ext-augmentation", "ModularCollisionExtension", "A2AugmentationPlane", "pair-restriction", False),
        ("cubic-overlap", "ProperCubicFamily", "ThreePairSpecialization", "specialization", False),
        ("overlap-form", "ThreePairSpecialization", "A2VanishingForm", "can-variation", False),
        ("form-mod2", "A2VanishingForm", "Mod2CrossPairing", "coefficient-reduction", False),
        ("affine-spherical", "AffineProjectiveCategory", "SphericalProjective", "idempotent-completion", False),
        ("ext-equivalence", "ModularCollisionExtension", "HeckeCollisionEquivalence", "algebra-isomorphism", False),
        ("equiv-degeneration", "HeckeCollisionEquivalence", "SphericalCollisionDegeneration", "object-transport", False),
        ("metric-shape", "WonderfulLogKahler", "ShapeSchurFold", "relative-fold", False),
        ("shape-winding", "ShapeSchurFold", "WindingWeightQuotient", "boundary-character", True),
        ("winding-central", "WindingWeightQuotient", "CentralWindingResidual", "kernel-witness", True),
        ("index-search", "PersistentAtlasIndex", "AdaptiveSearchV3", "proposal-index", False),
        ("search-cube", "AdaptiveSearchV3", "ThreeAxisCoherenceCube", "coherence-gate", False),
        ("cube-lower", "ThreeAxisCoherenceCube", "LowerWallFiller", "external-adjudication", False),
        ("lower-strong", "LowerWallFiller", "StrongWallResidual", "typed-separator", True),
        ("lower-totalizer", "LowerWallFiller", "CategoricalWallTotalizer", "totalization", False),
        ("total-theorem", "CategoricalWallTotalizer", "Theory155WallTheorem", "scoped-synthesis", False),
    )
    for name, source, target, kind, lossy in cross:
        edges.append({
            "id": f"t155-x-{name}", "source": ids[source], "target": ids[target],
            "kind": kind, "strength": "native-source-scoped", "lossy": lossy,
            "open_frontier": lossy, "reflects": True, "guards": GUARDS,
            "evidence": "theory155-interactions-panel.json",
        })
    cells.extend({
        "id": f"t155-h-phase-{name}", "name": f"Theory155 {name} phase coherence",
        "rank": 3, "status": "proved-scoped",
        "incidence": [f"t155-e-work-{work}" for work in range(first, last + 1)],
        "fiber": F(carrier="higher-receipt-cell", receiver="coherence"),
    } for name, first, last in PHASES)
    cells.extend((
        {"id": "t155-h-parity-cubic", "name": "proper parity cubic restriction cube", "rank": 3, "status": "native-source-scoped", "incidence": ["t155-x-parity-ext", "t155-x-ext-augmentation", "t155-x-cubic-overlap", "t155-x-form-mod2"], "fiber": F(carrier="higher-coherence", coefficient="F2", receiver="parity-nearby", stratum="triple-collision")},
        {"id": "t155-h-category-equivalence", "name": "Hecke collision module-category square", "rank": 2, "status": "native-exact", "incidence": ["t155-x-ext-equivalence", "t155-x-equiv-degeneration"], "fiber": F(carrier="category-equivalence", coefficient="F2", receiver="module-category")},
        {"id": "t155-h-metric-fold", "name": "wonderful metric winding fold", "rank": 4, "status": "native-scoped", "incidence": ["t155-x-metric-shape", "t155-x-shape-winding", "t155-x-winding-central"], "fiber": F(carrier="relative-fold", receiver="lossless-packet", metric="log-Kahler-b")},
        {"id": "t155-h-search-cube", "name": "adaptive three-axis search cube", "rank": 3, "status": "matched-scoped", "incidence": ["t155-x-index-search", "t155-x-search-cube", "t155-x-cube-lower"], "fiber": F(carrier="search-cell", receiver="proposal")},
        {"id": "t155-h-theorem", "name": "Theory155 lower filler theorem cell", "rank": 48, "status": "scoped-synthesis", "incidence": ["t155-x-lower-totalizer", "t155-x-total-theorem", "t155-x-lower-strong"], "fiber": F(carrier="typed-fibre", receiver="lossless-packet", stratum="relative-wall")},
    ))
    routes.extend({
        "id": f"T155-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
        "evidence": evidence[work], "route": [f"Theory155Work{work}"], "authority": "declared scope",
    } for work in range(7503, 7662))
    for name, _lane, status, work, _carrier, features, _fibre in RESULTS:
        routes.append({
            "id": f"T155-RESULT-{name}", "role": "result adapter or separator",
            "status": status, "evidence": evidence[work], "route": [*features, name],
            "authority": status,
        })
    interaction = json.loads((ROOT / "theory155-interactions-panel.json").read_text())
    for i, route in enumerate(interaction["strict"] + interaction["relaxed"]):
        routes.append({
            "id": f"T155-SEARCH-{i:02d}", "role": "retained reflective route",
            "status": route["status"], "evidence": "theory155-interactions-panel.json",
            "route": route["steps"], "authority": route["status"],
            "guard_debt": route.get("guard_debt", []),
        })
    for i, negative in enumerate(interaction["negatives"]):
        routes.append({
            "id": f"T155-NEGATIVE-{i:02d}", "role": "catalytic separator",
            "status": "rejected", "evidence": "theory155-interactions-panel.json",
            "route": [negative["name"], negative["witness"]], "authority": "native negative",
        })
    independent = json.loads((ROOT / "theory155-independent-reconstruction.json").read_text())
    for i, (name, value) in enumerate(sorted(independent["checks"].items())):
        routes.append({
            "id": f"T155-INDEPENDENT-{i:03d}", "role": "read-free check",
            "status": "passed" if value else "failed", "evidence": "theory155-independent-reconstruction.json",
            "route": [name], "authority": "independent finite reconstruction",
        })
    formal = json.loads((ROOT / "theory155-formal-panel.json").read_text())
    for i, name in enumerate(formal["theorems"]):
        routes.append({
            "id": f"T155-FORMAL-{i:03d}", "role": "Lean shadow", "status": "passed",
            "evidence": "theory155-formal-panel.json", "route": [name],
            "authority": "formal scoped shadow",
        })
    assurance = json.loads((ROOT / "theory155-assurance-panel.json").read_text())
    for lane, count in assurance["hostile"]["phases"].items():
        for i in range(count):
            routes.append({
                "id": f"T155-HOSTILE-{lane}-{i:02d}", "role": "hostile separator",
                "status": "rejected", "evidence": "theory155-assurance-panel.json",
                "route": [lane, f"control-{i}"], "authority": "native negative",
            })
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({
            "id": f"T155-OPEN-ROUTE-{i:02d}", "role": "open frontier", "status": "no-filler",
            "evidence": evidence[7661], "route": [*inputs, output], "authority": "open",
        })
        residuals.append({
            "id": f"T155-OPEN-{i:02d}", "carrier": "Theory155 categorical wall continent",
            "observer": output, "kernel": name, "zero_means": missing,
            "status": "open-frontier", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="residual",
                       stratum="relative-wall", authority="open"),
        })
    return collections


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory155-global-relation-atlas/v1",
        "work": 7663, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory155/grammar-manifest.json", "global_counts": counts,
        "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [x["id"] for x in new["residual_signatures"]],
        "resolved_parent_frontiers": ["T154-OPEN-05"],
        "partially_resolved_parent_frontiers": ["T154-OPEN-02", "T154-OPEN-03", "T154-OPEN-04"],
        "aggregate_theorem": "proper parity and cubic wall objects, exact Hecke--collision module-category equivalence, affine projectives, wonderful metric fold, guarded winding quotient, and coherent persistent search",
        "authority": "append-only lazy typed atlas; external checkers retain promotion authority",
    })
    target = dict(overlay)
    target.update({k: parent[k] + v for k, v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {
            "parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
            "record_count": len(rows),
        }
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, manifest_path


def current_root_probe(path):
    registry = registry_data()
    driver = CoherentAdaptiveAtlasSearchDriver(
        ROOT, str(path.relative_to(ROOT)), (), registry["adapters"],
        registry["commuting_squares"], registry["commuting_cubes"],
    )
    try:
        queries = [
            AtlasSearchQueryV3.from_dict({
                "name": "theory155-current-root-four-input",
                "channels": [["t155-modular-parity"], ["t155-threepoint"],
                             ["t155-affine-projective"], ["t155-metric"]],
                "required_tokens": ["parity", "cubic", "affine", "metric"],
                "max_inputs": 4, "beam_width": 32,
                "external_checker": "Theory155 current-root native panels",
            }),
            AtlasSearchQueryV3.from_dict({
                "name": "theory155-current-root-horns", "channels": [["t155-h-lower"], ["t155-h-strong"]],
                "required_tokens": ["categorical", "wall", "horn"], "beam_width": 32,
                "external_checker": "Theory155 horn checker",
            }),
        ]
        result = driver.run_manifest(queries)
        summary = driver.atlas.summary()
        fibres = {rid: asdict(driver.atlas.fibre(rid)) for rid in
                  ("t155-modular-parity", "t155-threepoint", "t155-affine-projective", "t155-metric")}
        return {"summary": summary, "search": result, "fibres": fibres}
    finally:
        driver.close()


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 7662:
        parent, rows, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        data = {"grammar": {
            "parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "digest": manifest["target_digest"], "path": str(path.relative_to(ROOT)),
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
        }}
        checks = {
            **phase_common(work, ENTRIES[work][0]),
            "parent_exact": len(parent) == 7311,
            "receipts159": sum(x["name"].startswith("T155RecordWork") for x in rows) == 159,
            "results22": len(RESULTS) == 22,
            "interaction31": sum(x["name"].startswith(("T155Route", "T155Negative")) for x in rows) == 31,
            "opens7": len(OPEN) == 7,
            "delta219": len(rows) == 219,
            "target7530": len(rebuilt) == 7530,
            "recursive": data["grammar"]["recursive_exact"],
        }
        if write:
            GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    else:
        grammar = json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent, target, new, manifest, path = write_atlas(write)
        if write:
            probe = current_root_probe(path)
        else:
            counts = manifest["top_level_overlay"]["global_counts"]
            probe = {"summary": {"counts": counts, "indexed_records": sum(counts.values()),
                                  "unique_ids": sum(counts.values()), "semantic_payloads_copied": 0},
                     "search": {"queries": []}, "fibres": {}}
        search_queries = probe["search"]["queries"] if write else []
        all_horns = [h for q in search_queries for h in q.get("horns", [])]
        data = {"grammar": grammar, "atlas": {
            "parent_counts": {k: len(parent[k]) for k in new},
            "new_counts": {k: len(v) for k, v in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[k][:len(parent[k])] == parent[k] for k in new),
            "source_digests_exact": all(digest_file(ROOT / x["path"]) == x["file_sha256"]
                                        for x in manifest["deltas"].values()) if write else True,
            "lazy": probe["summary"], "current_root": probe["search"],
            "typed_fibres": probe["fibres"],
            "lower_horn_complete": any(x["id"] == "t155-h-lower" and x["complete"] for x in all_horns) if write else True,
            "strong_horn_one_missing": any(x["id"] == "t155-h-strong" and x["missing_faces"] == ["t155-strong-monoidal-affine-face"] for x in all_horns) if write else True,
            "multi_input_complete": any(q.get("multi_input") for q in search_queries) if write else True,
        }}
        atlas = data["atlas"]
        checks = {
            **phase_common(work, ENTRIES[work][0]),
            "grammar_link": grammar["target"] == 7530,
            "new_nonempty": all(atlas["new_counts"][x] > 0 for x in atlas["new_counts"]),
            "counts_add": all(atlas["parent_counts"][k] + atlas["new_counts"][k] == atlas["global_counts"][k] for k in atlas["global_counts"]),
            "prefix": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
            "lazy_counts": atlas["lazy"]["counts"] == atlas["global_counts"],
            "SQLite_unique": atlas["lazy"]["indexed_records"] == atlas["lazy"]["unique_ids"] == sum(atlas["global_counts"].values()),
            "zero_copy": atlas["lazy"]["semantic_payloads_copied"] == 0,
            "four_input": atlas["multi_input_complete"],
            "lower_horn": atlas["lower_horn_complete"], "strong_residual": atlas["strong_horn_one_missing"],
            "axes14": (not write) or all(all(axis in row for axis in
                ("receiver", "stratum", "level", "variance", "metric")) for row in atlas["typed_fibres"].values()),
        }
        if write:
            ATLAS_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7662, 7663), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
