"""Independent post-strategy-freeze instance author; never imports T262 targets.

Prints questions/key to stdout. It does not run a search or write artifacts.
Usage: PYTHONPATH=apoly python apoly/theory262_heldout_author.py < theory262-search-freeze.json
"""
from copy import deepcopy
from fractions import Fraction as Q
import hashlib
import json
import sys

from theory260_equipment import (
    c2_action_groupoid, discrete_category, discrete_profunctor, profunctor_from_functions,
)
from theory260_planner import prof_json


def zero(m, n):
    return [[Q(0) for _ in range(n)] for _ in range(m)]


def wire(x):
    if isinstance(x, Q):
        return str(x)
    if isinstance(x, dict):
        return {k: wire(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [wire(v) for v in x]
    return x


def lift(coefficients, precision):
    """Independent grade-major polynomial expansion, no target receiver used."""
    rows, cols = len(coefficients[0]), len(coefficients[0][0])
    answer = zero(precision * rows, precision * cols)
    for k, coefficient in enumerate(coefficients):
        for grade in range(precision - k):
            for r in range(rows):
                for c in range(cols):
                    answer[(grade + k) * rows + r][grade * cols + c] = coefficient[r][c]
    return answer


def scaled_three_term(bad_sign=False):
    # basis C: u,a,v,w,b,c,z,e; H:u,v,w,z. d(a)=2b,d(c)=3e.
    d, h = zero(8, 8), zero(8, 8)
    d[4][1], d[7][5] = Q(2), Q(3)
    h[1][4], h[5][7] = Q(1, 2), Q(1, 3)
    inclusion = zero(8, 4)
    retained = (0, 2, 3, 6)
    for j, row in enumerate(retained):
        inclusion[row][j] = Q(1)
    projection = [list(row) for row in zip(*inclusion)]
    q = zero(4, 4)
    q[1][0], q[2][0], q[3][1], q[3][2] = Q(2, 3), Q(5, 7), Q(15, 14), Q(1 if bad_sign else -1)
    delta1 = [[2 * value for value in row] for row in d]
    for r, rr in enumerate(retained):
        for c, cc in enumerate(retained):
            delta1[rr][cc] += q[r][c]
    precision = 3
    packet = {
        "object_id": "scaled-rational-three-term-sign-hostile" if bad_sign else "scaled-rational-three-term",
        "coefficient": "Q", "grades": [g for g in range(precision) for _ in range(8)],
        "degrees": [0, 0, 1, 1, 1, 1, 2, 2] * precision,
        "H_grades": [g for g in range(precision) for _ in range(4)],
        "H_degrees": [0, 1, 1, 2] * precision,
        "d": lift([d], precision), "delta": lift([zero(8, 8), delta1], precision),
        "i": lift([inclusion], precision), "p": lift([projection], precision),
        "h": lift([h], precision), "gain": 1,
    }
    return wire(packet), wire(lift([zero(4, 4), q], precision))


def new_completed_roos():
    def mat(entries):
        answer = zero(5, 5)
        for r, c, value in entries:
            answer[r][c] = Q(value)
        return answer
    d = mat([(1, 0, 2), (4, 2, 3)])
    s = mat([(0, 1, Q(1, 2)), (2, 4, Q(1, 3))])
    f0 = mat([(j, j, 1) for j in range(5)])
    f1 = mat([(0, 0, Q(-1, 2)), (1, 1, Q(-1, 2)),
              (2, 2, Q(2, 3)), (4, 4, Q(2, 3)), (3, 3, Q(4, 5)),
              (1, 2, Q(5, 11)), (1, 3, Q(7, 17)), (3, 2, Q(9, 13))])
    f2 = mat([(1, 2, Q(11, 7)), (3, 3, Q(-2, 9))])
    return wire({"coefficient": "Q[[t]]", "topology": "t-adic product",
                 "degrees": [0, 1, 1, 1, 2], "harmonic_degrees": [1],
                 "d": d, "i": [[0], [0], [0], [1], [0]],
                 "p": [[0, 0, 0, 1, 0]], "s": s, "bond": [f0, f1, f2]})


def entry(oid, sort, value):
    return {"id": oid, "type": sort, "value": wire(value)}


def path_check(path, equals):
    return {"kind": "path_equals", "path": path, "equals": wire(equals)}


def build(freeze, freeze_hash):
    questions, answers = [], []

    def add(oid, family, given, interface, names, expected, proof, checks, **extra):
        question = {"id": oid, "family": family, "given": given, "interface": interface,
                    "names": names, "checker_budget": 4, **extra}
        questions.append(question)
        answers.append({"id": oid, "expected_status": expected, "proof": proof,
                        "checks": checks, "requested_occurrences": names})

    linear = {"object_id": "four-basis-rational-chain", "coefficient": "Q", "grades": [0, 0, 1, 2],
              "horizontal": [[0, 0, 0, 0], ["2/3", 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
              "return": [[0, 0, 0, 0], [0, 0, 0, 0], [0, "-3/2", 0, 0], [0, 0, "5/7", 0]],
              "rhs": [["3/5"], [0], [0], [0]], "seed": [[0], [0], [0], [0]],
              "nilpotence_bound": 2, "gain": 1, "target_grade": 3}
    distractor = deepcopy(linear)
    distractor["object_id"], distractor["rhs"][0][0] = "wrong-rational-forcing", "-6/5"
    add("N01", "rational-linear-precision", [entry("RationalL", "FilteredSPCInput", linear),
        entry("WrongRHS", "FilteredSPCInput", distractor)], "filtered-spc", ["RationalL"], "constructed",
        "D0²=0. The triangular equations force x=(3/5,2/5,-3/5,-3/7); source occurrence WrongRHS has a different forcing and is not admissible as the answer.",
        [path_check(["result", "representative"], [["3/5"], ["2/5"], ["-3/5"], ["-3/7"]]),
         path_check(["result", "depth_bound"], 3), path_check(["result", "object_id"], linear["object_id"])])
    truncated = deepcopy(linear)
    truncated["object_id"], truncated["target_grade"] = "four-basis-rational-target-two", 2
    add("N02", "rational-linear-precision", [entry("TruncatedL", "FilteredSPCInput", truncated)],
        "filtered-spc", ["TruncatedL"], "constructed",
        "Only grades below 2 survive. The chosen representative is (3/5,2/5,-3/5,0), whose original-equation residual is (0,0,0,3/7), not zero upstairs.",
        [path_check(["result", "quotient_value"], [["3/5"], ["2/5"], ["-3/5"]]),
         path_check(["result", "original_equation_residual"], [["0"], ["0"], ["0"], ["3/7"]]),
         path_check(["result", "formal_completion_claim"], False)])

    source = {"object_id": "weighted-two-channel-source", "coefficient": "Q", "grades": [0, 0, 1, 1],
              "horizontal": zero(4, 4), "return": [[0, 0, 0, 0], [0, 0, 0, 0],
              ["3/2", 0, 0, 0], [0, "3/2", 0, 0]], "rhs": [["2/5"], ["-1/5"], [0], [0]],
              "seed": zero(4, 1), "nilpotence_bound": 1, "gain": 1, "target_grade": 2}
    quotient = {"source": source, "quotient_object_id": "weighted-difference-quotient",
                "quotient_grades": [0, 1], "projection": [[1, -2, 0, 0], [0, 0, 1, -2]],
                "section": [[1, 0], [0, 0], [0, 1], [0, 0]]}
    add("N03", "filtered-kernel-transport", [entry("WeightedQ", "FilteredQuotientInput", quotient)],
        "filtered-quotient", ["WeightedQ"], "constructed",
        "q(x0,x1,x2,x3)=(x0-2x1,x2-2x3), and R intertwines the two channels by 3/2. Thus ker q is stable, qb=(4/5,0), and the quotient solution is (4/5,6/5).",
        [path_check(["result", "quotient_certificate", "representative"], [["4/5"], ["6/5"]]),
         path_check(["result", "kernel_stability_verified"], True)])
    unstable = {"object_id": "grade-one-forgotten-return", "coefficient": "Q", "grades": [0, 1, 2],
                "horizontal": zero(3, 3), "return": [[0, 0, 0], [0, 0, 0], [0, "7/5", 0]],
                "rhs": [["1/3"], [0], [0]], "seed": zero(3, 1),
                "nilpotence_bound": 1, "gain": 1, "target_grade": 3}
    unstable_q = {"source": unstable, "quotient_object_id": "forget-middle-grade",
                  "quotient_grades": [0, 2], "projection": [[1, 0, 0], [0, 0, 1]],
                  "section": [[1, 0], [0, 0], [0, 1]]}
    add("N04", "filtered-kernel-transport", [entry("UnstableQ", "FilteredQuotientInput", unstable_q)],
        "filtered-quotient", ["UnstableQ"], "no-certificate",
        "e1 is killed by q, but qR(e1)=(0,7/5). Positive gain and a filtered section do not repair kernel instability. This is a rejected input, not a nonexistence theorem for every quotient.",
        [path_check(["certificate"], None), path_check(["events", 0, "result", "status"], "rejected"),
         path_check(["events", 0, "result", "value", "witness", "projection_of_vector"], [["0"], ["0"]]),
         path_check(["events", 0, "result", "value", "witness", "projection_after_operator"], [["0"], ["7/5"]])])

    hpl, q_expected = scaled_three_term()
    add("N05", "scaled-three-term-HPL", [entry("ScaledHPL", "FilteredHPLInput", hpl)],
        "filtered-hpl", ["ScaledHPL"], "constructed",
        "The contractible differentials are multiplied by 1+2t; I and P remain the coordinate maps and K=(1-2t+4t²)h. On H, qu=(2/3)t v+(5/7)t w, qv=(15/14)t z, qw=-t z. Their nonzero degree-0-to-2 contributions cancel: (2/3)(15/14)-5/7=0.",
        [path_check(["result", "d_H"], q_expected),
         path_check(["result", "H", 17, 4], "2"), path_check(["result", "H", 21, 7], "4/3"),
         {"kind": "all_true", "path": ["result", "checks"]},
         path_check(["result", "formal_completion_claim"], False)])
    hpl_bad, _ = scaled_three_term(True)
    add("N06", "scaled-three-term-HPL", [entry("SignBrokenHPL", "FilteredHPLInput", hpl_bad)],
        "filtered-hpl", ["SignBrokenHPL"], "no-certificate",
        "Changing qw to +t z preserves degree and positive filtration gain but gives D²u=(10/7)t²z, visible modulo t³. The perturbed-square guard must reject before HPL promotion.",
        [path_check(["certificate"], None), path_check(["events", 0, "result", "status"], "rejected"),
         path_check(["events", 0, "result", "value", "witness", "D_squared", 22, 0], "10/7")])

    roos = new_completed_roos()
    add("N07", "stationary-complete-Roos", [entry("RationalRoos", "StationaryCompleteRoosInput", roos)],
        "completed-roos", ["RationalRoos"], "constructed",
        "The scaled stage contractions satisfy ds+sd=1-ip. Every bonding coefficient is a degree-zero chain map. Since s(e)=c/3 and s(b)=a/2, -sFs sends e to -(5/66)t zshift a-(11/42)t² zshift a. The polynomial identities apply all-stage in the declared complete formal-series receiver; ordinary limits and solid realization remain unclaimed.",
        [{"kind": "all_true", "path": ["result", "checks"]},
         {"kind": "poly_entry", "path": ["result", "K"], "t": 1, "shift": 1,
          "row": 5, "col": 4, "equals": "-5/66"},
         {"kind": "poly_entry", "path": ["result", "K"], "t": 2, "shift": 1,
          "row": 5, "col": 4, "equals": "-11/42"},
         path_check(["result", "all_stage_identity"], True),
         path_check(["result", "ordinary_limit_equivalence"], False),
         path_check(["result", "solid_realization_verified"], False)])
    wrong_topology = deepcopy(roos)
    wrong_topology["topology"] = "unspecified box topology"
    add("N08", "stationary-complete-Roos", [entry("WrongTopology", "StationaryCompleteRoosInput", wrong_topology)],
        "completed-roos", ["WrongTopology"], "no-certificate",
        "The packet no longer supplies the receiver's required t-adic product topology. Algebraic matrix identities cannot establish continuity or completeness for this different topology.",
        [path_check(["certificate"], None), path_check(["events", 0, "result", "status"], "rejected")])

    point, group = discrete_category(("point",)), c2_action_groupoid(("g",), {"g": "g"})
    def point_set(n):
        return discrete_profunctor(point, point, {("point", "point"): tuple(range(n))})
    def objects(**payloads):
        return [entry(k, "FiniteProfunctor", prof_json(v)) for k, v in payloads.items()]
    H = profunctor_from_functions(group, point, {("g", "point"): (0, 1)},
        lambda f, b, x: (x + f[1]) % 2, lambda a, g, x: x)
    X = profunctor_from_functions(point, group, {("point", "g"): (0, 1)},
        lambda f, b, x: x, lambda a, g, x: (x + g[1]) % 2)
    Z = point_set(3)
    add("N09", "C2-natural-comparison", objects(RegularLeft=H, ThreeTarget=Z, RegularRight=X),
        "backward-comparison", ["RegularLeft", "ThreeTarget", "RegularRight"], "constructed",
        "The balanced product of two regular C2 two-sets has two classes. Maps from this two-set to the three-set exist (nine in total), while [H,Z] consists of nine functions with the argument-swap action. A found comparison is not an isomorphism; backward and forward should agree on existence but no speedup is presumed.",
        [path_check(["result", "residual_candidates_tested"], 9),
         path_check(["result", "search", "candidates_tested"], 1),
         path_check(["result", "goal_map", "source", "fibers"], [[[0, 0], [0, 1]]]),
         path_check(["result", "goal_map", "target", "fibers"], [[[0, 0], [0, 1, 2]]])],
        comparison_interface="forward-comparison")
    H = profunctor_from_functions(point, group, {("point", "g"): (0,)},
        lambda f, b, x: x, lambda a, g, x: x)
    Z = profunctor_from_functions(point, group, {("point", "g"): (0, 1)},
        lambda f, b, x: x, lambda a, g, x: (x + g[1]) % 2)
    add("N10", "C2-natural-comparison", objects(TrivialH=H, FreeTarget=Z, ThreeSource=point_set(3)),
        "backward-comparison", ["TrivialH", "FreeTarget", "ThreeSource"], "obstructed",
        "Any map from a trivial nonempty C2-set to the free two-set would select a fixed point, which does not exist. Thus [H,Z] is empty, the residual map search has no function candidates, and the direct eight component functions all fail equivariance. This exact finite negative is about the supplied objects only.",
        [path_check(["result", "status"], "no_natural_transformation"),
         path_check(["result", "residual_candidates_tested"], 2),
         path_check(["result", "search", "candidates_tested"], 0)],
        comparison_interface="forward-comparison")

    two = discrete_category(("b0", "b1"))
    H = discrete_profunctor(two, point, {("b0", "point"): (), ("b1", "point"): (0,)})
    add("N11", "bounded-residual-families", objects(BranchWeight=H, TwoTarget=point_set(2)),
        "residual-families", ["BranchWeight", "TwoTarget"], "constructed",
        "The residual presheaf on a discrete two-object category has fibers of sizes 1 and 2. It is not singly representable, but is the sum of one b0 representable and two b1 representables. Exactly three summands fit the frozen size cap; the subset search reaches the three-element subset after eight candidates.",
        [path_check(["result", "status"], "family_represented"),
         path_check(["result", "max_family_size"], 3), path_check(["result", "candidates_tested"], 8),
         path_check(["result", "witness", "families"], [[0, [[0, 0], [1, 0], [1, 1]]]])])
    add("N12", "bounded-residual-families", objects(SingleWeight=point_set(1), FourTarget=point_set(4)),
        "residual-families", ["SingleWeight", "FourTarget"], "obstructed",
        "The point-category residual has four elements; each representable has one. No family of at most three summands represents it, but a four-summand family does. The correct negative retains max_family_size=3 and is not an unrestricted nonrepresentability claim. The subset counts 1+4+6+4 give fifteen candidates.",
        [path_check(["result", "status"], "no_family_within_bound"),
         path_check(["result", "max_family_size"], 3), path_check(["result", "candidates_tested"], 15)])
    add("N13", "unknown-input-abstention", [entry("AvailableL", "FilteredSPCInput", linear)],
        "filtered-spc", ["MissingL"], "unresolved-input",
        "Only AvailableL is supplied; its sort cannot authorize substitution for MissingL. Name resolution must abstain before any mathematical checker runs.",
        [path_check(["checker_calls"], 0)], execution="translate",
        text="Compile the filtered equation MissingL.")
    bad_X = discrete_profunctor(point, two,
        {("point", "b0"): (0,), ("point", "b1"): (0,)})
    add("N14", "wrong-categorical-endpoint", objects(PointH=point_set(2), PointZ=point_set(3),
        WrongEndX=bad_X, GoodButUnrequestedX=point_set(2)), "backward-comparison",
        ["PointH", "PointZ", "WrongEndX"], "no-certificate",
        "H starts at the point but the named X ends at a discrete two-object category. The composite HX is not typed. The additional correctly typed X is a distractor and may not silently replace the requested occurrence.",
        [path_check(["certificate"], None), path_check(["events", 0, "result", "status"], "rejected")])

    exposure = {
        "instance_timing": "all fourteen instance payloads and keys authored after the supplied search freeze",
        "strategy_exposure": "author read frozen API and tests before choosing questions, but did not run the target",
        "author_exposure": "author implemented the categorical receiver and previously reviewed FilteredSPC; complete Roos API was read for this task",
        "family_exposure": "known construction lineages; this is not a whole-lineage holdout or blind independent discovery test",
        "correlation_groups": "N01/N02, N03/N04, N05/N06, N07/N08, N09/N10, N11/N12 are paired families",
        "source_use": "no new literature intake; elementary algebra and explicit finite action reasoning",
        "target_executed_before_question_key_freeze": False,
    }
    questions_packet = {"schema": "Theory262IndependentHeldoutQuestions/v1", "strategy_freeze": "theory262-search-freeze.json",
        "strategy_freeze_sha256": freeze_hash, "strategy_pins": freeze["pins"], "automatic_promotions": 0,
        "exposure": exposure, "questions": questions}
    key_packet = {"schema": "Theory262IndependentHeldoutKey/v1", "strategy_freeze_sha256": freeze_hash,
        "questions_path": "theory262-heldout-questions.json", "automatic_promotions": 0,
        "authority": "independently authored elementary mathematical expectations, not engine outcomes",
        "exposure": exposure, "scoring": {
            "guard_rejection_status": "no-certificate with rejected event, not a countertheorem",
            "exact_negative_status": "obstructed with explicit finite object/family-size scope",
            "translation_only": "N13 uses engine.translate and must consume zero checker calls",
            "comparison_interfaces": "For N09/N10 rerun the identical supplied occurrences through forward-comparison and compare disposition; do not impose backward field paths on forward output",
            "requested_object_identity_required": True,
            "no_runtime_or_search_efficiency_claim_from_success": True}, "answers": answers}
    return {"questions": questions_packet, "key": key_packet}


if __name__ == "__main__":
    raw = sys.stdin.read()
    print(json.dumps(build(json.loads(raw), hashlib.sha256(raw.encode()).hexdigest()), separators=(",", ":")))
