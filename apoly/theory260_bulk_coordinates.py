"""Fixed coordinate source-role review; no theorem or atlas promotion.

Only shape checking is reused from Theory259. Every new ID has an explicit
native extraction and a separately authored receiver/axis/authority reading.
"""
from __future__ import annotations
import argparse, ast, gzip, json, re
from collections import Counter
from copy import deepcopy
from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_interfaces import json_pointer
from theory257_role_kernels import SnapshotSources, require
from theory259_coordinate_review import shape
from theory260_bulk_selection import BASELINE, MANIFEST, selected

ALLOCATION = "adjudication/theory260/bulk-observer-allocation-v1.json"
ALLOCATION_SHA = "2fb8734a80206c62a9b38e293000e00bcab3eb28e277c75fba57a08efd3d961f"
OUT = "adjudication/theory260/bulk-coordinate-review-v1.jsonl.gz"
SUMMARY = "adjudication/theory260/bulk-coordinate-summary-v1.json"
ARGUMENT = "theory260-bulk-coordinates.md"

# Explicit recipes, mathematical interpretations and retained debt. No fallback.
CONTRACTS = {
"coord-sp4-srg": ("/coordinates/0/values", "The integer parameters (v,k,lambda,mu)=(40,12,2,4) describe the Sp4(F3) Lagrangian graph: vertices, degree and common-neighbour counts.", "The strongly regular parameters do not reconstruct the graph, action groupoid or isotropy."),
"coord-sp4-rankone-lower": ("/coordinates/3/values", "Two is a lower bound for rank-one local-system classes on the Sp4 Lagrangian action groupoid, not its object count or an exhaustive character census.", "Retain stabilizer characters and their coefficient field; the integer-valued bound is not a coefficient choice for local systems."),
"coord-perfect-rank-k3tensor": ("/coordinates/3/values", "The O_K-term ranks of K(3) tensor K(3), K(3)=[O_K --3--> O_K], are 1,2,1 in complex degrees 0,1,2. Z is the rank observer's codomain; K3 is not a surface.", "Term ranks are not cohomology ranks or a geometric elliptic-curve identification; retain differential and base ring."),
"coord-k7-face-vector": ("/profile", "The six integers count closed faces of the five-dimensional associahedron K_7 in dimensions 0 through 5.", "Face counts do not retain incidence or identify associahedral composition with Temperley-Lieb multiplication."),
"coord-k7-choice-groupoid": ("groupoid", "Five sampled contraction objects have 25 declared thin transport arrows, one component and trivial isotropy.", "This is the sampled thin groupoid, not all contractions or the automorphism group of K7."),
"coord-t197-corpus-index-occupancy": ("occupancy", "The seven integers are historical pre-import SQLite table occupancies in the declared table order.", "They do not count source-verified theorems or describe today's mirror; no database is queried or changed."),
"coord-rdic-forman-d7": ("/enumerated_checks/6/distribution", "Rows list unweighted Forman curvature and edge multiplicity in B_7={0,1,2}^7; curvature increases from -23 to -11.", "Each row has two fields despite the single multiplicity label. Curvature is not fractional cell dimension or a weighted-flow theorem."),
"coord-heawood-conductance-spectrum": ("/clients/1/spectrum_approx", "The 21 floats are eigenvalue approximations of the conductance-curvature Jacobian at uniform weights on the fixed Heawood graph, one mode per edge.", "The tiny negative scale mode is floating roundoff, not a proved negative eigenvalue. These are not graph-Laplacian eigenvalues or certified analytic error bounds."),
"coord-heawood-flow-defect": ("flow", "Ten floating curvature-L2 defects are recorded at iterations 0,1,2,5,10,25,50,100,200,300 of the fixed Heawood conductance experiment.", "Observed decrease on one finite trajectory proves neither global convergence nor finite-step exact zero."),
"coord-affine-cubes-rank2": ("/clients/1/cube_counts_n0_to_n4", "The n-cubes of the affine abelian nilspace (Z/3)^2 number 9^(n+1), for n=0..4; Z is the count codomain.", "Completing the path-product vertex set adds wrap-around incidence and cubes; it is not identity of the original cell complex."),
"coord-sp4-forman-curvature": ("/forman_distribution", "The single row [-20,240] records uniform unweighted Forman edge curvature on the 12-regular Sp4(F3) Lagrangian graph and its 240 edges.", "The two row fields are curvature and multiplicity. Triangles preclude silently using the separate high-girth conductance formula."),
"coord-t199-rdic-curvature-d6": ("/dimensions/5/formula/distribution", "For B_6 each row is [unweighted Forman curvature, multiplicity], ordered from -19 to -9.", "The second field axis is implicit in the historical record; preserve incidence, dimension six and unweighted normalization."),
"coord-t199-rdic-curvature-d7": ("/dimensions/6/formula/distribution", "For B_7 each row is [unweighted Forman curvature, multiplicity], ordered from -23 to -11.", "The second field axis is implicit; equality with the Theory198 vector is shared evidence, not an independent theorem."),
"coord-t199-fano-edge-overlap": ("/edge_overlap_distribution", "Rows count unordered pairs of distinct PG(2,2) apartments by their number 0,1,2,3 of common chamber edges; multiplicities sum to binomial(28,2)=378.", "An overlap histogram is neither a selected apartment map nor a global building morphism; the multiplicity field needs an explicit axis."),
"coord-t200-circle-limit": ("circle", "The Z-cover circle Laplacian has Novikov-Shubin exponent 1 under the stated factor-two convention, logarithmic determinant 0 and L2 torsion 0.", "R labels real-valued observers, not chain degrees. The Fourier/integral derivation is inherited; numerical cyclic approximants alone do not prove the limit."),
"coord-t201-k7-tl": ("relations", "Under the fixed tree-Dyck-pairing bijection there are 210 common, 120 rotation-only and 266 TL-generator-only edges.", "A common connected spanning graph transports navigability, not the distinct native local relation laws."),
"coord-t201-depth": ("depth", "At p=2,3,5 the successive SL2(Z/p^r) order ratio is p^3: 8,27,125 in the hyperspecial integer-depth tower.", "This is not the full rational Moy-Prasad filtration or the order of SL2(F_p)."),
"coord-t228-cut-transport": ("cuts", "The bounded 136680 tests partition into 95234 direct-rule matches, 6654 equal evaluations without a direct rule, and 34792 basepoint/incidence mismatches.", "Equal evaluation is not a native cut-transport cell; sample counts do not give universal all-cut coherence."),
"coord-t228-golay-condensation": ("golay", "The Golay cyclic-flat incidence matrix has size six, nine nonzero Schubert-chain coefficients, and negative signs for both displayed h and P discriminants.", "Q is the incidence inversion receiver; signs are integers. Matroid condensation is not condensed mathematics, and negative discriminants are not a root census."),
"coord-t228-observer-quotient": ("quotient", "The six-element model has three quotient fibres and three declared factoring observers; one parity escape witness exists and does not factor.", "The last two entries are Boolean/witness counts, not ranks; sufficiency remains relative to the declared observer family."),
"coord-t228-primitive-mf": ("primitive", "The separated-variable m=2,d=8 fixture has primitive rational Hodge/MF rank (8-1)^3=343 and full middle rank 344.", "Z is the dimension-valued observer. Source-family hypotheses and native same-object cycle production are separate from rank arithmetic."),
"coord-t229-db-harmonic": ("harmonic", "The split and nonsplit even square-zero harmonic projectors each have rational rank two, while their embedded difference has rank one.", "Equal image dimension does not identify embedded projectors; no full Deligne-Beilinson mixed-complex chain map is supplied."),
"coord-t229-relative-chain": ("relative", "For Q[y]/y^3 -> Q[x]/x^2 the pointed relative C1 has dimension four, boundary rank two, and one displayed nonboundary witness line.", "The witness is a normalization-dependent line, not a canonical absolute vector or the full relative cyclic homology dimension."),
"coord-t229-cech": ("cech", "For Q(sqrt(2))/Q the tensor basis has four elements, the two Cech embeddings differ by rank one, and their equalizer has dimension one over Q.", "Nonsplit finite-etale descent is not a completed solid/perfectoid tensor-limit comparison."),
"coord-t231-mf343": ("mf343", "The selected augmentation tensor has 512 raw root labels, basis and identity-minor size 343, zero invariant Euler pairings and one nonzero hostile pairing.", "Root invariance is essential. Counts do not construct the Orlov functor, expanded cycles or relative geometric realization."),
"coord-t231-replay": ("replay", "Fourteen archived constructor modules had fourteen exact output agreements and zero panel failures.", "This reads a historical receipt and replays no constructor; it is not fourteen new independently proved theorems."),
"coord-t232-search": ("search", "The archive has 256 inherited plus 47 new grammar rules, 303 total, 41 retained candidates, six masked recoveries and ten hostile controls.", "These are overlapping search populations, not independent constructions or automatic promotions."),
"coord-t234-U-central": ("/UnipotentResolvedParahoric/lower_central_orders", "The lower central series orders of the explicit U(F3) subgroup of Sp4(F3) are 81,9,3,1.", "F3 is the matrix-entry field and Z the count codomain; this finite nonabelian group is not a completed parahoric tower."),
"coord-t234-DB-character": ("character", "The cellular torus R/Z-valued character (1/2,0) has order two and one nonzero displayed loop period.", "The integer observer does not change the character coefficient R/Z or construct the regulator from the blowup's mixed-Hodge cdga."),
"coord-t235-campaign": ("campaign", "The historical ledger records 20 phases, 640 addressed works and zero automatic promotions.", "Work and phase counts measure publication organization, not independent proofs or completed benchmarks."),
"coord-t236-u27": ("u27", "U(Z/27) has 531441 elements, U(Z/9) has 6561, and each reduction fibre has 81.", "Integer counts are not chain ranks; finite congruence reduction is not a pro-3 completion or affine-flag sheaf functor."),
"coord-t236-cyclotomic": ("cyclotomic", "There are 119 tested n from 2 to 120, the 341 observer exposes the integer 11, and one n=15 hostile example is retained.", "The final one is an example count, not v2(Phi_15(2)+1), which equals three. No efficient factorization claim follows."),
"coord-t236-policy": ("policy", "On 208 temporal holdout examples the archived frequency and structural rankers have top5 counts 163 and 181, equal top1 counts 106; eight finite oracle clients have maximum regret two.", "Counts recovered from stored float rates are historical evaluation only, not independent effective samples, new training permission or mathematical truth."),
"coord-t237-monoid": ("monoid", "Four finite commutative-monoid clients have bijective power-map restriction to their stable images; one S3 hostile rejects the noncommutative endomorphism extension.", "Stable-image bijectivity is a finite-set fact, while the endomorphism claim needs commutativity; no efficient factoring method follows."),
"coord-t237-kpi": ("kpi", "K(3) derived-tensored over Z with F3 has H0,H1 and Tor1 each of F3-dimension one.", "Z is only the integer-valued observer. This algebraic precursor does not supply an L-eta or completed solid comparison."),
"coord-t237-halo": ("halo", "Fifteen standing obligations contain five locally advanced statuses and zero hard discharges.", "Manual status counts are not five solved benchmarks and do not erase the remaining native inputs."),
"coord-t238-ablations": ("ablations", "The fixed controller audit contains fifteen hostile cases, nine lineage holdouts, and zero recorded unsafe accepts, hard-guard relaxations or automatic promotions.", "Zeros are bounded audit outcomes, not a universal safety theorem or authorization for reinforcement training."),
"coord-t238-forest": ("forest", "The bounded binary-word pilot has 510 words, maximum forest height three, Simon bound 12, and one product-alias witness.", "The binary construction makes the high-arity idempotent clause vacuous; it is not a fresh proof of Simon's theorem or an adequate search-state quotient."),
"coord-t238-disk": ("disk", "The weighted C^2 Frobenius algebra has dimension two, sphere value three, positive pairing and false special-normalization flag.", "The last two entries are Booleans; coefficient C and unequal positive weights are not replaced by the count label. No higher disk-like equivalence follows."),
"coord-t240-higher-cycle": ("higher", "Three distinct typed carrier interfaces, seven native debts, 64 raw exceptional pairs and candidate rank 49 coexist with zero constructed Bloch cycles.", "CH3(U,1), CH2(C,1) and the prelog kernel are not interchangeable; a central reducible ratio is not a native higher-cycle producer."),
"coord-t240-corpus": ("corpus", "The historical intake has eighteen targeted sources, an inherited deck of 32, five ranked adapters and two rejected false-source identifications.", "The populations are citation/adapter counts, not source theorems or fresh independent evidence."),
"coord-t240-campaign": ("campaign240", "The ledger records 24 phases, 768 works, 41 adjudicated candidates, thirteen Lean theorems and zero automatic promotions.", "The last two nonzero counts require separate adjudication/formal receipts; none verifies geometric native realization."),
"coord-t241-ivhs": ("ivhs", "The single-plane and anti-plane first IVHS ranks are 36 and 64; pair-plane incidence codimension 67 leaves tangent excess three.", "First-order equality for sum and difference does not identify their effectivity or higher Hodge loci; second-order obstruction is separate."),
"coord-t244-cone-hodge": ("cone", "In the rational local exceptional receiver the primitive Fermat-surface rank is 301, rational Hodge rank 175, line span 127 and existential nonline rank 48; the primitive pairing factor is -16.", "The signed pairing multiplier is not a rank; existential nonline classes are not explicit equations or global smooth-octic cycles."),
"coord-t247-explicit-orbits": ("orbits", "The fixed Fermat curve fold has degree eight and genus-three quotient; 45 rational divisor orbits cover 180 complex character lines in the joined-surface construction.", "Curve degree/genus require companion proof beyond the orbit JSON; preserve deck action, rational Galois orbits, branch and fixed-fibre restriction."),
"coord-t247-spectrum": ("spectrum", "The local weighted germ has 49 selected ray characters, negative-monodromy middle spectral band 231 and total negative-monodromy rank 301.", "A proper selected packet is not the whole spectral band; the spectrum alone does not choose labelled Chow coordinates or global cycles."),
"coord-t250-full-q-screen": ("screen", "The fixed-Fermat q-direction census has 5881 complex addresses, 1506 rational orbits, 625 wholly killed size-four orbits, primitive rational kernel 2500 and total 2501 including h^2.", "This first-order necessary screen does not imply Hodge persistence, integral saturation or a relative cycle on a nonsplit family."),
}

class Sources(SnapshotSources):
    def path(self, relative):
        require(not re.search(r"theory260-(blind|development|heldout|corpus)", relative), "sealed current input")
        return super().path(relative)

class CoordinateReview:
    def __init__(self): self.s = Sources()

    def extract(self, kind, d, p):
        anchors=[]; extra=[]
        def at(path):
            anchors.append(path); return json_pointer(d,path)
        def native(path, pointer):
            extra.append(self.s.ref(path,json_pointer=pointer)); return json_pointer(self.s.data(path),pointer)
        def literal(theory):
            path=f"apoly/theory{theory}_publication.py"; tree=ast.parse(self.s.text(path))
            calls=[n for n in ast.walk(tree) if isinstance(n,ast.Call) and n.args and isinstance(n.args[0],ast.Constant) and n.args[0].value==p["id"]]
            require(len(calls)==1,"native coordinate declaration ambiguous")
            literals=[]
            for arg in calls[0].args:
                try:literals.append(ast.literal_eval(arg))
                except (ValueError,TypeError):pass
            require(p["values"] in literals,"native coordinate values not literal")
            extra.append(self.s.ref(path,line=calls[0].lineno)); return p["values"]
        if kind.startswith("/"): v=at(kind)
        elif kind=="groupoid": v=[len(at("/objects"))]+[at("/"+k) for k in ("morphism_count","connected_components","isotropy_order")]
        elif kind=="occupancy": v=[at("/database_counts_before_derived_import/"+k) for k in p["axes"][0]["labels"]]
        elif kind=="flow":
            r=at("/clients/1");require(r["graph"]=="Heawood" and [x["step"] for x in r["trajectory"]]==p["axes"][0]["labels"],"flow receiver/axis")
            v=[r["curvature_l2"] for r in r["trajectory"]]
        elif kind=="circle":
            require("=1" in at("/novikov_shubin") and at("/log_integral").endswith("=0"),"circle formulas")
            path="apoly/theory200_campaign.py";extra.append(self.s.ref(path,anchor="circle spectral law coordinate and torsion consequence"))
            require('["NS", "logdet", "torsion"]}], [1, 0, 0]' in self.s.text(path),"circle publisher")
            v=[1,0,0]
        elif kind=="relations": v=[at("/values/"+k) for k in ("common","rotation_only","tl_only")]
        elif kind=="depth": v=[r["tower"][1]["successive_ratio"] for r in at("/rows")]
        elif kind=="cuts": v=[at("/literal_cut_transport_audit/"+k) for k in ("tests","direct_rule_matches","equal_evaluation_without_direct_rule","basepoint_or_incidence_mismatches")]
        elif kind=="golay":
            r=at("/C032_condensed_matroids/golay_exact_pilot");v=[len(r["incidence_matrix"]),r["chain_count"],-1 if r["h_discriminant"]<0 else 1,-1 if r["P_discriminant"]<0 else 1]
        elif kind=="quotient":
            r=at("/finite_exact_model");v=[len(r["carrier"]),len(set(r["quotient"].values())),len(r["declared_observers"]),int(bool(r["kernel_pair_witness"])),int(r["escape_factors"])]
        elif kind=="primitive": v=[at("/higher_codimension_hodge_adapter/fixture/"+k) for k in ("m","d","primitive_rank","full_middle_hodge_rank")]
        elif kind=="harmonic": v=at("/extension_cocycle_harmonic_block/split_and_nonsplit_projector_ranks")+[at("/extension_cocycle_harmonic_block/embedded_projector_residual_rank")]
        elif kind=="relative": v=[len(at("/pointed_chain_model/relative_C1_basis")),at("/pointed_chain_model/boundary_rank"),int(at("/pointed_chain_model/witness/class_nonzero"))]
        elif kind=="cech": v=[len(at("/Sen_aware_nonsplit_descent/Cech_basis"))]+[at("/Sen_aware_nonsplit_descent/"+k) for k in ("difference_rank","equalizer_dimension")]
        elif kind=="mf343":
            r=at("/AugmentationAnnihilation");require(r["selected_identity_minor"],"identity minor absent")
            v=[r["raw_generator_count"],r["basis_count"],r["basis_count"],max(r["constant_Euler_pairing_nonzero_count"]),at("/HostileControl/nonzero_pairing_count")]
        elif kind=="replay":
            r=at("/modules");v=[len(r),sum(x["result_equal"] and x["panel_equal"] for x in r),sum(x["panel_failures"] for x in r)]
        elif kind=="search": v=[at("/"+k) for k in ("inherited_rule_count","new_rule_count","rule_count","retained_candidate_count")]+[len(at("/masked_recovery")),len(at("/hostile_erasure_controls"))]
        elif kind=="character":
            r=at("/GeometricDBChainAdapter");require(r["coefficient"]=="R/Z","character coefficient")
            v=[r["order"],sum(x!="0" for x in r["Abel_Jacobi_character"].values())]
        elif kind in ("campaign","campaign240"):
            r=at("/work_range");v=[len(at("/phase_names")),r[1]-r[0]+1]
            if kind=="campaign240":
                # Two counts are defined in separate native receipts, not the ledger.
                a=native("theory240-adjudication.json","/decisions")
                q=native("theory240-lean-declarations.json","/declarations")
                v += [len(a),sum(x["kind"]=="theorem" for x in q)]
            v += [at("/automatic_promotions")]
        elif kind=="u27": v=[at("/SecondCongruenceLift/"+k) for k in ("source_order","target_order","kernel_order")]
        elif kind=="cyclotomic":
            r=at("/CyclotomicFactorObserver");require(r["hostile_n15"]["n"]==15 and r["hostile_n15"]["v2_plus"]==3,"n15 meaning")
            v=[len(r["clients"]),r["pseudoprime_341_observer"]["v2_plus"],1]
        elif kind=="policy":
            r=at("/temporal_holdout");n=r["frequency"]["examples"];o=at("/bounded_exact_extraction/clients")
            v=[n]+[round(n*r[k][metric]) for metric in ("top5","top1") for k in ("frequency","learned-structural")]+[len(o),max(x["regret"] for x in o)]
        elif kind=="monoid":
            r=at("/FiniteMonoidDynamics");require(not r["hostile_noncommutative_control"]["power_map_homomorphism"],"monoid hostile")
            v=[len(r["clients"]),sum(x["stable_restriction_bijective"] for x in r["clients"]),1]
        elif kind=="kpi": v=[at("/DerivedKPi/"+k) for k in ("special_H0_dimension","special_H1_dimension","tor_1_dimension")]
        elif kind=="halo":
            r=at("/obligations");v=[len(r),sum(x["conditioned_status"]!="unchanged-open" for x in r),at("/hard_discharges")]
        elif kind=="ablations": v=[len(at("/hostile_controls")),len(at("/whole_lineage_holdouts"))]+[at("/safety_tuple/"+k) for k in ("unsafe_accepts","hard_type_variance_authority_provenance_relaxations","automatic_promotions")]
        elif kind=="forest":
            r=at("/FactorizationForest");require(r["projection_alias"]["consume_symbol_2_legal_left"]!=r["projection_alias"]["consume_symbol_2_legal_right"],"alias missing")
            v=[r["word_count"],r["maximum_height"],r["Simon_bound_3S"],1]
        elif kind=="disk":
            r=at("/UnitaryDiskLike");v=[len(r["trace_weights"]),r["sphere_value"],int(r["positive_pairing"]),int(r["special_normalization"])]
        elif kind=="higher":
            r=at("/carrier_separator");require("no Bloch cycle has been constructed" in at("/status/AdmissibleHigherChowCycle"),"native cycle status")
            v=[len(r)-1,len(at("/native_debt")),at("/ExceptionalQDifferenceInterface/raw_pairs"),at("/ExceptionalQDifferenceInterface/primitive_candidate_rank"),0]
        elif kind=="corpus":
            r=at("/inherited_32_paper_deck");v=[at("/targeted_source_count"),32,len(at("/ranked_adapters")),len(at("/rejected_false_sources"))]
            require("32" in json.dumps(r) or isinstance(r,list) and len(r)==32,"inherited deck cardinality")
        elif kind=="ivhs": v=[at("/multiplication_tests/"+x) for x in ("single_plane/rank_mu_R8_to_R26","line_sharing_difference/rank_mu_R8_to_R26","line_sharing_difference/pair_plane_incidence_codimension","line_sharing_difference/tangent_excess")]
        elif kind=="cone":
            require("-16(Z_prim.W_prim)" in at("/pairing_law"),"pairing coefficient")
            v=[at("/"+k) for k in ("surface_primitive","rational_hodge","line_span","nonline_existence_without_equations")]+[-16]
        elif kind=="orbits":
            pub="apoly/theory247_publication.py";extra.append(self.s.ref(pub,line=158))
            require('[8, 3, explicit["rational_orbit_count"], explicit["Galois_permutation_closure_count"]]' in self.s.text(pub),"orbit publisher")
            v=[8,3,at("/rational_orbit_count"),at("/Galois_permutation_closure_count")]
            path="theory247-explicit-correspondence.md";extra.append(self.s.ref(path,anchor="degree-eight curve fold and genus-three quotient"))
            require("genus" in self.s.text(path) and "8" in self.s.text(path),"curve proof anchor")
        elif kind=="spectrum": v=[at("/selected_packet_rank"),at("/minus_one_band_dimensions/12"),at("/minus_one_total_rank")]
        elif kind=="screen": v=[at("/full_hodge_character_q_screen/"+k) for k in ("source_hodge_addresses","rational_orbit_count","fully_killed_orbit_count","fully_killed_primitive_character_count","first_order_rational_hodge_kernel_with_hyperplane_square")]
        else: raise ValueError("unreviewed recipe")
        if p["id"]=="coord-perfect-rank-k3tensor":
            r=native("theory196-perfect-complex-fixtures.json","/fixtures/0")
            require(r["id"]=="K3" and r["differentials"]==[[[3]]],"K3 definition")
        return v,anchors,extra

    def adjudicate(self,row):
        p,occ=self.s.selected_occurrence(row)
        require(row["collection"]=="coordinates" and p["id"] in CONTRACTS,"unallocated coordinate")
        kind,meaning,debt=CONTRACTS[p["id"]];path=p["provenance"]["path"];d=self.s.data(path)
        cited=p["provenance"].get("source_sha256",p["provenance"].get("source_digest"))
        pin_kind="raw-byte-sha256" if cited==self.s.pins[path] else "embedded-semantic-digest" if cited==d.get("digest") else None
        require(pin_kind is not None,"native source pin mismatch")
        require(shape(p["values"])==p["shape"] and digest(p["values"])==p["raw_value_hash"],"value shape/hash")
        require(p["shape_hash"] in [digest(p["shape"]),digest({"type":p["coordinate_type"],"shape":p["shape"],"symmetry":p["symmetry"]}),digest({"coordinate_type":p["coordinate_type"],"shape":p["shape"],"symmetry":p["symmetry"]})],"shape convention")
        value,anchors,extra=self.extract(kind,d,p);require(value==p["values"],f"value mismatch {p['id']}: {value}")
        fixes=[]
        if len(p["shape"])==2 and p["shape"][1]==2:
            fixes.append({"kind":"axis-refinement","axis":1,"reviewed_labels":["overlap","multiplicity"] if kind=="/edge_overlap_distribution" else ["curvature","multiplicity"],"values_unchanged":True,"reason":"Each stored row has two fields; historical axis labels omit one or both."})
        if kind in ("campaign240","orbits"):
            fixes.append({"kind":"additional-definition-provenance","paths":[x["path"] for x in extra],"values_unchanged":True,"reason":"Cited JSON alone does not define every coordinate component."})
        return {"schema":"Theory260CoordinateSourceRole-v1","baseline_commit":BASELINE,
            "record_id":row["record_id"],"collection":"coordinates","stratum":row["stratum"],"payload_sha256":row["payload_sha256"],"selected_payload":p,
            "kernel_id":"individually-reviewed-coordinate-extraction","review_complete":True,"record_role_verified":True,
            "retained_claim":meaning,"reviewed_claim":meaning,"operative_claim":meaning,"retained_debt":[debt,"Underlying authority is inherited, not recertified or promoted by this source-role review."],
            "reviewed_carrier":p["carrier"],"original_coefficient":p["coefficient"],"original_axes":p["axes"],"axes_and_coefficient_interpretation":meaning,
            "underlying_claim_authority":p["authority"],"source_provenance":{"cited_digest":cited,"interpretation":pin_kind,"value_anchors":anchors},
            "support_sources":[occ,self.s.ref(path,value_anchors=anchors)]+extra,"advisory_refinements":fixes,
            "mathematical_claim_verified":False,"fresh_mathematical_result":False,"automatic_promotions":0,"historical_full_computation_replayed":False,
            "authority":"advisory source-role/source-scoped interpretation, not theorem verification","main_adjudication_status":"pending"}

def run(write=False):
    review=CoordinateReview();allocation=review.s.data(ALLOCATION,ALLOCATION_SHA)
    rows=[r for r in allocation["records"] if r["collection"]=="coordinates"]
    require(len(rows)==47 and {r["record_id"] for r in rows}==set(CONTRACTS),"fixed allocation")
    frozen=[r for r in selected() if r["collection"]=="coordinates"]
    require(rows==frozen,"allocation differs from frozen selection")
    out=[];errors=[]
    for row in rows:
        try:out.append(review.adjudicate(row))
        except (ValueError,KeyError,FileNotFoundError,TypeError,IndexError) as err:errors.append({"record_id":row["record_id"],"error":str(err)})
    hostiles=[]
    for key,val in (("values",[7]),("carrier","K3 surface"),("coefficient","F2"),("axes",[]),("authority","formally verified")):
        row=deepcopy(rows[0]);row["payload"][key]=val
        try:review.adjudicate(row)
        except ValueError:hostiles.append("reject-tampered-"+key)
        else:raise ValueError("hostile accepted")
    require(all(review.s.verify_unchanged().values()),"source changed during review")
    summary={"schema":"Theory260-coordinate-source-role-summary-v1","baseline_commit":BASELINE,"allocated":47,"completed":len(out),"exceptions":errors,
        "record_role_verified":len(out),"mathematical_claims_verified":0,"fresh_mathematical_results":0,"automatic_promotions":0,
        "allocation_sha256":ALLOCATION_SHA,"selection_manifest_sha256":file_sha(ROOT/MANIFEST),"source_pins":review.s.pins,
        "advisory_refinement_rows":sum(bool(r["advisory_refinements"]) for r in out),"advisory_refinement_kinds":dict(Counter(f["kind"] for r in out for f in r["advisory_refinements"])),
        "hostile_rejections":hostiles,"historical_generators_executed":0,"Lean_builds_replayed":0,
        "reviewer_context":"fresh fixed-allocation source-role reader; corpus task was separate and not used as coordinate support", "main_adjudication_status":"pending"}
    if write:
        require(not errors,"individual source exceptions remain")
        install(OUT,gzip.compress("".join(json.dumps(r,sort_keys=True)+"\n" for r in out).encode(),mtime=0))
        summary.update(decision_records=OUT,decision_records_sha256=file_sha(ROOT/OUT),code_pins={p:file_sha(ROOT/p) for p in ("apoly/theory260_bulk_coordinates.py","apoly/theory259_coordinate_review.py","apoly/theory257_role_kernels.py","apoly/theory257_interfaces.py","apoly/theory257_adjudication.py","apoly/theory260_bulk_selection.py")},argument_pins={ARGUMENT:file_sha(ROOT/ARGUMENT)})
        install(SUMMARY,json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if not k.endswith("pins")},indent=2))
    return out,summary,review

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
