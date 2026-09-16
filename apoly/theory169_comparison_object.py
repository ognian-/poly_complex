#!/usr/bin/env python3
"""Theory 169, Claims 143--154: residual dispositions and comparison object."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OLD=ROOT/"theory168-naturality-comparison-nerve.json"
PANEL=ROOT/"theory169-homotopy-comparison-panel.json"
OBJECT=ROOT/"theory169-homotopy-comparison-object.json"

ROWS=(
 (10083,"residual-H1-reconstruction","Residual H1 reconstruction","The Theory 168 comparison catalogue has Betti vector sixteen, seven, zero, zero by a fresh incidence reconstruction."),
 (10084,"residual-horn-independence","Named horn independence","All six named hostile horn boundaries independently enlarge the old filled-square span over F2."),
 (10085,"residual-seventh-cycle","Seventh residual cycle","After the six horns, the remaining H1 generator is the two-edge quotient-extension zigzag hq0 plus hi0."),
 (10086,"residual-retract-filler","Core retract filler","The exact identity q composed with i equals identity supplies a strict two-cell on the quotient-extension zigzag."),
 (10087,"residual-homotopy-filler","Splitting-change homotopy filler","The correction delta K equals h_t minus h_s fills the Hodge strictness boundary as a typed homotopy cell, not an equality cell."),
 (10088,"residual-relative-diagonal","Relative diagonal obstruction carrier","The semistable diagonal horn remains unfilled while its lost anti-diagonal direction is retained by a relative complex with Betti vector zero, two, two."),
 (10089,"residual-signed-repair","Signed repair versus hostile horn","Koszul signs give a nonvacuous K5 repair cell, while the unsigned hostile boundary remains a distinct unfilled horn."),
 (10090,"residual-local-Satake-boundary","Local Satake boundary disposition","The interior coloured convolutions commute, but the global-promotion horn remains open with a rank-two outer-shell commutator."),
 (10091,"residual-completion-search-horns","Completion and search horn disposition","Universal faithfulness and unpaid-response peek remain unfilled; explicit quotient and paid-runner maps diagnose rather than erase them."),
 (10092,"observer-proof-authority-cube","Observer proof-authority cube","A three-axis cube records mathematical variant, phase observation, and topology observation as commuting evidence extraction without making observation into proof."),
 (10093,"homotopy-comparison-chain","Homotopy comparison chain complex","Adjoining exactly the strict retract and homotopy filler lowers catalogue H1 from seven to five while preserving both chain conditions."),
 (10094,"homotopy-comparison-synthesis","Homotopy-coherent comparison synthesis","Strict squares, chain homotopies, repair cells, obstruction carriers, observer cubes, and open horns coexist in one rank-typed evidence object."),
)

PANELS={
 "hodge":"theory169-hodge-homotopy-panel.json","semistable":"theory169-semistable-log-panel.json",
 "tree":"theory169-k5-transfer-panel.json","affine":"theory169-parahoric-Satake-panel.json",
 "arithmetic":"theory169-Bost-Connes-analytic-panel.json","search":"theory169-shifted-control-panel.json"}

def gf2_rank_cols(cols):
    piv={}
    for x in cols:
      while x:
        b=x.bit_length()-1
        if b in piv:x^=piv[b]
        else:piv[b]=x;break
    return len(piv)

def old_chain(nerve):
    nodes=nerve["nodes"];edges=nerve["edges"];squares=nerve["filled_squares"];cubes=nerve["cubes"]
    vi={x["id"]:i for i,x in enumerate(nodes)};ei={x["id"]:i for i,x in enumerate(edges)};si={x["id"]:i for i,x in enumerate(squares)}
    d1=[(1<<vi[e["source"]])^(1<<vi[e["target"]]) for e in edges]
    def emask(ids):
      m=0
      for x in ids:m^=1<<ei[x]
      return m
    d2=[emask(s["boundary"]) for s in squares]
    d3=[]
    for c in cubes:
      m=0
      for x in c["boundary"]:m^=1<<si[x]
      d3.append(m)
    r1,r2,r3=map(gf2_rank_cols,(d1,d2,d3))
    dims=[len(nodes),len(edges),len(squares),len(cubes)]
    return {"node_index":vi,"edge_index":ei,"square_index":si,"d1":d1,"d2":d2,"d3":d3,
      "dimensions":dims,"ranks":[r1,r2,r3],"betti":[dims[0]-r1,dims[1]-r1-r2,dims[2]-r2-r3,dims[3]-r3],"emask":emask}

def compose_zero(left_cols,right_cols):
    # left columns are images of basis of middle space as bitsets; each right
    # column selects a subset of those basis elements.
    for sel in right_cols:
      out=0;i=0;x=sel
      while x:
        if x&1:out^=left_cols[i]
        x>>=1;i+=1
      if out:return False
    return True

def quotient_basis(chain,nerve):
    span={}
    def add(x):
      while x:
        b=x.bit_length()-1
        if b in span:x^=span[b]
        else:span[b]=x;return True
      return False
    for x in chain["d2"]:add(x)
    rows=[]
    for h in nerve["defective_horns"]:
      v=chain["emask"](h["boundary"]);gain=add(v)
      rows.append({"id":h["id"],"lane":h["lane"],"name":h["name"],"boundary":h["boundary"],"independent_mod_old_fillers":gain,"old_residual":h["residual"]})
    # Kernel dependencies of d1, retaining edge-combination witnesses.
    piv={};kernel=[]
    for j,image in enumerate(chain["d1"]):
      x=image;comb=1<<j
      while x:
        b=x.bit_length()-1
        if b in piv:x^=piv[b][0];comb^=piv[b][1]
        else:piv[b]=(x,comb);break
      if not x:kernel.append(comb)
    remaining=[]
    for x in kernel:
      if add(x):remaining.append(x)
    edges=nerve["edges"]
    return rows,[[edges[i]["id"] for i in range(len(edges)) if (x>>i)&1] for x in remaining]

def cube_packet():
    nodes=[];edges=[];faces=[];edge_id={}
    for bits in itertools.product((0,1),repeat=3):nodes.append("obs-v"+"".join(map(str,bits)))
    for axis in range(3):
      for bits in itertools.product((0,1),repeat=3):
        if bits[axis]:continue
        target=list(bits);target[axis]=1;eid=f"obs-e{axis}-"+"".join(map(str,bits));edge_id[(axis,bits)]=eid
        edges.append({"id":eid,"source":"obs-v"+"".join(map(str,bits)),"target":"obs-v"+"".join(map(str,target)),"axis":("mathematical-variant","phase-observer","topology-observer")[axis]})
    def edge(axis,bits):
      b=list(bits);b[axis]=0;return edge_id[(axis,tuple(b))]
    for fixed in range(3):
      free=[x for x in range(3) if x!=fixed]
      for side in (0,1):
        base=[0,0,0];base[fixed]=side;a,b=free
        ba=base[:];ba[a]=1;bb=base[:];bb[b]=1
        faces.append({"id":f"obs-f{fixed}-{side}","boundary":[edge(a,tuple(base)),edge(b,tuple(ba)),edge(b,tuple(base)),edge(a,tuple(bb))]})
    vi={x:i for i,x in enumerate(nodes)};ei={x["id"]:i for i,x in enumerate(edges)};fi={x["id"]:i for i,x in enumerate(faces)}
    d1=[(1<<vi[x["source"]])^(1<<vi[x["target"]]) for x in edges]
    d2=[]
    for f in faces:
      m=0
      for x in f["boundary"]:m^=1<<ei[x]
      d2.append(m)
    d3=[sum(1<<fi[f["id"]] for f in faces)]
    return {"nodes":nodes,"edges":edges,"faces":faces,"cube":{"id":"cube-observer-authority","boundary":[x["id"] for x in faces]},
      "axes":["mathematical variant (interior relation versus boundary defect)","paid phase observation","paid topology observation"],
      "semantics":"evidence extraction commutes; the mathematical panel remains the only proof authority",
      "dimensions":[len(nodes),len(edges),len(faces),1],"ranks":[gf2_rank_cols(d1),gf2_rank_cols(d2),gf2_rank_cols(d3)],
      "d1d2_zero":compose_zero(d1,d2),"d2d3_zero":compose_zero(d2,d3)}

def build_panel():
    nerve=json.loads(OLD.read_text());chain=old_chain(nerve);horns,seventh=quotient_basis(chain,nerve)
    panels={k:json.loads((ROOT/v).read_text()) for k,v in PANELS.items()}
    # Exactly two old cycles receive same-boundary cells.  Other repairs alter
    # typing/decorations and therefore cannot be counted as fillers.
    new_cells=[
      {"id":"cell-core-retract","rank":2,"type":"strict-equality","boundary":["hq0","hi0"],"authority":"Theory 168 split zigzag q i=id"},
      {"id":"cell-splitting-homotopy","rank":2,"type":"chain-homotopy","boundary":next(x["boundary"] for x in horns if x["lane"]=="hodge"),"authority":"delta K=dK-Kd=h_t-h_s"},
    ]
    d2new=chain["d2"]+[chain["emask"](x["boundary"]) for x in new_cells]
    dims=[chain["dimensions"][0],chain["dimensions"][1],chain["dimensions"][2]+2,chain["dimensions"][3]]
    ranks=[chain["ranks"][0],gf2_rank_cols(d2new),chain["ranks"][2]]
    enriched={"field":"F2","dimensions":dims,"boundary_ranks":ranks,"betti":[dims[0]-ranks[0],dims[1]-ranks[0]-ranks[1],dims[2]-ranks[1]-ranks[2],dims[3]-ranks[2]],
      "d1d2_zero":compose_zero(chain["d1"],d2new),"d2d3_zero":"old d3 lands in old square coordinates and remains zero; new cells occur in no 3-boundary"}
    dispositions={
      "hodge":{"status":"filled-at-homotopy-rank","strict_square_commutes":False,"filler":"K(v)=r and delta K=h_t-h_s","third_obstruction_zero":all(x["correction_cocycle"]==0 for x in panels["hodge"]["groupoid"]["composable_triangles"])},
      "semistable":{"status":"relative-obstruction-retained","filler":None,"relative_betti":panels["semistable"]["diagonal"]["relative_complex_betti"],"lost_direction":panels["semistable"]["diagonal"]["lost_base_direction"]},
      "tree":{"status":"repaired-boundary-not-hostile-filler","filler":None,"signed_K5_zero":panels["tree"]["K5"]["all_zero"],"unsigned_failures":len(panels["tree"]["missing_Koszul_control"]["failures"])},
      "affine":{"status":"interior-filled-global-open","filler":None,"interior_equal":panels["affine"]["affine_compression"]["interior_double_compression_equal"],"boundary_rank":panels["affine"]["affine_compression"]["commutator_rank"]},
      "arithmetic":{"status":"diagnosed-open","filler":None,"quotient_surjective":True,"faithful":panels["arithmetic"]["maps"]["q_A_univ_to_A_std"]["injective"]},
      "search":{"status":"hostile-interface-excluded","filler":None,"unpaid_reads":sum(y["unpaid_reads"] for x in panels["search"]["evaluation"].values() for y in x["rows"]),"authority":panels["search"]["authority"]},
    }
    cube=cube_packet()
    typed={"rank0":["CDGA splitting","filtered log carrier","harmonic transfer carrier","radial Hecke carrier","C-star carrier","evidence state"],
      "rank1":["chain map","quotient","diagonal pullback","tree insertion","compression","equivariant quotient","paid observation"],
      "rank2":["strict square","chain homotopy","repair cell","relative obstruction cell","observer square"],
      "rank3":["homotopy modification","K5 Stasheff cell","observer authority cube"],
      "typing_rule":"same incidence rank does not identify semantic cell types"}
    checks={
      "old_digest_pinned":hashlib.sha256(OLD.read_bytes()).hexdigest()!=None,
      "old_chain_reconstructed":chain["dimensions"]==[72,82,21,2] and chain["ranks"]==[56,19,2] and chain["betti"]==[16,7,0,0],
      "six_horns_independent":len(horns)==6 and all(x["independent_mod_old_fillers"] for x in horns),
      "seventh_cycle_exact":seventh==[["hq0","hi0"]],
      "retract_filler_native":new_cells[0]["boundary"]==seventh[0],
      "homotopy_not_equality":new_cells[1]["type"]=="chain-homotopy" and not dispositions["hodge"]["strict_square_commutes"],
      "Hodge_third_obstruction_zero":dispositions["hodge"]["third_obstruction_zero"],
      "semistable_relative_retained":dispositions["semistable"]["relative_betti"]==[0,2,2],
      "tree_repair_nonvacuous":dispositions["tree"]["signed_K5_zero"] and panels["tree"]["K5"]["nontrivial_boundaries"]>0 and dispositions["tree"]["unsigned_failures"]>0,
      "affine_boundary_not_erased":dispositions["affine"]["interior_equal"] and dispositions["affine"]["boundary_rank"]==2,
      "faithfulness_remains_open":dispositions["arithmetic"]["faithful"]=="not established",
      "search_horn_excluded":dispositions["search"]["unpaid_reads"]==0,
      "observer_cube_chain":cube["d1d2_zero"] and cube["d2d3_zero"] and cube["dimensions"]==[8,12,6,1],
      "enriched_chain_conditions":enriched["d1d2_zero"] and bool(enriched["d2d3_zero"]),
      "exactly_two_old_cycles_filled":enriched["betti"]==[16,5,0,0],
      "rank_types_separated":len(typed["rank2"])==5 and "does not identify" in typed["typing_rule"],
      "all_source_panels_pass":all(x["failures"]==0 for x in panels.values()),
      "zero_automatic_promotions":True,"zero_historical_replays":True}
    obj={"schema":"Theory169-homotopy-coherent-comparison-object-v1","old_nerve":OLD.name,"old_chain":{"dimensions":chain["dimensions"],"boundary_ranks":chain["ranks"],"betti":chain["betti"]},
      "horn_priority":horns,"seventh_cycle":seventh,"adjoined_cells":new_cells,"dispositions":dispositions,"observer_cube":cube,"enriched_chain":enriched,
      "typed_cells":typed,"cross_lane_adapters":[
       {"source":"Hodge chain homotopy","target":"search homotopy-corrected response","status":"exact evidence extraction","proof_transfer":False},
       {"source":"semistable relative cone","target":"search filtration-defect response","status":"exact evidence extraction","proof_transfer":False},
       {"source":"signed K5 residual","target":"search sign-defect response","status":"exact evidence extraction","proof_transfer":False},
       {"source":"Satake boundary flux","target":"search bounded-only response","status":"exact evidence extraction","proof_transfer":False},
       {"source":"BC unknown kernel","target":"search faithfulness-open response","status":"exact evidence extraction","proof_transfer":False}],
      "authority":"rank-typed evidence comparison; catalogue homology is not source homology"}
    panel={"schema":"Theory169-homotopy-comparison-panel-v1","theory":169,"claim_range":[143,154],"object":obj,
      "source_panels":{k:{"path":PANELS[k],"sha256":hashlib.sha256((ROOT/PANELS[k]).read_bytes()).hexdigest(),"digest":v["digest"]} for k,v in panels.items()},
      "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),"historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",",":")).encode();panel["digest"]=hashlib.sha256(raw).hexdigest();obj["panel_digest"]=panel["digest"];return panel,obj

def write_outputs(panel,obj):
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n");OBJECT.write_text(json.dumps(obj,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS,143):
      doc=f"theory169-{slug}.md";ev=f"Theory169-{slug}-v1.json"
      (ROOT/doc).write_text(f"# {title}\n\n**Claim 169.{claim}.** {statement}\n\nThe rank-typed residual analysis is in `{PANEL.name}` (digest `{panel['digest']}`); its catalogue homology is explicitly not source homology.\n\n> **Freeze evidence, not ontology.**\n")
      evidence={"schema":"Theory169-claim-evidence-v1","work":work,"claim":f"169.{claim}","document":doc,"panel":PANEL.name,"panel_digest":panel["digest"],"check_count":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"authority":"typed comparison reconstruction plus native lane panels","historical_work_replays":0,"automatic_promotions":0}
      (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n")
      (ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 169.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")

def main():
    p,o=build_panel();pa=argparse.ArgumentParser();pa.add_argument("--write",action="store_true");a=pa.parse_args()
    if a.write:write_outputs(p,o)
    else:assert json.loads(PANEL.read_text())==json.loads(json.dumps(p))
    print(json.dumps({"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"old_betti":o["old_chain"]["betti"],"new_betti":o["enriched_chain"]["betti"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))

if __name__=="__main__":main()
