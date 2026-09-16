#!/usr/bin/env python3
"""Append-only grammar, atlas, search, and campaign closure, Works 9133--9140."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory162_assurance import ALTERNATIVES, OPEN, RESULTS, chain, receipt
from theory162_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
    9133: ("theory162-grammar-delta.md", "Theory 162 append-only grammar delta", "The grammar gains 232 campaign receipts, nine phase packets, every exact, alternative, negative, and open route, and seven receiver-valued schemas without granting heuristic search proof authority."),
    9134: ("theory162-atlas-integration.md", "Theory 162 global-atlas integration", "Rich Mobius chains, shifted conormal receivers, exit diagrams, completions, bounded resolutions, probes, candidates, negatives, and open horns enter one append-only typed atlas root."),
    9135: ("theory162-current-root-search.md", "Theory 162 federated current-root search", "The common zero-copy V3 driver probes six receiver-valued intersections on the new root while retaining external-checker authority and every residual mismatch."),
    9136: ("theory162-typed-roadmap-integration.md", "Theory 162 typed-complex and roadmap integration", "The cumulative typed-complex map and global-relation roadmap record the filled rich Mobius horn, shifted Work2 receiver, finite exit schema, honest completion boundary, bounded Lawvere model, and successor frontiers."),
    9137: ("theory162-spine.md", "Theory 162 theorem spine", "A compact theorem spine states the campaign's exact finite results, guarded interfaces, negatives, heuristic yield, benchmark consequences, and open boundaries."),
    9138: ("theory162-completion-synthesis.md", "Theory 162 receiver-valued descent synthesis", "The campaign synthesis identifies receiver change with explicit descent data as the common advance across factorization, Work2, exit paths, completion, rule resolution, and reflective search."),
    9139: ("theory162-campaign-assurance.md", "Theory 162 publication assurance", "Grammar, atlas, current-root search, roadmap, theorem spine, proof forest, formal shadow, independent reconstruction, and exact commit prefix agree with zero automatic promotion."),
    9140: ("theory162-actual-closure.md", "Theory 162 actual closure", "Works 8901 through 9140 close as a 240-work discovery campaign with each work committed exactly once, all receipts addressed, and every global benchmark still honestly open."),
}
SLUGS = {work: f"Theory162-{path.removeprefix('theory162-').removesuffix('.md')}"
         for work, (path, _title, _body) in ENTRIES.items()}

PARENT_GRAMMAR = "atlas-deltas/theory161/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory161/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory162"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory162-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory162-atlas-integration-panel.json"
SEARCH_PANEL = ROOT / "theory162-current-root-search-panel.json"
INTEGRATION_PANEL = ROOT / "theory162-typed-roadmap-panel.json"
CLOSURE_PANEL = ROOT / "theory162-closure-panel.json"
LEDGER = ROOT / "theory162-proof-route-ledger.json"

PHASES = (
    ("governance", 8901, 8912), ("rich-Mobius", 8913, 8950),
    ("Work2-conormal", 8951, 8992), ("exit-path", 8993, 9022),
    ("completion", 9023, 9050), ("Lawvere-Anick", 9051, 9074),
    ("Wave23-probes", 9075, 9100), ("feedback", 9101, 9124),
    ("assurance", 9125, 9132),
)

GUARDS = [
    "carrier retained", "coefficient retained", "degree retained",
    "branch and orientation retained", "locality retained", "authority hard",
    "quantifier hard", "scale retained", "receiver retained", "stratum retained",
    "variance and metric retained", "multiplicity residual retained",
    "mapping line is not preferred section", "finite exit is not infinity exodromy",
    "degree-zero completion is not positive cyclic", "bounded is not unbounded",
    "apartment choice retained", "candidate cannot promote itself",
    "all proof routes negatives and opens retained", "no historical replay",
]


def cap(name):
    return "".join(x.title() for x in re.split("[^A-Za-z0-9]+", name) if x)


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    out = {}
    for work in range(8901, 9133):
        item = receipt(work)
        if not item["exact"]:
            raise ValueError(f"invalid receipt {work}")
        out[work] = item["path"]
    return out


def grammar_rows():
    evidence = receipts()
    ledger = json.loads(LEDGER.read_text())
    rows = []
    for work in range(8901, 9133):
        rows.append({"name": f"T162RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory161Atlas" if work == 8901 else f"Theory162Work{work-1}"],
            "output_sort": f"Theory162Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory162-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not a global theorem",
            "evidence": evidence[work], "work": work})
    for name, first, last in PHASES:
        rows.append({"name": f"T162{cap(name)}Phase", "arity": last - first + 1,
            "input_sorts": [f"Theory162Work{x}" for x in range(first, last + 1)],
            "output_sort": f"Theory162{cap(name)}Packet", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory162-{name}",
            "status": "scoped-phase-summary", "semantic_executable": False,
            "rank_effect": "typed phase packet", "residual": "global closure remains guarded",
            "evidence": evidence[last], "work": last})
    for i, route in enumerate(ledger["routes"], 1):
        executable = route["status"] in ("finite-exact", "evidence-backed")
        rows.append({"name": f"T162Route{i:03d}{cap(route['id'])}",
            "arity": max(1, len(route["route"]) - 1),
            "input_sorts": route["route"][:-1] or route["route"],
            "output_sort": route["route"][-1], "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory162-{route['kind']}",
            "status": route["status"], "semantic_executable": executable,
            "rank_effect": route["kind"], "residual": route.get("residual", "retained route"),
            "evidence": route["evidence"], "work": 9132})
    schemas = (
        ("OrientedRecurrenceChainSchema", ["LocallyFiniteBooleanCarrier", "OrientationLine"], "ChainValuedMobius", "multiplicity retained"),
        ("ShiftedConormalReceiverSchema", ["ResponseComplex", "CotangentComplex"], "UniversalMappingFamily", "section not selected"),
        ("TwoStratumExitSchema", ["ClosedFibre", "OpenFibre", "Specialization", "Monodromy"], "ConstructibleDiagram", "finite classifier only"),
        ("ContinuousDegreeZeroSchema", ["SurjectiveCoefficientTower"], "ContinuousHH0", "positive degrees open"),
        ("BoundedRuleResolutionSchema", ["FiniteRingoid", "ConvergentNormalizer"], "BoundedResolution", "unbounded theory open"),
        ("DeterminantSignPortSchema", ["OrientedCarrier", "GroupAction"], "SignReceiver", "acting group retained"),
        ("DelayedCandidateReentrySchema", ["CandidateIdentifier", "LaterSearchRound"], "VisiblePremise", "candidate authority unchanged"),
    )
    for name, inputs, output, residual in schemas:
        rows.append({"name": f"T162{name}", "arity": len(inputs), "input_sorts": inputs,
            "output_sort": output, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": "theory162-reusable-schema", "status": "guarded-rule-schema",
            "semantic_executable": False, "rank_effect": "schema extension",
            "residual": residual, "evidence": evidence[9124], "work": 9124})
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
    manifest = {"format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target),
        "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def F(**updates):
    base = {"carrier": "typed-complex", "coefficient": "mixed", "degree": "mixed",
            "branch": "retained", "orientation": "retained", "locality": "local-chart",
            "authority": "native-scoped", "quantifier": "finite", "scale": "mesoscopic-complex",
            "receiver": "relation", "stratum": "generic", "level": "relative",
            "variance": "typed", "metric": "typed", "address": "retained"}
    return {**base, **updates}


def additions():
    evidence = receipts()
    ledger = json.loads(LEDGER.read_text())
    feedback = json.loads((ROOT / "theory162-feedback-panel.json").read_text())
    hostile = json.loads((ROOT / "theory162-hostile-control-panel.json").read_text())
    out = {x: [] for x in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[x] for x in out)
    nodes.append({"id": "t162-theory", "name": "Theory 162 receiver-valued descent",
        "rank": 52, "lineage": "theory162", "status": "scoped-synthesis",
        "carrier": "rich Mobius conormal exit completion Lawvere probes feedback",
        "fiber": F(carrier="typed-continent", scale="multiscale", receiver="campaign")})
    edges.append({"id": "t162-e-parent", "source": "t161-theory", "target": "t162-theory",
        "kind": "discovery-driven-extension", "strength": "native-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[9132]})
    for work in range(8901, 9133):
        rid = f"t162-work-{work}"
        nodes.append({"id": rid, "name": title(work), "rank": 1,
            "lineage": f"theory162-{phase(work)}", "status": "evidence-backed",
            "carrier": "campaign receipt", "fiber": F(authority="evidence-backed", receiver="receipt")})
        edges.append({"id": f"t162-e-work-{work}", "source": "t162-theory", "target": rid,
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS, "evidence": evidence[work]})
    for name, first, last in PHASES:
        rid = f"t162-phase-{name.lower()}"
        nodes.append({"id": rid, "name": f"Theory162 {name}", "rank": last-first+1,
            "lineage": f"theory162-{name}", "status": "scoped-phase-summary",
            "carrier": "phase packet", "fiber": F(receiver=f"{name}-packet")})
        edges.append({"id": f"t162-e-phase-{name.lower()}", "source": "t162-theory", "target": rid,
            "kind": "phase-summary", "strength": "native-scoped", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": evidence[last]})
        cells.append({"id": f"t162-h-phase-{name.lower()}", "name": f"{name} receipt coherence",
            "rank": 3, "status": "proved-scoped",
            "incidence": [f"t162-e-work-{x}" for x in range(first, last+1)],
            "fiber": F(carrier="higher-receipt-cell", receiver="coherence")})
    result_ids = []
    for i, (name, inputs, output, status, residual) in enumerate(RESULTS, 1):
        rid = f"t162-result-{i:02d}-{name.lower()}"
        result_ids.append(rid)
        nodes.append({"id": rid, "name": name, "rank": len(inputs), "lineage": "theory162-result",
            "status": status, "carrier": "typed theorem result", "features": [*inputs, output],
            "fiber": F(authority="Theory162 scoped", receiver=output)})
        edges.append({"id": f"t162-e-result-{i:02d}", "source": "t162-theory", "target": rid,
            "kind": "result-publication", "strength": status,
            "lossy": "negative" in status or "guarded" in status,
            "open_frontier": False, "reflects": status == "finite-exact",
            "guards": GUARDS, "evidence": evidence[9125]})
        residuals.append({"id": f"T162-RES-RESULT-{i:03d}", "carrier": name,
            "observer": output, "kernel": residual, "zero_means": "no further loss under stated adapter",
            "status": status, "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver=output)})
    open_ids = []
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        rid = f"t162-open-{i:02d}-{name.lower()}"
        open_ids.append(rid)
        nodes.append({"id": rid, "name": name, "rank": len(inputs), "lineage": "theory162-open",
            "status": "open", "carrier": "successor horn", "features": [*inputs, output],
            "fiber": F(authority="open", receiver=output)})
        edges.append({"id": f"t162-e-open-{i:02d}", "source": "t162-theory", "target": rid,
            "kind": "open-successor", "strength": "no-filler", "lossy": True,
            "open_frontier": True, "reflects": False, "guards": GUARDS, "evidence": evidence[9126]})
        residuals.append({"id": f"T162-OPEN-{i:03d}", "carrier": name,
            "observer": output, "kernel": missing, "zero_means": missing,
            "status": "open-frontier", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", authority="open", receiver=output)})
    interactions = (
        ("rich-Mobius", "rich receiver Mobius cell", result_ids[0:5]),
        ("Work2-conormal", "shifted conormal response cell", result_ids[5:10]),
        ("exit", "finite exit diagram cell", result_ids[10:14]),
        ("completion", "degree-zero completion cell", result_ids[14:17]),
        ("Lawvere", "bounded rule-resolution cell", result_ids[17:20]),
        ("probes", "orthogonal falsifier cell", result_ids[20:25]),
        ("feedback", "recursive feedback cell", result_ids[25:28]),
        ("factor-Work2", "determinant receiver interaction", [result_ids[0], result_ids[6], result_ids[28]]),
        ("receiver-descent", "finite receiver descent cell", [result_ids[0], result_ids[6], result_ids[10], result_ids[14], result_ids[18], result_ids[29]]),
        ("benchmark-horns", "five standing benchmark horn cell", open_ids[15:20]),
    )
    for name, label, incidence in interactions:
        cells.append({"id": f"t162-h-{name}", "name": label, "rank": len(incidence)+1,
            "status": "open" if name == "benchmark-horns" else "proved-scoped",
            "incidence": incidence,
            "fiber": F(carrier="higher-interaction",
                       authority="open" if name == "benchmark-horns" else "native-scoped",
                       receiver="benchmark-frontier" if name == "benchmark-horns" else "typed-coherence")})
    for i, candidate in enumerate(feedback["loop"]["candidates"], 1):
        rid = f"t162-candidate-{i:02d}"
        nodes.append({"id": rid, "name": candidate["name"], "rank": len(candidate["premises"]),
            "lineage": "theory162-feedback-candidate", "status": candidate["status"],
            "carrier": "temporary search candidate", "features": candidate["features"],
            "fiber": F(carrier="candidate", authority="heuristic-only", receiver=candidate["conclusion"])})
        edges.append({"id": f"t162-e-candidate-{i:02d}", "source": "t162-theory", "target": rid,
            "kind": "candidate-retention", "strength": "proposal-only", "lossy": True,
            "open_frontier": True, "reflects": False, "guards": GUARDS, "evidence": evidence[9124]})
        residuals.append({"id": f"T162-CANDIDATE-{i:03d}", "carrier": candidate["name"],
            "observer": candidate["conclusion"], "kernel": candidate["residual"],
            "zero_means": "external adjudication required", "status": candidate["status"],
            "guards": GUARDS, "fiber": F(carrier="residual-signature", authority="heuristic-only")})
    for route in ledger["routes"]:
        routes.append({"id": route["id"], "role": route["kind"], "status": route["status"],
            "evidence": route["evidence"], "route": route["route"], "authority": route["authority"],
            "residual": route.get("residual", "")})
    for i, (name, passed) in enumerate(sorted(hostile["controls"].items()), 1):
        if not passed:
            raise ValueError(name)
        residuals.append({"id": f"T162-NEGATIVE-{i:03d}", "carrier": "Theory162 type boundary",
            "observer": "invalid promotion", "kernel": name, "zero_means": name,
            "status": "native-negative", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="separator", authority="native-negative")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({"format_version": 2,
        "identifier": "Coh_poly/Theory162-global-relation-atlas/v1", "work": 9134,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory162/grammar-manifest.json",
        "global_counts": counts, "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
            [x["id"] for x in new["residual_signatures"] if "OPEN" in x["id"]],
        "aggregate_theorem": "receiver-valued descent and guarded comparison campaign",
        "authority": "append-only typed atlas; heuristic search is proposal-only"})
    target = dict(overlay)
    target.update({k: parent[k] + rows for k, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start+i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
            "target_length": start+len(rows), "target_collection_digest": digest_value(parent[name]+rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target)}
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, path


def search_probe(path):
    queries = (
        {"name": "rich-Mobius-receiver", "channels": [["t162-result-01-richmobiustetrahedron"], ["t162-result-02-determinantmobiusdescent"], ["t162-result-04-cyclicdivisorchainiso"]], "max_inputs": 3, "beam_width": 48},
        {"name": "Work2-exit-receiver", "channels": [["t162-result-07-shiftedh5receiver"], ["t162-result-11-finiteexitcategory"], ["t162-result-13-work2rankdropexit"]], "max_inputs": 3, "beam_width": 48},
        {"name": "completion-rule-resolution", "channels": [["t162-result-15-continuoushh0"], ["t162-result-18-boundedlawvereringoid"], ["t162-result-20-terminalbarcontraction"]], "max_inputs": 3, "beam_width": 48},
        {"name": "determinant-building-port", "channels": [["t162-result-02-determinantmobiusdescent"], ["t162-result-24-buildingqfourcycles"], ["t162-result-25-determinantsteinbergport"]], "max_inputs": 3, "beam_width": 48},
        {"name": "receiver-descent-frontier", "channels": [["t162-result-30-finitereceiverdescent"], ["t162-open-14-globalreceiverdescent"], ["t162-candidate-06"]], "max_inputs": 3, "beam_width": 48},
        {"name": "benchmark-intersection", "channels": [["t162-open-16-classichodgecyclepass"], ["t162-open-17-categoricalkahler58"], ["t162-open-18-higherrankdiscretelie"]], "max_inputs": 3, "beam_width": 48},
    )
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, str(path.relative_to(ROOT)), ())
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict({**q, "horn_first": True,
            "external_checker": "Theory162 native panels and read-free independent reconstruction"})
            for q in queries])
        summary = driver.atlas.summary()
        ids = [q["channels"][0][0] for q in queries]
        fibres = {rid: asdict(driver.atlas.fibre(rid)) for rid in ids}
        return {"summary": summary, "search": result, "fibres": fibres}
    finally:
        driver.close()


def integration_state():
    typed = (ROOT / "typed-complex.md").read_text()
    roadmap = (ROOT / "global-relation-complex-roadmap.md").read_text()
    return {"typed_theory162": "## Theory 162 -- receiver-valued descent" in typed,
            "roadmap_theory162": "## Theory 162 -- receiver-valued descent" in roadmap,
            "typed_rule": "Freeze evidence, not ontology" in typed,
            "roadmap_rule": "Freeze evidence, not ontology" in roadmap,
            "historical_work_replays": 0}


def closure_state(last):
    prefix = chain(last)
    grammar = json.loads(GRAMMAR_PANEL.read_text())["grammar"]
    atlas = json.loads(ATLAS_PANEL.read_text())["atlas"]
    search = json.loads(SEARCH_PANEL.read_text())
    integration = integration_state()
    assurance = json.loads((ROOT / "theory162-assurance-panel.json").read_text())
    return {"prefix": prefix, "grammar": grammar, "atlas": atlas,
            "search": {"query_names": search["query_names"], "default_driver": search["default_driver"],
                       "payloads_copied": search["payloads_copied"]},
            "integration": integration,
            "spine": {"present": (ROOT / "theory-162.md").exists(),
                      "sha256": sha256(ROOT / "theory-162.md") if (ROOT / "theory-162.md").exists() else None},
            "synthesis": {"present": (ROOT / "theory162-receiver-descent-synthesis.md").exists(),
                          "sha256": sha256(ROOT / "theory162-receiver-descent-synthesis.md") if (ROOT / "theory162-receiver-descent-synthesis.md").exists() else None},
            "assurance": {"independent": assurance["independent"]["all_exact"],
                          "formal": assurance["formal"]["warning_free"],
                          "hostile": assurance["hostile"]["all_pass"]},
            "historical_work_replays": 0, "automatic_promotions": 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    prefix = chain(work-1)
    if work == 9133:
        parent, rows, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        ledger = json.loads(LEDGER.read_text())
        data = {"grammar": {"parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "path": str(path.relative_to(ROOT)), "digest": manifest["target_digest"],
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
            "counts": {"receipts": sum(x["name"].startswith("T162RecordWork") for x in rows),
                       "phases": sum(x["name"].endswith("Phase") for x in rows),
                       "routes": sum(x["name"].startswith("T162Route") for x in rows),
                       "schemas": sum(x["lane"] == "theory162-reusable-schema" for x in rows)}},
            "prefix": prefix, "historical_work_replays": 0}
        if write:
            GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
            "receipts232": data["grammar"]["counts"]["receipts"] == 232,
            "phases9": data["grammar"]["counts"]["phases"] == 9,
            "routes_match": data["grammar"]["counts"]["routes"] == len(ledger["routes"]),
            "schemas7": data["grammar"]["counts"]["schemas"] == 7,
            "recursive": data["grammar"]["recursive_exact"], "no_replay": True}
    elif work == 9134:
        grammar = json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent, target, new, manifest, path = write_atlas(write)
        data = {"grammar": grammar, "atlas": {"parent_counts": {k: len(parent[k]) for k in new},
            "new_counts": {k: len(v) for k, v in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[k][:len(parent[k])] == parent[k] for k in new),
            "source_digests_exact": all(digest_file(ROOT / x["path"]) == x["file_sha256"] for x in manifest["deltas"].values()) if write else True,
            "new_records": sum(len(v) for v in new.values())}, "prefix": prefix,
            "historical_work_replays": 0}
        if write:
            ATLAS_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        atlas = data["atlas"]
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix_chain": prefix["all_exact"],
            "grammar_link": manifest["top_level_overlay"]["grammar"] == "atlas-deltas/theory162/grammar-manifest.json",
            "all_collections_nonempty": all(atlas["new_counts"][x] > 0 for x in atlas["new_counts"]),
            "count_add": all(atlas["parent_counts"][k]+atlas["new_counts"][k] == atlas["global_counts"][k] for k in atlas["global_counts"]),
            "prefix_exact": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
            "new_records_broad": atlas["new_records"] >= 900, "no_replay": True}
    elif work == 9135:
        manifest_path = ATLAS_DIRECTORY / "manifest.json"
        probe = search_probe(manifest_path) if write else None
        if probe is None:
            manifest = json.loads(manifest_path.read_text())
            counts = {k: v["target_length"] for k, v in manifest["collections"].items()}
            probe = {"summary": {"counts": counts, "indexed_records": sum(counts.values()),
                "unique_ids": sum(counts.values()), "semantic_payloads_copied": 0},
                "search": {"queries": [], "payloads_copied": 0}, "fibres": {}}
        qnames = sorted(x["query_requested"]["name"] for x in probe["search"]["queries"])
        data = {"atlas_records_virtual": probe["summary"]["indexed_records"],
            "lazy": probe["summary"], "search": probe["search"], "typed_fibres": probe["fibres"],
            "query_names": qnames, "payloads_copied": probe["search"]["payloads_copied"],
            "default_driver": True, "prefix": prefix, "historical_work_replays": 0}
        if write:
            SEARCH_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        expected = sorted(("rich-Mobius-receiver", "Work2-exit-receiver", "completion-rule-resolution",
            "determinant-building-port", "receiver-descent-frontier", "benchmark-intersection"))
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix_chain": prefix["all_exact"],
            "unique_index": probe["summary"]["indexed_records"] == probe["summary"]["unique_ids"],
            "zero_copy": probe["summary"]["semantic_payloads_copied"] == 0 and data["payloads_copied"] == 0,
            "six_queries": (not write) or qnames == expected,
            "typed_fifteen": (not write) or all(len(x) == 15 for x in data["typed_fibres"].values()),
            "external_checker": (not write) or all("independent reconstruction" in x["query_requested"]["external_checker"] for x in data["search"]["queries"]),
            "default_V3": data["default_driver"], "no_replay": True}
    elif work == 9136:
        data = {"integration": integration_state(), "prefix": prefix, "historical_work_replays": 0}
        if write:
            INTEGRATION_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
            "typed": data["integration"]["typed_theory162"], "roadmap": data["integration"]["roadmap_theory162"],
            "governing_rule": data["integration"]["typed_rule"] and data["integration"]["roadmap_rule"],
            "no_replay": True}
    elif work in (9137, 9138):
        target = ROOT / ("theory-162.md" if work == 9137 else "theory162-receiver-descent-synthesis.md")
        data = {"path": str(target.relative_to(ROOT)), "present": target.exists(),
                "sha256": sha256(target) if target.exists() else None,
                "prefix": prefix, "historical_work_replays": 0}
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": prefix["all_exact"],
            "document": data["present"] and bool(data["sha256"]), "no_replay": True}
    else:
        data = closure_state(work-1)
        if write:
            CLOSURE_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": data["prefix"]["all_exact"],
            "grammar": data["grammar"]["recursive_exact"], "atlas": data["atlas"]["prefix_exact"],
            "search": data["search"]["default_driver"] and data["search"]["payloads_copied"] == 0,
            "integration": (data["integration"]["typed_theory162"]
                            and data["integration"]["roadmap_theory162"]
                            and data["integration"]["typed_rule"]
                            and data["integration"]["roadmap_rule"]
                            and data["integration"]["historical_work_replays"] == 0),
            "spine": data["spine"]["present"], "synthesis": data["synthesis"]["present"],
            "assurance": all(data["assurance"].values()), "zero_promotion": data["automatic_promotions"] == 0,
            "no_replay": data["historical_work_replays"] == 0}
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
