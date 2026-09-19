#!/usr/bin/env python3
"""Theory 201, Claims 401--440: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory201_common import ROOT, finalize_panel, load, safe, seal, topic_rows, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory201"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory200/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory200/atlas/manifest.json"
PANEL = ROOT / "theory201-publication-panel.json"
PHASES = (
    ("governance",18401,18440),("bass-chain",18441,18480),("bruhat-hecke",18481,18520),
    ("approximation",18521,18560),("tube-bar",18561,18600),("jones-k7",18601,18640),
    ("dl-a1",18641,18680),("a2-frobenius",18681,18720),("affine-depth",18721,18760),
    ("integration",18761,18800),("publication",18801,18840),("independent-closure",18841,18880),
)

PUBLICATION_TOPICS = (
    ("append-only-grammar", "Append-only Theory201 grammar", "All 480 receipts, twelve phases, and typed operations extend the Theory200 grammar.", "No parent production changes."),
    ("append-only-atlas", "Append-only Theory201 atlas", "Every Work, coordinate, theorem, candidate, guard, and residual extends the five atlas collections.", "The Theory200 semantic digest is immutable."),
    ("l2-publication", "Cellular L2 publication", "Bass chain spectra, gaps, fold residuals, and determinant obligations become searchable.", "Adjacency and chain operators remain distinct."),
    ("hecke-publication", "Bruhat-Hecke publication", "Spherical and affine Hecke clients publish with Satake, Plancherel, depth, and coefficient walls.", "Rank and Haar normalization remain hard axes."),
    ("planar-publication", "Planar/Jones publication", "Finite TL bars, Jones closures, and the K7/TL relation spine become searchable.", "Tube completion and categorification remain open."),
    ("frobenius-publication", "Frobenius publication", "A1 DL and A2 flag point towers retain cohomological eigenvalue data beyond K0.", "Flag and open DL varieties remain distinct."),
    ("langlands-publication", "Langlands interface publication", "Affine targets and the HKW elliptic quotient publish as guarded interfaces.", "No Weil-group or packet constructor is claimed."),
    ("coordinate-search-publication", "Coordinate/search publication", "Fourteen new coordinates and six multiscale queries expose cross-lineage candidates.", "Search has zero promotion authority."),
    ("negative-publication", "Theory201 negative publication", "Thirty hostile casts and sixteen successor residuals remain queryable.", "Negative evidence is retained."),
    ("publication-synthesis", "Theory201 publication synthesis", "Trace, Hecke, Frobenius, planar, and relation charts form one guarded fibration.", "The synthesis is reconstructible append-only."),
)
ROWS = tuple(topic_rows(18801, PUBLICATION_TOPICS))
CLOSURE_TOPICS = (
    "independent-reconstruction", "closure-governance", "closure-bass", "closure-bruhat",
    "closure-approximation", "closure-tube-jones", "closure-frobenius", "closure-affine",
    "closure-search", "closure-publication",
)
CLOSURE_SLUGS = tuple(slug + suffix for slug in CLOSURE_TOPICS for suffix in ("", "-verification", "-guard", "-atlas"))
FUTURE = dict(zip(range(18801,18881), tuple(row[1] for row in ROWS) + CLOSURE_SLUGS, strict=True))

GUARDS = [
    "carrier retained", "operator retained", "trace/Haar normalization retained",
    "Weyl rank retained", "cohomological and bar degrees separated", "Frobenius convention retained",
    "coefficient wall retained", "relation system retained", "authority retained",
    "first information loss retained", "search proposes only", "zero automatic promotion",
]

SCHEMAS = (
    "BuildBassChainSpectrum","TakePositivePolarSpectrum","RetainKernelAtom","SolveTwoTypeCavity",
    "ComputeBassGap","FoldWithStabilizers","BuildBruhatTitsTree","TakeSphericalHeckeOperator",
    "ApplySatakeCoordinate","TakeSphericalPlancherel","TakeTreeFKDeterminant","BuildRadialJacobi",
    "DemandRegularCover","BuildTLNormalizedBar","TakeCountingLaplacian","CompleteTubeHilbertModule",
    "BuildFussColorShadow","CloseBraid","NormalizeMarkovTrace","TakeJonesPolynomial",
    "CompareK7TLRelations","RetainRelationResidual","BuildDLCurve","TakeExtensionPointTower",
    "TakeFrobeniusTrace","BuildSteinbergCharacter","SeparateA1A2","BuildA2FlagTower",
    "RetainFrobeniusWeights","BuildAffineHeckeA1","TakeCongruenceDepth","SeparateCoefficientWalls",
    "TakeGaussPhase","TakeFormalDegree","BuildBezrukavnikovTarget","BuildHKWInterface",
    "QuotientByEllipticKernel","BuildTraceHeckeFrobeniusFibration","RegisterTypedCoordinate",
    "RunMultiscaleSearch","AdjudicateManually","RegisterHostile","RegisterResidual",
    "PublishHigherCell","ReconstructGrammar","ReconstructAtlas","ValidateCommitOrder","CloseTheory201",
)


def expected(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        matches = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if matches:
            return matches[-1]
    return f"evidence/Theory201-{FUTURE[work]}-v1.json"


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def grammar_rows():
    rows = []
    for work in range(18401,18881):
        rows.append({"name":f"Theory201Work{work}","arity":1,"input_sorts":["ScopedEvidence"],
                     "output_sort":"ClaimReceipt","guards":GUARDS,"lane":"theory201-receipt",
                     "status":"receipt-address","semantic_executable":False,
                     "residual":"receipt is not an unscoped theorem","evidence":expected(work),"work":work})
    for name,_first,last in PHASES:
        rows.append({"name":"Theory201Phase"+"".join(x.title() for x in name.split("-")),"arity":1,
                     "input_sorts":["ClaimReceiptFamily"],"output_sort":"ScopedPhasePacket","guards":GUARDS,
                     "lane":"theory201-phase","status":"panel-backed","semantic_executable":False,
                     "residual":"globalization remains guarded","evidence":expected(last),"work":last})
    proof_gated = {"CompleteTubeHilbertModule","DemandRegularCover","TakeFormalDegree",
                   "BuildBezrukavnikovTarget","BuildHKWInterface","BuildTraceHeckeFrobeniusFibration",
                   "RunMultiscaleSearch"}
    for index,name in enumerate(SCHEMAS):
        rows.append({"name":"T201"+name,"arity":1+index%3,"input_sorts":["TypedPacket"]*(1+index%3),
                     "output_sort":name+"Result","guards":GUARDS,"lane":"theory201-schema",
                     "status":"proof-gated" if name in proof_gated else "exact-scoped",
                     "semantic_executable":name not in proof_gated,
                     "residual":"operator, trace, Frobenius, and authority guards retained",
                     "evidence":expected(18800),"work":18800})
    return rows


def publish_grammar(write):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for index,row in enumerate(rows,1):
        row["id"] = f"P{len(parent)+index}"
    raw = "".join(atlas_canonical({"ordinal":len(parent)+index,"payload":row})+"\n" for index,row in enumerate(rows))
    path = DIRECTORY / "grammar.jsonl"
    manifest_path = DIRECTORY / "grammar-manifest.json"
    manifest = {"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,
                "parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),
                "parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),
                "delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),
                "target_length":len(parent)+len(rows),"target_digest":digest_value(parent+rows)}
    if write:
        DIRECTORY.mkdir(parents=True,exist_ok=True);path.write_text(raw);write_json(manifest_path,manifest)
    return seal({"schema":"Theory201-grammar-publication-v1","parent":len(parent),"delta":len(rows),
                 "target":len(parent)+len(rows),"manifest":str(manifest_path.relative_to(ROOT)),
                 "checks":{"receipts_480":sum(x["lane"]=="theory201-receipt" for x in rows)==480,
                           "phases_12":sum(x["lane"]=="theory201-phase" for x in rows)==12,
                           "schemas":sum(x["lane"]=="theory201-schema" for x in rows)==len(SCHEMAS)}}),manifest


def fibre(**updates):
    value={"carrier":"typed-complex","coefficient":"retained","observer":"retained","operator":"retained",
           "trace_normalization":"retained","degree":"retained","Frobenius":"retained","Weyl_rank":"retained",
           "authority":"scoped","provenance":"digest-addressed","residual":"retained"}
    value.update(updates);return value


def additions():
    out={name:[] for name in ("nodes","edges","higher_cells","proof_routes","residual_signatures")}
    nodes,edges,cells,routes,residuals=(out[name] for name in out)
    nodes.append({"id":"t201-theory","name":"Theory201 trace-Hecke-Frobenius complex","rank":117,
                  "lineage":"theory201","status":"scoped-synthesis","carrier":"typed campaign complex","fiber":fibre(receiver="campaign")})
    edges.append({"id":"t201-e-parent","source":"t200-theory","target":"t201-theory","kind":"discovery-driven-extension",
                  "strength":"exact-source-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(18800)})
    for name,first,last in PHASES:
        pid="t201-phase-"+safe(name)
        nodes.append({"id":pid,"name":name,"rank":10,"lineage":"theory201-phase","status":"panel-backed","carrier":expected(last),"fiber":fibre(receiver=name)})
        edges.append({"id":"t201-e-phase-"+safe(name),"source":pid,"target":"t201-theory","kind":"phase-to-synthesis",
                      "strength":"panel-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(last)})
        for work in range(first,last+1):
            wid=f"t201-work-{work}"
            nodes.append({"id":wid,"name":f"Work {work}","rank":0,"lineage":"theory201-work","status":"receipt-address","carrier":expected(work),"fiber":fibre(receiver="receipt")})
            edges.append({"id":f"t201-e-work-{work}","source":wid,"target":pid,"kind":"claim-in-phase","strength":"receipt-backed",
                          "lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(work)})
    concepts=("bass-chain-spectrum","bruhat-spherical-hecke","tree-FK-determinant","finite-TL-bar",
              "Jones-closure","K7-TL-relation-spine","DL-A1-Frobenius","A2-flag-Frobenius",
              "affine-Hecke-A1","congruence-depth","formal-degree-port","HKW-packet-interface",
              "trace-Hecke-Frobenius-fibration")
    for concept in concepts:
        cid="t201-"+safe(concept)
        nodes.append({"id":cid,"name":concept,"rank":5,"lineage":"theory201-concept","status":"panel-backed","carrier":concept,"fiber":fibre(receiver=concept)})
        edges.append({"id":"t201-e-"+safe(concept),"source":cid,"target":"t201-theory","kind":"concept-to-synthesis",
                      "strength":"panel-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected(18800)})
    for row in load("theory201-coordinate-delta.json")["records"]:
        cid="t201-coordinate-"+safe(row["id"])
        nodes.append({"id":cid,"name":row["id"],"rank":1,"lineage":"theory201-coordinate","status":row["authority"],
                      "carrier":row["carrier"],"features":[row["coordinate_type"],str(row["shape"]),row["observer"]],
                      "fiber":fibre(coefficient=row["coefficient"],observer=row["observer"],receiver="coordinate",
                                    values=row["values"],axes=row["axes"],source=row["provenance"],semantic_hash=row["semantic_hash"])})
        edges.append({"id":"t201-e-coordinate-"+safe(row["id"]),"source":cid,"target":"t201-theory","kind":"coordinate-of-campaign",
                      "strength":"exact-addressed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":row["provenance"]["path"]})
    structural=(
        ("bass-polar-square",["t201-bass-chain-spectrum","t201-bruhat-spherical-hecke"],"exact-operator-guarded"),
        ("determinant-obligation-horn",["t201-tree-fk-determinant","t201-bass-chain-spectrum"],"partially-filled"),
        ("planar-catalan-prism",["t201-finite-tl-bar","t201-jones-closure","t201-k7-tl-relation-spine"],"exact-partial"),
        ("frobenius-rank-square",["t201-dl-a1-frobenius","t201-a2-flag-frobenius"],"exact-controls-open-DL"),
        ("spherical-affine-horn",["t201-bruhat-spherical-hecke","t201-affine-hecke-a1"],"open-categorical-face"),
        ("packet-interface-horn",["t201-dl-a1-frobenius","t201-hkw-packet-interface"],"source-conditional"),
        ("global-fibration",["t201-bass-chain-spectrum","t201-bruhat-spherical-hecke","t201-dl-a1-frobenius","t201-finite-tl-bar"],"typed-guarded"),
    )
    for name,incidence,status in structural:
        cells.append({"id":"t201-cell-"+name,"name":name,"rank":len(incidence),"status":status,"incidence":incidence,"fiber":fibre(receiver="structural-comparison")})
    for work in range(18401,18881):
        routes.append({"id":f"T201-ROUTE-WORK-{work}","role":"claim-receipt","status":"addressed","evidence":expected(work),
                       "route":[f"Work {work}"],"authority":"phase-panel","residual":"receipt is not an unscoped theorem"})
    for index,candidate in enumerate(load("theory201-candidate-adjudication.json")["candidates"],1):
        routes.append({"id":f"T201-ROUTE-CANDIDATE-{index:02d}","role":"candidate-adjudication","status":candidate["status"],
                       "evidence":expected(18781),"route":[candidate["id"]],"authority":"manual adjudication","residual":candidate["separator"]})
    for index,control in enumerate(load("theory201-hostile-controls.json")["controls"],1):
        residuals.append({"id":f"T201-NEGATIVE-{index:02d}","carrier":"t201-theory","observer":"hostile control","kernel":control["id"],
                          "zero_means":"forbidden promotion absent","status":"exact-negative","guards":["receiver-local checker"],"fiber":fibre(authority="exact-negative")})
    for index,item in enumerate(load("theory201-successor-residuals.json")["open"],1):
        residuals.append({"id":f"T201-RESIDUAL-{index:02d}","carrier":"t201-theory","observer":"successor frontier","kernel":item,
                          "zero_means":"obligation discharged","status":"open","guards":["no automatic promotion"],"fiber":fibre(authority="external-open")})
    return out


def publish_atlas(write):
    parent=fast_materialize(PARENT_ATLAS);new=additions();overlay={key:value for key,value in parent.items() if key not in new}
    counts={name:len(parent[name])+len(rows) for name,rows in new.items()}
    coords=load("theory201-coordinate-delta.json")
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory201-global-relation-atlas/v1","work":18802,
                    "parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory201/grammar-manifest.json",
                    "coordinate_registry":{"parent_count":coords["parent_count"],"delta":"theory201-coordinate-delta.jsonl","count":coords["target_count"]},
                    "global_counts":counts,"new_counts":{name:len(rows) for name,rows in new.items()},
                    "global_frontiers":list(parent.get("global_frontiers",[]))+[row["id"] for row in new["residual_signatures"]],
                    "aggregate_theorem":"trace-Hecke-Frobenius fibration with cellular L2 and planar relation charts",
                    "authority":"append-only evidence atlas; search proposes and manual proof promotes"})
    target=dict(overlay);target.update({name:parent[name]+rows for name,rows in new.items()})
    collections,deltas={},{}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl"
        raw="".join(atlas_canonical({"collection":name,"ordinal":start+index,"payload":row})+"\n" for index,row in enumerate(rows))
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
        if write:
            ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);path.write_text(raw)
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),
              "parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,
              "top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    manifest_path=ATLAS_DIRECTORY/"manifest.json"
    if write:write_json(manifest_path,manifest)
    return seal({"schema":"Theory201-atlas-publication-v1","parent_counts":{k:len(parent[k]) for k in new},
                 "new_counts":{k:len(v) for k,v in new.items()},"target_counts":counts,
                 "manifest":str(manifest_path.relative_to(ROOT)),"semantic_digest":manifest["target_semantic_digest"]}),manifest


def build(write=False):
    grammar,gm=publish_grammar(write);atlas,am=publish_atlas(write);coordinates=load("theory201-coordinate-delta.json")
    proof=seal({"schema":"Theory201-proof-ledger-v1","entries":[{"work":work,"phase":phase(work),"evidence":expected(work)} for work in range(18401,18881)]})
    source=seal({"schema":"Theory201-publication-source-scope-v1","source":load("theory201-source-ledger.json"),"authority":load("theory201-authority-boundary.json")})
    negative=seal({"schema":"Theory201-publication-negative-ledger-v1","hostiles":load("theory201-hostile-controls.json")["controls"],"residuals":load("theory201-successor-residuals.json")["open"]})
    search=seal({"schema":"Theory201-publication-search-ledger-v1","v3":load("theory201-v3-search.json"),"candidates":load("theory201-candidate-adjudication.json")["candidates"],"morphisms":load("theory201-coordinate-morphisms.json")["morphisms"]})
    benchmark=seal({"schema":"Theory201-publication-benchmark-v1","updates":load("theory201-benchmark-update.json")["tracks"]})
    reconstruction=seal({"schema":"Theory201-publication-reconstruction-v1","grammar_target":gm["target_digest"],"atlas_target":am["target_semantic_digest"],
                         "checks":{"grammar_reconstructs":digest_value(reconstruct_grammar("atlas-deltas/theory201/grammar-manifest.json"))==gm["target_digest"] if write else True,
                                   "atlas_reconstructs":digest_value(fast_materialize("atlas-deltas/theory201/atlas/manifest.json"))==am["target_semantic_digest"] if write else True}})
    checksum=seal({"schema":"Theory201-publication-checksum-v1","coordinate_jsonl":coordinates["jsonl_sha256"],"grammar":gm["target_digest"],"atlas":am["target_semantic_digest"],"proof":proof["digest"],"source":source["digest"],"negative":negative["digest"]})
    synthesis=seal({"schema":"Theory201-publication-synthesis-v1","statement":"Cellular L2, spherical/affine Hecke, finite Frobenius cohomology, and planar relation charts form an equivariant trace-Hecke-Frobenius fibration.",
                    "strongest_native":"Bass full positive spectrum; tree FK determinant; K7/TL connected relation spine; DL A1 and A2 flag towers",
                    "strongest_open":"tube completion, affine sheaf comparison, Weil/packet constructor","automatic_promotions":0})
    checks={"grammar_green":all(grammar["checks"].values()),"atlas_works":atlas["new_counts"]["nodes"]>=480,
            "coordinates_14":coordinates["new_count"]==14,"proof_480":len(proof["entries"])==480,
            "hostiles_30":len(negative["hostiles"])==30,"residuals_16":len(negative["residuals"])==16,
            "candidates_20":len(search["candidates"])==20,"queries_6":len(search["v3"]["queries"])==6,
            "benchmarks_4":len(benchmark["updates"])==4,"reconstruction":all(reconstruction["checks"].values()),
            "zero_auto":synthesis["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory201-publication-panel-v1","claim_range":[401,440],"work_range":[18801,18840],
                          "grammar":grammar["digest"],"atlas":atlas["digest"],"proof":proof["digest"],"source":source["digest"],
                          "negative":negative["digest"],"search":search["digest"],"benchmark":benchmark["digest"],
                          "reconstruction":reconstruction["digest"],"checksum":checksum["digest"],"synthesis":synthesis["digest"]},checks)
    if write:
        for name,value in (("theory201-grammar-publication.json",grammar),("theory201-atlas-publication.json",atlas),
                           ("theory201-coordinate-publication.json",seal({"schema":"Theory201-coordinate-publication-v1","registry":coordinates})),
                           ("theory201-proof-ledger.json",proof),("theory201-publication-source-scope.json",source),
                           ("theory201-publication-negative-ledger.json",negative),("theory201-publication-search-ledger.json",search),
                           ("theory201-publication-benchmark.json",benchmark),("theory201-publication-reconstruction.json",reconstruction),
                           ("theory201-publication-checksum.json",checksum),("theory201-publication-synthesis.json",synthesis)):
            write_json(ROOT/name,value)
        write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=401,phase="publication",panel_path=PANEL,panel=panel)
    return panel


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args()
    value=build(args.write);print(json.dumps({"failures":value["failures"],"checks":value["checks"]},indent=2));raise SystemExit(bool(value["failures"]))


if __name__=="__main__":main()
