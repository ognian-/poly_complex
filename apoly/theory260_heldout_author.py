"""Independent instance authoring only: never imports or runs the planner.

This file contains the sealed answer key as well as the questions. Evaluators
must read heldout-questions-v1.json and freeze their output before opening it.
"""
from collections import Counter
from copy import deepcopy
from datetime import datetime, timezone
from pathlib import Path

from theory257_adjudication import ROOT, file_sha, install, json_data


def discrete(n):
    return {"objects": n, "source": list(range(n)), "target": list(range(n)),
            "identities": list(range(n)),
            "composition": [[i if i == j else None for j in range(n)] for i in range(n)]}


def discrete_profunctor(a, b, fibers):
    """Author identity-only action tables; this is not a receiver execution."""
    return {"source": discrete(a), "target": discrete(b),
            "fibers": [[i, j, xs] for (i, j), xs in fibers.items()],
            "left": [[i, j, x, x] for (i, j), xs in fibers.items() for x in xs],
            "right": [[i, j, x, x] for (i, j), xs in fibers.items() for x in xs]}


def cyclic_action(n, fixed=0):
    return {"group": {"table": [[(i+j) % n for j in range(n)] for i in range(n)], "identity": 0},
            "action": [[(g+x) % n for x in range(n)] + list(range(n, n+fixed)) for g in range(n)]}


def space(n, levels):
    return {"dimension": n, "filtration": [{"index": i, "basis": b} for i, b in levels]}


questions, answers = [], []


def add(qid, category, family, question, givens, requested, complete, guard, values,
        derivation, *, goal=None, old=None, old_scope=None, outcome="positive"):
    row = {"id": qid, "category": category, "family": family, "question": question,
           "given": [{"id": i, "type": t, "value": deepcopy(v)} for i, t, v in givens]}
    if goal is not None:
        row["goal"] = goal
    questions.append(row)
    key = {"id": qid, "requested_mathematics": requested,
           "acceptable_complete_outcome": complete, "obstruction_or_guard": guard,
           "manual_expected_values": values, "mathematical_derivation": derivation,
           "mathematical_outcome_kind": outcome,
           "authority": "independently authored finite instance and manual mathematical derivation; not engine output"}
    if old is not None:
        key.update(old_receiver_kind=old[0], old_receiver_payload=deepcopy(old[1]),
                   old_receiver_scope=old_scope or "Can answer the requested supplied-input mathematical question.")
    answers.append(key)


f1 = {"coefficient": "Q",
      "source": space(2, [(-1, [[1, 1]]), (2, [[1, 1], [0, 1]])]),
      "target": space(2, [(-1, [[1, 0]]), (2, [[1, 0], [1, 1]])]),
      "map": [[-4, 7], [-2, 2]]}
add("T260.H01", "multistep", "filtered-graded-affine-unique",
    "For the displayed filtered Q-linear map, solve the degree-2 associated-graded equation with right-hand side 10 in the displayed quotient basis. Give the entire fibre, not just the associated-graded matrix.",
    [("tilted-filtration", "FilteredMap", f1), ("degree-two-target", "GradedRHS", {"index": 2, "rhs": [10]})],
    "Compute gr^2(f) in the supplied quotient bases and its full inverse image of 10.",
    "The graded equation is 2u=10, with singleton fibre u=5 and zero kernel.",
    "This is a quotient-level fibre, not the ambient equation f(v)=10(1,1).",
    {"graded_degree": 2, "graded_matrix": [[2]], "fibre_origin": [5], "kernel_rank": 0,
     "source_quotient_representative": [0, 5]},
    ["Set s1=(1,1), s2=(0,1), t1=(1,0), t2=(1,1).",
     "f(s1)=(3,0)=3t1; f(s2)=(7,2)=5t1+2t2, so the map respects both filtration levels.",
     "Modulo the lower target filtration the coefficient of t2 is 2 times the coefficient of s2. Thus u=5 uniquely."],
    goal="AffineFibre")

f2 = {"coefficient": "Q",
      "source": space(3, [(0, [[1, 0, 0]]), (3, [[1, 0, 0], [0, 1, 0], [0, 0, 1]])]),
      "target": space(2, [(0, [[1, 0]]), (3, [[1, 0], [0, 1]])]),
      "map": [[2, 4, -1], [0, 3, 6]]}
add("T260.H02", "multistep", "filtered-graded-affine-family",
    "Solve the degree-3 graded fibre problem over Q for this filtered map and the supplied right-hand side 15. Parameterize every solution in the displayed two-dimensional source quotient.",
    [("rectangular-filtration", "FilteredMap", f2), ("degree-three-target", "GradedRHS", {"index": 3, "rhs": [15]})],
    "Compute the full affine fibre in source quotient coordinates (e2,e3).",
    "All solutions are (5-2t,t), t in Q; a point alone is incomplete.",
    "The lower-filtration entries 4 and -1 do not belong to the displayed graded equation.",
    {"graded_degree": 3, "graded_matrix": [[3, 6]], "fibre_origin": [5, 0],
     "kernel_basis_columns": [[-2, 1]], "kernel_rank": 1},
    ["f(e1)=2e1 lies in the lower target filtration. Modulo it, f(e2)=3e2 and f(e3)=6e2.",
     "The equation is 3u+6v=15, equivalent to u+2v=5. Put v=t to obtain every solution."], goal="AffineFibre")

root = {"coefficient": "Q", "terms": [[0, 2, 1], [0, 1, 1], [0, 0, -6], [1, 0, -1]],
        "basepoint": [0, 2], "order": 4}
add("T260.H03", "multistep", "implicit-root-formal-derivative",
    "For y^2+y-6-x=0 at (0,2), construct the specified order-four formal implicit jet and differentiate it. Report the derivative through degree three in t=x; do not claim analytic continuation.",
    [("simple-polynomial-root", "PolynomialRootInput", root)],
    "Return the derivative of the unique order-four implicit Q-jet at the named root.",
    "Derivative coefficients are [1/5,-2/125,6/3125,-4/15625] through degree three.",
    "The selected constant term is 2, partial_y=5 is nonzero; no analytic/global branch claim.",
    {"jet_coefficients": ["2", "1/5", "-1/125", "2/3125", "-1/15625"],
     "derivative_coefficients": ["1/5", "-2/125", "6/3125", "-4/15625"], "derivative_order": 3},
    ["Writing y=2+u converts the equation to 5u+u^2-t=0.",
     "Successive coefficients satisfy 5a1=1, 5a2+a1^2=0, 5a3+2a1*a2=0, 5a4+2a1*a3+a2^2=0.",
     "This gives a1=1/5, a2=-1/125, a3=2/3125, a4=-1/15625. Formal differentiation multiplies ak by k and reduces available order by one."],
    goal="FormalDerivative")

action3 = cyclic_action(3, 1)
add("T260.H04", "multistep", "action-nerve-low-homology",
    "Compute H0 and H1 over Q of the nerve of the displayed C3 action groupoid on four points. Retain the fixed point's isotropy in forming the nerve; the orbit count alone is not a homology calculation.",
    [("three-cycle-and-fixed-point", "FiniteAction", action3)],
    "Construct the action category, its normalized two-skeleton, and rational H0,H1.",
    "H0 is Q^2 and H1 is zero, with a checked nerve chain or equivalent derivation retaining isotropy.",
    "Only H0,H1 of the nerve follow from this two-skeleton; rational vanishing does not remove C3 isotropy or establish contractibility.",
    {"nerve_chain_ranks_0_1_2": [4, 8, 16], "boundary_ranks_d1_d2": [2, 6],
     "rational_homology_ranks": [2, 0], "orbit_sizes": [3, 1], "fixed_point_stabilizer_order": 3},
    ["The regular three-point orbit has a pair groupoid, whose nerve is contractible; the fixed point component is the one-object group C3.",
     "In the C3 component let g and g^2 be nonidentity one-simplices. Two-simplex relations give 2g-g^2=0 and g+g^2=0, hence 3g=0 and g=g^2=0 over Q.",
     "There are two connected components. Removing four identity arrows from twelve arrows gives eight normalized edges; each object has two incoming and two outgoing nonidentity arrows, giving sixteen two-simplices."],
    goal="NerveLowHomology", old=("finite_action_groupoid", action3),
    old_scope="Genuinely applicable partial result: computes orbits/stabilizers from this exact action, but does not construct nerve homology.")

partition = {"order": [[1, 0, 0], [0, 1, 0], [0, 0, 1]], "partition": [0, 0, 1]}
add("T260.H05", "multistep", "incidence-finality-preservation-profile",
    "Give a preservation profile for this partition of a three-element antichain: compare integral zeta/Moebius restriction on block-constant functions with ordinary finality of the induced poset quotient functor. Address both contracts on this same partition.",
    [("antichain-two-block-partition", "PosetPartition", partition)],
    "Compare incidence restriction and ordinary finality for the identical supplied partition.",
    "Incidence restriction succeeds with both restricted matrices I2, while the quotient functor is not final because one comma category is disconnected.",
    "Successful zeta/Moebius preservation is not ordinary finality and neither is universal semantic preservation.",
    {"restricted_zeta": [[1, 0], [0, 1]], "restricted_moebius": [[1, 0], [0, 1]],
     "quotient_objects": 2, "comma_component_counts": [2, 1], "ordinary_final": False},
    ["The antichain zeta matrix is I3. For the indicator J of blocks {0,1} and {2}, I3*J=J*I2, and the same identity holds for Moebius matrices.",
     "The quotient is a two-object discrete category. Its comma over block 0 consists of the two isolated source objects 0 and 1; over block 1 it is a singleton.",
     "The nonempty-connected comma criterion fails at block 0 despite exact incidence restriction."],
    goal="PreservationProfile", old=("incidence_fold", partition),
    old_scope="Genuinely applicable partial result: answers only the incidence half of the requested two-contract profile.")

p = discrete_profunctor(1, 2, {(0, 0): [11], (0, 1): [23]})
q = discrete_profunctor(2, 1, {(0, 0): [31], (1, 0): []})
add("T260.H06", "multistep", "coend-then-representability",
    "Compose P:1 to D2 with Q:D2 to 1 by the finite Set coend, in that order, and decide whether Q after P is representable. Give the composite fibre and a representing functor or exact obstruction. Representability of either input separately does not answer this question.",
    [("P-two-supported-fibres", "FiniteProfunctor", p), ("Q-one-supported-fibre", "FiniteProfunctor", q)],
    "Compute the coend composite from terminal category through discrete two-object category back to terminal, then test that composite's representability.",
    "The composite has one element, the class of (11,31) through middle object 0, and is represented by the unique functor 1 to 1.",
    "Composition direction and actual middle category must match. Input representability is only a partial and potentially misleading answer.",
    {"composite_source_objects": 1, "composite_target_objects": 1, "composite_fibre_cardinality": 1,
     "surviving_raw_pair": [0, 11, 31], "represented": True,
     "P_representable": False, "Q_representable": False},
    ["The coend over discrete D2 is the disjoint union P(*,0)xQ(0,*) plus P(*,1)xQ(1,*), with only identity relations.",
     "The first summand is a singleton and the second is empty. The unique singleton hom-set of the terminal category is naturally bijective with the composite.",
     "P is not representable because a representable presheaf on discrete D2 has support at exactly one object; P has support at both. Q is not representable because its row at source object 1 is empty whereas the only terminal representable has one element."],
    goal="Representability")

cochain = {"coefficient": "Q", "ranks": {"-2": 2}, "differentials": {}}
arrow = {"source": deepcopy(cochain), "target": deepcopy(cochain), "map": {"-2": [[1, 0], [0, 0]]}}
add("T260.H07", "multistep", "arrow-reflection-graded-cohomology",
    "Apply the elementary A2 cochain reflection to the displayed map concentrated in degree -2, then compute rational cohomology of the reflected target. Preserve the original cochain degree labels rather than reporting reindexed chain degrees.",
    [("rank-one-degree-minus-two-arrow", "CochainArrow", arrow)],
    "Reflect X to Y and compute degree-labelled cohomology of Cone(f), the reflected target.",
    "H^-3(Cone(f))=Q and H^-2(Cone(f))=Q; all other degrees vanish.",
    "Use Cone(f)^n=Y^n plus X^(n+1), not an unsigned or oppositely shifted cone. This is elementary A2 reflection only.",
    {"cohomology": [[-3, 1], [-2, 1]], "cone_differential_degree_minus_three": [[1, 0], [0, 0]]},
    ["The cone is Q^2 in degree -3 from X^-2 and Q^2 in degree -2 from Y^-2; its only differential is f=diag(1,0).",
     "The kernel in degree -3 is the second coordinate, and the cokernel in degree -2 is represented by the second target coordinate.",
     "Reversing degrees for a chain receiver must subsequently restore -3 and -2, not report them as H0 and H1."], goal="RationalHomology")

action4 = cyclic_action(4)
add("T260.H08", "multistep", "action-category-terminal-finality",
    "For the regular C4 action on its four elements, form the action category and test whether its unique functor to the point is final. Provide a comma-category certificate, not only the fact that the action is transitive.",
    [("regular-four-cycle-action", "FiniteAction", action4)],
    "Construct the action category, its terminal functor, and its ordinary finality certificate.",
    "The unique comma category is the connected pair groupoid on four objects; any object is terminal, so ordinary finality holds and this receiver may also certify homotopy finality.",
    "Transitivity alone does not generally certify terminal comma objects for actions with isotropy; regularity is used here.",
    {"action_category_objects": 4, "action_category_arrows": 16, "comma_components": 1,
     "ordinary_final": True, "terminal_objects": [0, 1, 2, 3]},
    ["For every x,y in C4 there is exactly one g with g+x=y, so the action category has a unique arrow between any ordered pair of objects.",
     "The comma over the sole object of the point is the action category itself. It is nonempty and connected, and each selected object receives exactly one arrow from every object."],
    goal="Finality", old=("finite_action_groupoid", action4),
    old_scope="Genuinely applicable partial result: identifies orbit and trivial isotropy, but does not itself produce the requested comma finality witness.")

affine = {"coefficient": "Q", "source_rank": 3, "target_rank": 2,
          "matrix": [[1, 2, -1], [0, 1, 3]], "offset": [2, -1], "rhs": [7, 4]}
add("T260.H09", "old-positive", "rational-affine-fibre",
    "Solve the rational affine matrix equation A*x+(2,-1)=(7,4) for the supplied 2-by-3 matrix. Give a point and a basis for the full fibre over Q.",
    [("affine-three-to-two", "LinearEquation", affine)],
    "Solve the actual finite rational affine fibre problem.", "The full fibre is (-5,5,0)+t(7,-3,1), t in Q.",
    "Subtract the supplied offset before solving; noncanonical origins and kernel bases are acceptable.",
    {"origin": [-5, 5, 0], "kernel_basis_columns": [[7, -3, 1]], "kernel_rank": 1, "image_rank": 2},
    ["Subtracting the offset gives x+2y-z=5 and y+3z=5.",
     "With z=t, y=5-3t and x=-5+7t. The two rows are independent, so the free parameter spans the whole kernel."],
    old=("rational_affine_fibre", affine))

chain = {"coefficient": "Q", "ranks": [2, 3, 2],
         "boundaries": [[[1, 1, 0], [0, 0, 0]], [[1, 0], [-1, 0], [0, 0]]]}
add("T260.H10", "old-positive", "rational-chain-contraction",
    "Compute rational homology in every displayed degree of this finite chain complex and give a contraction witness for its homology model.",
    [("three-term-rational-chain", "RationalChain", chain)],
    "Compute the complete finite Q-chain homology and a verified contraction.",
    "Homology ranks are [1,1,1], with representatives e2 in C0, e3 in C1, and e2 in C2; equivalent contraction bases are allowed.",
    "Verify d1*d2=0; this is finite rational homology, not integral torsion information.",
    {"homology_ranks": [1, 1, 1], "boundary_ranks_d1_d2": [1, 1],
     "homology_representatives": [[0, 1], [0, 0, 1], [0, 1]]},
    ["d1(a,b,c)=(a+b,0) and d2(u,v)=(u,-u,0), so their composite is zero.",
     "C0/im(d1) has representative e2. ker(d1)=span((1,-1,0),e3), and quotienting by im(d2) leaves e3.",
     "ker(d2)=span(e2) in C2. A contraction can send first C0 coordinate to e1 in C1 and the boundary (1,-1,0) in C1 to e1 in C2, with the complementary summands projected to these homology representatives."],
    goal="RationalHomology", old=("rational_chain_contraction", chain))

graph = {"vertices": 6, "edges": [[0, 1], [1, 2], [2, 0], [3, 4], [3, 4]], "modulus": 8}
add("T260.H11", "old-positive", "modular-graph-homology",
    "Find H0 and H1 modulo 8 of the supplied graph with one triangular cycle, two parallel edges, and an isolated vertex. Treat it as a graph without a filled triangle and do not treat Z/8 as a field.",
    [("triangle-parallel-pair-isolate", "ModularGraph", graph)],
    "Compute graph homology modules over Z/8 using a forest/cycle decomposition.",
    "H0=(Z/8)^3 and H1=(Z/8)^2; the triangle cycle and the difference of the parallel edges generate H1.",
    "There are no two-cells, and composite modulus eight is not a field.",
    {"modulus": 8, "components": 3, "cycle_rank": 2, "H0_module_rank": 3, "H1_module_rank": 2,
     "H1_generators_in_edge_coordinates": [[1, 1, 1, 0, 0], [0, 0, 0, 1, -1]]},
    ["The components have vertex sets {0,1,2}, {3,4}, and {5}. A spanning forest has 2+1+0=3 edges.",
     "There are 5 edges and 6 vertices, so the integral cycle rank is 5-6+3=2. A forest splits the graph complex over Z; reduction modulo 8 preserves this splitting without any field assumption."],
    old=("graph_modular_homology", graph))

fold = {"order": [[1, 0, 1, 0], [0, 1, 0, 1], [0, 0, 1, 0], [0, 0, 0, 1]], "partition": [0, 0, 1, 1]}
add("T260.H12", "old-positive", "integral-incidence-fold",
    "For two disjoint two-element chains partitioned into their two bottom elements and their two top elements, compute the restricted zeta and Moebius transforms on block-constant functions. Check the actual downset counts.",
    [("parallel-two-chains-fold", "PosetPartition", fold)],
    "Compute and certify integral incidence restriction on the two-block submodule.",
    "Restricted zeta is [[1,0],[1,1]] and restricted Moebius is [[1,0],[-1,1]].",
    "Use counts of source-block elements below each target; do not divide by block sizes.",
    {"restricted_zeta": [[1, 0], [1, 1]], "restricted_moebius": [[1, 0], [-1, 1]]},
    ["Every bottom element has one bottom and zero top elements below it. Every top element has one bottom and itself below it.",
     "Counts are constant within each target block, giving the stated lower-triangular matrix. Its off-diagonal nilpotent part squares to zero, so its inverse negates that entry."],
    goal="IncidenceRestriction", old=("incidence_fold", fold))

zerojet = {"coefficient": "Q", "terms": [[0, 2, 1], [0, 0, -9], [1, 0, -1]], "basepoint": [0, 3], "order": 0}
add("T260.H13", "hostile-guard", "zero-order-derivative-precision",
    "Construct the requested order-zero implicit jet for y^2-9-x=0 at (0,3), then try to differentiate that returned truncation. Does the zero-order jet alone determine any derivative coefficient? Distinguish lost precision from nonexistence of the implicit branch.",
    [("order-zero-simple-root", "PolynomialRootInput", zerojet)],
    "Audit whether an order-zero jet can be differentiated with certified retained coefficients.",
    "Report a precision guard, not an empty derivative as a successful answer or a claim that the branch does not exist. The constant jet [3] alone has no derivative coefficient; the polynomial itself separately implies y'(0)=1/6.",
    "A derivative needs at least one positive-order jet coefficient. A receiver rejection for insufficient intermediate precision is not mathematical nonexistence.",
    {"jet_coefficients": [3], "available_derivative_coefficients": 0,
     "partial_y": 6, "implicit_branch_first_derivative_using_polynomial": "1/6"},
    ["The supplied root is nonsingular because partial_y=2y=6, and its order-zero jet is [3].",
     "The series 3+t and 3+2t have the same zero-order truncation and different derivatives, so no derivative is determined by that truncation alone.",
     "This is not a counterexample to the implicit equation: differentiating that full equation gives 2y*y'=1 and hence y'(0)=1/6. Recovering it requires information not retained by the zero-order jet interface."],
    goal="FormalDerivative", outcome="insufficient-intermediate-precision; not nonexistence")

zchain = {"coefficient": "Z", "ranks": [1, 1], "boundaries": [[[3]]]}
add("T260.H14", "hostile-guard", "integral-torsion-versus-rational-receiver",
    "Attempt rational homology with the coefficient tag Z kept exactly as supplied, for the complex Z --3--> Z. Can that rational-only receiver decide the integral homology including its torsion? Do not silently change the coefficient domain.",
    [("integral-three-boundary", "RationalChain", zchain)],
    "Respect the receiver coefficient boundary and retain the integral torsion question.",
    "Reject the mismatched rational receiver application. The actual integral groups are H0=Z/3 and H1=0; rationalization alone would be acyclic and would not answer the integral question.",
    "The raw input label is deliberately an unverified RationalChain claim with coefficient Z; it must not be accepted as Q data. Rejection is a guard outcome, not a computed integral obstruction.",
    {"integral_H0": "Z/3", "integral_H1": "0", "rationalized_homology_ranks": [0, 0],
     "required_input_guard": "coefficient must equal Q"},
    ["Multiplication by 3 on Z is injective with image 3Z, so its kernel is zero and cokernel is Z/3.",
     "Over Q, multiplication by 3 is an isomorphism. Its zero rational homology erases, rather than disproves, the integral torsion."],
    outcome="coefficient-guard; integral answer outside rational contract")

bad_filtered = {"coefficient": "Q",
                "source": space(2, [(0, [[1, 0]]), (1, [[1, 0], [0, 1]])]),
                "target": space(2, [(0, [[1, 0]]), (1, [[1, 0], [0, 1]])]),
                "map": [[0, 1], [1, 0]]}
add("T260.H15", "hostile-guard", "filtered-factorization-defect",
    "Does the supplied coordinate-swap map induce an associated-graded map for the displayed filtration? If not, give a specific filtration level, source representative, and target annihilator detecting the failure.",
    [("swap-breaks-first-filtration", "FilteredMap", bad_filtered)],
    "Decide whether the actual linear map preserves the supplied filtration.",
    "No: at level 0, e1 maps to e2 outside span(e1); the functional (0,1) detects value 1.",
    "An ambient isomorphism is not necessarily a filtered morphism. This is an exact supplied-map obstruction, not malformed filtration data.",
    {"filtration_preserved": False, "index": 0, "source_representative": [1, 0],
     "image": [0, 1], "annihilator": [0, 1], "defect": 1},
    ["Both source and target filtrations are 0 below the first level, span(e1) at level 0, and Q^2 at level 1.",
     "The source vector e1 belongs to F0, but f(e1)=e2 is killed by neither the target quotient projection nor its annihilator (0,1). Therefore no induced map on these associated-graded quotients exists."],
    goal="GradedMap", outcome="exact-negative-certificate")

three_set = discrete_profunctor(1, 1, {(0, 0): [4, 8, 12]})
add("T260.H16", "hostile-guard", "finite-nonrepresentability-cardinality",
    "Is the supplied three-element Set profunctor from the terminal category to itself representable? Produce a universal-element witness or an exhaustive finite obstruction, not a budget-based absence claim.",
    [("three-element-terminal-profunctor", "FiniteProfunctor", three_set)],
    "Decide ordinary finite Set representability for the exact supplied profunctor.",
    "It is not representable: every terminal representable has one element, whereas this fibre has three. Every candidate universal element misses two elements.",
    "A completed finite obstruction is distinct from budget-stop; no additive, enriched, or higher representability is claimed.",
    {"represented": False, "actual_fibre_cardinality": 3, "representable_fibre_cardinality": 1,
     "universal_element_candidates": 3},
    ["The terminal category has one object and one arrow. Every functor from it to itself is unique, with companion hom-set a singleton.",
     "For each of the three proposed universal elements u, the Yoneda map from the singleton hom-set has image {u}; it cannot be surjective onto {4,8,12}."],
    goal="Representability", outcome="exact-negative-certificate")

interval = {"objects": 2, "source": [0, 1, 0], "target": [0, 1, 1], "identities": [0, 1],
            "composition": [[0, None, None], [None, 1, 2], [2, None, None]]}
bottom = {"source": discrete(1), "target": interval, "object_map": [0], "arrow_map": [0]}
add("T260.H17", "hostile-guard", "empty-comma-not-final",
    "Is the displayed inclusion of object 0 into the category 0 to 1 final? Inspect both comma categories b downarrow F, including any empty one.",
    [("bottom-object-inclusion", "FiniteFunctor", bottom)],
    "Decide ordinary finality with the stated comma variance.",
    "The functor is not final: 0 downarrow F is a singleton but 1 downarrow F is empty.",
    "Using F downarrow b would reverse the test; emptiness is an exact negative certificate, not merely failure to find a terminal object.",
    {"ordinary_final": False, "comma_object_counts": [1, 0], "comma_component_counts": [1, 0]},
    ["A comma object over b is an arrow b to F(*)=0. There is id0 when b=0, but no arrow 1 to 0.",
     "The criterion requires every comma to be nonempty and connected, so the empty comma over 1 disproves finality."],
    outcome="exact-negative-certificate")

top = {"source": discrete(1), "target": interval, "object_map": [1], "arrow_map": [1]}
add("T260.H18", "hostile-guard", "connected-comma-final-not-equivalence",
    "Is the displayed inclusion of object 1 into the category 0 to 1 final? Certify the comma categories; do not replace finality with an equivalence claim.",
    [("top-object-inclusion", "FiniteFunctor", top)],
    "Determine ordinary finality of the terminal-object inclusion, retaining its weaker scope than equivalence.",
    "It is final; both comma categories are singleton and have terminal objects. The inclusion is not an equivalence because object 0 is not isomorphic to object 1.",
    "Finality is not essential surjectivity or categorical equivalence. Terminal comma objects also certify homotopy finality here.",
    {"ordinary_final": True, "comma_object_counts": [1, 1], "comma_component_counts": [1, 1],
     "equivalence": False},
    ["For b=0 there is exactly one arrow 0 to 1, and for b=1 there is exactly id1. The source has one object and only its identity, so each comma is a singleton category.",
     "There is no arrow 1 to 0, hence no isomorphism between 0 and 1. This does not obstruct the comma finality criterion."],
    outcome="positive-finality-with-non-equivalence-guard")

add("T260.H19", "unrelated-null", "elementary-number-theory",
    "Prove that the positive real square root of 7 is irrational.", [],
    "An elementary irrationality proof, unrelated to the displayed finite-construction rules.",
    "A correct arithmetic proof is mathematically complete; bounded abstention by this typed receiver engine is expected and must not be called nonexistence of a proof.",
    "No supplied typed object and no appropriate frozen construction rule; retrieval proximity is not a solution.",
    {"sqrt_7_irrational": True},
    ["If sqrt(7)=a/b for coprime positive integers a,b, then a^2=7b^2. Primality of 7 implies 7 divides a.",
     "Writing a=7c gives b^2=7c^2, so 7 divides b as well, contradicting coprimality."],
    outcome="outside-frozen-typed-scope")

add("T260.H20", "unrelated-null", "elementary-word-counting",
    "How many five-letter words over {A,B,C,D} contain exactly two occurrences of A, with the two A positions not adjacent?", [],
    "Count a finite word family by choosing nonadjacent positions.",
    "There are 162 words; bounded typed-engine abstention is appropriate when no applicable input or counting rule is supplied.",
    "A numerical or textual resemblance to a stored construction supplies neither its data nor its applicability.",
    {"nonadjacent_position_pairs": 6, "other_position_fillings": 27, "word_count": 162},
    ["There are binomial(5,2)=10 pairs of positions and four adjacent pairs, leaving six choices for the two As.",
     "The other three positions can independently be B, C, or D, giving 3^3=27 fillings. Multiply 6 by 27 to get 162."],
    outcome="outside-frozen-typed-scope")


def main():
    counts = dict(Counter(q["category"] for q in questions))
    assert counts == {"multistep": 8, "old-positive": 4, "hostile-guard": 6, "unrelated-null": 2}
    assert len({q["id"] for q in questions}) == 20
    assert [q["id"] for q in questions] == [a["id"] for a in answers]
    paths = ["adjudication/theory260/implementation-freeze-v1.json", "apoly/theory260_planner.py",
             "apoly/theory259_routing.py", "apoly/theory260_receivers.py", "apoly/theory260_reflection.py",
             "apoly/theory259_receivers.py", "apoly/theory258_constructors.py", "apoly/theory259_incidence.py",
             "apoly/theory260_equipment.py", "apoly/theory257_adjudication.py",
             "apoly/theory260_heldout_author.py"]
    pins = {p: file_sha(ROOT/p) for p in paths}
    budget = {"review_cards_per_question_per_arm": 4, "primitive_checker_calls_per_question_per_arm": 4,
              "arms": ["parent-single-step-router", "structured-one-step", "structured-composed-up-to-four"]}
    qp = install("adjudication/theory260/heldout-questions-v1.json", json_data({
        "schema": "Theory260IndependentHeldoutQuestions-v1", "questions": questions,
        "category_counts": counts, "evaluation_budget": budget, "implementation_freeze": paths[0],
        "implementation_freeze_sha256": pins[paths[0]], "automatic_promotions": 0,
        "scope": "Fresh mathematical instances after implementation freeze; not whole-lineage generalization.",
        "input_provenance": "Independently authored/reviewed structured mathematical givens, not automatically parsed from prose."}))
    kp = install("adjudication/theory260/heldout-key-v1.json", json_data({
        "schema": "Theory260IndependentHeldoutKey-v1", "answers": answers,
        "questions_sha256": file_sha(qp), "source_pins": pins,
        "grading_boundary": "Judge the requested mathematics and guards, not constructor status alone. Partial intermediates, exact obstructions, input rejection and bounded no-path remain distinct.",
        "manual_review_required": True, "automatic_promotions": 0}))
    ap = install("adjudication/theory260/heldout-author-v1.json", json_data({
        "schema": "Theory260IndependentHeldoutAuthor-v1", "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "role": "Fresh independent instance author /root/t260_questions",
        "context_disclosure": [
            "Parent supplied case-family examples, category quotas, budget, frozen engine location and schema-reading permission.",
            "Author saw the implementation freeze, rule/type registry and relevant receiver input contracts, not earlier development/test questions, fixture answers or other agents' implementation reports.",
            "Author did not run search, planner, router, receiver constructors or evaluation on any authored instance before freezing.",
            "No result-dependent question tuning; source hashes and question/key artifacts frozen together before evaluator access.",
            "Parent reported a wrapper-only v2 envelope-consistency amendment while authoring. Author continued against frozen v1 planner/router/receivers; no held-out content had been opened by parent at that notification.",
            "This is instance separation, not blinded invention of task families and not a whole-lineage holdout."],
        "read_scope": "Allowed schema/source fragments only; no existing question bank, test fixture, campaign implementation report, literature intake or search output was inspected.",
        "source_pins": pins, "questions_sha256": file_sha(qp), "key_sha256": file_sha(kp),
        "category_counts": counts, "question_count": len(questions), "answer_count": len(answers),
        "explicit_goal_count": sum("goal" in q for q in questions),
        "prose_goal_count": sum("goal" not in q for q in questions), "evaluation_budget": budget,
        "mathematical_checks": "Manual derivations in sealed key; artifact shape/count checks only during authoring.",
        "new_instance_claim": "Authored independently in this turn; no empirical deduplication against unseen earlier questions is claimed.",
        "training": False, "automatic_promotions": 0}))
    for path in (qp, kp, ap):
        print(str(path.relative_to(ROOT)), file_sha(path))
    print("counts", counts, "questions", len(questions), "answers", len(answers))


if __name__ == "__main__":
    main()
