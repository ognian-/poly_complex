"""Fifth-tranche, individually interpreted coordinate source-role review.

No old allocation, current search input, theorem replay, or automatic promotion.
The exact selected payload is retained even when its interpretation is rejected.
"""
from __future__ import annotations
import argparse
import ast
import gzip
import json
import re
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_interfaces import json_pointer
from theory257_role_kernels import SnapshotSources, require
from theory259_coordinate_review import shape
from theory261_bulk_selection import BASELINE, MANIFEST, RECORDS, selected

OUT = "adjudication/theory261/bulk-coordinate-review-v1.jsonl.gz"
SUMMARY = "adjudication/theory261/bulk-coordinate-summary-v1.json"
ARGUMENT = "theory261-bulk-coordinates.md"

# Explicit receiver readings: extraction recipe, retained interpretation, debt.
# A generic pointer is used only where the named source field is the observer.
CONTRACTS = {
"coord-elliptic-ns-v4-character": ("/coordinates/0/values", "The Q-character on NS(E squared)_Q in the H,V,diagonal basis is (3,1,1,-1), at identity, swap, second-factor inversion, and their product; generic End(E)=Z makes this the full rank-three NS receiver.", "Second-factor inversion is not simultaneous inversion; the image V4 action on NS is not the entire automorphism group or a motive equivalence."),
"coord-perfect-euler-k3": ("/coordinates/4/values", "Zero is the Z-valued Euler characteristic of the two-term O_K complex K(3)=[O_K --3--> O_K] in degrees 0,1; K3 names this complex, not a surface.", "Zero Euler characteristic does not mean acyclicity: the native fixture has H1=O_K/3. Retain the differential and base ring."),
"coord-t197-small-diagonal-algebraic-s3-character": ("/degree_characters", "The four rows are Q-characters of the algebraic Hodge packet of Bl_Delta(E cubed), in codimensions 0,1,2,3 and S3 classes identity, transposition, three-cycle: (1,1,1),(7,3,1),(7,3,1),(1,1,1).", "E is complex with End(E)_Q=Q and the center is the small diagonal; this finite algebraic Hodge packet is not the full Chow ring."),
"coord-t197-small-diagonal-algebraic-s3-multiplicity": ("s3-multiplicity", "In codimensions 0..3 the trivial, sign, standard S3 multiplicities are (1,0,0),(3,0,2),(3,0,2),(1,0,0), over Q; standard has dimension two.", "Multiplicity is not representation dimension. Retain the same generic elliptic curve, small-diagonal blowup and algebraic Hodge-packet guard as the character record."),
"coord-rdic-forman-d3": ("/enumerated_checks/2/distribution", "Rows (-7,6),(-5,24),(-3,24) give unweighted Forman edge curvature and multiplicity for B3={0,1,2} cubed with 27 vertices and 54 edges; Z is the count and curvature codomain.", "The row has curvature and multiplicity fields despite the incomplete historical second axis; it is not a weighted conductance-flow law."),
"coord-c6-flow-defect": ("c6-flow", "Ten R-approx curvature-L2 defects belong to the single C6 conductance trajectory at iterations 0,1,2,5,10,25,50,100,200,300.", "These floating observations do not prove global convergence, a rate theorem or exact zero at finite time."),
"coord-heawood-curvature": ("heawood", "The singleton rational -2/3 is the uniform-conductance Lin-Lu-Yau curvature of the Heawood graph with the source high-girth normalization.", "This is not unweighted Forman curvature, a Laplacian eigenvalue, or a claim for arbitrary conductances."),
"coord-t3-ball-r3": ("/balls/2/degree_distribution", "The induced radius-three ball in the trivalent tree has 12 degree-one boundary vertices and 10 degree-three vertices; row fields are degree and multiplicity, valued in Z.", "Its induced degrees differ from ambient degree three; an exhaustion theorem still needs boundary conditions and a compatible limiting receiver."),
"coord-t199-rdic-curvature-d3": ("/dimensions/2/formula/distribution", "The integer pairs (-7,6),(-5,24),(-3,24) are the formula's unweighted Forman curvature/multiplicity distribution for B3.", "The omitted field axis must be restored; equality with the Theory198 vector is shared inherited evidence, not an independent theorem."),
"coord-t199-finite-groupoid-mass": ("mass", "The rational 3/2 is the action-groupoid mass of C2 acting by swapping two of three points and fixing the third: orbit contributions 1 and 1/2.", "Groupoid mass is neither the orbit count two nor the object count three; stabilizer denominators must be retained."),
"coord-t199-fano-spectrum": ("/laplacian_spectrum_exact", "Rows give eigenvalue and multiplicity for the 14-vertex PG(2,2) incidence-graph combinatorial Laplacian: 0 once, 3-sqrt(2) six times, 3+sqrt(2) six times, 6 once; eigenvalues lie in Q(sqrt(2)).", "The multiplicity field is implicit in the historical axes. This finite spectral fingerprint is not a global building-morphism stability theorem."),
"coord-t199-padic-p5": ("p5", "The Z-valued counts 1,7,37,187,937 enumerate vertices in radius 0..4 balls of the valence-six Bruhat-Tits tree for p=5.", "Counts do not construct an apartment map or measurable boundary map; Z is the observer codomain, not the local field."),
"coord-t199-superrigidity-obligations": ("ladder", "Six is the historical number of native filler-ladder stages: representation, action cocycle, measurable boundary map, rank-two incidence, global building morphism, ambient algebraic morphism.", "A count of six obligations does not supply any of these constructors or discharge superrigidity."),
"coord-t199-residuals": ("residuals", "Ten counts entries in the historical Theory199 open-residual list.", "This is governance metadata, not a current frontier census or evidence that any obligation was discharged."),
"coord-t201-bass-moments": ("moments", "The first nine Q-valued edge-trace moments of d-star d for the Bass-Serre C2*C3 cellular complex are 1,2,7,28,119,522,2333,10558,48223, in moment orders 0..8.", "This is the edge cellular operator, not bare adjacency; preserve von Neumann trace normalization, with C1 dimension one and C0 dimension 5/6."),
"coord-t202-tube-spectrum": ("tube", "The exact rational trace masses 1/2,1/2 sit at eigenvalues 0,4 of the finite Vec(Z/2) pointed tube-algebra Laplacian; R is the measure-value receiver.", "This TLJ level-one control does not identify the generic or infinite-depth TLJ tube algebra."),
"coord-t202-gauss-phase": ("gauss", "Five stored complex floating approximations to normalized quadratic Gauss sums are indexed by p=3,5,7,11,13, with additive character exp(2 pi i x/p).", "The historical native-exact/observer-exact label overstates these floats. They are numerical residue-field epsilon shadows, not exact values or local epsilon factors without class-field, conductor and measure conventions."),
"coord-t202-trace-separation": ("trace", "The Z-valued observer pair (2,0) is the positive total trace versus graded supertrace on a two-degree example with one eigenvalue one in each degree.", "A positive faithful trace must not be replaced by signed supertrace; cancellation here does not mean the object is zero."),
"coord-t228-karoubi-ranks": ("karoubi", "The values 1..7 are ranks of the complement I-P for rational cyclic orbit models of lengths 2..8, where P=(1/n)sum kappa^i has rank one.", "Despite the harmonic-rank type name, these are complement ranks, not ranks of P. General relative-cyclic decomposition remains source-scoped, not reproved here."),
"coord-t228-newton-breakpoint": ("newton", "The integer triple (8,0,1) gives N, the positive pilot's half-integral breakpoint count, and the hostile pilot's count, for lambda=1/8 and 1/4 respectively.", "A finite breakpoint discriminator is not a Newton-stratum trace formula; endoscopy, sufficiently large Frobenius and spectral-passage guards remain."),
"coord-t228-search": ("search228", "The historical counts are 111 inherited rules,29 new,140 total,16 retained candidates,3 masked recoveries and4 highlighted missing-input findings.", "The last entry is the publisher's four selected holes, not an exhaustive count of all missing types; search counts do not establish constructions."),
"coord-t229-positroid": ("positroid", "The finite Gr(2,4)(F3) shadow has 130 planes,28 open-positroid points,11 cyclic C4 orbits and9 dihedral D8 orbits; Z is the count codomain and F3 the geometric field.", "Orthogonal complementation is contragredient, not same-action equivariance; object counts do not supply a schober-category equivalence."),
"coord-t230-halo": ("halo230", "The manual historical halo counts 15 hard obligations,7 structural advances and0 hard discharges.", "Seven advances do not mean seven solved benchmark clients, and no current discharge is inferred."),
"coord-t231-schober": ("schober", "The integer profile (24,4,6,3120,520,130) records addresses,cuts,lifts per cut,and object counts in the address-faithful/four-cut/unaddressed quotients of Z/24 times Gr(2,4)(F3).", "This is a finite coherence shadow; categorical schobers, braid coherence and missing 2-cells are not constructed by quotient counts."),
"coord-t232-db": ("db", "The profile counts 4 rational even Tate-algebra basis elements,18 path-contraction test inputs,6 selected Hochschild chains,then ranks b2=1,B0=1,and the displayed degree-one mixed residual=0.", "The all-even square-zero identity-comparison model is not the full mixed-Hodge cdga of the blowup; two ambient chains are not individually relative."),
"coord-t232-adjudication": ("adjud232", "The historical integers count 41 search candidates,27 admitted,14 blocked/proposal and16 separately rejected false identifications.", "The first three form a partition; the false-identification controls are a separate population, not additional search candidates or proofs."),
"coord-t232-corpus": ("corpus232", "Eight source audits accompany archived wave31 markers for 2002 mirrored items,1944 pass1 items,806 cohort items and85 unique cards.", "The last four are named historical markers, not a fresh mirror query or independently verified theorem counts."),
"coord-t234-cube-response": ("cube", "The stored integer triple (8,1,7) is a native publisher declaration, but its conditional-projection rank interpretation is rejected: on eight cube states E[-|X0] has ranks (2,6), not (1,7).", "On the mean-zero seven-dimensional subspace the ranks are (1,6). To retain (8,1,7), a different span(X0) projection must be named and checked; do not silently substitute that receiver or overwrite the payload."),
"coord-t234-Orlov-Betti": ("/GradedOrlovConvention/Betti_profile", "The Z-valued Betti numbers 1,3,3,1 are ranks in homological degrees 0..3 of the three-equation plane Koszul resolution with internal twists 0,-1,-2,-3.", "Ranks do not choose the common internal shift/window torsor or construct a global Orlov family functor."),
"coord-t235-bellman-KL": ("bellman", "The integers (5,2) count five numerical sanity clients and the two Fenchel variables p,theta in the stated analytic Bernoulli-KL/Legendre identity; q parametrizes theta.", "The historical axis exact-samples is inaccurate for the floating clients. The separately stated exact analytic identity is inherited, not proved by these samples or identified with global Courtade-Kumar proofs."),
"coord-t235-U-Cayley": ("cayley", "The positive-unipotent U(F3) subgroup of Sp4(F3) has 81 vertices,324 directed Cayley edges,undirected degree4 and diameter6 for the declared simple-root generators and inverses.", "F3 is the group-entry field and Z the count codomain; this is neither the whole Sp4 group nor an affine-flag/parahoric sheaf construction."),
"coord-t235-corpus": ("corpus235", "The archived index counts 38471 papers,2006 mirrored versions,2019 extractions,36 candidate cards and13 intake entries.", "Versions, extractions and cards are different populations; these historical counts neither describe today's corpus nor confer mathematical authority."),
"coord-t236-search": ("search236", "The historical search has 479 inherited rules,63 new,542 total,61 retained candidates and18 hostile erasure controls.", "Counts are bounded proposal metadata, not independent discoveries, causal performance evidence or promoted mathematics."),
"coord-t236-adjudication": ("adjud236", "The five integer counts are 61 search candidates,12 corpus candidates,45 admitted search candidates,16 blocked/proposal search candidates and28 separately rejected false identifications.", "Only 45+16=61 is the search partition; corpus candidates and hostile false identifications are different populations."),
"coord-t236-halo": ("halo236", "Fifteen obligations have six specifically named locally strengthened conditioned statuses and zero hard discharges.", "This manual status classification is not a theorem count or a claim that six standing benchmarks were solved."),
"coord-t237-response": ("response", "The flat response-local-system observer records rank6,49 pair checks,and circle H0,H1 dimensions1,1 in characteristic zero.", "Integer-valued dimensions do not erase coefficient characteristic: the archived positive-characteristic clients have extra invariants. General EML/DAG flatness is not established."),
"coord-t238-trajectories": ("trajectories", "The historical training export counts426 records,1511 steps,491 rules,59 new prospective rich records and10 native rich fields.", "Record counts are not independent effective samples or a proof of safe learned action; inherited partial records and whole-lineage leakage guards remain."),
"coord-t238-adjudication": ("adjud238", "The historical adjudication has83 candidate entries,8 macro entries,32 portfolio reviews,16 later-deck reviews and0 automatic promotions.", "Overlapping manual populations must not be added as independent theorem counts; no new admission is made here."),
"coord-t239-blowup-chow-hodge": ("/orthogonal_blowup_client/Chow_dimensions_by_codimension", "For the rational Tate client Bl_P1(P3), codimension0..3 Chow dimensions are1,2,2,1, matching even Betti dimensions through the compatible blowup summands.", "This specific same-object cycle-class comparison is not a universal Hodge theorem, and rational dimensions do not imply integral saturation."),
"coord-t240-semistable": ("semistable", "The integer profile gives weights(4,1,1,1,1),weighted degree8,two reduced SNC components,and the named exceptional primitive transverse candidate rank49 after t=r^8.", "Candidate rank49 does not produce nonzero Chow classes or transfer them to a general smooth fibre; central-fibre and branch guards remain."),
"coord-t240-categorical": ("categorical", "The relative gauged-LG SOD has d8,N6,mu=d-N=2 and complement indices -1,0; the final49 addresses the separately selected exceptional packet.", "The49 is not the rank of an already realized relative cycle-class map. Affine/LG total-space SOD is not a global projective Orlov family or a Chow-cycle producer."),
"coord-t246-fermat-hodge": ("fermat", "On the fixed Fermat octic the primitive/total rational Hodge ranks are5881/5882 while primitive/total complex h22 dimensions are9331/9332; h squared supplies the added one.", "Rational Hodge rank and complex Hodge dimension are different receivers; character counts alone do not prove algebraicity or apply to arbitrary octics."),
"coord-t248-db-two-cell": ("two-cell", "The rational restricted source companion has two cells R and eta_R=1|R,one detected nonzero degree-one companion via the Tate Euler map2R,and zero supplied full relative mixed-complex comparisons.", "Tate degree two is not cohomological degree two. Full relative comparison, filtration, integral order-two character and native geometry remain open."),
"coord-t248-search": ("search248", "The historical receipt contains19 checks and0 automatic promotions.", "Nineteen checks are not nineteen independent constructions or a global search-completeness theorem."),
"coord-t249-mixed-period": ("period", "One of four selected mixed Jacobian targets survives and three vanish; the final1 flags the proved reduced split-axis statement for the same labelled flat class in the specified analytic bidisc.", "The final flag requires the companion native period argument, not finite targets alone. It is neither a general period rank nor exclusion of all nonsplit directions or other classes."),
"coord-t250-preprobe": ("preprobe", "Five frozen historical questions yielded10 strict and12 abductive retained portfolio entries, counted with their question occurrences.", "Portfolio entries are proposals, not independent mechanisms, successful native constructions or mathematical verifications."),
"coord-t252-metric-shortcut": ("metric", "Three unit-edge charts glue on five vertices; a named chart pair at distance3 has union distance2,so the shortening gap is1.", "This fixed union-edge metric obstruction does not rule out all alternative gluing categories; retain named chart, vertices and required edges."),
}


class Sources(SnapshotSources):
    def path(self, relative):
        require(not re.search(r"theory261[-_](search|blind|heldout|development)", relative), "sealed current search input")
        return super().path(relative)


def matrix_rank(rows):
    """Only extract ranks of the small, explicitly selected source matrices."""
    a = [[Fraction(x) for x in row] for row in rows]
    rank = 0
    for col in range(len(a[0]) if a else 0):
        pivot = next((k for k in range(rank, len(a)) if a[k][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        q = a[rank][col]; a[rank] = [x/q for x in a[rank]]
        for k in range(rank+1, len(a)):
            q = a[k][col]; a[k] = [x-q*y for x,y in zip(a[k],a[rank])]
        rank += 1
    return rank


class CoordinateReview:
    def __init__(self):
        self.s = Sources()

    def extract(self, kind, d, p):
        anchors, extra, operands, fixes = [], [], {}, []
        def at(pointer):
            anchors.append(pointer); value = json_pointer(d,pointer)
            operands[pointer] = value; return value
        def native(path, pointer):
            value = json_pointer(self.s.data(path),pointer)
            extra.append(self.s.ref(path,json_pointer=pointer)); operands[path+pointer] = value
            return value
        def text_anchor(path, needle):
            content = self.s.text(path); require(needle in content, "missing reviewed text anchor: "+needle)
            extra.append(self.s.ref(path,line=content[:content.index(needle)].count("\n")+1,anchor=needle))
        def literal(theory):
            path = f"apoly/theory{theory}_publication.py"
            calls = [n for n in ast.walk(ast.parse(self.s.text(path))) if isinstance(n,ast.Call) and n.args and isinstance(n.args[0],ast.Constant) and n.args[0].value==p["id"]]
            require(len(calls)==1,"ambiguous publisher declaration")
            literals=[]
            for arg in calls[0].args:
                try: literals.append(ast.literal_eval(arg))
                except (ValueError,TypeError): pass
            require(p["values"] in literals,"publisher has no exact selected literal")
            extra.append(self.s.ref(path,line=calls[0].lineno,anchor=p["id"]))
            return p["values"]
        def refinement(kind, **kw):
            fixes.append({"kind":kind,"values_unchanged":True,**kw})

        if kind.startswith("/"):
            value=at(kind)
        elif kind=="s3-multiplicity":
            chars=at("/degree_characters")
            value=[[(a+3*b+2*c)//6,(a-3*b+2*c)//6,(a-c)//3] for a,b,c in chars]
            at("/blowup_codimension_one_decomposition")
            require(all((a+3*b+2*c)%6==(a-3*b+2*c)%6==(a-c)%3==0 for a,b,c in chars),"S3 multiplicity integrality")
        elif kind=="c6-flow":
            client=at("/clients/0")
            require(client["graph"]=="C6" and [r["step"] for r in client["trajectory"]]==p["axes"][0]["labels"],"C6 iteration axis")
            value=[r["curvature_l2"] for r in client["trajectory"]]
        elif kind=="heawood": value=[at("/clients/1/uniform_curvature")]
        elif kind=="mass": value=[at("/groupoid_cardinality")]
        elif kind=="p5":
            rows=[r for r in at("/clients") if r["prime"]==5]
            require([r["radius"] for r in rows]==list(range(5)),"p5 radius order")
            value=[r["vertices"] for r in rows]
        elif kind=="ladder": value=[len(at("/steps"))]
        elif kind=="residuals": value=[len(at("/open"))]
        elif kind=="moments": value=at("/edge_trace_moments")[:9]
        elif kind=="tube":
            rows=at("/laplacian_spectral_measure")
            require([r["eigenvalue"] for r in rows]==[0,4],"tube spectral axis")
            value=[r["trace_mass"] for r in rows]
        elif kind=="gauss":
            rows=at("/rows"); require([r["p"] for r in rows]==[3,5,7,11,13],"Gauss prime axis")
            value=[r["epsilon"] for r in rows]
            text_anchor("apoly/theory202_math.py","def tame_gauss_packet(")
            refinement("authority-refinement",reviewed_authority="floating-computational-observer",reason="The retained complex numbers have floating approximation errors, not exact algebraic encodings.")
        elif kind=="trace":
            r=at("/counterexamples/0"); value=[r["positive_total_trace"],r["supertrace"]]
        elif kind=="karoubi":
            rows=at("/relative_cyclic_harmonic_carrier/finite_cyclic_models")
            require([r["cycle_length"] for r in rows]==list(range(2,9)) and all(r["projector_rank"]==1 for r in rows),"cyclic rank convention")
            value=[r["complement_rank"] for r in rows]
            refinement("observer-name-refinement",reviewed_name="KaroubiComplementRankProfile",reason="Stored values are ranks of I-P, not of the harmonic projector P.")
        elif kind=="newton":
            r=at("/newton_trace_adapter/finite_breakpoint_pilot")
            value=[r["positive"]["N"],len(r["positive"]["half_integral_breakpoints"]),len(r["hostile"]["half_integral_breakpoints"])]
        elif kind=="search228":
            value=[at("/"+k) for k in ("inherited_rule_count","new_rule_count","rule_count","retained_candidate_count")]+[len(at("/masked_recovery"))]
            findings=at("/search_findings")
            require(len(findings)==5 and "constructible" in findings[0] and all(any(word in x for word in ("hole","requires","stop","conditionally")) for x in findings[1:]),"four highlighted holes")
            value += [len(findings)-1]; require(value==literal(228),"publisher finding count")
            refinement("axis-refinement",reviewed_component="four-highlighted-missing-input-findings",reason="This is a selected findings count, not all open types.")
        elif kind=="positroid":
            r=at("/contragredient_cyclic_shadow")
            value=[r[k] for k in ("all_plane_count","open_positroid_count","C4_orbit_count","D8_orbit_count")]
        elif kind=="halo230": value=[at("/summary/"+k) for k in ("hard_obligations","structural_advances","hard_discharges")]
        elif kind=="schober":
            r=at("/carrier"); cuts=r["four_cut_decomposition"]
            require(len({x["lift_count"] for x in cuts})==1,"unequal cut lifts")
            value=[r["address_count"],len(cuts),cuts[0]["lift_count"]]+[r["objects"] for r in at("/quotient_ladder")]
        elif kind=="db":
            value=[len(at("/FiniteTateAlgebra/basis")),len(at("/DBPathCdga/contraction_basis_tests")),sum(map(len,at("/NativeCyclicCompanion/selected_chains").values()))]
            value += [matrix_rank(at("/NativeCyclicCompanion/"+k)) for k in ("b2","B0","mixed_degree1_matrix")]
        elif kind=="adjud232": value=[at("/summary/"+k) for k in ("search_candidates","admitted","blocked_or_proposal","false_identifications_rejected")]
        elif kind=="corpus232":
            value=[len(at("/source_audits"))]
            markers=at("/broad_corpus/markers")
            for marker,n in (("mirrored_2002",2002),("pass1_1944",1944),("cohort_806",806),("cards_85_unique",85)):
                require(markers[marker] is True,"historical corpus marker"); value.append(n)
            require(value==literal(232),"corpus publisher")
        elif kind=="cube":
            r=at("/BooleanCube"); require(r["dimension"]==3 and r["states"]==8 and r["conditional_projection"]=="P_K=E[-|X_0]","cube receiver")
            text_anchor("apoly/theory234_markov.py","def conditional_expectation(n, retained):")
            text_anchor("apoly/theory234_markov.py","projection = conditional_expectation(n, (0,))")
            text_anchor("apoly/theory234_markov.py","complement = subtract(identity(len(points)), projection)")
            value=literal(234)
            refinement("semantic-rejection",source_projection_ranks=[2,6],mean_zero_projection_ranks=[1,6],reason="P has two constant 4-by-4 blocks, not rank one on the full eight-state carrier.")
        elif kind=="bellman":
            r=at("/BellmanSpectralDual"); value=[len(r["samples"]),2]
            require(r["identity"]=="F(p)+F*(theta)-p theta=KL(Ber(p)||Ber(q))" and value==literal(235),"Fenchel variables")
            refinement("axis-refinement",reviewed_labels=["numerical-sanity-clients","Fenchel-pair-variables"],reason="The five floating samples are not exact computations; the analytic identity has separate inherited authority.")
        elif kind=="cayley": value=[at("/U_F3_CayleyCongruence/"+k) for k in ("vertices","directed_edges","undirected_degree","diameter")]
        elif kind=="corpus235": value=[at("/corpus_index/"+k) for k in ("papers","mirrored_versions","extractions","candidate_cards")]+[len(at("/candidate_intake"))]
        elif kind=="search236": value=[at("/"+k) for k in ("inherited_rule_count","new_rule_count","rule_count","retained_candidate_count")]+[len(at("/hostile_erasure_controls"))]
        elif kind=="adjud236": value=[at("/summary/"+k) for k in ("search_candidates","corpus_candidates","admitted_search","blocked_or_proposal_search","false_identifications_rejected")]
        elif kind=="halo236":
            rows=at("/obligations")
            changed={"higher-jet-local-strengthening","tangent-gate-sharpened","second-congruence-stage-exact","residual-span-sharpened","source-authorized-finite-free","correction-sensitive-trigger"}
            require(set(r["conditioned_status"] for r in rows)==changed|{"no-discharge","unchanged-guarded","unchanged-negative-guard"},"halo status interpretation changed")
            value=[len(rows),sum(r["conditioned_status"] in changed for r in rows),at("/hard_discharges")]
        elif kind=="response":
            r=at("/FlatResponseLocalSystem")
            value=[r["rank"],r["pair_checks"],r["circle_cohomology_characteristic_zero"]["H0_dimension"],r["circle_cohomology_characteristic_zero"]["H1_dimension"]]
        elif kind=="trajectories": value=[at("/statistics/"+k) for k in ("records","steps","rules","new_prospective_rich_records","native_rich_fields")]
        elif kind=="adjud238": value=[len(at("/"+k)) for k in ("candidate_adjudications","macro_adjudications","portfolio_reviews","later_deck_reviews")]+[at("/automatic_promotions")]
        elif kind=="semistable":
            value=at("/weighted_local_check/weights")+[at("/weighted_local_check/weighted_degree")]
            model=at("/degree8_semistable_model/model"); require("D_1" in model and "D_2" in model,"two semistable components")
            value += [2,at("/ExceptionalPlaneCandidate/primitive_transverse_rank")]
        elif kind=="categorical":
            r=at("/Hirano_relative_total_space_SOD/numerics")
            value=[r[k] for k in ("d","N","mu_d_minus_N")]+r["base_complement_indices"]
            value += [native("theory240-semistable.json","/ExceptionalPlaneCandidate/primitive_transverse_rank")]
            at("/GlobalOrlovFamily_status"); at("/GlobalOrlovFamily_status/abstract_projection_guard")
            refinement("additional-definition-provenance",reason="The final49 names the companion exceptional packet; it is not derived from the SOD numerics.")
        elif kind=="fermat":
            value=[at("/primitive_rational_Hodge_rank"),at("/total_rational_Hodge_rank_with_hyperplane_square"),at("/hodge_profile_primitive/3")]
            value += [value[-1]+1]
        elif kind=="two-cell":
            text_anchor(p["provenance"]["path"],"V_R=\\langle R,\\eta_R\\rangle")
            text_anchor(p["provenance"]["path"],"D_T(R)=2R")
            text_anchor(p["provenance"]["path"],"It does not arise from a strict multiplicative map")
            value=literal(248)
        elif kind=="search248": value=[at("/check_count"),at("/automatic_promotions")]
        elif kind=="period":
            targets=at("/mixed_targets"); value=[sum(x is not None for x in targets),sum(x is None for x in targets),1]
            text_anchor("theory249-hodge-agent.md","f(t,s)=s\\,g(t,s)")
            text_anchor("theory249-hodge-agent.md","exactly the reduced split axis")
            require(value==literal(249),"period publisher")
            refinement("additional-definition-provenance",reason="The reduced-axis flag needs the native analytic period/division argument, not the Jacobian target array alone.")
        elif kind=="preprobe":
            rows=at("/results"); value=[len(rows)]+[sum(len(r[mode]["portfolio"]) for r in rows) for mode in ("strict","abductive")]
        elif kind=="metric":
            r=at("/exact"); require(len(r["shortened_pairs"])==1,"named shortened pair")
            chart,u,v,old,new=r["shortened_pairs"][0]
            operands["shortened_pair_semantics"]={"chart_index":chart,"vertices":[u,v],"chart_distance":old,"union_distance":new}
            value=[len(r["charts"]),r["pushout_vertices"],old,new,old-new]
        else: raise ValueError("unreviewed coordinate extraction")

        rid=p["id"]
        if rid=="coord-elliptic-ns-v4-character":
            native("theory196-elliptic-ns-v4-action.json","/character")
            require(native("theory195-elliptic-graph-lattice.json","/generic_End_E")=="Z","generic elliptic NS guard")
            text_anchor("theory196-elliptic-ns-v4-action.md","inversion")
            refinement("receiver-guard-refinement",reason="Interpret inversion as second-factor inversion on the generic rank-three NS lattice.")
        if rid=="coord-perfect-euler-k3":
            r=native("theory196-perfect-complex-fixtures.json","/fixtures/0")
            require(r["id"]=="K3" and r["differentials"]==[[[3]]],"K(3) definition")
        if "small-diagonal" in rid:
            at("/guards"); require(at("/full_Chow_ring_claimed") is False,"algebraic Hodge packet guard")
        fields={"coord-rdic-forman-d3":["curvature","multiplicity"],"coord-t199-rdic-curvature-d3":["curvature","multiplicity"],"coord-t3-ball-r3":["degree","multiplicity"],"coord-t199-fano-spectrum":["eigenvalue","multiplicity"]}
        if rid in fields:
            refinement("axis-refinement",axis=1,reviewed_labels=fields[rid],reason="The stored rows have two fields; the historical field axis is incomplete.")
        return value,anchors,extra,operands,fixes

    def adjudicate(self,row):
        p,occ=self.s.selected_occurrence(row)
        require(row["collection"]=="coordinates" and p["id"] in CONTRACTS,"unallocated coordinate")
        kind,meaning,debt=CONTRACTS[p["id"]]; path=p["provenance"]["path"]
        d=self.s.text(path) if path.endswith(".md") else self.s.data(path)
        cited=p["provenance"].get("source_sha256",p["provenance"].get("source_digest"))
        pin_kind="raw-byte-sha256" if cited==self.s.pins[path] else "embedded-semantic-digest" if isinstance(d,dict) and cited==d.get("digest") else None
        require(pin_kind is not None,"native source pin mismatch")
        require(shape(p["values"])==p["shape"] and digest(p["values"])==p["raw_value_hash"],"value shape/hash")
        require(p["shape_hash"] in [digest(p["shape"]),digest({"type":p["coordinate_type"],"shape":p["shape"],"symmetry":p["symmetry"]}),digest({"coordinate_type":p["coordinate_type"],"shape":p["shape"],"symmetry":p["symmetry"]})],"shape convention")
        value,anchors,extra,operands,fixes=self.extract(kind,d,p)
        require(value==p["values"],f"selected value/source mismatch {p['id']}: {value}")
        rejected=p["id"]=="coord-t234-cube-response"
        return {"schema":"Theory261CoordinateSourceRole-v1","baseline_commit":BASELINE,
            "record_id":row["record_id"],"collection":"coordinates","stratum":row["stratum"],"payload_sha256":row["payload_sha256"],"selected_payload":p,
            "theory261_review_stage":"CoordinateReview","kernel_id":"individually-reviewed-coordinate-extraction",
            "review_complete":True,"record_role_verified":not rejected,"disposition":"reviewed-role-rejection" if rejected else "source-role-verified-with-retained-guards",
            "retained_claim":meaning,"reviewed_claim":meaning,"operative_claim":meaning,
            "retained_debt":[debt,"Native mathematical authority is retained as historical attribution, not recertified or promoted by this coordinate review."],
            "reviewed_carrier":p["carrier"],"original_coefficient":p["coefficient"],"original_axes":p["axes"],"axes_and_coefficient_interpretation":meaning,
            "original_authority":p["authority"],"underlying_claim_authority":p["authority"],"native_operands":operands,
            "source_provenance":{"cited_digest":cited,"interpretation":pin_kind,"value_anchors":anchors},
            "support_sources":[occ,self.s.ref(path,value_anchors=anchors)]+extra,"advisory_refinements":fixes,
            "mathematical_claim_verified":False,"math_claim_verified":False,"fresh_mathematical_result":False,"automatic_promotions":0,
            "historical_full_computation_replayed":False,"authority":"advisory source-role interpretation only, not theorem verification","main_adjudication_status":"pending"}


def run(write=False):
    review=CoordinateReview(); rows=[r for r in selected() if r["collection"]=="coordinates"]
    require(len(rows)==47 and {r["record_id"] for r in rows}==set(CONTRACTS),"fresh exact coordinate allocation differs")
    out,errors=[],[]
    for row in rows:
        try: out.append(review.adjudicate(row))
        except (ValueError,KeyError,FileNotFoundError,TypeError,IndexError) as err:
            errors.append({"record_id":row["record_id"],"error":str(err),"status":"unsupported-exception-not-admitted"})
    hostiles=[]
    for key,val in (("values",[7]),("carrier","K3 surface"),("coefficient","F2"),("axes",[]),("authority","formally verified")):
        row=deepcopy(rows[0]);row["payload"][key]=val
        try:review.adjudicate(row)
        except ValueError:hostiles.append("reject-tampered-"+key)
        else:raise ValueError("tampered selected payload accepted")
    require(all(review.s.verify_unchanged().values()),"source changed during review")
    summary={"schema":"Theory261-coordinate-source-role-summary-v1","baseline_commit":BASELINE,
        "allocated":len(rows),"completed":len(out),"exceptions":errors,
        "record_role_verified":sum(r["record_role_verified"] for r in out),
        "reviewed_role_rejections":[r["record_id"] for r in out if r["disposition"]=="reviewed-role-rejection"],
        "mathematical_claims_verified":0,"fresh_mathematical_results":0,"automatic_promotions":0,
        "selection_manifest_sha256":file_sha(ROOT/MANIFEST),"selected_records_sha256":file_sha(ROOT/RECORDS),
        "exact_selected_coordinate_ids":sorted(CONTRACTS),"source_pins":review.s.pins,
        "advisory_refinement_rows":sum(bool(r["advisory_refinements"]) for r in out),
        "advisory_refinement_kinds":dict(Counter(f["kind"] for r in out for f in r["advisory_refinements"])),
        "hostile_rejections":hostiles,"historical_generators_executed":0,"Lean_builds_replayed":0,
        "reviewer_context":"fresh47 native coordinate review; no old allocation or current search code/design/tests/results consumed",
        "main_adjudication_status":"pending"}
    if write:
        require(not errors,"unsupported exceptions remain; inspect without writing incomplete coverage")
        install(OUT,gzip.compress("".join(json.dumps(r,sort_keys=True)+"\n" for r in out).encode(),mtime=0))
        summary.update(decision_records=OUT,decision_records_sha256=file_sha(ROOT/OUT),
            code_pins={p:file_sha(ROOT/p) for p in ("apoly/theory261_bulk_coordinates.py","apoly/theory259_coordinate_review.py","apoly/theory257_role_kernels.py","apoly/theory257_interfaces.py","apoly/theory257_adjudication.py","apoly/theory261_bulk_selection.py")},
            argument_pins={ARGUMENT:file_sha(ROOT/ARGUMENT)})
        install(SUMMARY,json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if not k.endswith("pins") and k!="exact_selected_coordinate_ids"},indent=2))
    return out,summary,review


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    run(parser.parse_args().write)
