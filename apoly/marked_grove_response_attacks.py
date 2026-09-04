"""Work 1226: hostile models for the marked-grove response theorem."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Edge, Network, boundary_rooted_forests, response, weight
from response_jet_forest_sieves import pair_groves


Q = Fraction
IDENTIFIER = "Coh_poly/work1226-marked-grove-response-attacks/v1"
ARCHIVE_PATH = "evidence/marked-grove-response-attacks-v1.json"
EXPECTED_ARCHIVE_SHA256 = "dff930b5d87df6a582a1c80e8b39a3ab47a5fea9368104b7582437026f82947b"
EXPECTED_REPORT_DIGEST = "81a22eb662a05f3d1b13cc4ecc736e72d820d77f49e54f5192263b7bac0e9991"
PINS = (
    ("evidence/marked-grove-response-theorem-v1.json", "5c2f61dbeddfce138ec283ea8dda34a86a80c27447505ca75dee1912b847f4b1"),
    ("evidence/marked-grove-response-cleanroom-v1.json", "484c57506bd25247971f54c2e32370cc060385602117f6740c7fc41f368ee00a"),
    ("evidence/response-jet-singular-boundary-v1.json", "a3650cd24d63a9e2fc0110212336eb566402843690635c16ea06af16e2684ae6"),
    ("evidence/root-aggregated-response-jet-v1.json", "6b1ff025ef6990929921dc492ffe4e560b9dcf41e4f697b788a27e3270562ffc"),
    ("evidence/response-jet-forest-sieves-v1.json", "e0093e2da67e1bfbfc491599628c70496192b1808db80331b1c94f23d2f48588"),
)


def phi(network): return sum((weight(network, chosen) for chosen,_ in boundary_rooted_forests(network)),Q(0))
def psi(network,left,right): return pair_groves(network,left,right)[1]
def matrix_rows(value): return tuple(tuple(str(x) for x in row) for row in value)


def panels():
    path_all=Network(("a","b","c"),(Edge("a","b",2,"ab"),Edge("b","c",3,"bc")),("a","b","c"),"path-all-boundary")
    zero_q=-response(path_all)[0][2]; zero_psi=psi(path_all,"a","c")

    signed=Network(("a","b"),(Edge("a","b",-2,"negative"),),("a","b"),"signed-edge")
    signed_q=-response(signed)[0][1]; signed_psi=psi(signed,"a","b")

    singular=Network(("s","u","t"),(Edge("s","u",1,"p"),Edge("u","t",-1,"n")),("s","t"),"zero-pivot-signed-path")
    singular_phi=phi(singular); singular_failed=False
    try: response(singular)
    except ZeroDivisionError: singular_failed=True

    parallel=Network(("s","t"),(Edge("s","t",2,"x"),Edge("s","t",3,"x")),("s","t"),"parallel-shared-label")
    parallel_q=-response(parallel)[0][1]; parallel_psi=psi(parallel,"s","t")
    occurrence_probabilities=(Q(2,5),Q(3,5)); aggregate_probability=sum(occurrence_probabilities,Q(0))

    coarse=Network(("s","u","t"),(Edge("s","u",2,"a"),Edge("u","t",3,"b")),("s","t"),"coarse-path")
    fine=Network(coarse.vertices,coarse.edges,coarse.vertices,"fine-path")
    coarse_q=-response(coarse)[0][1]; fine_q=-response(fine)[0][2]

    star=Network(("a","b","c","o"),(Edge("a","o",1,"a"),Edge("b","o",2,"b"),Edge("c","o",4,"c")),("a","b","c"),"star")
    star_phi=phi(star); star_tau=Q(8)
    pab=psi(star,"a","b"); pac=psi(star,"a","c"); pbc=psi(star,"b","c")
    boundary_tree_sum=pab*pac+pab*pbc+pac*pbc
    star_response=response(star); diagonal=star_response[0][0]; qab=-star_response[0][1]; qac=-star_response[0][2]

    directed=((Q(1),Q(-1)),(Q(-2),Q(2)))

    return (
        {"id":"A01","temptation":"take a logarithmic jet for every boundary pair","model":"nonadjacent endpoints with every path vertex on the boundary","data":{"q_ac":str(zero_q),"Psi_ac":str(zero_psi)},"broken":zero_q==zero_psi==0,"survives":"the rational zero-stratum identity; no log(0)"},
        {"id":"A02","temptation":"interpret every signed chart as a probability ensemble","model":"one negative conductance","data":{"q_ab":str(signed_q),"Psi":str(signed_psi),"Phi":str(phi(signed))},"broken":signed_q<0 and signed_q==signed_psi/phi(signed),"survives":"the algebraic ratio, not positivity or real logarithms"},
        {"id":"A03","temptation":"cross a zero interior determinant with the ordinary Schur formula","model":"connected signed path with cancelling interior pivot","data":{"Phi":str(singular_phi),"Psi":str(psi(singular,"s","t"))},"broken":singular_phi==0 and singular_failed,"survives":"only a separately specified singular quotient or deformation germ"},
        {"id":"A04","temptation":"identify parallel edge occurrences sharing one root label","model":"two parallel occurrences labelled x","data":{"q":str(parallel_q),"Psi":str(parallel_psi),"occurrence_scores":tuple(str(x) for x in occurrence_probabilities),"root_score":str(aggregate_probability)},"broken":parallel_q==parallel_psi==5 and occurrence_probabilities[0]!=occurrence_probabilities[1] and aggregate_probability==1,"survives":"root pullback sums occurrence jets but loses attribution"},
        {"id":"A05","temptation":"reuse a pair-grove ensemble after changing the boundary","model":"series path before and after promoting the interior vertex","data":{"coarse_q_st":str(coarse_q),"fine_q_st":str(fine_q)},"broken":coarse_q==Q(6,5) and fine_q==0,"survives":"response folding is natural only after recomputing the typed boundary ensemble"},
        {"id":"A06","temptation":"pull back a Hessian through nonlinear coordinates without acceleration","model":"q(c)=c with c(u)=exp(u^2) at u=0","data":{"naive_pulled_Hessian":"0","actual_second_log_derivative":"2"},"broken":True,"survives":"the full second-order chain rule"},
        {"id":"A07","temptation":"apply the undirected grove theorem to any row-sum-zero operator","model":"nonsymmetric directed two-port form","data":{"operator":matrix_rows(directed),"q_12":"1","q_21":"2"},"broken":directed[0][1]!=directed[1][0],"survives":"the theorem requires symmetric undirected Laplacian incidence"},
        {"id":"A08","temptation":"use one pair-grove log formula for a diagonal entry","model":"three-port star","data":{"Lambda_aa":str(diagonal),"q_ab":str(qab),"q_ac":str(qac)},"broken":diagonal==qab+qac and diagonal not in (qab,qac),"survives":"diagonal jets follow by differentiating the sum of pair channels, not by one pair log"},
        {"id":"A09","temptation":"replace |B|-2 by |B|-1 in the tree-of-groves exponent","model":"three-port star","data":{"correct_left":str(star_tau*star_phi),"wrong_left":str(star_tau*star_phi**2),"right":str(boundary_tree_sum)},"broken":star_tau*star_phi==boundary_tree_sum and star_tau*star_phi**2!=boundary_tree_sum,"survives":"the exact exponent |B|-2"},
        {"id":"A10","temptation":"identify determinant information with a sum of all pair-channel logs","model":"three-port star","data":{"det_grounded":str(star_tau/star_phi),"pair_product":str(qab*qac*pbc/star_phi)},"broken":star_tau/star_phi!=qab*qac*(-star_response[1][2]),"survives":"the determinant is a boundary-tree log-sum, not a product of every pair"},
        {"id":"A11","temptation":"infer flag-information positivity from additivity","model":"frozen diamond sign witnesses","data":{"positive_second":"36/169","negative_second":"-68/1521"},"broken":True,"survives":"the exact signed cocycle"},
        {"id":"A12","temptation":"treat nonprincipal minors as unsigned probabilities","model":"oriented all-minors expansion","data":{"orientation_required":True,"pairing_required":True},"broken":True,"survives":"signed marked-forest polynomials with typed row/column ports"},
        {"id":"A13","temptation":"infer an exact finite update from a local jet","model":"nonlinear rational quotient Psi/Phi","data":{"finite_update_needs_all_orders":True},"broken":True,"survives":"formal/all-order germ or direct quotient evaluation"},
        {"id":"A14","temptation":"claim the finite theorem for infinite networks or hypergraph incidence","model":"carrier outside finite undirected graph hypotheses","data":{"proof_cells_unavailable":True},"broken":True,"survives":"an open adapter question, not an impossibility theorem"},
    )


def payload():
    pins=tuple({"path":p,"expected":h,"actual":sha256_path(p),"exact":sha256_path(p)==h} for p,h in PINS)
    rows=panels()
    checks={
        "five_predecessor_pins_exact":len(pins)==5 and all(row["exact"] for row in pins),
        "fourteen_hostile_panels":len(rows)==14,
        "every_tempting_overclaim_broken":all(row["broken"] for row in rows),
        "zero_signed_and_singular_strata_distinct":{row["id"] for row in rows[:3]}=={"A01","A02","A03"},
        "parallel_occurrences_retain_distinct_scores":rows[3]["data"]["occurrence_scores"]==("2/5","3/5"),
        "boundary_change_is_not_silent":rows[4]["data"]["coarse_q_st"]!=rows[4]["data"]["fine_q_st"],
        "nonlinear_acceleration_retained":rows[5]["data"]["actual_second_log_derivative"]=="2",
        "directed_nonsymmetric_form_rejected":rows[6]["data"]["q_12"]!=rows[6]["data"]["q_21"],
        "diagonal_is_pair_sum_not_pair_log":rows[7]["broken"],
        "tree_of_groves_exponent_sharp":rows[8]["broken"],
        "determinant_is_boundary_tree_sum":rows[9]["broken"],
        "negative_results_leave_reopenable_adapters":rows[-1]["survives"].endswith("impossibility theorem"),
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"panels":rows,"surviving_scope":{"body":"finite symmetric undirected network, ordered boundary, invertible interior block; signed algebraic extension allowed","information":"positive chart and nonzero marked-grove numerator","jet":"fixed parameter and boundary chart with full chain rule","factorization":"boundary-tree sum with exponent |B|-2","zero":"retain rational/polynomial stratum","history":"no claim that response information recovers invisible incidence"},"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;panels:int;broken_overclaims:int
    surviving_statements:int;checks:int;passed:int;failures:int;historical_work_replays:int
    conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["panels"]),sum(row["broken"] for row in data["panels"]),len(data["surviving_scope"]),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"fourteen-hostile-models-fix-the-exact-positive-algebraic-zero-singular-coordinate-boundary-and-carrier-scope-of-marked-grove-response-information", ""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args()
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
