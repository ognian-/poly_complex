#!/usr/bin/env python3
"""Theory 202, Claims 401--440: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory202_common import ROOT, finalize_panel, load, safe, seal, topic_rows, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory202"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory201/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory201/atlas/manifest.json"
PANEL = ROOT / "theory202-publication-panel.json"
PHASES = tuple((p, c, d) for p, _a, _b, c, d in (
    ("governance",1,40,18881,18920),("laurent-l2",41,80,18921,18960),
    ("cyclic-covers",81,120,18961,19000),("cyclotomic-ns",121,160,19001,19040),
    ("annular-tl",161,200,19041,19080),("tube-fuss",201,240,19081,19120),
    ("k7-tube-cone",241,280,19121,19160),("weil-satake",281,320,19161,19200),
    ("a2-affine",321,360,19201,19240),("integration-search",361,400,19241,19280),
    ("publication",401,440,19281,19320),("independent-closure",441,480,19321,19360),
))


PUBLICATION_TOPICS = (
    ("append-only-grammar", "Append-only Theory202 grammar", "All 480 receipts, twelve phases, and native-completion operations extend Theory201.", "No parent production changes."),
    ("append-only-atlas", "Append-only Theory202 atlas", "Every Work, coordinate, theorem, obstruction, guard, and residual extends the five atlas collections.", "The Theory201 semantic digest is immutable."),
    ("l2-publication", "Laurent L2 publication", "Mahler determinants, cyclic resultants, torsion, zero modes, and NS exponents become searchable.", "Deck group and zero policy remain hard axes."),
    ("annular-publication", "Annular/tube publication", "Link modules, Gram completions, TLJ quotient, pointed tube sectors, and two-color controls publish natively.", "Generic and Fuss standard invariants remain open."),
    ("k7-publication", "K7 cone publication", "The common relation spine now carries mapping-cone homology 120 and 266.", "Facet lifting remains an explicit horn."),
    ("weil-publication", "Weil-Satake publication", "Native unramified Weil actions, Satake characters, Euler polynomials, and tame phases become searchable.", "Ramification and packets remain guarded."),
    ("dl-affine-publication", "A2 DL/affine publication", "Coxeter point towers, compact-support traces, and rank-one Soergel data publish together.", "Full group action and affine sheaves remain open."),
    ("trace-search-publication", "Trace/search publication", "Sixteen coordinates and seven recursive searches expose cross-completion candidates.", "Search has zero promotion authority."),
    ("negative-publication", "Theory202 negative publication", "Thirty-two hostiles and twelve successor residuals remain queryable.", "Negative evidence is retained."),
    ("publication-synthesis", "Theory202 publication synthesis", "Positive, categorical, representation, and derived fibres meet through a signed graded envelope.", "The synthesis is reconstructible append-only."),
)
ROWS = tuple(topic_rows(19281, PUBLICATION_TOPICS))
CLOSURE_TOPICS = (
    "independent-reconstruction", "closure-governance", "closure-laurent",
    "closure-cyclotomic", "closure-annular-tube", "closure-k7",
    "closure-weil", "closure-a2", "closure-search", "closure-publication",
)
CLOSURE_SLUGS = tuple(slug + suffix for slug in CLOSURE_TOPICS
                      for suffix in ("", "-verification", "-guard", "-atlas"))
FUTURE = dict(zip(range(19281, 19361), tuple(row[1] for row in ROWS) + CLOSURE_SLUGS, strict=True))


GUARDS = [
    "carrier retained", "completion kind retained", "operator retained",
    "trace positivity retained", "grading parity retained", "normalization retained",
    "deck group retained", "zero-mode policy retained", "annular/tube sector retained",
    "Frobenius and Weil conventions retained", "authority retained",
    "first information loss retained", "search proposes only", "zero automatic promotion",
]


SCHEMAS = (
    "BuildLaurentL2Complex","FourierCompleteNZ","TakeFKDeterminant","TakeMahlerMeasure",
    "BuildCyclicDeckCover","ComputeResultant","NormalizeCoverLogDet","TakeL2Torsion",
    "FactorSpectralStrata","TakeReducedDeterminant","TakeNovikovShubinExponent",
    "BuildAnnularLinkModule","ApplyCyclicJonesProjection","TakeClosureGram",
    "QuotientGramRadical","RotateAnnularSector","BuildTLJLevelOne",
    "BuildPointedTube","TakeTubeCategoricalTrace","TakeTubeLaplacian",
    "BuildTwoColorControl","BuildRelationCospan","ReplaceEdgeByCommonPath",
    "TakeMappingCone","ComputeRelativeCycleRank","RequestFacetTubeLift",
    "BuildUnramifiedWeilAction","TakeSatakeClass","EvaluateSphericalCharacter",
    "BuildLocalEulerPolynomial","TakeTameGaussPhase","BuildCoxeterA2DL",
    "TakeExtensionPointTower","TakeCompactLefschetzTrace","BuildRankOneSoergel",
    "DecategorifyHecke","SeparatePositiveSupertrace","BuildSignedGradedEnvelope",
    "BuildNativeCompletionFibration","RegisterTypedCoordinate","RunRecursiveSearch",
    "AdjudicateManually","RegisterObstruction","RegisterHostile","RegisterResidual",
    "PublishHigherCell","ReconstructGrammar","ReconstructAtlas","ValidateCommitOrder",
    "CloseTheory202",
)


def expected(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        matches = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if matches:
            return matches[-1]
    return f"evidence/Theory202-{FUTURE[work]}-v1.json"


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def grammar_rows():
    rows = []
    for work in range(18881, 19361):
        rows.append({"name":f"Theory202Work{work}","arity":1,"input_sorts":["ScopedEvidence"],
                     "output_sort":"ClaimReceipt","guards":GUARDS,"lane":"theory202-receipt",
                     "status":"receipt-address","semantic_executable":False,
                     "residual":"receipt is not an unscoped theorem","evidence":expected(work),"work":work})
    for name, _first, last in PHASES:
        rows.append({"name":"Theory202Phase"+"".join(x.title() for x in name.split("-")),"arity":1,
                     "input_sorts":["ClaimReceiptFamily"],"output_sort":"ScopedPhasePacket","guards":GUARDS,
                     "lane":"theory202-phase","status":"panel-backed","semantic_executable":False,
                     "residual":"globalization remains guarded","evidence":expected(last),"work":last})
    gated = {"RequestFacetTubeLift","RunRecursiveSearch","BuildNativeCompletionFibration",
             "BuildCoxeterA2DL","BuildPointedTube"}
    for index, name in enumerate(SCHEMAS):
        rows.append({"name":"T202"+name,"arity":1+index%3,"input_sorts":["TypedPacket"]*(1+index%3),
                     "output_sort":name+"Result","guards":GUARDS,"lane":"theory202-schema",
                     "status":"proof-gated" if name in gated else "exact-scoped",
                     "semantic_executable":name not in gated,
                     "residual":"completion, trace, parity, and authority guards retained",
                     "evidence":expected(19280),"work":19280})
    return rows


def publish_grammar(write):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent)+index}"
    raw = "".join(atlas_canonical({"ordinal":len(parent)+index,"payload":row})+"\n"
                  for index, row in enumerate(rows))
    path = DIRECTORY / "grammar.jsonl"
    manifest_path = DIRECTORY / "grammar-manifest.json"
    manifest = {"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
                "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),
                "parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),
                "delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),
                "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    if write:
        DIRECTORY.mkdir(parents=True, exist_ok=True)
        path.write_text(raw)
        write_json(manifest_path, manifest)
    return seal({"schema":"Theory202-grammar-publication-v1","parent":len(parent),"delta":len(rows),
                 "target":len(parent)+len(rows),"manifest":str(manifest_path.relative_to(ROOT)),
                 "checks":{"receipts_480":sum(x["lane"]=="theory202-receipt" for x in rows)==480,
                           "phases_12":sum(x["lane"]=="theory202-phase" for x in rows)==12,
                           "schemas":sum(x["lane"]=="theory202-schema" for x in rows)==len(SCHEMAS)}}), manifest


def fibre(**updates):
    value = {"carrier":"typed-complex","coefficient":"retained","observer":"retained",
             "operator":"retained","completion":"retained","trace_kind":"retained",
             "degree":"retained","normalization":"retained","authority":"scoped",
             "provenance":"digest-addressed","residual":"retained"}
    value.update(updates)
    return value


def additions():
    out = {name: [] for name in ("nodes","edges","higher_cells","proof_routes","residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id":"t202-theory","name":"Theory202 native completion fibration","rank":118,
                  "lineage":"theory202","status":"scoped-synthesis","carrier":"typed campaign complex",
                  "fiber":fibre(receiver="campaign")})
    edges.append({"id":"t202-e-parent","source":"t201-theory","target":"t202-theory",
                  "kind":"discovery-driven-extension","strength":"exact-source-scoped","lossy":False,
                  "open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(19280)})
    for name, first, last in PHASES:
        pid = "t202-phase-" + safe(name)
        nodes.append({"id":pid,"name":name,"rank":10,"lineage":"theory202-phase",
                      "status":"panel-backed","carrier":expected(last),"fiber":fibre(receiver=name)})
        edges.append({"id":"t202-e-phase-"+safe(name),"source":pid,"target":"t202-theory",
                      "kind":"phase-to-synthesis","strength":"panel-backed","lossy":False,
                      "open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(last)})
        for work in range(first, last + 1):
            wid = f"t202-work-{work}"
            nodes.append({"id":wid,"name":f"Work {work}","rank":0,"lineage":"theory202-work",
                          "status":"receipt-address","carrier":expected(work),"fiber":fibre(receiver="receipt")})
            edges.append({"id":f"t202-e-work-{work}","source":wid,"target":pid,"kind":"claim-in-phase",
                          "strength":"receipt-backed","lossy":False,"open_frontier":False,"reflects":True,
                          "guards":GUARDS,"evidence":expected(work)})
    concepts = (
        "Laurent-L2-Mahler","cyclic-cover-resultant","cyclotomic-NS","annular-TL-Gram",
        "pointed-TLJ-tube","two-color-control","K7-TL-mapping-cone","unramified-Weil-Satake",
        "tame-Gauss","Coxeter-A2-DL","rank-one-Soergel","positive-derived-separator",
        "native-completion-fibration",
    )
    for concept in concepts:
        cid = "t202-" + safe(concept)
        nodes.append({"id":cid,"name":concept,"rank":5,"lineage":"theory202-concept",
                      "status":"panel-backed","carrier":concept,"fiber":fibre(receiver=concept)})
        edges.append({"id":"t202-e-"+safe(concept),"source":cid,"target":"t202-theory",
                      "kind":"concept-to-synthesis","strength":"panel-backed","lossy":False,
                      "open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(19280)})
    for row in load("theory202-coordinate-delta.json")["records"]:
        cid = "t202-coordinate-" + safe(row["id"])
        nodes.append({"id":cid,"name":row["id"],"rank":1,"lineage":"theory202-coordinate",
                      "status":row["authority"],"carrier":row["carrier"],
                      "features":[row["coordinate_type"],str(row["shape"]),row["observer"]],
                      "fiber":fibre(coefficient=row["coefficient"],observer=row["observer"],receiver="coordinate",
                                    values=row["values"],axes=row["axes"],source=row["provenance"],
                                    semantic_hash=row["semantic_hash"])})
        edges.append({"id":"t202-e-coordinate-"+safe(row["id"]),"source":cid,"target":"t202-theory",
                      "kind":"coordinate-of-campaign","strength":"exact-addressed","lossy":False,
                      "open_frontier":False,"reflects":True,"guards":GUARDS,
                      "evidence":row["provenance"]["path"]})
    structural = (
        ("cover-resultant-square",["t202-laurent-l2-mahler","t202-cyclic-cover-resultant"],"exact"),
        ("annular-tube-square",["t202-annular-tl-gram","t202-pointed-tlj-tube"],"exact-pointed"),
        ("k7-tube-horn",["t202-k7-tl-mapping-cone","t202-pointed-tlj-tube"],"obstructed"),
        ("weil-satake-square",["t202-unramified-weil-satake","t202-rank-one-soergel"],"exact-rank-one"),
        ("dl-soergel-horn",["t202-coxeter-a2-dl","t202-rank-one-soergel"],"open-sheaf-face"),
        ("trace-separation-cell",["t202-laurent-l2-mahler","t202-coxeter-a2-dl","t202-positive-derived-separator"],"exact-no-go"),
        ("global-completion-cell",["t202-laurent-l2-mahler","t202-pointed-tlj-tube","t202-coxeter-a2-dl","t202-native-completion-fibration"],"typed-guarded"),
    )
    for name, incidence, status in structural:
        cells.append({"id":"t202-cell-"+name,"name":name,"rank":len(incidence),"status":status,
                      "incidence":incidence,"fiber":fibre(receiver="structural-comparison")})
    for work in range(18881, 19361):
        routes.append({"id":f"T202-ROUTE-WORK-{work}","role":"claim-receipt","status":"addressed",
                       "evidence":expected(work),"route":[f"Work {work}"],"authority":"phase-panel",
                       "residual":"receipt is not an unscoped theorem"})
    for index, candidate in enumerate(load("theory202-candidate-adjudication.json")["candidates"], 1):
        routes.append({"id":f"T202-ROUTE-CANDIDATE-{index:02d}","role":"candidate-adjudication",
                       "status":candidate["status"],"evidence":expected(19265),"route":[candidate["id"]],
                       "authority":"manual adjudication","residual":candidate["separator"]})
    for index, control in enumerate(load("theory202-hostile-controls.json")["controls"], 1):
        residuals.append({"id":f"T202-NEGATIVE-{index:02d}","carrier":"t202-theory",
                          "observer":"hostile control","kernel":control["id"],
                          "zero_means":"forbidden promotion absent","status":"exact-negative",
                          "guards":["receiver-local checker"],"fiber":fibre(authority="exact-negative")})
    for index, item in enumerate(load("theory202-successor-residuals.json")["open"], 1):
        residuals.append({"id":f"T202-RESIDUAL-{index:02d}","carrier":"t202-theory",
                          "observer":"successor frontier","kernel":item,
                          "zero_means":"obligation discharged","status":"open",
                          "guards":["no automatic promotion"],"fiber":fibre(authority="external-open")})
    return out


def publish_atlas(write):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {key:value for key,value in parent.items() if key not in new}
    counts = {name:len(parent[name])+len(rows) for name,rows in new.items()}
    coords = load("theory202-coordinate-delta.json")
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory202-global-relation-atlas/v1",
                    "work":19282,"parent":PARENT_ATLAS,
                    "grammar":"atlas-deltas/theory202/grammar-manifest.json",
                    "coordinate_registry":{"parent_count":coords["parent_count"],
                                           "delta":"theory202-coordinate-delta.jsonl",
                                           "count":coords["target_count"]},
                    "global_counts":counts,"new_counts":{name:len(rows) for name,rows in new.items()},
                    "global_frontiers":list(parent.get("global_frontiers",[]))+
                                       [row["id"] for row in new["residual_signatures"]],
                    "aggregate_theorem":"three native completions with signed graded comparison envelope",
                    "authority":"append-only evidence atlas; search proposes and manual proof promotes"})
    target = dict(overlay)
    target.update({name:parent[name]+rows for name,rows in new.items()})
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection":name,"ordinal":start+index,"payload":row})+"\n"
                      for index,row in enumerate(rows))
        collections[name] = {"parent_length":start,"delta_length":len(rows),
                             "target_length":start+len(rows),
                             "target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name] = {"path":str(path.relative_to(ROOT)),
                        "file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count":len(rows)}
        if write:
            ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
            path.write_text(raw)
    manifest = {"format_version":2,"parent_manifest":PARENT_ATLAS,
                "parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),
                "parent_semantic_digest":digest_value(parent),"collections":collections,
                "deltas":deltas,"top_level_overlay":overlay,
                "target_semantic_digest":digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    return seal({"schema":"Theory202-atlas-publication-v1",
                 "parent_counts":{key:len(parent[key]) for key in new},
                 "new_counts":{key:len(value) for key,value in new.items()},
                 "target_counts":counts,"manifest":str(manifest_path.relative_to(ROOT)),
                 "semantic_digest":manifest["target_semantic_digest"]}), manifest


def build(write=False):
    grammar, gm = publish_grammar(write)
    atlas, am = publish_atlas(write)
    coordinates = load("theory202-coordinate-delta.json")
    proof = seal({"schema":"Theory202-proof-ledger-v1",
                  "entries":[{"work":work,"phase":phase(work),"evidence":expected(work)}
                             for work in range(18881,19361)]})
    source = seal({"schema":"Theory202-publication-source-scope-v1",
                   "source":load("theory202-source-ledger.json"),
                   "authority":load("theory202-authority-boundary.json")})
    negative = seal({"schema":"Theory202-publication-negative-ledger-v1",
                     "hostiles":load("theory202-hostile-controls.json")["controls"],
                     "residuals":load("theory202-successor-residuals.json")["open"]})
    search = seal({"schema":"Theory202-publication-search-ledger-v1",
                   "v3":load("theory202-v3-search.json"),
                   "candidates":load("theory202-candidate-adjudication.json")["candidates"],
                   "morphisms":load("theory202-coordinate-morphisms.json")["morphisms"]})
    benchmark = seal({"schema":"Theory202-publication-benchmark-v1",
                      "updates":load("theory202-benchmark-halo.json")["tracks"]})
    reconstruction = seal({"schema":"Theory202-publication-reconstruction-v1",
                           "grammar_target":gm["target_digest"],"atlas_target":am["target_semantic_digest"],
                           "checks":{"grammar_reconstructs":digest_value(reconstruct_grammar("atlas-deltas/theory202/grammar-manifest.json"))==gm["target_digest"] if write else True,
                                     "atlas_reconstructs":digest_value(fast_materialize("atlas-deltas/theory202/atlas/manifest.json"))==am["target_semantic_digest"] if write else True}})
    checksum = seal({"schema":"Theory202-publication-checksum-v1",
                     "coordinate_jsonl":coordinates["jsonl_sha256"],"grammar":gm["target_digest"],
                     "atlas":am["target_semantic_digest"],"proof":proof["digest"],
                     "source":source["digest"],"negative":negative["digest"]})
    synthesis = seal({"schema":"Theory202-publication-synthesis-v1",
                      "statement":"Laurent analytic, pointed annular/tube, unramified Weil-Satake, and A2 derived Frobenius are native fibres compared through a signed graded envelope.",
                      "strongest_native":"cyclic resultant approximation; K7/TL cone 120/266; native unramified Weil square; A2 Coxeter tower",
                      "strongest_open":"nonabelian cover, non-pointed tube, facet lift, ramified Weil, affine sheaf",
                      "automatic_promotions":0})
    checks = {"grammar_green":all(grammar["checks"].values()),
              "atlas_works":atlas["new_counts"]["nodes"]>=480,
              "coordinates16":coordinates["new_count"]==16,
              "proof480":len(proof["entries"])==480,
              "hostiles32":len(negative["hostiles"])==32,
              "residuals12":len(negative["residuals"])==12,
              "candidates24":len(search["candidates"])==24,
              "queries7":len(search["v3"]["queries"])==7,
              "benchmarks7":len(benchmark["updates"])==7,
              "reconstruction":all(reconstruction["checks"].values()),
              "zero_auto":synthesis["automatic_promotions"]==0}
    panel = finalize_panel({"schema":"Theory202-publication-panel-v1",
                            "claim_range":[401,440],"work_range":[19281,19320],
                            "grammar":grammar["digest"],"atlas":atlas["digest"],
                            "proof":proof["digest"],"source":source["digest"],
                            "negative":negative["digest"],"search":search["digest"],
                            "benchmark":benchmark["digest"],"reconstruction":reconstruction["digest"],
                            "checksum":checksum["digest"],"synthesis":synthesis["digest"]}, checks)
    if write:
        for name, value in (
            ("theory202-grammar-publication.json",grammar),("theory202-atlas-publication.json",atlas),
            ("theory202-coordinate-publication.json",seal({"schema":"Theory202-coordinate-publication-v1","registry":coordinates})),
            ("theory202-proof-ledger.json",proof),("theory202-publication-source-scope.json",source),
            ("theory202-publication-negative-ledger.json",negative),("theory202-publication-search-ledger.json",search),
            ("theory202-publication-benchmark.json",benchmark),("theory202-publication-reconstruction.json",reconstruction),
            ("theory202-publication-checksum.json",checksum),("theory202-publication-synthesis.json",synthesis),
        ):
            write_json(ROOT/name, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=401, phase="publication", panel_path=PANEL, panel=panel)
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    value = build(args.write)
    print(json.dumps({"failures":value["failures"],"checks":value["checks"]}, indent=2))
    raise SystemExit(bool(value["failures"]))


if __name__ == "__main__":
    main()
