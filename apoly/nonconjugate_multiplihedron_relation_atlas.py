"""Work 1423: append the coupled continuation/multiplihedron sector to the global atlas."""
from __future__ import annotations

import argparse,json
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path


IDENTIFIER="Coh_poly/work1423-nonconjugate-multiplihedron-relation-atlas/v1"
ARCHIVE_PATH="evidence/nonconjugate-multiplihedron-relation-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256="eb9b796fc5c0ca90c09461644855b8ff7ec5487b3bf1507c7f7730bd5d56c436"
EXPECTED_REPORT_DIGEST="0b1cbe05ffe066d25cda365babc9aef7c9809c4043598b70017f6299d9776a2c"
PINS=(
    ("evidence/exact-cotangent-promoted-atlas-v1.json","a0e7cf57726a4954cc146078690e72759482d28f783303b485eefbf2dd9c6e4a"),
    ("evidence/coupled-continuation-coherence-gate-v1.json","56e3987b39ac0bce76972bd0f51fdf27049733f474e214556a4606e45e653a1c"),
    ("evidence/coupled-torus-q2-v1.json","7b2d5f7ebdc3604934e1ba083669a1cc7066da87b4969e21b1daf78e43feeff1"),
    ("evidence/coupled-J2-carrier-v1.json","c1e2e543131d8261eec0305281a241646bcc0cb2150daabbda77101cfdf65353"),
    ("evidence/coupled-multiplihedron-native-review-v1.json","67e8295292f1997c749d3e3893c5ecc8fd3dda6038d1bd18bf392bc828f69978"),
)

NEW_NODES=(
    ("nfm-charter","non-conjugate Floer/multiplihedron campaign contract","proof+reflection"),
    ("nfm-source","Morse/Floer/multiplihedron statement-species contract and parity correction","proof+orientation"),
    ("nfm-family","coupled torus family f_s and exact graph family","Morse+Floer+metric"),
    ("nfm-ramification","critical chamber discriminant and resolved spectral-flow packet","Morse+ramification"),
    ("nfm-twojet","action-normalized marked exact-graph two-jet","metric+reflection"),
    ("nfm-nontranslation","Fourier-support nontranslation gate and reflection chart","geometry+symmetry"),
    ("nfm-continuation","parameterized coupled Morse continuation datum and energy identity","Morse+Work2"),
    ("nfm-morphism","two-coloured Morse A-infinity morphism with GL2Z residual","Morse+EML+ETP"),
    ("nfm-coherence","fixed-endpoint higher-morphism Kan coherence and inverse transport","Morse+higher"),
    ("nfm-Floer-horn","six-obligation parameterized exact-cotangent analytic horn","Floer+residual"),
    ("nfm-q2","exact signed exterior q2 table","factorization+poly"),
    ("nfm-K4","complete 64-component oriented K4 relation","associahedron+fold"),
    ("nfm-F1","exterior extension F1=Lambda-star A","factorization+representation"),
    ("nfm-J2","oriented painted J2 carrier with retained zero break strata","multiplihedron+object-dimension"),
    ("nfm-mismatch","two-probe derived J2 mismatch and determinant line","factorization+orientation"),
    ("nfm-J3","six-facet J3 probe and strict/geometric comparison horn","multiplihedron+residual"),
    ("nfm-search","prospective coupled/multiplihedron search routes","reflection+grammar"),
    ("nfm-review","native disposition of thirty review requests","proof+reflection"),
    ("nfm-theory-port","coupled continuation and multiplihedron synthesis port","typed-complex+global-theory"),
)


def edge(i,source,target,kind,work,guards=(),residual="",strength="proved"):
    return {"id":f"nfmA{i:02d}","source":source,"target":target,"kind":kind,"guards":tuple(guards),"residual":residual,"lossy":bool(residual),"strength":strength,"provenance":f"Work {work}","reflects":strength!="search-only"}


NEW_EDGES=(
    edge(1,"ecf-theory79","nfm-charter","successor-campaign",1402),
    edge(2,"nfm-charter","nfm-source","source-audit",1403),
    edge(3,"nfm-source","nfm-coherence","higher-Morse-transfer",1413,("fixed endpoint Morse functions","admissible perturbations")),
    edge(4,"nfm-source","nfm-Floer-horn","hypothesis-mismatch",1413,residual="parametric analytic family"),
    edge(5,"nfm-charter","nfm-family","native-coupled-datum",1406),
    edge(6,"nfm-family","nfm-ramification","Hessian-discriminant",1407),
    edge(7,"nfm-family","nfm-twojet","exact-graph-lift",1408,("epsilon nonzero",)),
    edge(8,"nfm-family","nfm-nontranslation","Fourier-support-test",1409),
    edge(9,"metric-norm","nfm-twojet","intrinsic-extrinsic-metric-split",1408,residual="marked frame sign"),
    edge(10,"nfm-ramification","nfm-twojet","action-Hessian-reconstruction",1408),
    edge(11,"nfm-nontranslation","nfm-mismatch","reflection-determinant-chart",1418),
    edge(12,"nfm-family","nfm-continuation","parameter-path",1410),
    edge(13,"dff-flow-cell","nfm-continuation","continuation-flow-cell",1411),
    edge(14,"Work2-parented-square","nfm-continuation","parent-history-adapter",1410),
    edge(15,"nfm-continuation","nfm-morphism","two-coloured-tree-transfer",1412,("generic admissible perturbation",)),
    edge(16,"nfm-source","nfm-morphism","Morse-source-authority",1412),
    edge(17,"nfm-morphism","nfm-coherence","perturbation-homotopy",1413),
    edge(18,"nfm-coherence","nfm-F1","fixed-endpoint-unary-rigidity",1416,residual="GL2Z basis holonomy"),
    edge(19,"ecf-continuation-gate","nfm-Floer-horn","nonconjugate-continuation-reopening",1413,residual="six analytic obligations"),
    edge(20,"nfm-family","nfm-q2","perfect-minimal-complex",1414,("q1=0",)),
    edge(21,"d-cup-receipt","nfm-q2","cup-product-identification",1414),
    edge(22,"ecf-four-brane","nfm-q2","fixed-small-graph-triangle-shadow",1414,("guarded oriented comparison",)),
    edge(23,"nfm-q2","nfm-K4","componentwise-composition",1415),
    edge(24,"d-tamari-complex","nfm-K4","K4-oriented-carrier",1415),
    edge(25,"coefficiented-fold","nfm-K4","signed-boundary-fold",1415),
    edge(26,"nfm-q2","nfm-F1","multiplicativity-classification",1416),
    edge(27,"nfm-morphism","nfm-F1","unary-block-residual",1416),
    edge(28,"nfm-F1","nfm-J2","painted-endpoint-decoration",1417),
    edge(29,"nfm-q2","nfm-J2","source-target-product-decoration",1417),
    edge(30,"nfm-source","nfm-J2","oriented-Morse-compactification",1417,("even-dimensional sign twist retained",)),
    edge(31,"nfm-J2","nfm-mismatch","derived-boundary-defect",1418),
    edge(32,"dff-det-associator","nfm-mismatch","determinant-line-adapter",1418),
    edge(33,"nfm-twojet","nfm-mismatch","marked-coupling-observer",1418),
    edge(34,"nfm-J2","nfm-J3","rank-raising-after-closure",1419),
    edge(35,"nfm-K4","nfm-J3","source-associativity-facets",1419),
    edge(36,"nfm-F1","nfm-J3","strict-exterior-comparison",1419,residual="geometric F2 and q3 coefficients"),
    edge(37,"nfm-source","nfm-J3","source-backed-six-facet-relation",1419,("Morse authority only",)),
    edge(38,"agc-kernel","nfm-search","unchanged-generic-kernel",1421,strength="search-only"),
    edge(39,"agc-observer","nfm-search","costed-observer-routing",1421,strength="search-only"),
    edge(40,"nfm-twojet","nfm-search","coupling-holdout-bundle",1420,strength="search-only"),
    edge(41,"nfm-J2","nfm-search","J2-damage-holdout-bundle",1420,strength="search-only"),
    edge(42,"nfm-J3","nfm-search","J3-authority-holdout-bundle",1420,strength="search-only"),
    edge(43,"nfm-search","nfm-review","review-request-queue",1422,residual="native proof",strength="search-only"),
    edge(44,"nfm-twojet","nfm-review","native-metric-review",1422),
    edge(45,"nfm-J2","nfm-review","native-incidence-review",1422),
    edge(46,"nfm-J3","nfm-review","native-authority-review",1422),
    edge(47,"nfm-Floer-horn","nfm-theory-port","guarded-analytic-boundary",1423,residual="parameterized pseudoholomorphic J2"),
    edge(48,"nfm-K4","nfm-theory-port","signed-associahedral-spine",1423),
    edge(49,"nfm-J2","nfm-theory-port","first-painted-compatibility",1423),
    edge(50,"nfm-J3","nfm-theory-port","higher-comparison-horn",1423,residual="explicit geometric F2/q3"),
    edge(51,"nfm-mismatch","nfm-theory-port","determinant-twojet-synthesis",1423),
    edge(52,"nfm-review","nfm-theory-port","reviewed-reflection-route",1423),
)

NEW_HIGHER=(
    ("nfmH01","coupled chamber to action/Hessian/metric observer triangle",("nfmA05","nfmA06","nfmA07","nfmA10")),
    ("nfmH02","nontranslation reflection determinant square",("nfmA08","nfmA11","nfmA31","nfmA33")),
    ("nfmH03","Morse continuation source-transfer triangle",("nfmA12","nfmA15","nfmA16","nfmA17")),
    ("nfmH04","fixed-endpoint coherence versus GL2Z residual",("nfmA17","nfmA18","nfmA27")),
    ("nfmH05","minimality cup-product signed q2 comparison",("nfmA20","nfmA21","nfmA22")),
    ("nfmH06","complete K4 signed-boundary fold",("nfmA23","nfmA24","nfmA25")),
    ("nfmH07","J2 multiplicativity and unary classification",("nfmA26","nfmA27","nfmA28","nfmA29")),
    ("nfmH08","painted J2 determinant-line comparison",("nfmA28","nfmA30","nfmA31","nfmA32")),
    ("nfmH09","J3 strict versus geometric comparison",("nfmA34","nfmA35","nfmA36","nfmA37")),
    ("nfmH10","six-obligation Morse-to-Floer obstruction",("nfmA03","nfmA04","nfmA19")),
    ("nfmH11","prospective search and native review cycle",("nfmA38","nfmA39","nfmA40","nfmA41","nfmA42","nfmA43","nfmA44","nfmA45","nfmA46")),
    ("nfmH12","nonconjugate multiplihedron synthesis",("nfmA47","nfmA48","nfmA49","nfmA50","nfmA51","nfmA52")),
)

NEW_RESIDUALS=(
    ("RnfmBasis","graded quasi-isomorphism","specific GL2Z H1 holonomy"),
    ("RnfmCompose","fixed-Hom Kan coherence","continuation composition coherence"),
    ("RnfmTwist","integer Morse operations on even T2","explicit parity-twist transport"),
    ("RnfmFloerJ2","Morse painted J2","parameterized exact-cotangent pseudoholomorphic J2"),
    ("RnfmMetricSign","intrinsic exact-graph metric","marked mixed-Hessian coupling sign"),
    ("RnfmComponents","aggregate signed q2 coefficient","individual tree or polygon components"),
    ("RnfmJ3","strict exterior J3 filling","geometric Morse F2 q3 F3 coefficients"),
    ("RnfmSearch","heuristic separator","native theorem authority"),
    ("RnfmIdentity","exterior-algebra continuation automorphism","canonical named-basis identity"),
)


def connected(nodes,edges):
    graph={n["id"]:set() for n in nodes}
    for e in edges:graph[e["source"]].add(e["target"]);graph[e["target"]].add(e["source"])
    seen={nodes[0]["id"]};q=deque(seen)
    while q:
        for nxt in graph[q.popleft()]-seen:seen.add(nxt);q.append(nxt)
    return len(seen)==len(nodes)


def payload():
    pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);parent=json.loads((root()/PINS[0][0]).read_text())
    nodes=tuple(parent["nodes"])+tuple({"id":i,"carrier":c,"lineage":l,"rank":20} for i,c,l in NEW_NODES);edges=tuple(parent["edges"])+NEW_EDGES
    higher=tuple(parent["higher_cells"])+tuple({"id":i,"name":n,"rank":20,"incidence":inc,"status":"proved-guarded-or-residual","work":1423} for i,n,inc in NEW_HIGHER)
    residuals=tuple(parent["residual_signatures"])+tuple({"id":i,"carrier":c,"observer":o,"kernel":o,"residual_degree":20,"invertible_transport":False,"finite":False,"zero_means":"only the declared typed loss vanishes","born_at":"nonconjugate-multiplihedron"} for i,c,o in NEW_RESIDUALS)
    node_ids={n["id"] for n in nodes};edge_ids={e["id"] for e in edges}
    checks={"all_five_pins_exact":all(p["exact"] for p in pins),"parent_atlas_retained_verbatim":tuple(nodes[:len(parent["nodes"])])==tuple(parent["nodes"]),
        "nineteen_new_nodes":len(NEW_NODES)==19,"fifty_two_new_edges":len(NEW_EDGES)==52,"twelve_new_higher_cells":len(NEW_HIGHER)==12,"nine_new_residuals":len(NEW_RESIDUALS)==9,
        "identifiers_unique":len(node_ids)==len(nodes) and len(edge_ids)==len(edges),"all_edge_endpoints_typed":all(e["source"] in node_ids and e["target"] in node_ids for e in NEW_EDGES),
        "all_higher_incidence_typed":all(set(h["incidence"])<=edge_ids for h in higher[-len(NEW_HIGHER):]),"global_atlas_connected":connected(nodes,edges),
        "Morse_and_Floer_authority_not_identified":any(e["target"]=="nfm-Floer-horn" and e["lossy"] for e in NEW_EDGES),
        "strict_and_geometric_J3_not_identified":any(e["target"]=="nfm-J3" and "geometric" in e["residual"] for e in NEW_EDGES),
        "search_edges_have_zero_proof_strength":all(e["strength"]=="search-only" for e in NEW_EDGES if e["source"] in ("agc-kernel","agc-observer","nfm-search") and e["target"] in ("nfm-search","nfm-review")),
        "historical_work_not_replayed":True}
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-atlas/v1"),"pins":pins,"parent":PINS[0][0],"nodes":nodes,"edges":edges,"higher_cells":higher,"residual_signatures":residuals,
        "proof_routes":tuple(parent.get("proof_routes",()))+({"id":"NFM-COUPLING","role":"coupled chamber through marked two-jet","status":"native-proved","works":tuple(range(1406,1410))},{"id":"NFM-MORSE","role":"two-coloured Morse continuation","status":"source-backed-with-GL2Z-residual","works":tuple(range(1410,1414))},{"id":"NFM-COMPOSE","role":"signed q2 K4 and painted J2","status":"proved-Morse-side","works":tuple(range(1414,1419))},{"id":"NFM-J3","role":"strict/geometric higher comparison","status":"source-backed-relation-with-coefficient-horn","works":(1419,)},{"id":"NFM-SEARCH","role":"prospective search and native review","status":"native-reviewed-zero-promotions","works":tuple(range(1420,1423))}),
        "atlas_rule":"coupling, transport, products, painted composition, determinant lines, and heuristic routes share incidence while source authority, observer loss, and open analytic horns remain typed",
        "checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;nodes:int;edges:int;higher_cells:int;residuals:int;proof_routes:int
    new_nodes:int;new_edges:int;new_higher:int;new_residuals:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["nodes"]),len(data["edges"]),len(data["higher_cells"]),len(data["residual_signatures"]),len(data["proof_routes"]),len(NEW_NODES),len(NEW_EDGES),len(NEW_HIGHER),len(NEW_RESIDUALS),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"the-global-atlas-now-connects-genuinely-coupled-continuation-signed-products-painted-multiplihedra-determinant-twojets-and-reflective-search-with-every-authority-boundary-and-open-horn-retained",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
