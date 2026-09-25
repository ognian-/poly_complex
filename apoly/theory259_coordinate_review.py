"""Fixed 47-row Theory259 coordinate source-role review; never theorem promotion.

Default execution is read-only. --write freezes only the owned review ledger and
summary, refusing to overwrite different bytes. Historical generators are not
imported or executed. The mathematical interpretations below are individually
authored; successful extraction is not a proof of their underlying theorems.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
from fractions import Fraction
import hashlib
import json

from theory257_adjudication import ROOT, digest, file_sha, install
from theory257_interfaces import json_pointer
from theory257_role_kernels import SnapshotSources, require

BASELINE = "c908a55c36be8fbb3a0c946af17f99a9159f9ae9"
ALLOCATION = "adjudication/theory259/bulk-observer-allocation-v1.json"
ALLOCATION_SHA = "abd56f6e56fa672c40e5da94e46b6787026dcaf6a9f703335ac91a8f26a423e1"
OUTPUT = "adjudication/theory259/coordinate-review-v1.jsonl"
SUMMARY = "adjudication/theory259/coordinate-review-summary-v1.json"
ARGUMENT = "theory259-coordinate-review.md"

# id -> (explicit extraction recipe, mathematical meaning, retained debt).
# No fallback interpretation is permitted for an unlisted ID.
CONTRACTS = {
 "coord-perfect-rank-k3": ("/coordinates/0/values",
   "[1,1] lists the ranks over O_K in complex degrees 0 and 1 of K(3)=[O_K --3--> O_K]. Z is the coefficient of the rank-valued observer, not the base ring of the complex. K3 is its fixture name, not a K3 surface.",
   "Term ranks do not determine differentials, torsion cohomology or equivalence; the identity complex has the same ranks."),
 "coord-mbar08-lefschetz-shapes": ("/L_shapes",
   "Rows are d=0..4 for multiplication by kappa on A^d(Mbar_0,8) over Q; each pair is [target dimension, source dimension]. The Hilbert vector [1,99,715,715,99,1] determines these five shapes.",
   "Matrix shape alone proves neither rank, Hard Lefschetz nor Hodge-Riemann definiteness; positive-class/source hypotheses remain separate."),
 "coord-mbar08-times-e-hodge": ("hodge_grid",
   "The 7 by 7 array is h^(p,q)(Mbar_0,8 x E), p then q, obtained from the diagonal Chow/Hodge polynomial times (1+u+v+uv). Entries are dimensions over C, not rational Hodge-class dimensions.",
   "Kunneth and the stated smooth projective product receiver are retained; an equal Hodge diamond does not identify a carrier or produce cycles."),
 "coord-untilt-stage-degree": ("/stage_degrees",
   "The integer entries are [Q_3(3^(1/3^n)):Q_3]=3^n, n=0..6. The native polynomials X^(3^n)-3 are Eisenstein at 3 with compatible roots pi_n=pi_(n+1)^3.",
   "Finite extension degrees do not construct the completed perfectoid field, tilt/untilt comparison, or a categorical equivalence."),
 "coord-t197-blowup-genus-hodge-response": ("/response_per_genus",
   "For Bl_C(A), A an abelian threefold and C a smooth codimension-two curve, increasing genus by one adds one in Hodge bidegrees (1,2) and (2,1). This is the genus derivative of H(A)+uv H(C), not the full Hodge diamond.",
   "Keep smooth center, codimension two and fixed ambient object; matching a response does not identify the genus-one and genus-seven blowups."),
 "coord-t197-blowup-genus-betti-response": ("/betti_response_per_genus",
   "Diagonal sums of the preceding genus response give only delta b_3=2 in degrees 0..6; the Euler response is -2. Integer values are ranks, not coefficient-field choices for a cohomology realization.",
   "Betti response forgets Hodge bidegrees and the center embedding; the blowup hypotheses remain essential."),
 "coord-t197-rdic-b3-lazy-ollivier": ("/boxes/2/ollivier_half_lazy_distribution",
   "On the graph of {0,1,2}^3, rows pair half-lazy Ollivier edge curvatures 1/30,1/20,1/12 with edge multiplicities 6,24,24. The masses sum to 54 unoriented edges.",
   "Retain half-laziness and graph metric; these are not Forman or Bakry-Emery values and do not alter cell dimensions."),
 "coord-t197-p3-weighted-carry-total20": ("/sample_profiles/1/weighted_carry_profile",
   "At p=3, k=0..20 indexes the rational weighted defect w_3(k)+w_3(20-k)-w_3(20)=sum_i c_i 3^(-i). It is 1/3 for the twelve displayed carry positions and zero otherwise.",
   "Weighted carry defect is not the unweighted Kummer valuation sum_i c_i; digit order and normalization p/(p^2-1) remain fixed."),
 "coord-t197-gm-component-counts": ("components",
   "The seven-vertex Godsil-McKay switching pair has two connected components before switching and one afterwards, despite equal adjacency characteristic polynomials and exact conjugation.",
   "Adjacency cospectrality does not preserve connectedness, degree profiles or the cellular Laplacian; the coordinate is an incidence separator."),
 "coord-rdic-forman-d4": ("/enumerated_checks/3/distribution",
   "For unweighted B4, each stored row is [Forman curvature, multiplicity], ordered by curvature -11,-9,-7,-5. F(4,m)=3-8-2m and M(4,m)=4*2^(4-m)*binomial(3,m) give 8,48,96,64 edges.",
   "The historical second axis has one label but two values per row; preserve values and append a two-field axis clarification. No weighted-flow claim follows."),
 "coord-c6-curvature": ("c6",
   "The scalar 0 is uniform-conductance Lin-Lu-Yau curvature of C6 in the fixed graph metric. Its degree is two and girth six.",
   "It is not a zero spectrum, vanishing topology, or proof that the separately recorded numerical flow converges on arbitrary graphs."),
 "coord-condensed-square-guards": ("condensed",
   "Four counts the guards additive group only, profinite topology, concrete fibrancy, and limit-preservation source theorem for the finite/profinite condensed affine-cubes square.",
   "The cited flow-comparison cube does not contain that guard list; add the native condensed-cubical packet. Four guards do not establish a condensed-perfectoid equivalence."),
 "coord-t199-psl2-euler": ("psl2",
   "The L2 cellular Euler characteristic of C2*C3=PSL2(Z) is 1/2+1/3-1=-1/6, using reciprocal finite-stabilizer trace dimensions in ordinary chain degrees 0 and 1.",
   "Do not replace it by the bare quotient graph Euler characteristic 1 or by a fractional chain grading."),
 "coord-t199-source-authority": ("source_counts",
   "[4,4] counts entries of the native external_local and external_urls dictionaries. These are two citation populations, not eight reconstructed theorems or a mathematical authority score.",
   "Only the historical registry census is checked here; external URLs or mirrored papers are not reaudited by counting them."),
 "coord-t200-cyclic-cdf-n8": ("cyclic8",
   "For C8, the three numbers are the maximum CDF discrepancy on a 401-point grid, the largest heat discrepancy among t=0.1,0.5,1,2,5, and log of the nonzero-mode pseudodeterminant divided by 8. They are stored floating diagnostics.",
   "Refine native-exact to floating-computational-observer, preserving values. Grid maximum is not a certified continuum supremum; floating heat/log evaluations carry no rigorous analytic error certificate."),
 "coord-t200-bass-weights": ("/unimodular_type_weights",
   "The C2 and C3 vertex-type probabilities on the (2,3)-biregular Bass-Serre tree are normalized reciprocal stabilizer masses: (1/2,1/3)/(5/6)=(3/5,2/5), satisfying balanced edge mass.",
   "These exact rational weights are embedded in an R-valued observer; adjacency root law is not silently the cellular chain Laplacian or an unweighted quotient law."),
 "coord-t200-k7-tl6": ("catalan",
   "132 seven-leaf binary trees/K7 vertices correspond to 132 noncrossing pairings on twelve points, the TL6 basis; 20 counts octagon diagonals/K7 facets.",
   "The Dyck-word vertex bijection does not identify associahedral face incidence with Temperley-Lieb multiplication or tube relations."),
 "coord-t201-hostiles": ("hostiles201",
   "Thirty is the number of declared rejected hostile identifications; sixteen is the separately archived list of successor residual obligations. They are governance counts, not ranks or disjoint theorem statuses.",
   "Add the successor-residual source because the cited controls file alone contains only the first count; no obligation is discharged by being counted."),
 "coord-t202-annular-ranks": ("annular",
   "The closure Gram form ranks are 2 and 5 for four/six boundary points at delta=2, and 1 for four points at delta=1. The latter has a one-dimensional radical, so ranks are not raw link-pattern counts.",
   "The theorem summary lists no ranks and fixes delta=2; add all three native Gram packets, including the delta=1 wall. Finite link modules are not the full tube completion."),
 "coord-t202-two-color-spectrum": ("two_color",
   "For the tensor product Vec(Z/2) x Vec(Z/2) pointed tube model, the sum of red/blue Laplacians has eigenvalues 0,4,8 with normalized trace masses 1/4,1/2,1/4.",
   "Eigenvalue labels and probability masses have distinct roles; the tensor product is not the Bisch-Jones Fuss-Catalan standard invariant."),
 "coord-t229-solid-sen": ("sen",
   "The product receiver is based at p=3, with the prime-to-3 quadratic Kummer cover w^2=z, and a surviving Sen quotient O dt/t O dt, one direction over O/(t). The last entry is a nonzero lower-bound witness, not positive O-module rank or a full cokernel computation.",
   "Finite free/Reynolds algebra and source-authorized completed solid descent remain distinct; pro-tower tensor/limit comparison and benchmark-wide realization remain open."),
 "coord-t230-observer-minimum": ("minimum",
   "On eight addressed apartment objects, crossed-product ranks are 256 for full arrows, 128 for the H1-faithful quotient, and 64 for the bare D8 quotient. The H1 quotient group has order 16 and residual isotropy order 2.",
   "Observer-relative minimality is not a globally minimal geometric receiver; apartment isotropy is not tame Galois inertia, and bare quotient loses H1 information."),
 "coord-t230-weil": ("/TameWeilAndNewtonControl/constant_Weil_trace/kernel_Lefschetz_values",
   "The four integers -80,-80,-8,-8 are Lefschetz values 1-chi_H1(g) on the displayed kernel elements in the split F3 fixture, where arithmetic and geometric Frobenius act identically.",
   "This constant-Weil finite control does not give nontrivial Frobenius weights, finite-field descent of Hecke motives, or a local Langlands packet."),
 "coord-t231-adjudication": ("adjudication",
   "Thirty-five search candidate decisions partition into 24 admissions and 11 blocked/proposal outcomes. Fourteen counts a separate list of rejected false identifications; it is not another disjoint candidate status.",
   "Admissions retain their source/local scope and hard discharges stay zero; tallying manual decisions is not proof verification."),
 "coord-t233-monodromy": ("monodromy",
   "Three eight-root binary factors yield Aug(Z^8) tensor-cubed of rank (8-1)^3=343. The S8^3 action permutes labelled cycles on the ordered-root smooth split-octic cover.",
   "The local system descends, not 343 globally distinguished cycles on the unordered base; no transport through the full octic moduli space is asserted."),
 "coord-t233-lean": ("lean",
   "The historical finite-algebra export receipt records 83 declarations, 46 theorems and zero unexpected axioms. These are counts from a successful archived build/export, not a count of geometric theorems proved here.",
   "No Lean build is replayed; flatness, algebraic cycles, building, DB and solid-geometric claims keep separate authority."),
 "coord-t234-building-response": ("building",
   "Simple random walk A/4 on the 80-vertex Sp4(F3) spherical building is degree four. Folding 40 line and 40 plane vertices gives two type states and discards a 78-dimensional response complement.",
   "Type lumping is not an action-groupoid reconstruction or the addressed 81-state U(F3) torsor; an additional transition kernel would be required there."),
 "coord-t234-base-change": ("base_change",
   "Derived base change of the homological complex [Z --2--> Z] to F2 has H0 and H1 each dimension one. Tor_1^Z(Z/2,F2)=F2 supplies the additional degree-one class.",
   "Z denotes integer-valued dimensions here; the homology field is F2. Underived homology base change misses H1, and arbitrary solid/almost comparison is not proved."),
 "coord-t234-search": ("search234",
   "The frozen grammar has 356 inherited plus 51 new rules, total 407; its recorded run retains 44 candidates, seven masked recovery clients and eleven hostile-erasure controls.",
   "Different test populations are not independent constructions; recovered syntactic routes and checked proposals do not promote target mathematics."),
 "coord-t235-residue-automaton": ("residue",
   "Decimal append acts by r -> 10r+d modulo 7. There are seven states and ten labelled outgoing digits per state, not necessarily ten distinct targets; uniform stationarity holds but reversibility fails.",
   "The final zero is a Boolean reversibility flag, not spectral rank. Use a directed transfer operator unless detailed balance is separately established."),
 "coord-t235-syndrome-entropy": ("syndrome",
   "The first two entries describe four increments and zero entropy loss in the no-loss F2^3-to-F2^2 syndrome walk. The hidden-111 walk has five increments and loss 2/5 bits per step; 2 is the initial fibre lift factor.",
   "The historical label hidden-loss-fifths attached to value 5 does not represent the loss: the loss is two fifths. Retain the literal 5 as the hidden walk increment count/denominator and append a semantic-axis correction; do not infer one bit of loss."),
 "coord-t236-response": ("response",
   "Order eight gives nine basis terms L^0..L^8; seven displayed sheet clients k=-3..3 use T_k[r,q]=binomial(r,q)k^(r-q). Integer Pascal matrices act on finite exponent-response jets.",
   "Physical deck displacement replaces k by 2*pi*i*k; value descent does not imply positive response descent or global analytic branch compatibility."),
 "coord-t237-u27": ("u27",
   "The second congruence fibre of U(Z/27)->U(Z/9) is (F3)^4 with 81 vertices and four oriented directions, hence 324 edges. Boundary rank over Q is 80 and graph H1 dimension is 324-80=244.",
   "F3 labels the torsor, not the chain coefficient field used for rank. No higher-cell boundaries, affine-flag sheaf or global-building morphism are supplied."),
 "coord-t237-corpus": ("corpus237",
   "The historical native intake records 14 source pins, 16 guarded candidate entries and five named exact-local pilots. This source-role review counts the packet, not external papers or new results.",
   "No external corpus mechanism or source theorem is imported through these counts; candidate and pilot populations overlap conceptually."),
 "coord-t238-generation": ("generation",
   "Six allowed relaxation axes, a cap of two changed axes, 242 generated variants per client and 14278=59*242 total are bounded prospective-deck generation counts; hard guards were excluded.",
   "Generated variants are not useful constructions, independent examples or training permission; performance and leakage remain separately measured."),
 "coord-t238-spectral-fold": ("spectral_fold",
   "For symmetric normalized adjacency of C6, the equitable parity partition has squared Frobenius off-block norm zero; the consecutive-triples hostile partition has 2/9. Four blocks PTP,QTP,PTQ,QTQ reconstruct the operator.",
   "The integer 4 is a block count, not rank. Retaining only compressed spectrum loses response; directed/nonnormal transfer needs a different interface."),
 "coord-t238-component-forest": ("forest",
   "In the graph with edges 12,13 and a loop at 3, two forests both have edge count one and global external activity one, but component weights x1^2 and x2*x0 differ. The third one records successful separation.",
   "The first two ones are shared numerical counts, the last is a Boolean; this finite activity example is distinct from Simon factorization forests."),
 "coord-t239-halo": ("halo239",
   "Three is the number of explicitly enumerated Hodge obligations, all three labelled locally advanced, while hard discharges are zero. The other three standing clients have unchanged receipts, not additional enumerated obligation rows in this file.",
   "Do not read three as the total standing obligation census or as three hard completions; restricted split-family cycle/period advances do not solve arbitrary Hodge inputs."),
 "coord-t241-incidence": ("incidence",
   "Ordered line-sharing plane pairs in P5 have parameter dimension 14, impose 81 octic containment conditions and have expected image codimension 67. Self-intersection 43 and excess intersection -6 give difference square 98.",
   "67 is the native expected incidence codimension, not a universal Hodge-locus codimension theorem; the proper cycle lives on this pair-plane family, not arbitrary octics."),
 "coord-t241-categorical": ("categorical",
   "For degree-eight potentials in six variables, the general-type gap is two and exceptional twists are -1,0. The selected 49-dimensional virtual plane-difference packet is unchanged by the fixed-fibre numerical K0 projection.",
   "Retain original weight-one versus pulled-back weight-eight actions. Numerical K0 annihilation does not construct relative objects, an s=0 projector, or a Walker/classical-ch2 comparison."),
 "coord-t241-search": ("search241",
   "Forty grammar rules produce the archived forty candidates, partitioned as 25 grounded routes, eight conditional routes and seven abductive holes.",
   "Grounded means scoped route syntax here, not universal theorem authority; conditional ports and holes remain explicit."),
 "coord-t241-halo": ("halo241",
   "Four standing clients receive sentinel review; Hodge alone is deep, with four scoped advance descriptions and zero hard discharges.",
   "The categorical, condensed-perfectoid and discrete-Lie clients are unchanged; local Hodge cycles/projectors do not discharge arbitrary-class gates."),
 "coord-t245-sketch-v3": ("sketch",
   "The three charts retain 16+1+16=33 sketches, of which 16+1+0=17 are partial. Six counts rejected hostile input cases, not the sum of their internal rejection events.",
   "The bounded V3 constructor has depth eight and three-hole bounds; complete syntax on a selected chart is not automatic mathematical promotion or arbitrary-Hodge coverage."),
 "coord-t247-benchmark": ("benchmark247",
   "The conditioned registry retains 15 standing hard obligations open, zero hard discharges and one scoped completed fixed-Fermat rank-5882 instance.",
   "The instance is not arbitrary nonsplit-octic coverage; other standing clients keep no-change receipts and relative Chow/period realization remains open."),
 "coord-t249-filtered-clients": ("filtered249",
   "Ten archived exact checks cover two unlike Q-power-series finite-target clients: frozen-derivative square-root return and a two-term chain perturbation. Zero false fillers is the publication's scoped hostile-policy flag.",
   "The JSON failure count is not itself a general false-filler theorem. Kernel-checked finite abstract statements and the two finite clients do not prove general Hensel/HPL, analytic convergence or native ETP filtration."),
 "coord-t250-technique-library": ("techniques",
   "There were 27 reviewed preprobe contracts and 28 after feedback, spanning 25 mechanism families, with two bounded checked-instance capabilities and one structural analogy. The first count belongs to the separate frozen preprobe record.",
   "Add preprobe provenance; contracts are proposal interfaces, not 28 transported theorems, and finite checkers require their supplied matrices or atoms."),
 "coord-t253-formal-root": ("formal253",
   "[1,1,1,0] records gain one, compatibility of finite roots from one fixed formal polynomial, uniqueness on the chosen rational simple-root branch, and no unrestricted Hensel claim. The coefficient ring is Q[[t]].",
   "Retain nonzero constant derivative, fixed polynomial and branch. This audit locates the native Lean declarations without rerunning the kernel or asserting analytic/general-local-ring authority."),
}


class ReviewSources(SnapshotSources):
    def path(self, relative):
        require(not any(s in relative for s in ("theory259-blind", "theory259-corpus", "theory259-halo", "theory259-frontier", "theory259-plan")),
                "sealed/evaluation/frontier inputs forbidden")
        return super().path(relative)


def shape(value):
    if not isinstance(value, list):
        return []
    children = [shape(x) for x in value]
    require(not children or all(x == children[0] for x in children), "ragged values")
    return [len(value)] + (children[0] if children else [])


class CoordinateReview:
    def __init__(self):
        self.s = ReviewSources()

    def extract(self, kind, data, p):
        refs = []
        anchors = []

        def at(pointer):
            anchors.append(pointer)
            return json_pointer(data, pointer)

        def extra(path, pointer=None, anchor=None):
            refs.append(self.s.ref(path, **({"json_pointer": pointer} if pointer is not None else {"anchor": anchor})))
            return json_pointer(self.s.data(path), pointer) if pointer is not None else self.s.text(path)

        def text_assert(value, needles):
            require(all(n in value for n in needles), "reviewed source formula changed")

        if kind.startswith("/"):
            value = at(kind)
            if p["id"] == "coord-perfect-rank-k3":
                fixture = extra("theory196-perfect-complex-fixtures.json", "/fixtures/0")
                require(fixture["id"] == "K3" and fixture["differentials"] == [[[3]]] and fixture["ranks"] == value, "K(3) definition changed")
            return value, anchors, refs
        if kind == "hodge_grid":
            value = [[0]*7 for _ in range(7)]
            for e in at("/entries"):
                value[e["p"]][e["q"]] = e["h"]
            text_assert(at("/polynomial"), ["(1+u+v+uv)"])
        elif kind == "components":
            value = [len(at("/components_original")), len(at("/components_switched"))]
        elif kind == "c6":
            require(at("/clients/0/graph") == "C6", "wrong cycle")
            value = [at("/clients/0/uniform_curvature")]
        elif kind == "condensed":
            guards = extra("theory198-condensed-cubical-comparison.json", "/guards")
            require(guards == ["additive group only", "profinite topology", "concrete fibrancy", "limit-preservation source theorem"], "guard list changed")
            value = [len(guards)]
            extra("apoly/theory198_campaign.py", anchor="comparison_tags, lines 668-675")
        elif kind == "psl2":
            value = [at("/cellular_euler")]
            require(Fraction(1,2)+Fraction(1,3)-1 == Fraction(value[0]), "trace Euler arithmetic")
        elif kind == "source_counts":
            value = [len(at("/external_local")), len(at("/external_urls"))]
        elif kind == "cyclic8":
            row = at("/rows/0")
            require(row["n"] == 8, "wrong cover")
            value = [row["cdf_sup_grid_error"], max(x["error"] for x in row["heat"]), row["normalized_log_pseudodeterminant"]]
            text_assert(extra("apoly/theory200_math.py", anchor="cyclic_cover_packet, lines 59-83"), ["grid = [4.0 * i / 400", "math.sin", "math.log", "log_pdet / n"])
        elif kind == "catalan":
            value = [at("/k7_vertices"), at("/tl6_basis"), at("/facet_count")]
        elif kind == "hostiles201":
            value = [len(at("/controls")), len(extra("theory201-successor-residuals.json", "/open"))]
        elif kind == "annular":
            value = [extra(f"theory202-annular-tl{n}-delta{d}.json", "/gram_rank") for n,d in ((4,2),(6,2),(4,1))]
            extra("apoly/theory202_campaign.py", anchor="annular Gram packets lines 411-415; coordinate line 675")
        elif kind == "two_color":
            rows = at("/spectral_measure")
            require([r["eigenvalue"] for r in rows] == [0,4,8], "spectrum axes changed")
            value = [r["trace_mass"] for r in rows]
        elif kind == "sen":
            row = at("/nonsplit_perfectoid_solid_Sen_product")
            text_assert(row["base"], ["Z_3^2"])
            text_assert(row["cover"], ["w^2=z", "2 is prime to 3"])
            text_assert(row["Sen_residual"], ["nonzero quotient of O dt by t O dt"])
            value = [3,2,1]
            extra("apoly/theory229_publication.py", anchor="coord-t229-solid-sen, line 212")
        elif kind == "minimum":
            row = at("/LinkRestrictionWithNormalizerIsotropy/observer_relative_minimum")
            ranks = row["crossed_product_ranks"]
            value = [ranks[k] for k in ("full_arrow_faithful","H1_minimal_faithful","bare_D8")]+[row["quotient_order"],row["residual_isotropy_order"]]
        elif kind == "adjudication":
            r = at("/summary")
            value = [r[k] for k in ("search_candidates","admitted","blocked_or_proposal","false_identifications_rejected")]
            require(value[0] == value[1]+value[2] and len(at("/false_identifications")) == value[3], "decision census")
        elif kind == "monodromy":
            row = at("/FlatPrimitiveLocalSystem")
            text_assert(row["monodromy"], ["S8^3", "Aug(Z^8) tensor-cubed"])
            value = [8,3,row["rank"]]
            require((value[0]-1)**value[1] == value[2], "augmentation rank")
        elif kind == "lean":
            value = [at("/declaration_count"),at("/theorem_count"),len(at("/unexpected_axioms"))]
            require(at("/build_returncode") == 0 and at("/export_returncode") == 0, "failed historical receipt")
        elif kind == "building":
            r = at("/Sp4F3Building")
            text_assert(r["type_fold"], ["two-state"])
            value = [r["vertices"],r["degree_set"][0],2,r["vertices"]-2]
        elif kind == "base_change":
            r = at("/PerfectBaseChange")
            text_assert(r["Tor_residual"], ["Tor_1^Z(Z/2,F2)=F2"])
            value = [r["homology_after"]["H0_dimension_F2"],r["homology_after"]["H1_dimension_F2"],1]
        elif kind == "search234":
            value = [at("/"+k) for k in ("inherited_rule_count","new_rule_count","rule_count","retained_candidate_count")]+[len(at("/masked_recovery")),len(at("/hostile_erasure_controls"))]
        elif kind == "residue":
            r = at("/ResidueAutomaton")
            require(all(len(x)==r["base"] for x in r["digit_transitions"]), "digit arity")
            value = [r["states"],r["base"],len(r["digit_transitions"][0]),int(r["reversible_under_uniform_measure"])]
        elif kind == "syndrome":
            a,b = at("/exact_pilots/SyndromeNoEntropyLoss"),at("/exact_pilots/SyndromeHiddenEntropyLoss")
            require(b["entropy_loss_bits_per_step"] == "2/5", "hidden loss changed")
            value = [a["increment_count"],Fraction(a["entropy_loss_bits_per_step"]).numerator,b["increment_count"],int(a["lift_count_for_z_zero_steps"])]
            extra("apoly/theory235_publication.py", anchor="historical syndrome coordinate, line 186")
            extra("apoly/theory235_corpus.py", anchor="syndrome_markov projected-zero multiplicity, lines 40-70")
        elif kind == "response":
            r = at("/HigherDeckJet")
            value = [r["order"],len(r["basis"]),len(r["clients"])]
        elif kind == "u27":
            r = at("/CongruenceActionChain")
            value = [r[k] for k in ("vertices","oriented_edges","boundary_rank_over_Q","H1_dimension")]
            require(value[1]-value[2] == value[3], "graph H1 arithmetic")
        elif kind == "corpus237":
            value = [len(at("/source_pins")),len(at("/candidate_intake")),len(at("/exact_pilots"))]
        elif kind == "generation":
            r = at("/generation")
            value = [len(at("/relaxable_axes")),r["axis_cardinality_cap"],r["variants_per_client"],r["total_generated"]]
            require(value[3] == 59*value[2], "generation population")
        elif kind == "spectral_fold":
            r = at("/SpectralFold")
            text_assert(r["theorem"], ["(PTP,QTP,PTQ,QTQ)"])
            value = [r["lossless_client"]["off_block_frobenius_squared"],r["hostile_client"]["off_block_frobenius_squared"],4]
        elif kind == "forest":
            r = at("/component_forest")
            value = [r["same_edge_count"],r["same_total_external_activity"],int(r["distinguished_after_component_resolution"])]
        elif kind == "halo239":
            obligations = [o for c in at("/clients") for o in c.get("obligations",[])]
            value = [len(obligations),sum(o.get("conditioned_status",o.get("status","unchanged-open")) not in ("unchanged-open","no-change","no-discharge") for o in obligations),at("/hard_discharges")]
        elif kind == "incidence":
            r,w = at("/pair_plane_incidence"),at("/intersection_witness")
            value = [r["dimensions"]["ordered_pair_space"],r["containment_conditions"]["union_P_cup_Q"],r["expected_image_codimension"],w["plane_self_intersection"],w["two_planes_meeting_in_line"],w["difference_square"]]
            require(value[1]-value[0]==value[2] and 2*(value[3]-value[4])==value[5], "incidence arithmetic")
        elif kind == "categorical":
            r = at("/source_instantiation")
            text_assert(at("/two_action_clarification/blind_alarm"), ["A6_S"])
            text_assert(r["affine_action"], ["lambda^8"])
            require(r["gap"] == "d-N=2", "gap changed")
            value = [8,6,2]+r["complements"]+[len(at("/selected_fixed_fibre_numerical_projection/augmentation_column_sums"))]
        elif kind == "search241":
            r = at("/status_counts")
            value = [at("/rule_count"),at("/candidate_count")]+[r[k] for k in ("grounded-route","conditional-route","abductive-hole")]
        elif kind == "halo241":
            clients = at("/clients")
            require(all("remaining" in c or c["status"] == "no-change-receipt" for c in clients.values()), "halo no-discharge guard changed")
            value = [len(clients),len(at("/deep_clients")),len(clients["classic_Hodge"]["advances"]),0]
            extra("apoly/theory241_publication.py", anchor="coord-t241-halo, hard-discharges flag")
        elif kind == "sketch":
            charts = at("/charts")
            value = [sum(r["candidate_count"] for r in charts.values()),sum(bool(r["rejected"]) for r in at("/hostile_controls")),sum(r["partial_count"] for r in charts.values())]
        elif kind == "benchmark247":
            text_assert(data, ["Hard discharges: **0 of 15**", "instance: **1**"])
            anchors.append("final paragraph: Hard discharges and scoped completed fixed-Fermat instance")
            value = [15,0,1]
        elif kind == "filtered249":
            require(at("/failures") == 0 and at("/passed") == at("/check_count"), "finite checks failed")
            text_assert(extra("theory249-filtered-spc.md", anchor="Two unlike receiver-local examples; hostile controls"), ["Two unlike receiver-local examples", "not fake fillers"])
            extra("apoly/theory249_publication.py", anchor="coord-t249-filtered-clients, lines 175-178")
            value = [at("/check_count"),2,0]
        elif kind == "techniques":
            a = at("/audit")
            value = [extra("theory250-preprobe.json", "/results/0/strict/visibility/reviewed_contracts"),len(at("/contracts")),a["families"],a["capabilities"]["checked-instance"],a["capabilities"]["structural-analogy"]]
            extra("apoly/theory250_publication.py", anchor="coord-t250-technique-library, lines 217-225")
        elif kind == "formal253":
            text_assert(data, ["improves through grade", "finiteRootAt_restrict", "branch-local uniqueness", "not", "general Hensel"])
            lean = extra("env-lean/EnvLean/FilteredSPC253.lean", anchor="branchReturn_gain; finiteRootAt_restrict; formalSimpleRoot_unique")
            text_assert(lean, ["theorem branchReturn_gain", "theorem finiteRootAt_restrict", "theorem formalSimpleRoot_unique"])
            extra("apoly/theory253_publication.py", anchor="formal-root coordinate specification, lines 48-51")
            anchors.append("A concrete simple-root branch, paragraphs 1-3")
            value = [1,1,1,0]
        else:
            raise ValueError(f"unreviewed recipe {kind}")
        return value, anchors, refs

    def adjudicate(self, row):
        p, occurrence = self.s.selected_occurrence(row)
        require(p["id"] in CONTRACTS and row["collection"] == "coordinates", "outside fixed coordinate allocation")
        recipe, meaning, debt = CONTRACTS[p["id"]]
        path = p["provenance"]["path"]
        raw = self.s.raw(path)
        data = self.s.data(path) if path.endswith(".json") else raw.decode()
        cited = p["provenance"].get("source_sha256",p["provenance"].get("source_digest"))
        pin_kind = "raw-byte-sha256" if cited == self.s.pins[path] else "embedded-semantic-digest" if isinstance(data,dict) and cited == data.get("digest") else None
        require(pin_kind is not None, "native provenance digest mismatch")
        require(shape(p["values"]) == p["shape"] and digest(p["values"]) == p["raw_value_hash"], "shape/value hash mismatch")
        shapes = [p["shape"],{"type":p["coordinate_type"],"shape":p["shape"],"symmetry":p["symmetry"]},{"coordinate_type":p["coordinate_type"],"shape":p["shape"],"symmetry":p["symmetry"]}]
        require(p["shape_hash"] in [digest(v) for v in shapes], "unrecognized shape hash convention")
        value,anchors,extra = self.extract(recipe,data,p)
        require(value == p["values"], f"native value extraction mismatch: {p['id']}")
        fixes=[]
        if recipe == "cyclic8":
            fixes.append({"kind":"authority-refinement","declared_authority":p["authority"],"reviewed_authority":"floating-computational-observer","values_unchanged":True,"reason":debt})
        if p["id"] == "coord-rdic-forman-d4":
            fixes.append({"kind":"axis-refinement","axis":1,"declared_labels":["multiplicity"],"reviewed_labels":["curvature","multiplicity"],"values_unchanged":True,"reason":"shape [4,2] stores curvature and multiplicity in each row"})
        if recipe == "syndrome":
            fixes.append({"kind":"axis-meaning-refinement","axis_label":"hidden-loss-fifths","reviewed_label":"hidden-increment-count","stored_value":5,"actual_entropy_loss":"2/5 bits per step","values_unchanged":True,"reason":debt})
        if recipe in ("condensed","hostiles201","annular","techniques"):
            fixes.append({"kind":"additional-definition-provenance","paths":[r["path"] for r in extra],"values_unchanged":True,"reason":debt})
        return {
            "schema":"Theory259CoordinateReview-v1","baseline_commit":BASELINE,
            "record_id":row["record_id"],"collection":"coordinates","stratum":row["stratum"],
            "payload_sha256":row["payload_sha256"],"original_selected_row":row,
            "source_ref":{**row["source_address"],**row["source_locator"]},
            "coordinate_contract":p,"kernel_id":"individually-reviewed-coordinate-extraction",
            "reviewed_claim":meaning,"retained_claim":meaning,"operative_claim":meaning,
            "original_axes":p["axes"],"reviewed_carrier":p["carrier"],"original_coefficient":p["coefficient"],
            "axes_and_coefficient_interpretation":meaning,
            "exact_applicability":"Literal native extraction plus receiver/axes/coefficient interpretation only. "+meaning,
            "source_provenance":{"cited_digest":cited,"interpretation":pin_kind,"value_anchors":anchors},
            "support_sources":[occurrence,self.s.ref(path,value_anchors=anchors)]+extra,
            "advisory_refinements":fixes,"retained_debt":[debt,"Underlying theorem/analytic/geometric authority is retained, not rebuilt or promoted by source-role review."],
            "remaining_debt":[debt],"semantic_review_complete":True,"review_complete":True,
            "record_role_verified":True,"mathematical_claim_verified":False,"fresh_mathematical_result":False,
            "authority":"advisory source-role/source-scoped interpretation, not theorem verification",
            "main_adjudication_status":"pending","historical_full_computation_replayed":False,"automatic_promotions":0,
        }


def hostile_tests(review, rows):
    """Read-only input corruptions must not pass as source-role evidence."""
    passed=[]

    def rejected(name, operation):
        try:
            operation()
        except (ValueError,KeyError,IndexError):
            passed.append(name)
        else:
            raise ValueError(f"hostile input accepted: {name}")

    for key,value in (("payload_sha256","0"*64),("record_id","unallocated-coordinate")):
        row=deepcopy(rows[0]);row[key]=value
        rejected("selected-"+key,lambda row=row:review.adjudicate(row))
    for key,value in (("values",[7,7]),("shape",[1,2]),("coefficient","F2"),("carrier","K3 surface"),("axes",[{"name":"surface degree","labels":[0,2]}])):
        row=deepcopy(rows[0]);row["payload"][key]=value
        rejected("payload-"+key,lambda row=row:review.adjudicate(row))
    row=deepcopy(rows[0]);row["source_address"]["sha256"]="0"*64
    rejected("source-pin",lambda:review.adjudicate(row))
    rejected("ragged-array",lambda:shape([[1],[2,3]]))
    rejected("sealed-input",lambda:review.s.path("theory259-blind-key.json"))
    rejected("source-root-escape",lambda:review.s.path("../outside.json"))
    byid={r["record_id"]:r["payload"] for r in rows}
    p=byid["coord-t235-syndrome-entropy"]
    data=deepcopy(review.s.data(p["provenance"]["path"]))
    data["exact_pilots"]["SyndromeHiddenEntropyLoss"]["entropy_loss_bits_per_step"]="1"
    rejected("hidden-loss-is-not-one",lambda:review.extract("syndrome",data,p))
    p=byid["coord-t200-cyclic-cdf-n8"]
    data=deepcopy(review.s.data(p["provenance"]["path"]))
    data["rows"][0]["n"]=64
    rejected("wrong-cyclic-cover",lambda:review.extract("cyclic8",data,p))
    p=byid["coord-t202-two-color-spectrum"]
    data=deepcopy(review.s.data(p["provenance"]["path"]))
    data["spectral_measure"][0]["eigenvalue"]=4
    rejected("eigenvalue-mass-axis-swap",lambda:review.extract("two_color",data,p))
    return passed


def run(write=False):
    review=CoordinateReview()
    allocation=review.s.data(ALLOCATION,ALLOCATION_SHA)
    rows=[r for r in allocation["records"] if r["collection"]=="coordinates"]
    require(len(rows)==47 and {r["record_id"] for r in rows}==set(CONTRACTS),"fixed allocation changed")
    out=[]
    for row in rows:
        result=review.adjudicate(row)
        result["review_argument"]=review.s.ref(ARGUMENT)
        result["selection_records_sha256"]=ALLOCATION_SHA
        result["selection_manifest_sha256"]=allocation["selection_manifest_sha256"]
        out.append(result)
    require(all(review.s.verify_unchanged().values()),"review input changed during extraction")
    tests=hostile_tests(review,rows)
    ledger=("".join(json.dumps(r,sort_keys=True)+"\n" for r in out)).encode()
    summary={
        "schema":"Theory259CoordinateReviewSummary-v1","baseline_commit":BASELINE,
        "allocation_sha256":ALLOCATION_SHA,"reviewed":len(out),"record_role_verified":47,
        "mathematical_claim_verified":0,"automatic_promotions":0,"historical_rows_rewritten":0,
        "reviewer_context":"reused instance with disclosed Theory258 review context; this is independent fixed-allocation source review, not whole-lineage blindness",
        "advisory_refinement_rows":sum(bool(r["advisory_refinements"]) for r in out),
        "advisory_refinement_kinds":dict(Counter(f["kind"] for r in out for f in r["advisory_refinements"])),
        "refinement_records":[{"record_id":r["record_id"],"payload_sha256":r["payload_sha256"],"advisory_refinements":r["advisory_refinements"],"support_sources":r["support_sources"]} for r in out if r["advisory_refinements"]],
        "source_pins":review.s.pins,"ledger_sha256":hashlib.sha256(ledger).hexdigest(),
        "reviewer_code":{"path":"apoly/theory259_coordinate_review.py","sha256":file_sha(ROOT/"apoly/theory259_coordinate_review.py")},
        "historical_generators_executed":0,"Lean_builds_replayed":0,"errors":[],
        "hostile_rejection_checks":tests,"hostile_rejection_count":len(tests),
    }
    if write:
        install(OUTPUT,ledger)
        install(SUMMARY,(json.dumps(summary,sort_keys=True,indent=2)+"\n").encode())
    print(json.dumps({k:summary[k] for k in ("reviewed","record_role_verified","mathematical_claim_verified","advisory_refinement_rows","automatic_promotions","errors")},indent=2))
    return out,summary,review


if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    run(parser.parse_args().write)
