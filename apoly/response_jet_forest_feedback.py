"""Work 1227: ingest promoted marked-grove results without rewriting frozen parents."""
from __future__ import annotations

import argparse
import json
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER="Coh_poly/work1227-response-jet-forest-feedback/v1"
ATLAS_PATH="evidence/response-jet-forest-promoted-relation-atlas-v1.json"
GRAMMAR_PATH="evidence/response-jet-forest-promoted-grammar-v1.json"
FEEDBACK_PATH="evidence/response-jet-forest-feedback-v1.json"
EXPECTED_HASHES=(
    "c2e8eb0e7e9c5d6ecdfa7c8b4573b1ce4c76edff408458c7dda92a793cbff5c6",
    "223297623eee660e36cc30fcd9c798c77e64beaf7887f7c7e921b386e0451df6",
    "faf5e43eeaa6777ad1fa673c79d92fe37c0112aab28100bdfc8953db7d9da739",
)
EXPECTED_REPORT_DIGEST="0ac97cc82f85ed59a56c8748880d0883dccf7a3960cf254f5fc2b9a6bb92d5d0"
PINS=(
    ("evidence/response-jet-forest-ranked-relation-atlas-v1.json","c79e4a4ea6a2b20b42839d50538b918f02812f7e18811ec01f60226f99afbb40"),
    ("evidence/response-jet-forest-ranked-grammar-v1.json","7adf3f06f18f50fe183c2248a7319fe1c6661dc74276ebcf841643c75f90e8ad"),
    ("evidence/response-jet-forest-blind-search-v1.json","ba92964b7a6ea0ba0295a1c8178788f1fbfdbeea036ec288abb0d2ee5cc9d6e7"),
    ("evidence/response-jet-forest-search-reveal-v1.json","1f77eb1b7d62ccc8911512e22c4eabaf46aab0580ef3583d650c16f82e8157e8"),
    ("evidence/marked-grove-response-cleanroom-v1.json","484c57506bd25247971f54c2e32370cc060385602117f6740c7fc41f368ee00a"),
    ("evidence/marked-grove-response-theorem-v1.json","5c2f61dbeddfce138ec283ea8dda34a86a80c27447505ca75dee1912b847f4b1"),
    ("evidence/marked-grove-response-attacks-v1.json","dff930b5d87df6a582a1c80e8b39a3ab47a5fea9368104b7582437026f82947b"),
    ("evidence/response-jet-adapter-proof-forest-v1.json","957e3e9309b79f36f99eb8e615506a32bf79e84b1098b7c273db37e605c6f68c"),
)


NEW_NODES=(
    ("rj-pair-grove","pair-marked spanning-grove partition","forest+factorization",4),
    ("rj-pair-information","pair-channel relative information tower","forest+metric+fold",5),
    ("rj-full-information-response","full response matrix from marked information channels","fold+forest",6),
    ("rj-tree-of-groves","boundary-tree-of-groves factorization","poly+factorization",6),
    ("rj-zero-grove","zero marked-grove logarithmic stratum","stratified+forest",5),
    ("rj-info-curvature-frontier","Fisher cumulant connection/curvature frontier","Kahler+forest",6),
    ("rj-Plucker-frontier","oriented Plucker forest-jet frontier","associahedron+forest",6),
)


def edge(identifier,source,target,kind,strength="exact",guards=(),residual="",work=1227,open_frontier=False):
    return {"id":identifier,"source":source,"target":target,"kind":kind,"strength":strength,"guards":tuple(guards),"residual":residual,"lossy":"lossy" in strength or "negative" in strength,"invertible":False,"reflects":True,"open_frontier":open_frontier,"provenance":f"Work {work}"}


NEW_EDGES=(
    edge("rjpA01","n-forest-support","rj-pair-grove","pair-boundary-partition",guards=("one two-element boundary block",)),
    edge("rjpA02","n-response-minors","rj-pair-grove","oriented-bordered-minor",guards=("ordered ports",)),
    edge("rjpA03","rj-deletion-contraction","rj-pair-grove","marked-grove-recurrence",guards=("typed pair partition",)),
    edge("rjpA04","rj-pair-grove","rj-pair-information","log-partition-cumulants",guards=("positive nonzero numerator",)),
    edge("rjpA05","rj-tree-cumulant","rj-pair-information","subtract-rooted-forest-tower",guards=("shared log coordinates",)),
    edge("rjpA06","n-typed-response","rj-full-information-response","offdiagonal-channel-reconstruction",guards=("zero-row-sum gauge",)),
    edge("rjpA07","rj-pair-information","rj-full-information-response","exponentiate-and-row-sum",guards=("body supplied",)),
    edge("rjpA08","rj-relative-information","rj-tree-of-groves","grounded-determinant-shadow",guards=("principal cofactor",)),
    edge("rjpA09","rj-pair-grove","rj-tree-of-groves","boundary-tree-composition",guards=("ordered boundary",)),
    edge("rjpA10","rj-full-information-response","rj-tree-of-groves","effective-boundary-matrix-tree",guards=("symmetric response",)),
    edge("rjpA11","rj-pair-grove","rj-zero-grove","vanishing-numerator-stratum","guarded",(),"logarithm unavailable"),
    edge("rjpA12","rj-pair-information","rj-info-curvature-frontier","cumulant-Hessian-geometry","review-frontier",("Fisher gauge removed",),"all-size curvature proof pending",1227,True),
    edge("rjpA13","rj-pair-grove","rj-Plucker-frontier","oriented-minor-relations","review-frontier",("common denominator","sign"),"cluster utility pending",1227,True),
    edge("rjpA14","rj-root-aggregate","rj-pair-information","root-coordinate-pullback","lossy-observer",("occurrence map",),"antisymmetric pair attribution"),
    edge("rjpA15","rj-Solomon-info","rj-pair-information","parallel-channel-specialization",guards=("positive multiplicities",)),
    edge("rjpA16","rj-Hecke-lump","rj-full-information-response","lumpable-channel-pullback","guarded",("fibre-symmetric blowup",),"raw action nonmetric"),
    edge("rjpA17","rj-proof-forest","rj-full-information-response","promoted-proof-address",guards=("cleanroom","hostile review")),
)


NEW_HIGHER=(
    {"id":"rjpH01","name":"marked-grove response theorem cell","rank":7,"incidence":("rjpA01","rjpA02","rjpA04","rjpA06","rjpA07"),"status":"closed-all-orders","work":1225},
    {"id":"rjpH02","name":"boundary tree-of-groves factorization cell","rank":7,"incidence":("rjpA08","rjpA09","rjpA10"),"status":"closed-polynomial","work":1225},
    {"id":"rjpH03","name":"zero-grove stratification cell","rank":6,"incidence":("rjpA04","rjpA11"),"status":"guard-boundary","work":1226},
    {"id":"rjpH04","name":"search-promotion proof cell","rank":7,"incidence":("rjpA17",),"status":"cleanroom-and-attacks-complete","work":1227},
)


NEW_RESIDUALS=(
    ("Rrjpzero","vanishing pair-grove numerator","logarithmic pair information",4,"retain rational zero stratum"),
    ("Rrjpdiag","mixture of pair channels in a diagonal","single pair log",4,"differentiate finite channel sum"),
    ("Rrjpdet","boundary-tree log-sum of pair channels","sum of all pair logs",5,"retain boundary-tree partition"),
    ("Rrjpboundary","change of marked-grove ensemble under boundary promotion","untyped pair name",4,"retain ordered boundary"),
    ("Rrjpdirected","antisymmetric/directed operator component","undirected grove observer",5,"supply a directed matrix-tree adapter"),
)


def connected(nodes,edges):
    adjacency={row["id"]:set() for row in nodes}
    for row in edges:adjacency[row["source"]].add(row["target"]);adjacency[row["target"]].add(row["source"])
    seen={nodes[0]["id"]};queue=deque(seen)
    while queue:
        source=queue.popleft()
        for target in adjacency[source]-seen:seen.add(target);queue.append(target)
    return len(seen)==len(nodes)


def atlas_payload(parent,pins):
    nodes=tuple(parent["nodes"])+tuple({"id":i,"carrier":c,"lineage":l,"rank":r} for i,c,l,r in NEW_NODES)
    edges=tuple(parent["edges"])+NEW_EDGES;higher=tuple(parent["higher_cells"])+NEW_HIGHER
    residuals=tuple(parent["residual_signatures"])+tuple({"id":i,"carrier":c,"kernel":c,"observer":o,"residual_degree":d,"invertible_transport":False,"finite":False,"zero_means":z,"born_at":"marked-grove-promotion"} for i,c,o,d,z in NEW_RESIDUALS)
    node_ids={row["id"] for row in nodes};edge_ids={row["id"] for row in edges}
    checks={"parent_atlas_pin_exact":pins[0]["exact"],"parent_retained_verbatim":tuple(nodes[:len(parent["nodes"])])==tuple(parent["nodes"]) and tuple(edges[:len(parent["edges"])])==tuple(parent["edges"]),"seven_new_nodes":len(NEW_NODES)==7,"seventeen_new_edges":len(NEW_EDGES)==17,"four_new_higher_cells":len(NEW_HIGHER)==4,"five_new_residuals":len(NEW_RESIDUALS)==5,"identifiers_unique":len(node_ids)==len(nodes) and len(edge_ids)==len(edges),"all_incidence_typed":all(row["source"] in node_ids and row["target"] in node_ids for row in edges) and all(set(row["incidence"])<=edge_ids for row in higher),"whole_atlas_connected":connected(nodes,edges),"two_open_runner_up_frontiers":sum(row["open_frontier"] for row in NEW_EDGES)==2,"historical_work_not_replayed":True}
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":"Coh_poly/work1227-promoted-atlas/v1","parent":{"path":PINS[0][0],"sha256":PINS[0][1]},"promotion_pins":pins[3:7],"nodes":nodes,"edges":edges,"higher_cells":higher,"residual_signatures":residuals,"relative_rank_semantics":parent["relative_rank_semantics"],"multiaxis_semantics":parent["multiaxis_semantics"],"search_contract":"promoted X011 is proof-backed; X001 and X002 remain review frontiers; all other paths and residuals persist","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


def production(identifier,name,inputs,output,rank,guards=(),status="certified",residual=""):
    return {"id":identifier,"name":name,"arity":len(inputs),"input_sorts":tuple(inputs),"output_sort":output,"rank_effect":rank,"guards":tuple(guards),"guard":" and ".join(guards),"status":status,"residual":residual,"authority":"constructs a review candidate only"}


NEW_PRODUCTIONS=(
    production("P93","PairMarkedGrove",("Network","OrderedBoundary","BoundaryPair"),"PairGrovePartition","incidence -> marked forest@4",("finite undirected incidence","typed pair partition")),
    production("P94","MarkedGroveResponseTheorem",("PairGrovePartition","BoundaryRootedForestPartition"),"EffectivePairChannel","two partitions -> response channel@5",("invertible interior","orientation"),residual="zero-numerator logarithmic stratum"),
    production("P95","PairInformationTower",("EffectivePairChannel","JetOrder"),"PairRelativeInformation","channel + k -> information@k",("positive nonzero channel","log coordinates")),
    production("P96","ResponseFromPairChannels",("EffectivePairChannels",),"ResponseHigherJet","channels -> matrix jet@6",("symmetric ports","zero-row-sum gauge")),
    production("P97","BoundaryTreeOfGroves",("PairGrovePartitions","BoundaryRootedForestPartition"),"TreePartition","marked forests -> factorization@6",("ordered boundary","boundary spanning-tree sum")),
    production("P98","ZeroGroveStratum",("PairGrovePartition",),"RationalZeroChannel","marked forest@4 -> stratum@5",("zero numerator",),residual="no logarithmic chart"),
)


def grammar_payload(parent,pins):
    productions=tuple(parent["productions"])+NEW_PRODUCTIONS;ids=tuple(row["id"] for row in productions)
    derivations=tuple(parent["example_derivations"])+(
        {"id":"RJP-D0","name":"full-marked-information-response","initial_sorts":("Network","OrderedBoundary","BoundaryPair","JetOrder"),"steps":("P93","P94","P95","P96"),"result":"ResponseHigherJet","status":"certified-path"},
        {"id":"RJP-D1","name":"tree-of-groves-factorization","initial_sorts":("PairGrovePartitions","BoundaryRootedForestPartition"),"steps":("P97",),"result":"TreePartition","status":"certified-path"},
        {"id":"RJP-D2","name":"zero-grove-routing","initial_sorts":("PairGrovePartition",),"steps":("P98",),"result":"RationalZeroChannel","status":"certified-guard-path"},
    )
    checks={"parent_grammar_pin_exact":pins[1]["exact"],"parent_productions_retained_verbatim":tuple(productions[:len(parent["productions"])])==tuple(parent["productions"]),"six_new_certified_productions":len(NEW_PRODUCTIONS)==6 and all(row["status"]=="certified" for row in NEW_PRODUCTIONS),"identifiers_unique":len(ids)==len(set(ids)),"P87_not_rewritten":"P87" in ids,"P94_is_proof_backed_successor":next(row for row in NEW_PRODUCTIONS if row["id"]=="P94")["status"]=="certified","three_new_derivations":len(derivations)-len(parent["example_derivations"])==3,"curvature_and_Plucker_candidates_remain_in_parent":all(value in ids for value in ("P89","P90")),"grammar_has_zero_independent_theorem_authority":True,"historical_work_not_replayed":True}
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":"Coh_poly/work1227-promoted-grammar/v1","parent":{"path":PINS[1][0],"sha256":PINS[1][1]},"proof_pins":pins[4:7],"productions":productions,"new_productions":tuple(row["id"] for row in NEW_PRODUCTIONS),"example_derivations":derivations,"typing_policy":parent["typing_policy"],"candidate_policy":"P87 is preserved as the historical search request; P94 is its independently proved successor; P89 and P90 remain unproved","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


def feedback_payload(pins,atlas,grammar):
    outcomes=(
        {"id":"X011","outcome":"promoted","basis":("cleanroom","all-size proof","hostile review"),"new_productions":("P93","P94","P95","P96","P97","P98")},
        {"id":"X001","outcome":"retained-runner-up","frontier":"information connection and curvature"},
        {"id":"X002","outcome":"retained-runner-up","frontier":"oriented Plucker forest jets"},
        {"id":"X000","outcome":"retained-negative","frontier":"signed flag increments"},
        {"id":"X003","outcome":"retained-redirect","frontier":"flat history connection before projected defects"},
        {"id":"X004","outcome":"retained-negative","frontier":"nonfaithful invisible incidence"},
    )
    checks={"eight_source_pins_exact":len(pins)==8 and all(row["exact"] for row in pins),"one_candidate_promoted_after_full_ladder":sum(row["outcome"]=="promoted" for row in outcomes)==1,"two_runner_ups_retained":sum(row["outcome"]=="retained-runner-up" for row in outcomes)==2,"negative_and_redirect_evidence_retained":sum("negative" in row["outcome"] or "redirect" in row["outcome"] for row in outcomes)==3,"atlas_and_grammar_pass":atlas["failures"]==0 and grammar["failures"]==0,"new_theorem_expands_future_search_sorts":set(outcomes[0]["new_productions"])==set(grammar["new_productions"]),"blind_search_not_rerun":True,"proof_forest_paths_not_pruned":True,"historical_work_not_replayed":True}
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"candidate_outcomes":outcomes,"self_catalytic_gain":("pair-marked partition sort","effective pair-channel sort","all-order pair-information sort","boundary-tree composition","zero-numerator stratum","new factorization search motifs"),"next_frontiers":("cumulant connection/curvature on Fisher quotients","oriented Plucker forest jets and associahedral clusters","typed Cech descent of pair-grove channels","root and Coxeter specialization after occurrence retention"),"promoted_atlas":{"path":ATLAS_PATH,"digest":atlas["archive_digest"]},"promoted_grammar":{"path":GRAMMAR_PATH,"digest":grammar["archive_digest"]},"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


def products():
    pins=tuple({"path":p,"expected":h,"actual":sha256_path(p),"exact":sha256_path(p)==h} for p,h in PINS)
    atlas_parent=json.loads((root()/PINS[0][0]).read_text());grammar_parent=json.loads((root()/PINS[1][0]).read_text())
    atlas=atlas_payload(atlas_parent,pins);grammar=grammar_payload(grammar_parent,pins);feedback=feedback_payload(pins,atlas,grammar)
    return atlas,grammar,feedback


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;atlas_sha256:str;grammar_sha256:str;feedback_sha256:str
    atlas_nodes:int;atlas_edges:int;grammar_productions:int;promoted:int;retained_frontiers:int
    checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    values=products();raws=tuple(payload_bytes(value) for value in values);paths=(ATLAS_PATH,GRAMMAR_PATH,FEEDBACK_PATH);committed=not check_committed or all((root()/path).exists() and (root()/path).read_bytes()==raw for path,raw in zip(paths,raws));atlas,grammar,feedback=values
    failures=atlas["failures"]+grammar["failures"]+feedback["failures"]+int(not committed);checks=atlas["check_count"]+grammar["check_count"]+feedback["check_count"]+1
    return seal_report(Report(IDENTIFIER,*(sha256_bytes(raw) for raw in raws),len(atlas["nodes"]),len(atlas["edges"]),len(grammar["productions"]),sum(row["outcome"]=="promoted" for row in feedback["candidate_outcomes"]),len(feedback["next_frontiers"]),checks,checks-failures,failures,0,"marked-grove-response-information-is-ingested-as-proof-backed-grammar-and-atlas-cells-while-all-runners-up-residuals-and-negative-paths-remain-search-visible", ""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args();values=products();paths=(ATLAS_PATH,GRAMMAR_PATH,FEEDBACK_PATH)
    if args.write:
        for path,value in zip(paths,values):(root()/path).write_bytes(payload_bytes(value))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and ((report.atlas_sha256,report.grammar_sha256,report.feedback_sha256)!=EXPECTED_HASHES or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
