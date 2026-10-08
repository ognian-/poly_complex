"""Freeze proposals first, then execute scoped exact receiver/hostile probes.

The eight original states are receiver descriptors.  The controls below are
actual supplied finite data, not automatic native bindings.  Probe feedback
records them as separate computational evidence and leaves the broader
source-to-receiver producer guards unknown.
"""
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import itertools
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "apoly"))
from mechanism_discovery import digest
from theory357_mechanisms import ReviewedMechanismService

DEST = Path(__file__).resolve().parent


def install(name, value):
    path = DEST / name
    if path.exists():
        raise ValueError("refuse to overwrite frozen question/proposal/probe evidence")
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def power(poly, n):
    result = [1]
    for _ in range(n):
        result = mul(result, poly)
    return result


def finite_difference_control():
    examples = []
    for m, q in itertools.product(range(1, 5), repeat=2):
        left = power([1] + [0] * (2*q-1) + [-1], m)
        right = mul(power([1, -1], m), power([1] * (2*q), m))
        assert left == right
        examples.append({"M": m, "Q": q, "coefficient_identity": True})
    x = F(1, 2)
    correct = 1-x**4
    literal_reversed = F(13, 16)
    assert correct == F(15, 16) and literal_reversed != correct
    return {"scope": "exact Z[x] identity on16 finite exponent pairs; any native bounded operator substitution still requires its own typed binding",
            "controls": examples, "printed_M1_Q2_x_half": str(literal_reversed),
            "correct_M1_Q2_x_half": str(correct), "native-Gamma-clock-binding": False,
            "analytic-or-RDIC-estimate": False}


def circuit_control():
    # A bounded circuit packet, deliberately not certified as an oriented
    # matroid.  Thus this is a hostile control for erasing the global guard,
    # not a counterexample to a theorem about orderly matroids.
    circuits = [["a", "b", "e"], ["e^-1", "c", "d"]]
    outer = ["a", "b", "c", "d"]
    local_pairs = {(c[i], c[(i+1) % len(c)]) for c in circuits for i in range(len(c))}
    assert outer not in circuits
    # Clique support is stronger than path length: square0123, tree01,12,23.
    edges = {frozenset(e) for e in ((0,1),(1,2),(2,3),(3,0))}
    path = [0,1,2,3]
    missing = [list(e) for e in itertools.combinations(path, 2) if frozenset(e) not in edges]
    assert missing == [[0,2],[1,3]]
    return {"scope": "exact finite path/clique control; a partial circuit packet is not certified as an orderly matroid",
            "source_packet": circuits, "assembled_outer_word": outer,
            "global_source_circuit_present": False,
            "local_successor_pairs": sorted([list(pair) for pair in local_pairs]),
            "square_tree_path": path, "absent_clique_edges": missing,
            "BB-isomorphism-or-AC-legal-move-proof": False}


def finite_signature_control():
    plus = [[5] * 6 for _ in range(6)]
    times = [[5] * 6 for _ in range(6)]
    expo = [[5] * 6 for _ in range(6)]
    plus[1][1], plus[2][2] = 3, 0
    times[1][2] = times[2][1] = 4
    expo[0][1], expo[3][2] = 1, 2
    add, product, exp = (lambda a,b: plus[a][b]), (lambda a,b: times[a][b]), (lambda a,b: expo[a][b])
    checked = {name: 0 for name in ("plus-commutative", "times-commutative", "plus-associative",
                                    "times-associative", "distributive", "power-of-sum",
                                    "power-of-product", "iterated-power")}
    for x,y in itertools.product(range(6),repeat=2):
        assert add(x,y)==add(y,x); checked["plus-commutative"] += 1
        assert product(x,y)==product(y,x); checked["times-commutative"] += 1
    for x,y,z in itertools.product(range(6),repeat=3):
        assert add(add(x,y),z)==add(x,add(y,z)); checked["plus-associative"] += 1
        assert product(product(x,y),z)==product(x,product(y,z)); checked["times-associative"] += 1
        assert product(x,add(y,z))==add(product(x,y),product(x,z)); checked["distributive"] += 1
        assert exp(x,add(y,z))==product(exp(x,y),exp(x,z)); checked["power-of-sum"] += 1
        assert exp(product(x,y),z)==product(exp(x,z),exp(y,z)); checked["power-of-product"] += 1
        assert exp(exp(x,y),z)==exp(x,product(y,z)); checked["iterated-power"] += 1
    w,x,y,z=0,1,2,3
    left=product(exp(add(exp(w,x),exp(w,x)),y),exp(add(exp(z,y),exp(z,y)),x))
    right=product(exp(add(exp(w,y),exp(w,y)),x),exp(add(exp(z,x),exp(z,x)),y))
    assert (left,right)==(4,5)
    units=[u for u in range(6) if all(product(u,a)==a for a in range(6))]
    assert units==[]
    return {"scope": "exact exhaustive constant-free RSI finite source receiver; no complex EML or native Fold cast",
            "symbols": list("abcdef"), "plus": plus, "times": times, "power": expo,
            "law_checks": checked, "Martin_witness": list("abcd"),
            "Martin_left": "e", "Martin_right": "f", "multiplicative_units": units,
            "polynomial_marker_comparison": {"x+x^x": {"polynomial": "x", "exponential_presence": True},
                                              "x^x": {"polynomial": "0", "exponential_presence": True}},
            "global-quotient-congruence-proved": False}


def integral_control():
    target, multiplier = 1,2
    rational=F(target,multiplier)
    assert multiplier*rational==target and target%multiplier!=0
    return {"scope": "exact marked Z one-generator cochain receiver", "boundary_matrix": [[2]],
            "target_coboundary": [1], "rational_filling": [str(rational)],
            "integral_image_membership": False, "integral_valuedness": True,
            "finite_lifting_volume_supplied": False,
            "conclusion": "Integral-valued boundary is insufficient; an actual integral coboundary witness must be supplied."}


def gram_control():
    G=[[3,3],[3,7]]; determinant=G[0][0]*G[1][1]-G[0][1]*G[1][0]
    pairings=[3,-1]
    coordinates=[F(G[1][1]*pairings[0]-G[0][1]*pairings[1],determinant),
                 F(-G[1][0]*pairings[0]+G[0][0]*pairings[1],determinant)]
    assert coordinates==[2,-1] and sum(a*b for a,b in zip(coordinates,pairings))==7
    return {"scope": "actual inherited cubic scroll span with basis h^2,S; this is a necessary source-to-current-receiver pairing check",
            "Gram":G,"determinant":determinant,"R_pairings":pairings,
            "recovered_R_coordinates":[str(x) for x in coordinates],"R_square":7,
            "independent_new_class_produced":False,"span_exhaustion_proved":False,
            "conclusion":"The source's rational inversion recovers R in the known span and does not enlarge that span."}


def localized_flow_control():
    return {"scope": "exact polynomial chart control chi=X*Y,G=Y for the selected Hamiltonian localization formula",
            "chi_G":"X*Y^2", "correct_velocity":["2*X*Y","-Y^2"],
            "correct_divergence_terms":["2*Y","-2*Y"], "correct_divergence":"0",
            "naive_cutoff_velocity":["X*Y","0"],"naive_divergence":"Y",
            "native_compact_plateau_or_chain_adapter_supplied":False,
            "closed_global_cycle_produced":False,
            "conclusion":"Retain cutoff derivatives; local divergence cancellation does not give a global chain or period invariant."}


def filtered_control():
    examples=[]
    for a,b in ((2,2),(2,3),(3,2)):
        examples.append({"differential":f"(p-x)^{a}*(p-y)^{b}",
                         "horizontal_lengths":[a,b],"specialization_x_y_zero":f"p^{a+b}",
                         "vertical_length":a+b,"source_thickness_retained":True})
    return {"scope":"finite two-term rank-one polynomial model over Zp[x,y], restricted at the specified prime branches; not A_inf or a solid limit",
            "examples":examples,"infinite_tower_comparison_supplied":False,
            "conclusion":"Finite length/minor behavior depends on thickness; no infinite completion or tensor-limit exchange follows."}


def splitting_control():
    examples=[]
    for a in (0,1):
        P=[[1,0],[a,0]];Q=[[0,0],[-a,1]]
        mm=lambda A,B:[[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        assert mm(P,P)==P and mm(Q,Q)==Q and mm(P,Q)==[[0,0],[0,0]]
        assert [[P[i][j]+Q[i][j] for j in range(2)] for i in range(2)]==[[1,0],[0,1]]
        examples.append({"a":a,"F":[[1,0]],"X":[[1],[a]],"XF":P,"I_minus_XF":Q})
    difference=[[0,0],[1,0]]
    assert examples[0]["XF"]!=examples[1]["XF"]
    return {"scope":"actual rank-one complementary projectors over Q, a unital-ring subcase",
            "examples":examples,"projector_difference":difference,"choice_independence":False,
            "conclusion":"Valid complementary identities do not erase the chosen splitting."}


def main():
    service=ReviewedMechanismService(ROOT)
    states=json.loads((DEST/"states-before-source-review.json").read_text())["states"]
    firsts=[]
    # The file is installed before a control or a constructor is evaluated.
    for state in states:
        pinned=service.pin_question(state)
        firsts.append({"question_id":state["id"],
                       "strict":service.run(pinned,round_id=state["id"]+":strict"),
                       "abductive":service.run(pinned,round_id=state["id"]+":abductive",allow_missing=True)})
    install("first-rounds.json",{"schema":"Theory357ProspectiveFirstRounds-v1","rounds":firsts,
                                 "all_proposals_frozen_before_controls":True,"automatic_promotions":0})
    controls=[finite_difference_control(),circuit_control(),finite_signature_control(),integral_control(),
              gram_control(),localized_flow_control(),filtered_control(),splitting_control()]
    install("probe-evidence.json",{"schema":"Theory357ReceiverProbeEvidence-v1",
                                   "controls":controls,"authority":"exact finite evidence; broader adapters remain absent",
                                   "automatic_promotions":0})
    feedback=[]
    for i,(first,evidence) in enumerate(zip(firsts,controls)):
        round=first["abductive"]
        candidates=[row for row in round["portfolio"] if row["contract_id"].startswith("T357.")]
        if not candidates:
            raise AssertionError("frozen receiver question has no new reviewed proposal")
        candidate=candidates[0]
        event={"id":first["question_id"]+":probe-v1", "candidate_id":candidate["id"],
               "outcome":"narrowed-hypothesis", "evidence":{
                   "path":"campaign-code/theory357/mechanisms/probe-evidence.json",
                   "control_index":i,"control_digest":digest(evidence)},
               "new_objects":{"T357.control."+str(i):{
                   "sort":"FiniteReceiverProbeEvidence","category":"computational-evidence",
                   "data":evidence,"authority":"exact finite computational evidence only"}},
               "guard_updates":{guard:"unknown" for guard in candidate["guard_debt"]
                                if not guard.startswith("uncertified-context:")},
               "non_claim":"No new native source-to-receiver map, class-span exhaustion, benchmark theorem or full PDE simulation is inferred."}
        result=service.feedback(round,event,round_id=first["question_id"]+":feedback-v1")
        feedback.append({"question_id":first["question_id"],"proposal_contract_id":candidate["contract_id"],
                         "feedback":result,"residual":evidence["conclusion"] if "conclusion" in evidence else evidence["scope"]})
    install("feedback-rounds.json",{"schema":"Theory357MechanismFeedback-v1","rounds":feedback,
                                    "automatic_promotions":0})
    summary={"schema":"Theory357ReviewedMechanismExecution-v1", "questions":len(states),
             "new_contracts":len([r for r in service.contracts if r["id"].startswith("T357.")]),
             "total_valid_contracts":len(service.contracts),
             "strict_candidates":[len(row["strict"]["portfolio"]) for row in firsts],
             "abductive_candidates":[len(row["abductive"]["portfolio"]) for row in firsts],
             "feedback_events":len(feedback),"native_source_to_receiver_bindings_added":0,
             "closed_parent_questions":0,"automatic_promotions":0,
             "source_readiness":"8 manuscripts pinned; one OAI376 local proof formula extracted beyond its previous introduction-only record",
             "scope_limit":"A valid operational proposal bridge and8 scoped probes; not corpus-wide recall or mathematical completion of every receiver",
             "library_digest":service.library_digest}
    install("execution-summary.json",summary)
    print(json.dumps(summary,indent=2))


if __name__=="__main__":
    main()
