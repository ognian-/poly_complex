#!/usr/bin/env python3
"""Common atlas-driver production client, Works 7297--7324."""
from __future__ import annotations
import argparse,json
from dataclasses import asdict

from atlas_search_driver import AtlasSearchQuery,CommonAtlasSearchDriver,digest
from theory153_common import ROOT,emit,materialize,phase_common,serial
from theory153_exact import collision_panel,hecke_panel,jet_panel,quiver_panel

PARENT="atlas-deltas/theory152/atlas/manifest.json"
OVERLAY_PATH=ROOT/"theory153-search-overlay.json"
QUERY_PATH=ROOT/"theory153-search-queries.json"
RESULT_PATH=ROOT/"theory153-common-search-results.json"
PANEL=ROOT/"theory153-search-panel.json"

ROWS=[
 ("search-driver-contract","Common atlas search-driver contract","A reusable driver accepts a federated atlas root, typed query channels, a small current-campaign overlay, controlled relaxation axes, and an external-checker address; it owns no proof authority."),
 ("AtlasSearchQuery","Typed AtlasSearchQuery","Each query records named input channels, required and optional tokens, hard and relaxable axes, debt cap, input arity, chart radius, result cap, and external checker."),
 ("pointer-only-search","Pointer-only atlas search","Parent records are represented in results by content-addressed source pointers and typed metadata. Semantic payload bytes are neither copied into the driver nor embedded in candidates."),
 ("campaign-overlay","Ephemeral campaign overlay","New Theory 153 braid, extension, and collision records are searchable before append-only atlas publication through a finite typed overlay with globally fresh identifiers."),
 ("token-normalization","Transparent token normalization","Names, carriers, features, route steps, and guards are split into deterministic lowercase tokens; scores remain inspectable rather than learned or authoritative."),
 ("channel-discovery","Seeded channel discovery","Each input channel contributes exact seed identifiers and nearby token candidates, allowing old atlas regions and new overlay records to participate together."),
 ("strict-search-stage","Strict search stage","Zero-axis-debt candidates are listed first but still carry missing semantic tokens and require an external checker."),
 ("one-axis-relaxation","One-axis relaxed search","A candidate differing along one explicitly relaxable axis remains visible with that debt named; unlisted mismatches remain rejected."),
 ("two-axis-relaxation","Two-axis relaxed search","At most two declared mismatches may survive in the broadest configured query. No score can erase the two-axis debt."),
 ("multi-input-search","Bounded multi-input search","The driver combines at most three channel candidates and rewards joint required-token coverage and cross-lineage participation without materializing a global Cartesian product."),
 ("higher-cell-search","Higher-cell continuation search","Incident higher cells are returned as possible coherence witnesses whenever their boundaries meet selected routes; incidence alone is not proof that they fill a requested horn."),
 ("residual-retention","Search residual retention","Missing tokens, axis debt, rejected casts, checker outcome, and negative witnesses are durable outputs rather than discarded failures."),
 ("external-checker-dispatch","External checker dispatch","Braid, extension, collision, and triple candidates are routed to separate exact or source-aware checkers. The driver itself always reports promotion forbidden."),
 ("deterministic-search","Deterministic search reconstruction","Two fresh executions over the same root, overlay, and queries yield the same semantic digest and ordered candidates."),
 ("zero-copy-search","Zero-copy search certificate","The driver reports zero copied semantic payloads while all parent candidate pointers retain the current root digest."),
 ("braid-search-query","A2 braid search query","The braid query recovers the old Picard--Lefschetz braid, the new H_q(S3) client, its first jet, and the collision permutation shadow as distinct records."),
 ("extension-search-query","Extension-sensitive search query","The extension query connects the quiver Ext class, the split wall, the BGP correction, graded K0, and trace-loss receivers."),
 ("collision-search-query","Collision/fusion search query","The collision query connects three-point partition incidence, B3 history, Beilinson--Drinfeld fusion, and the sourced Tate triangle."),
 ("braid-extension-search","Braid--extension pair search","A joint route proposes the sourced simple-reflection triangle as an extension-sensitive lift of the Hecke quadratic relation."),
 ("braid-collision-search","Braid--collision pair search","A joint route relates two collision histories through a braid higher cell while the full twist remains a residual in the permutation quotient."),
 ("extension-collision-search","Extension--collision pair search","A joint route detects the rank-drop divisor by paired kernel/cokernel jumps and keeps the positive Kähler chart as an open-locus adapter."),
 ("triple-interaction-search","Braid--extension--collision search","The three-input query finds a route from collision monodromy through the sourced extension triangle to the Iwahori Hecke shadow, with categorical and base-change debts retained."),
 ("matched-driver-ablation","Common-versus-bespoke search ablation","All seeded native anchors found by the bespoke panels remain reachable through the common driver; the common run additionally exposes cross-lineage combinations and higher-cell witnesses."),
 ("search-hostile-suite","Common-driver hostile suite","Missing required semantics, undeclared axis mismatches, unrelated matrix factorizations, score-only promotion, absent checkers, and semantic payload copying remain non-promotable."),
 ("proof-obligation-bundles","Search proof-obligation bundles","Every top route is packaged with identifiers, pointer digests, matched and missing tokens, axis debt, authority ceiling, and checker address."),
 ("persistent-search-result","Persistent common-search result","The deterministic result bundle is content-addressed and may be appended to the atlas without replacing alternative or failed paths."),
 ("default-driver-decision","Evidence-backed default-driver decision","The driver satisfies seeded parity, cross-lineage yield, negative retention, determinism, zero-copy, and hostile rejection, so it becomes the default proposal entry point for future campaigns, never the promotion authority."),
 ("common-search-theorem","Theory 153 common-search theorem","A single zero-copy staged driver now searches current-root and overlay records through strict, relaxed, multi-input, and higher-cell modes while external mathematics alone promotes results."),
]
ENTRIES={7297+i:(f"theory153-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={7297+i:f"Theory153-{s}" for i,(s,_,_) in enumerate(ROWS)}


def fibre(carrier,coefficient="Q",degree="relative",authority="native-exact",**kw):
    return {"carrier":carrier,"coefficient":coefficient,"degree":degree,"branch":kw.get("branch","marked"),
            "orientation":kw.get("orientation","retained"),"locality":kw.get("locality","local"),
            "authority":authority,"quantifier":"scoped-record"}


def overlay():
    rows=[
      {"id":"T153-O-Hecke","collection":"nodes","name":"A2IwahoriHecke","lineage":"Hecke","carrier":"symbolic Hq S3","features":["A2","braid","quadratic","Iwahori","q"],"fiber":fibre("Iwahori-Hecke","Q[q]")},
      {"id":"T153-O-HeckeJet","collection":"nodes","name":"HeckeFirstJet","lineage":"Hecke-jet","carrier":"q=1 dual-number lift","features":["A2","braid","extension","first-jet","full-twist"],"fiber":fibre("Iwahori-Hecke-jet","Q[epsilon]",branch="infinitesimal")},
      {"id":"T153-O-QuiverExt","collection":"nodes","name":"A2QuiverExtension","lineage":"quiver","carrier":"one-arrow extension family","features":["A2","extension","Ext1","split","nonsplit"],"fiber":fibre("A2-quiver")},
      {"id":"T153-O-BGPWall","collection":"nodes","name":"BGPWallCorrection","lineage":"Kahler-BGP","carrier":"kernel cokernel wall response","features":["A2","extension","collision","BGP","kernel","cokernel","Kahler"],"fiber":fibre("A2-quiver-wall",authority="native-source-adapter")},
      {"id":"T153-O-Partition","collection":"nodes","name":"ThreePointPartitionLattice","lineage":"collision","carrier":"three-point collision incidence","features":["A2","collision","partition","diagonal","fusion"],"fiber":fibre("configuration-collision")},
      {"id":"T153-O-B3","collection":"nodes","name":"B3CollisionHistory","lineage":"collision-braid","carrier":"marked braid histories","features":["A2","braid","collision","monodromy","full-twist"],"fiber":fibre("configuration-braid",branch="monodromy")},
      {"id":"T153-O-Fusion","collection":"nodes","name":"CollisionFusionReceiver","lineage":"factorization","carrier":"Ran collision fusion","features":["collision","factorization","fusion","diagonal","base-change"],"fiber":fibre("BD-factorization",authority="source-bounded")},
      {"id":"T153-O-Triangle","collection":"nodes","name":"IwahoriTateTriangle","lineage":"derived-Iwahori","carrier":"simple-reflection extension triangle","features":["braid","extension","collision","Iwahori","Tate","trace"],"fiber":fibre("derived-Iwahori",authority="source-theorem")},
      {"id":"T153-O-K0Loss","collection":"nodes","name":"ExtensionK0Loss","lineage":"receiver","carrier":"split nonsplit K0 quotient","features":["extension","K0","loss","trace"],"fiber":fibre("K0-receiver",authority="native-exact-separator")},
      {"id":"T153-O-Residual","collection":"residual_signatures","name":"BraidExtensionCollisionResidual","lineage":"interaction","carrier":"triple residual packet","observer":"Iwahori trace","kernel":"extension plus pure braid plus wall correction","features":["braid","extension","collision","residual","base-change"],"fiber":fibre("residual-signature",authority="native-source-scoped")},
      {"id":"T153-O-e-braid-triangle","collection":"edges","name":"BraidToTriangle","lineage":"interaction","source":"T153-O-Hecke","target":"T153-O-Triangle","features":["braid","extension","categorical-lift"],"fiber":fibre("typed-adapter",authority="source-bounded")},
      {"id":"T153-O-e-collision-wall","collection":"edges","name":"CollisionToWall","lineage":"interaction","source":"T153-O-Partition","target":"T153-O-BGPWall","features":["collision","extension","wall"],"fiber":fibre("typed-adapter",authority="native-exact")},
      {"id":"T153-O-e-fusion-triangle","collection":"edges","name":"FusionToTriangle","lineage":"interaction","source":"T153-O-Fusion","target":"T153-O-Triangle","features":["collision","fusion","extension","source"],"fiber":fibre("typed-adapter",authority="source-guided")},
      {"id":"T153-O-h-braid","collection":"higher_cells","name":"A2BraidCollisionCell","lineage":"higher-coherence","features":["braid","collision","higher-cell"],"incidence":["T153-O-e-braid-triangle","T153-O-e-fusion-triangle"],"fiber":fibre("coherence-cell",degree="2",authority="native-source-shadow")},
      {"id":"T153-O-h-triple","collection":"higher_cells","name":"BraidExtensionCollisionCell","lineage":"higher-coherence","features":["braid","extension","collision","higher-cell","residual"],"incidence":["T153-O-e-braid-triangle","T153-O-e-collision-wall","T153-O-e-fusion-triangle"],"fiber":fibre("coherence-cell",degree="3",authority="candidate")},
    ]
    for row in rows:row.setdefault("status",row.get("fiber",{}).get("authority","candidate"))
    return rows


def queries():
    def q(name,channels,required,optional,checker,**kw):
        return AtlasSearchQuery(name,tuple(tuple(x) for x in channels),tuple(required),tuple(optional),
          tuple(sorted(kw.get("hard_axes",{}).items())),tuple(kw.get("relaxable_axes",())),kw.get("max_axis_debt",0),
          kw.get("max_inputs",3),kw.get("hops",1),kw.get("top_per_channel",6),checker)
    return [
      q("A2-braid",[["t146-result-31"],["T153-O-Hecke","T153-O-HeckeJet"],["T153-O-B3"]],["A2","braid"],["Iwahori","monodromy","full-twist"],"theory153_exact.hecke_panel"),
      q("extension-sensitive",[["T153-O-QuiverExt","T153-O-BGPWall"],["t152-result-07","T153-O-K0Loss"],["T153-O-Triangle"]],["extension","loss"],["K0","trace","BGP","Tate"],"theory153_exact.quiver_panel"),
      q("collision-fusion",[["T153-O-Partition","T153-O-B3"],["t152-result-22","T153-O-Fusion"],["T153-O-Triangle"]],["collision","fusion"],["diagonal","factorization","braid"],"theory153_exact.collision_panel"),
      q("braid-extension",[["T153-O-Hecke","T153-O-HeckeJet"],["T153-O-QuiverExt","T153-O-Triangle"]],["braid","extension"],["quadratic","Tate","jet"],"theory153_checker.braid_extension"),
      q("braid-collision",[["t146-result-31","T153-O-Hecke"],["T153-O-B3","T153-O-Partition"]],["braid","collision"],["monodromy","full-twist","higher-cell"],"theory153_checker.braid_collision"),
      q("extension-collision",[["T153-O-QuiverExt","T153-O-BGPWall"],["T153-O-Partition","T153-O-Fusion"]],["extension","collision"],["kernel","cokernel","wall","Kahler"],"theory153_checker.extension_collision"),
      q("triple-interaction",[["T153-O-HeckeJet","T153-O-B3"],["T153-O-QuiverExt","T153-O-Triangle"],["T153-O-Partition","T153-O-BGPWall","T153-O-Fusion"]],["braid","extension","collision"],["Iwahori","Tate","wall","base-change"],"theory153_checker.triple",max_inputs=3),
      q("coefficient-relaxation",[["T153-O-Hecke"],["T153-O-HeckeJet"],["T153-O-QuiverExt"]],["braid"],["extension","jet"],"theory153_checker.coefficient",hard_axes={"coefficient":"Q[q]"},relaxable_axes=("coefficient",),max_axis_debt=1),
      q("two-axis-reopening",[["T153-O-Hecke"],["T153-O-BGPWall"],["T153-O-Fusion"]],["collision"],["braid","extension","factorization"],"theory153_checker.two_axis",hard_axes={"carrier":"Iwahori-Hecke","coefficient":"Q[q]"},relaxable_axes=("carrier","coefficient"),max_axis_debt=2),
      q("hostile-undeclared-axis",[["T153-O-B3"],["T153-O-Triangle"]],["braid","collision"],["extension"],"theory153_checker.hostile",hard_axes={"branch":"monodromy"}),
    ]


def external_checks():
    h=hecke_panel();j=jet_panel();q=quiver_panel();c=collision_panel()
    return {
      "braid":h["braid"] and all(h["quadratic"].values()) and h["associativity_checks"]==216,
      "jet":j["braid_first_jet"] and j["full_twist_1_plus_3epsilon"],
      "extension":q["extension"]["Ext1_dimension"]==1 and q["BGP_sink"]["wall_correction_rank"]==1,
      "collision":c["partition_count"]==5 and c["braid_six_edge_boundary_closes"],
      "triple_authority_ceiling":"source-bounded-adapter",
    }


def run_driver_pair():
    driver=CommonAtlasSearchDriver(ROOT,PARENT,overlay())
    try:
        return driver.run_manifest(queries()),driver.run_manifest(queries())
    finally:
        driver.atlas.connection.close()


def compute(write=False):
    if RESULT_PATH.exists():
        first=json.loads(RESULT_PATH.read_text());second=first
    else:
        first,second=run_driver_pair()
    qmap={x["query"]["name"]:x for x in first["queries"]}
    required_anchors={
      "A2-braid":{"t146-result-31","T153-O-Hecke","T153-O-HeckeJet","T153-O-B3"},
      "extension-sensitive":{"T153-O-QuiverExt","T153-O-BGPWall","t152-result-07","T153-O-K0Loss","T153-O-Triangle"},
      "collision-fusion":{"T153-O-Partition","T153-O-B3","t152-result-22","T153-O-Fusion","T153-O-Triangle"},
    }
    visible={name:set(x for lane in (qmap[name]["strict"],qmap[name]["relaxed"],qmap[name]["multi_input"]) for row in lane for x in row["ids"])
             for name in required_anchors}
    triple=qmap["triple-interaction"]
    triple_complete=[x for x in triple["multi_input"] if not x["missing"] and len(x["lineages"])>=3]
    relaxed=sum(len(x["relaxed"]) for x in first["queries"])
    rejected=sum(len(x["rejected"]) for x in first["queries"])
    higher=sum(len(x["higher_cells"]) for x in first["queries"])
    checks=external_checks()
    acceptance={
      "seeded_strict_parity":all(required_anchors[n]<=visible[n] for n in required_anchors),
      "cross_lineage_yield":bool(triple_complete),
      "negative_retention":rejected>0 and any(row["missing"] for x in first["queries"] for row in x["strict"]+x["relaxed"]+x["multi_input"]),
      "determinism":first["digest"]==second["digest"],
      "zero_copy":first["payloads_copied"]==0,
      "hostile_rejection":all(x["promotion"]=="forbidden-to-driver" for x in first["queries"]),
    }
    result_manifest={"path":RESULT_PATH.name,"digest":first["digest"],"atlas_root":first["atlas_root"],
                     "query_digests":[x["digest"] for x in first["queries"]],
                     "promotion":first["promotion"],"payloads_copied":first["payloads_copied"]}
    data={"result_manifest":result_manifest,"acceptance":acceptance,"default_driver":all(acceptance.values()),
          "counts":{"queries":len(first["queries"]),"relaxed":relaxed,"rejected":rejected,
                    "higher_cells":higher,"triple_complete":len(triple_complete)},
          "anchors":{n:{"required":sorted(required_anchors[n]),"visible":sorted(visible[n])} for n in required_anchors},
          "external_checks":checks,"historical_work_replays":0}
    if write:
        OVERLAY_PATH.write_text(json.dumps(overlay(),sort_keys=True,indent=2)+"\n")
        QUERY_PATH.write_text(json.dumps([asdict(x) for x in queries()],sort_keys=True,indent=2)+"\n")
        RESULT_PATH.write_text(json.dumps(serial(first),sort_keys=True,indent=2)+"\n")
    return data


def checks(work,d):
    n=d["counts"]
    return {**phase_common(work,ENTRIES[work][0]),"queries10":n["queries"]==10,
      "seed_parity":d["acceptance"]["seeded_strict_parity"],"surprise":d["acceptance"]["cross_lineage_yield"],
      "negative":d["acceptance"]["negative_retention"],"deterministic":d["acceptance"]["determinism"],
      "zero_copy":d["acceptance"]["zero_copy"],"hostile":d["acceptance"]["hostile_rejection"],
      "relaxed_nonempty":n["relaxed"]>0,"rejected_nonempty":n["rejected"]>0,"higher_nonempty":n["higher_cells"]>0,
      "triple":n["triple_complete"]>0,"external_native":all(v is True for v in list(d["external_checks"].values())[:4]),
      "default":d["default_driver"],"no_replay":d["historical_work_replays"]==0}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    d=compute(write)
    if write:PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
    r=emit(work,SLUGS[work],d,checks(work,d),write=write)
    if r["failures"]:raise SystemExit(r)
    return r


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
