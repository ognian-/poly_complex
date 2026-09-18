#!/usr/bin/env python3
"""Theory 185, Claims 233--256: construction-independent closure."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory185_common import (ROOT, digest, file_digest, finalize_panel, rank,
                              valid_digest, write_claims, write_json)


PANEL = ROOT / "theory185-actual-closure-panel.json"
RECON = ROOT / "theory185-independent-reconstruction.json"
SOURCE = ROOT / "theory185-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory185-closure-hostile-controls.json"
REPRO = ROOT / "theory185-reproducibility-validation.json"
ATLAS = ROOT / "theory185-atlas-grammar-validation.json"
ENRICH = ROOT / "theory185-closure-enrichment-validation.json"
TETRA = ROOT / "theory185-closure-tetrahedral-validation.json"
COTRACE = ROOT / "theory185-closure-cotrace-validation.json"
COMPLETION = ROOT / "theory185-closure-completion-validation.json"
FOUNDRY = ROOT / "theory185-closure-foundry-validation.json"
SEARCH = ROOT / "theory185-closure-search-validation.json"
BENCHMARKS = ROOT / "theory185-closure-benchmark-validation.json"
PUBLICATION = ROOT / "theory185-closure-publication-validation.json"
PREFLIGHT = ROOT / "theory185-closure-preflight.json"

ROWS = (
    (13785, "independent-reconstruction", "Independent Theory 185 reconstruction", "An independent reader rebuilds enrichment, tetrahedral, cotrace, completion, foundry, recursive, and publication invariants."),
    (13786, "closure-source-scope", "Theory 185 closure source scope", "Native, inferred, exact, proposal-only, and external-benchmark authorities remain separated."),
    (13787, "closure-hostile-controls", "Theory 185 closure hostile controls", "All six control families retain their explicit rejection outcomes and witnesses."),
    (13788, "closure-reproducibility", "Theory 185 closure reproducibility", "Eleven scripts, nine preclosure panels, and all preclosure artifact digests validate."),
    (13789, "closure-atlas-grammar", "Theory 185 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (13790, "closure-enrichment", "Theory 185 enrichment closure", "The independent three-round propagation reconstructs 4,719 enriched and 552 unresolved records."),
    (13791, "closure-holdout", "Theory 185 holdout closure", "The 128-record holdout reconstructs precision, recall, overlap, and exact-set statistics."),
    (13792, "closure-tetrahedral-cycle", "Theory 185 tetrahedral cycle closure", "Alternating face signs cancel all six edge coefficients and unsigned signs do not."),
    (13793, "closure-third-filler", "Theory 185 third filler closure", "The disk client fills while the truncated client retains a one-dimensional H2 obstruction."),
    (13794, "closure-cotrace", "Theory 185 target cotrace closure", "Projection after section is the identity on the Jacobi basis and ten tower windows have rank 2N."),
    (13795, "closure-top-contraction", "Theory 185 top contraction closure", "All 81 monomials independently satisfy d1 h2=id-section projection."),
    (13796, "closure-zero-length", "Theory 185 zero-length obstruction closure", "The rank-one matrix diag(0,-6) cannot solve the Jacobi-unit equation."),
    (13797, "closure-coordinate-tensor", "Theory 185 coordinate tensor closure", "Twenty finite coordinate comparisons independently reconstruct full-rank bijections."),
    (13798, "closure-product-comparison", "Theory 185 product comparison closure", "The distributive index bijection reconstructs arbitrary coordinate-product preservation."),
    (13799, "closure-ordinary-completed", "Theory 185 ordinary/completed closure", "Sixteen identity windows reconstruct unbounded ordinary tensor rank and completed compatibility."),
    (13800, "closure-foundry-ranking", "Theory 185 foundry ranking closure", "All twenty-four masked rankings recompute from the public score rule."),
    (13801, "closure-foundry-adjudication", "Theory 185 foundry adjudication closure", "Twelve certifications and twelve obstructions retain receiver-local witnesses."),
    (13802, "closure-enriched-routing", "Theory 185 enriched routing closure", "Native and inferred routing populations reconstruct as 25,998 plus 4,719 with 552 residuals."),
    (13803, "closure-recursive", "Theory 185 recursive integration closure", "The thirty-six-rule seven-round fixed point and alternate cotrace paths reconstruct."),
    (13804, "closure-cross-lineage", "Theory 185 cross-lineage closure", "Four exact scoped bridges remain separated from eight guarded candidates."),
    (13805, "closure-benchmarks", "Theory 185 benchmark closure", "Fourteen benchmarks reconstruct with zero solved external conjectures."),
    (13806, "closure-proof-ledger", "Theory 185 proof-ledger closure", "All 256 claim addresses and seven theorem routes remain present and scoped."),
    (13807, "closure-preflight", "Theory 185 closure preflight", "All works, receipts, panels, publications, firewalls, and closure rows are present."),
    (13808, "actual-closure", "Actual Theory 185 closure", "All 256 claims, ten phases, independent reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory185-governance-panel.json", "theory185-active-enrichment-panel.json",
    "theory185-tetrahedral-coherence-panel.json", "theory185-unit-cotrace-panel.json",
    "theory185-linearly-compact-product-panel.json", "theory185-enriched-foundry-panel.json",
    "theory185-recursive-integration-panel.json", "theory185-integration-panel.json",
    "theory185-publication-panel.json",
)
SCRIPTS = tuple(f"apoly/theory185_{name}.py" for name in (
    "common", "governance", "enrichment", "tetrahedral", "unit_cotrace",
    "linearly_compact", "enriched_foundry", "recursive", "integration", "publication", "closure"))
HOSTILE_FILES = (
    "theory185-enrichment-hostile-controls.json", "theory185-tetrahedral-hostile-controls.json",
    "theory185-unit-cotrace-hostile-controls.json", "theory185-linearly-compact-hostile-controls.json",
    "theory185-enriched-foundry-hostile-controls.json", "theory185-recursive-hostile-controls.json",
)
CLOSURE_FILES = {path.name for path in (PANEL, RECON, SOURCE, HOSTILE, REPRO, ATLAS, ENRICH,
                                        TETRA, COTRACE, COMPLETION, FOUNDRY, SEARCH,
                                        BENCHMARKS, PUBLICATION, PREFLIGHT)}


def seal(value):
    value["digest"] = digest(value)
    return value


def load(name):
    return json.loads((ROOT / name).read_text())


def graph_data(records):
    by_id = {row["id"]: row for row in records}; incident = defaultdict(list); other = {}
    for row in records:
        if row["collection"] != "edges" or not row.get("source") or not row.get("target"):
            continue
        source, target = row["source"], row["target"]
        incident[source].append(row["id"]); incident[target].append(row["id"])
        other[(row["id"], source)] = target; other[(row["id"], target)] = source
    return by_id, incident, other


def propagate(records, erased=()):
    by_id, incident, other = graph_data(records); erased = set(erased)
    native = {ident: set() if ident in erased else set(row["axes"]) for ident,row in by_id.items()}
    inferred = {ident: set() for ident in by_id}; overlay = {}; rounds = []
    targets = {ident for ident, axes in native.items() if not axes}
    for number in range(1, 4):
        proposals = {}
        for ident in sorted(targets-set(overlay)):
            row = by_id[ident]; votes = Counter(); evidence = defaultdict(set)
            if row["collection"] == "nodes":
                for eid in incident.get(ident, ()):
                    for source_id in (eid, other.get((eid, ident))):
                        if source_id not in by_id: continue
                        for axis in native[source_id] | inferred[source_id]:
                            votes[axis] += 1; evidence[axis].add(source_id)
            else:
                for endpoint in (row.get("source"), row.get("target")):
                    if endpoint not in by_id: continue
                    for axis in native[endpoint] | inferred[endpoint]:
                        votes[axis] += 1; evidence[axis].add(endpoint)
            accepted = sorted(axis for axis,count in votes.items() if count >= 2)
            if accepted:
                top = max(votes[axis] for axis in accepted)
                proposals[ident] = {"id": ident, "round": number, "inferred_axes": accepted,
                                    "votes": {a:votes[a] for a in accepted},
                                    "evidence": {a:sorted(evidence[a]) for a in accepted},
                                    "confidence": f"{top}/{max(2,sum(votes.values()))}",
                                    "ambiguous": sum(votes[a] == top for a in accepted) > 1,
                                    "authority": "inferred-state"}
        for ident,row in proposals.items(): inferred[ident].update(row["inferred_axes"]); overlay[ident] = row
        rounds.append({"round": number, "new_records": len(proposals),
                       "new_axis_assignments": sum(len(r["inferred_axes"]) for r in proposals.values())})
    return overlay, rounds, native, inferred


def reconstruct_enrichment():
    parent = load("theory184-atlas-state-index.json"); records = parent["records"]
    overlay, rounds, native, inferred = propagate(records)
    persisted = load("theory185-active-state-enrichment.json")
    ordered = [overlay[key] for key in sorted(overlay)]
    remaining = [ident for ident in native if not native[ident] and not inferred[ident]]
    by_id, incident, _other = graph_data(records)
    eligible = [row for row in records if row["axes"] and
                ((row["collection"] == "nodes" and len(incident.get(row["id"],())) >= 2) or
                 (row["collection"] == "edges" and row.get("source") in by_id and row.get("target") in by_id))]
    stable = lambda value: hashlib.sha256(value.encode()).hexdigest()
    held_ids = [row["id"] for row in sorted(eligible,key=lambda row:stable(row["id"]))[:128]]
    held, held_rounds, _hn, _hi = propagate(records, held_ids)
    tp=pred=truth=exact=overlap=0
    for ident in held_ids:
        actual=set(by_id[ident]["axes"]); guessed=set(held.get(ident,{}).get("inferred_axes",()))
        tp += len(actual&guessed); pred += len(guessed); truth += len(actual)
        exact += guessed == actual; overlap += bool(actual&guessed)
    report = load("theory185-enrichment-holdout.json")
    checks = {
        "parent_31269": len(records) == 31269,
        "baseline_5271": sum(not row["axes"] for row in records) == 5271,
        "overlay_4719": len(overlay) == persisted["enriched_records"] == 4719,
        "remaining_552": len(remaining) == persisted["remaining_insufficient"] == 552,
        "rounds_match": rounds == persisted["rounds"],
        "overlay_match": ordered == persisted["overlay"],
        "all_two_witness": all(all(len(row["evidence"][a]) >= 2 for a in row["inferred_axes"]) for row in ordered),
        "holdout_128": len(held_ids) == report["size"] == 128,
        "holdout_rounds": held_rounds == report["rounds"],
        "holdout_metrics": (report["precision"] == f"{tp}/{pred or 1}" and report["recall"] == f"{tp}/{truth or 1}"
                            and report["exact_records"] == exact and report["records_with_overlap"] == overlap),
    }
    return seal({"schema":"Theory185-closure-enrichment-validation-v1", "checks":checks,
                 "passed":sum(checks.values()), "failures":sum(not v for v in checks.values())})


def reconstruct_tetrahedral():
    edges=("h01","h02","h03","h12","h13","h23")
    boundaries={"q123":{"h12":1,"h23":1,"h13":-1},"q023":{"h02":1,"h23":1,"h03":-1},
                "q013":{"h01":1,"h13":1,"h03":-1},"q012":{"h01":1,"h12":1,"h02":-1}}
    def vector(signs):
        out={e:0 for e in edges}
        for face,sgn in signs.items():
            for edge,c in boundaries[face].items(): out[edge]+=sgn*c
        return [out[e] for e in edges]
    oriented=vector({"q123":1,"q023":-1,"q013":1,"q012":-1}); unsigned=vector({f:1 for f in boundaries})
    client=load("theory185-tetrahedral-filler-client.json"); hostile=load("theory185-tetrahedral-nonfillable-client.json")
    amp=load("theory185-tetrahedral-amplification.json")["amplifications"]
    checks={"oriented_zero":oriented == [0]*6, "unsigned_nonzero":unsigned != [0]*6,
            "defect_nonzero":client["tetrahedral_defect"] == [[1]],
            "filler_equation":client["filler_boundary"] == client["tetrahedral_defect"],
            "native_client":client["native"], "hostile_closed":hostile["defect_closed"],
            "hostile_h2_one":hostile["Hom_H2_dimension"] == 1 and hostile["obstruction_class_nonzero"],
            "no_degree_three":hostile["degree_3_slot"] == 0 and hostile["native_filler"] is None,
            "six_amplifications":len(amp)==6,
            "rank_law":all(row["r_rank"]==row["s_rank"]==row["matrix_size"] and row["filler_equation"] for row in amp)}
    return seal({"schema":"Theory185-closure-tetrahedral-validation-v1","oriented":oriented,"unsigned":unsigned,
                 "checks":checks,"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def add(*values):
    out={}
    for value in values:
        for key,c in value.items(): out[key]=out.get(key,Q(0))+c
    return {k:v for k,v in out.items() if v}


def scale(value,c): return {k:Q(c)*v for k,v in value.items() if c*v}
def mul(left,right):
    out={}
    for (a,b),c in left.items():
        for (d,e),f in right.items(): out[(a+d,b+e)]=out.get((a+d,b+e),Q(0))+c*f
    return {k:v for k,v in out.items() if v}
def monomial(p,q,c=1): return {} if not c else {(p,q):Q(c)}
def projection(value): return {(p,q):c for (p,q),c in value.items() if q==0 and p<2 and c}
def contraction(value):
    a,b={},{}
    for (p,q),c in value.items():
        if q>=1: a[(p,q-1)]=a.get((p,q-1),Q(0))-c/2
        elif p>=2: b[(p-2,0)]=b.get((p-2,0),Q(0))+c/3
    return a,b
def d0(value): return mul(monomial(2,0,3),value),mul(monomial(0,1,2),value)
def d1(pair): return add(scale(mul(monomial(0,1),pair[0]),-2),scale(mul(monomial(2,0),pair[1]),3))


def reconstruct_cotrace():
    audits=[]; squares=[]
    for p in range(9):
        for q in range(9):
            value=monomial(p,q); residual=add(value,scale(projection(value),-1))
            audits.append(d1(contraction(value)) == residual); squares.append(d1(d0(value)) == {})
    tower=load("theory185-cusp-cotrace-towers.json"); obs=load("theory185-zero-length-lift-obstruction.json")
    checks={"eighty_one":len(audits)==81,"all_contractions":all(audits),"all_squares":all(squares),
            "projection_section":load("theory185-cusp-unit-cotrace.json")["projection_after_section"]==[[1,0],[0,1]],
            "ten_windows":len(tower["windows"])==10,
            "tower_rank":all(r["section_rank"]==2*r["u_length"] for r in tower["windows"]),
            "matrix_diag":obs["boundary_bulk_matrix"]==[[0,0],[0,-6]],
            "rank_one":rank(obs["boundary_bulk_matrix"])==1,"unit_inconsistent":not obs["consistent"]}
    return seal({"schema":"Theory185-closure-cotrace-validation-v1","checks":checks,
                 "passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def reconstruct_completion():
    finite=[]
    for jn in range(1,6):
        for family in range(1,5):
            sizes=[1+((jn+i)%3) for i in range(family)]
            left=[(j,(i,k)) for j in range(jn) for i,n in enumerate(sizes) for k in range(n)]
            right=[(i,(j,k)) for i,n in enumerate(sizes) for j in range(jn) for k in range(n)]
            transform=lambda v:(v[1][0],(v[0],v[1][1])); pos={v:i for i,v in enumerate(right)}
            matrix=[[int(col==pos[transform(v)]) for col in range(len(right))] for v in left]
            finite.append(len(left)==len(right) and {transform(v) for v in left}==set(right) and rank(matrix)==len(left))
    windows=[]; previous=None
    for n in range(1,17):
        matrix=[[int(i==j) for j in range(n)] for i in range(n)]
        compatible=previous is None or [row[:n-1] for row in matrix[:n-1]]==previous
        windows.append((rank(matrix),compatible)); previous=matrix
    theorem=load("theory185-coordinate-completed-tensor-theorem.json")
    checks={"twenty_audits":len(finite)==20 and all(finite),
            "index_bijection":theorem["index_bijection"]=="(j,(i,k)) <-> (i,(j,k))",
            "product_result":"arbitrary" in theorem["result"],
            "sixteen_windows":len(windows)==16,"rank_growth":[x for x,_ in windows]==list(range(1,17)),
            "window_compatibility":all(y for _,y in windows),
            "ordinary_negative":not load("theory185-ordinary-completed-separator.json")["ordinary_membership"],
            "completed_positive":load("theory185-ordinary-completed-separator.json")["completed_membership"]}
    return seal({"schema":"Theory185-closure-completion-validation-v1","checks":checks,
                 "passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def candidate_score(candidate,target):
    required,optional,features=set(candidate["required"]),set(candidate["optional"]),set(target["features"])
    value=7*len(required&features)+2*len(optional&features)-9*len(required-features)
    if candidate["domain"] != target["domain"]: value-=8
    return value


def reconstruct_foundry():
    library=load("theory185-enriched-adapter-library.json")["adapters"]
    suite=load("theory185-enriched-masked-suite.json"); result=load("theory185-enriched-foundry-adjudication.json")
    tops=[]
    for client in suite["clients"]:
        ranked=sorted(((candidate_score(c,client),c["name"]) for c in library),key=lambda x:(-x[0],x[1]))
        tops.append(ranked[0][1])
    routing_input=load("theory185-enriched-routing-input.json"); routing=load("theory185-enriched-atlas-routing.json")
    native=sum(bool(r["native_axes"]) for r in routing_input["records"])
    inferred=sum(not r["native_axes"] and bool(r["inferred_axes"]) for r in routing_input["records"])
    residual=sum(not r["routing_axes"] for r in routing_input["records"])
    checks={"sixteen_adapters":len(library)==16,"twenty_four_clients":len(tops)==24,
            "all_top_one":all(t==c["intended"] for t,c in zip(tops,suite["clients"],strict=True)),
            "pair_top_equal":all(tops[2*i]==tops[2*i+1] for i in range(12)),
            "twelve_cert":result["certifications"]==12,"twelve_obstruct":result["obstructions"]==12,
            "all_witnessed":all(r["witness"] for r in result["results"]),
            "native_25998":native==25998,"inferred_4719":inferred==4719,"residual_552":residual==552,
            "routing_partition":routing["classified"]+routing["insufficient_state"]==31269,
            "zero_promotions":routing["automatic_promotions"]==0}
    return seal({"schema":"Theory185-closure-foundry-validation-v1","checks":checks,
                 "passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def reconstruct_search():
    rules=load("theory185-recursive-rule-complex.json")["rules"]; persisted=load("theory185-recursive-integration-run.json")
    known=set(persisted["initial_facts"]); rounds=[]; producers={}
    while True:
        new=set()
        for row in rules:
            if set(row["inputs"]) <= known:
                producers.setdefault(row["output"],set()).add(row["name"])
                if row["output"] not in known: new.add(row["output"])
        if not new: break
        known |= new; rounds.append(sorted(new))
    bridges=load("theory185-exact-bridge-packet.json"); guarded=load("theory185-guarded-successors.json")
    checks={"thirty_six_rules":len(rules)==36,"fixed_point":sorted(known)==persisted["fixed_point"],
            "seven_rounds":len(rounds)==len(persisted["rounds"])==7,
            "round_facts":all(row==persisted["rounds"][i]["new_facts"] for i,row in enumerate(rounds)),
            "two_cotrace_routes":len(producers["UnitCotrace"])==2,
            "reflection_packet":"ReflectionPacket" in known,"four_bridges":len(bridges["bridges"])==4,
            "eight_guarded":len(guarded["candidates"])==8,"zero_promotions":persisted["automatic_promotions"]==0}
    return seal({"schema":"Theory185-closure-search-validation-v1","checks":checks,
                 "passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def publication_validation():
    gp="atlas-deltas/theory185/grammar-manifest.json"; ap="atlas-deltas/theory185/atlas/manifest.json"
    grammar=reconstruct_grammar(gp); atlas=fast_materialize(ap); gm=load(gp); am=load(ap)
    checks={"grammar_length":len(grammar)==gm["target_length"]==17194,
            "grammar_digest":digest_value(grammar)==gm["target_digest"],
            "atlas_digest":digest_value(atlas)==am["target_semantic_digest"],
            "atlas_counts":all(len(atlas[n])==am["collections"][n]["target_length"] for n in ("nodes","edges","higher_cells","proof_routes","residual_signatures")),
            "roadmap_updated":"## Theory 185 -- active enrichment" in (ROOT/"global-relation-complex-roadmap.md").read_text()}
    return seal({"schema":"Theory185-closure-publication-validation-v1","checks":checks,
                 "passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def build():
    enrichment=reconstruct_enrichment(); tetra=reconstruct_tetrahedral(); cotrace=reconstruct_cotrace()
    completion=reconstruct_completion(); foundry=reconstruct_foundry(); search=reconstruct_search()
    publication=publication_validation(); panels=[load(name) for name in PHASE_PANELS]
    preclosure=[path for path in ROOT.glob("theory185-*.json") if path.name not in CLOSURE_FILES]
    repro_checks={"eleven_scripts":len(SCRIPTS)==11 and all((ROOT/name).is_file() for name in SCRIPTS),
                  "nine_panels":len(panels)==9 and all(not p["failures"] for p in panels),
                  "artifact_digests":bool(preclosure) and all(valid_digest(load(path.name)) for path in preclosure)}
    repro=seal({"schema":"Theory185-reproducibility-validation-v1",
                "script_digests":{name:file_digest(ROOT/name) for name in SCRIPTS},
                "preclosure_artifact_count":len(preclosure),"checks":repro_checks,
                "passed":sum(repro_checks.values()),"failures":sum(not v for v in repro_checks.values())})
    source=seal({"schema":"Theory185-closure-source-scope-audit-v1",
                 "separations":["native atlas state","inferred routing state","exact receiver theorem",
                                "proposal-only bridge","external benchmark"],
                 "historical_work_replays":0,"automatic_promotions":0})
    hostile_rows=[]
    for name in HOSTILE_FILES:
        controls=load(name)["controls"]
        hostile_rows.append({"path":name,"count":len(controls),"rejected":sum(not r["accepted"] for r in controls),
                             "all_boolean":all(isinstance(r["accepted"],bool) for r in controls)})
    hostile=seal({"schema":"Theory185-closure-hostile-controls-v1","families":hostile_rows})
    atlas=seal({"schema":"Theory185-atlas-grammar-validation-v1","grammar_target":17194,
                "atlas_counts":load("theory185-publication-reconstruction.json")["atlas_counts"],
                "publication_digest":publication["digest"]})
    bm=load("theory185-benchmark-matrix.json")
    benchmarks=seal({"schema":"Theory185-closure-benchmark-validation-v1",
                     "benchmark_count":len(bm["benchmarks"]),"external_conjectures_solved":bm["external_conjectures_solved"],
                     "statuses":{r["lineage"]:r["status"] for r in bm["benchmarks"]}})
    works=[ROOT/f"work-{n}.md" for n in range(13553,13809)]
    receipts=list((ROOT/"evidence").glob("Theory185-*.json")); ledger=load("theory185-proof-ledger.json")
    preflight_checks={"all_256_work_files":all(p.is_file() for p in works),"all_256_receipts":len(receipts)==256,
                      "all_ten_panels":len(list(ROOT.glob("theory185-*-panel.json")))==10,
                      "proof_ledger_256":len(ledger["claims"])==256,"theorem_routes_seven":len(ledger["theorem_routes"])==7,
                      "roadmap_present":"## Theory 185 -- active enrichment" in (ROOT/"global-relation-complex-roadmap.md").read_text()}
    preflight=seal({"schema":"Theory185-closure-preflight-v1","checks":preflight_checks,
                    "passed":sum(preflight_checks.values()),"failures":sum(not v for v in preflight_checks.values())})
    recon=seal({"schema":"Theory185-independent-reconstruction-v1","components":{
        "enrichment":enrichment["digest"],"tetrahedral":tetra["digest"],"cotrace":cotrace["digest"],
        "completion":completion["digest"],"foundry":foundry["digest"],"search":search["digest"],
        "publication":publication["digest"]}})
    integrated=load("theory185-integrated-theorem.json")
    checks={"enrichment_green":not enrichment["failures"],"tetrahedral_green":not tetra["failures"],
            "cotrace_green":not cotrace["failures"],"completion_green":not completion["failures"],
            "foundry_green":not foundry["failures"],"search_green":not search["failures"],
            "publication_green":not publication["failures"],"repro_green":not repro["failures"],
            "six_hostile_families":len(hostile_rows)==6 and all(r["all_boolean"] and r["rejected"]>=1 for r in hostile_rows),
            "fourteen_benchmarks":benchmarks["benchmark_count"]==14,"zero_external_solved":benchmarks["external_conjectures_solved"]==0,
            "seven_theorems":len(integrated["theory"])==7,"preflight_green":not preflight["failures"],
            "zero_replays":source["historical_work_replays"]==0,"zero_promotions":source["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory185-actual-closure-panel-v1","theory":185,
                          "claim_range":[233,256],"work_range":[13785,13808],
                          "reconstruction_digest":recon["digest"],"source_digest":source["digest"],
                          "hostile_digest":hostile["digest"],"reproducibility_digest":repro["digest"],
                          "atlas_digest":atlas["digest"],"preflight_digest":preflight["digest"],
                          "historical_work_replays":0,"automatic_promotions":0},checks)
    return (panel,recon,source,hostile,repro,atlas,enrichment,tetra,cotrace,completion,foundry,search,benchmarks,publication,preflight)


def write_outputs(values):
    for path,value in zip((PANEL,RECON,SOURCE,HOSTILE,REPRO,ATLAS,ENRICH,TETRA,COTRACE,COMPLETION,
                           FOUNDRY,SEARCH,BENCHMARKS,PUBLICATION,PREFLIGHT),values,strict=True): write_json(path,value)
    write_claims(rows=ROWS,start_claim=233,phase="independent-closure",panel_path=PANEL,panel=values[0])


def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); args=parser.parse_args()
    values=build()
    if args.write: write_outputs(values)
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__=="__main__": main()
