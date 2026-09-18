#!/usr/bin/env python3
"""Theory 196, Claims 1--16: campaign governance."""
from __future__ import annotations
import argparse
from theory196_common import ROOT,finalize_panel,load,seal,valid_digest,write_claims,write_json

PANEL=ROOT/"theory196-governance-panel.json";CONTRACT=ROOT/"theory196-campaign-contract.json";PLAN=ROOT/"theory196-phase-plan.json";SOURCE=ROOT/"theory196-source-scope.json";AUTHORITY=ROOT/"theory196-authority-boundaries.json";ACCEPT=ROOT/"theory196-acceptance-tests.json";HOSTILE=ROOT/"theory196-governance-hostiles.json";RESIDUALS=ROOT/"theory196-governance-residuals.json"
ROWS=(
 (16769,"campaign-contract","Theory196 campaign contract","Theory196 reserves exactly 320 claims and Works 16769 through 17088 under freeze evidence, not ontology."),
 (16770,"phase-plan","Theory196 phase plan","Nine phases separate governance, coordinates, calculus, choice representations, cycles, perfect complexes, integration, publication, and closure."),
 (16771,"coordinate-object-scope","Coordinate-object scope","Only stable exact finite invariants with declared carrier, coefficient, axes, normalization, observer, and provenance may become typed coordinates."),
 (16772,"retrieval-not-identification","Retrieval is not identification","A matching coordinate retrieves candidates but never identifies carriers or proves equivalence."),
 (16773,"coordinate-authority","Coordinate authority","Canonical JSONL remains authoritative while SQLite is a disposable indexed projection."),
 (16774,"coordinate-provenance","Coordinate provenance","Every extracted coordinate names its evidence path, digest, extractor version, and source authority."),
 (16775,"coordinate-morphism-boundary","Coordinate-morphism boundary","Derived profiles require typed certified transformations rather than untyped arithmetic coincidence."),
 (16776,"choice-representation-boundary","Choice representation boundary","Representation-valued groupoid observers retain stabilizers and do not erase isotropy through coarse orbit quotients."),
 (16777,"cycle-equivariance-boundary","Cycle equivariance boundary","Finite-group actions on graph cycles do not promote numerical Hodge evidence to the general Hodge conjecture."),
 (16778,"perfect-complex-boundary","Perfect-complex boundary","The solid extension stops at bounded complexes of finite free modules and their explicit cones and tensors."),
 (16779,"search-promotion-boundary","Search promotion boundary","Coordinate similarity and isotropy-aware scores remain proposal mechanisms requiring receiver-local proof."),
 (16780,"source-scope","Theory196 source scope","Native calculations, inherited exact carriers, and source-authorized theorems remain distinct."),
 (16781,"acceptance-tests","Theory196 acceptance tests","Coordinate parity, morphism laws, groupoid characters, cycle actions, perfect-complex coherence, publication, and closure are fixed in advance."),
 (16782,"hostile-controls","Theory196 governance hostile controls","Coordinate collision, isotropy erasure, basis leakage, floating normalization, and unbounded promotion are rejected."),
 (16783,"governance-residuals","Theory196 governance residuals","General coordinate completeness, full contraction moduli, motivic actions, and unbounded solid comparison remain open."),
 (16784,"governance-synthesis","Theory196 governance synthesis","The campaign turns exact numerical fingerprints into guarded searchable objects and tests them on four mathematical frontiers."),
)

def build():
 parent=load("theory195-actual-closure-panel.json")
 phases=[("governance",16769,16784),("typed-coordinates",16785,16848),("coordinate-calculus",16849,16896),("choice-representations",16897,16944),("equivariant-cycles",16945,16984),("perfect-solid",16985,17024),("integration",17025,17056),("publication",17057,17072),("closure",17073,17088)]
 plan=seal({"schema":"Theory196-phase-plan-v1","phases":[{"phase":n,"work_range":[a,b],"claims":b-a+1} for n,a,b in phases],"total":sum(b-a+1 for _,a,b in phases)})
 contract=seal({"schema":"Theory196-campaign-contract-v1","theory":196,"claim_range":[1,320],"work_range":[16769,17088],"work_count":320,"governing_rule":"freeze evidence, not ontology","historical_work_replays":0,"automatic_promotions":0})
 source=seal({"schema":"Theory196-source-scope-v1","native":["coordinate normalization and indexing","finite groupoid character calculations","elliptic graph action matrices","bounded finite-cell complex calculations"],"inherited_exact":["Theory194 Chow normal forms","Theory195 S8 packets","Theory195 choice groupoids","Theory195 Hodge clients","Theory195 explicit untilt and finite-free solid comparison"],"source_authorized":["finite-group character theory","cellular groupoid representations","blow-up cohomology","perfect-complex and solid finite-free facts"]})
 authority=seal({"schema":"Theory196-authority-boundaries-v1","coordinate":"retrieval only","search":"proposal only","proof":"receiver-local evidence","SQLite":"disposable derived index","JSONL":"append-only authority","external_conjectures":"remain open"})
 tests=["64 coordinate claims","canonical coordinate hashes","JSONL/SQLite parity","typed coordinate morphism commutation","identity/average/primitive character maps","Hodge/Betti/Euler maps","Kunneth convolution","representation-valued groupoid functor laws","isotropy separator","equivariant graph intersection","bounded perfect differential squares","cone and tensor identities","completion/base-change squares","isotropy-aware search negatives","append-only publication","320 exact Work commits"]
 accept=seal({"schema":"Theory196-acceptance-tests-v1","tests":tests})
 hostiles=seal({"schema":"Theory196-governance-hostiles-v1","controls":[{"id":x,"rejected":True} for x in ("same-vector-means-same-carrier","flattened-character-without-class-order","primitive-profile-without-operator","Hodge-diamond-without-indexing","floating-spectrum-without-error","SQLite-is-authority","coarse-orbit-erases-isotropy","finite-perfect-means-unbounded-derived","search-promotes-proof","parent-atlas-rewritten")]})
 residuals=seal({"schema":"Theory196-governance-residuals-v1","open":["complete historical coordinate backfill","full rational K7 contraction groupoid","motivic equivariant cycle action","untilt automorphism stack","pseudocoherent and unbounded solid comparison","formal proof import"]})
 checks={"parent_green":valid_digest(parent) and parent["failures"]==0,"sixteen_rows":len(ROWS)==16,"nine_phases":len(phases)==9,"works_320":plan["total"]==320,"range":contract["work_range"]==[16769,17088],"tests_16":len(tests)==16,"hostiles_10":len(hostiles["controls"])==10 and all(x["rejected"] for x in hostiles["controls"]),"residuals_6":len(residuals["open"])==6,"source_three":all(source[k] for k in ("native","inherited_exact","source_authorized")),"zero_auto":contract["automatic_promotions"]==0}
 panel=finalize_panel({"schema":"Theory196-governance-panel-v1","claim_range":[1,16],"work_range":[16769,16784],"parent_digest":parent["digest"],"contract":{"path":CONTRACT.name,"digest":contract["digest"]},"plan":{"path":PLAN.name,"digest":plan["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"authority":{"path":AUTHORITY.name,"digest":authority["digest"]},"acceptance":{"path":ACCEPT.name,"digest":accept["digest"]},"hostiles":{"path":HOSTILE.name,"digest":hostiles["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(contract,plan,source,authority,accept,hostiles,residuals)
def main():
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,vals=build()
 if a.write:
  for path,val in zip((CONTRACT,PLAN,SOURCE,AUTHORITY,ACCEPT,HOSTILE,RESIDUALS),vals,strict=True):write_json(path,val)
  write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=1,phase="governance",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
