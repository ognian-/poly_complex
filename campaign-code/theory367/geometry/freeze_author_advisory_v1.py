"""Seal advisory results and exact evidence; no authoritative atlas mutation."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timezone
import json
ROOT=Path(__file__).resolve().parents[3]
OWN=Path(__file__).resolve().parent
def pin(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p
    raw=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),sha256=sha256(raw).hexdigest(),bytes=len(raw))
def ownpin(name):
    return pin(OWN/name)
def write(name,data):
    with (OWN/name).open("x") as f:
        json.dump(data,f,indent=2,sort_keys=True,ensure_ascii=False);f.write("\n")
    return ownpin(name)
now=datetime.now(timezone.utc).isoformat()
coverage=json.loads((OWN/"full-coverage-applications-v2.json").read_bytes())
check=json.loads((OWN/"full-coverage-check-receipt-v1.json").read_bytes())
assert check["status"]=="PASS"
construct=json.loads((OWN/"constructor-choice-v1.json").read_bytes())
sources=[p.name for p in sorted(OWN.glob("source-selection*.json"))]
resultdef=[
 dict(id="cubic4-all-algebraic-cycle-degree-parity",
  family="RR-Hermitian",claim="For every integral codim2 algebraic cycle x on a smooth cubic4 over any field, deg(x²)=deg(h²x) mod2.",
  proposed_authority="written receiver-local proof with imported perfect-resolution/leading-Chern/RR foundations and exact coefficient controls",
  proofs=["cubic4-all-cycle-parity-and-Hermitian-saturation-v1.md"],
  checks=["cycle-parity-exact-receipt-v1.json"],
  affected_facets=["t365-hermitian-discriminant-gluing-question","t366-Hermitian-Frobenius-gluing-restriction"],
  guards=dict(domain="smooth projective cubic4 in P5",coefficient="integral cycle intersection degrees; calculation in rational Chow",characteristic="arbitrary, including2",rank_zero_K0=True,c1_zero=True,ch2_cycle=True,
   effectivity="arbitrary signed cycles permitted",torsion="K0/Chow torsion not discarded before integer Chern degrees; torsion cannot affect degrees",choices="virtual resolution retained, not canonical from a numerical vector",
   native_realization="none supplied",orientation="Chow intersection convention",variance="Euler structure-map pushforward"),
  falsifier="A singular ambient/wrong-dimensional receiver invalidates the antecedent; a smooth cubic4 cycle violating the degree congruence refutes the theorem.",
  residual="No equality in full Chow mod2, no surface lifting, no effectivity/presentation/native/crystalline isomorphism.",
  reopening="Changed ambient smoothness/dimension or a concrete forbidden cycle."),
 dict(id="Hermitian-full-geometric-numerical-plane-lattice",
  family="RR-Hermitian",claim="On the exact smooth Hermitian cubic4 over Fbar2, the full geometric numerical codim2 cycle lattice equals inherited plane lattice Lambda, determinant4.",
  proposed_authority="new all-cycle theorem applied to exact inherited Gram/rational-span/coset inputs; root review required",
  proofs=["cubic4-all-cycle-parity-and-Hermitian-saturation-v1.md"],
  checks=["cycle-parity-exact-receipt-v1.json"],
  affected_facets=["t365-hermitian-discriminant-gluing-question","t366-Hermitian-Frobenius-gluing-restriction"],
  guards=dict(domain="sum Xi^3=0 in P5 over Fbar2",equivalence="numerical algebraic cycles, geometric not only F2-defined",rank=23,
   determinant=4,all_coset_square_degree_pairs=[[22,7],[12,5],[14,5]],current_Frobenius_fixed_pair=[14,5],
   foundations="inherited actual plane Gram and primary rational middle span",native_realization="no integral crystalline/native map"),
  falsifier="A changed Gram/span or concrete numerical cycle in any forbidden halfcoset changes the result.",
  residual="Integral Chow generators, effective cycle recipes, characteristic-prime integral cohomology and lifting/standing targets remain open.",
  reopening="Changed equivalence/receiver or actual extra-cycle/pairing evidence."),
 dict(id="actual-weighted-CM7-sixty-word-proper-models",
  family="weighted-CM7",claim="All60 retained words of t1,t2,t2,t3,t3,t3 yield actual proper regular semistable models and marked C7 maps; each positive DVR arc has an explicitly subsequently resolved SNC model with full nearby class[C7].",
  proposed_authority="written projective-blowup/etale/global-gluing derivation and exact symbolic controls",
  proofs=["weighted-CM7-toric-choice-and-nearby-proof-v1.md"],
  checks=["weighted-toric-exact-receipt-v1.json","weighted-DVR-refinement-receipt-v2.json"],
  affected_facets=["t365-CM7-triple-Rees-degeneration-question","t366-CM7-full-nearby-normalization","t366-CM7-nodal-middle-comparison"],
  guards=dict(domain="actual z*xi=t1*t2^2*t3^3 node, pulled exceptional Cartier ideals",coefficient="Q geometry, K7-labelled graph action, inherited integral six-loop lattice",
   words=60,global_regular_charts=360,global_overlaps=300,positive_arc_orders=True,
   thickness="n1+2n2+3n3",raw_ramified_model_regular=False,
   actual_refinement="s=A_k B_k,a=s^k A_k,b=s^(n-1-k)B_k,0<=k<n",
   all_final_multiplicities=1,node_covers="mu1",native_realization="C7 loops only; no physical Fermat GL10/84 cast",
   choices="all words and proper graph-normalization comparisons retained; not60nonisomorphic-family claim",
   common_graph_regular="not asserted without subsequent subdivision"),
  falsifier="Any chart/overlap/global-ideal failure, omitted rational tail/node or wrong weighted thickness invalidates the model/nearby application.",
  residual="Independent logCY valuations, arbitrary multi-Rees finite generation, nonisotrivial family, native physical marks and other-target maps remain open.",
  reopening="Changed node equation, nonpositive arc, independent valuation producer or actual target bridge."),
 dict(id="genus2-three-additional-literal-CH2-maps",
  family="genus2-boundary",claim="Three actual rational CH2 closure maps on the same unmarked Jbar2 from the two codim2 graphs and nu_*Pic^-1 over the irreducible nodal divisor; isogeny graphs are CH3.",
  proposed_authority="written sheaf-kernel/pushforward/closure construction under pinned moduli/PT foundations, with exact finite dimensional guards",
  proofs=["genus2-three-boundary-cycle-maps-v1.md"],
  checks=["genus2-cycle-check-receipt-v1.json"],
  affected_facets=["t366-genus2-universal-boundary-monodromy"],
  guards=dict(domain="unmarked rigidified Jbar2(sigma0,chi-1), dimension5 overC",coefficient="rational stack Chow",grading="codim2 dimension3 closures",
   stability="actual unique source PT multidegree retained, reducible numeric tuple not guessed",
   degree=0,normalization_nlf_degree=-1,Euler_characteristic=-1,
   automorphisms="finite graph quotient and branch reversals retained",marked_receiver="Jbar2,1 dimension6 distinct",
   native_realization="none",effectivity="fundamental closures; nonzero/independence in Chow not asserted"),
  falsifier="Incorrect PT chamber, quotient descent, sheaf Euler characteristic or closure dimension invalidates a map.",
  residual="Actual numerical PT tuple for executable degree recipe, all6unmarked/15marked maps, localization relations and same-stack target pairings; no independence/basis claim.",
  reopening="Explicit stable degree recipe, localization matrix/pairing certificate or degree-changing correspondence for special-locus graphs."),
 dict(id="literal329-sixparameter-extension-valued-plane-obstruction",
  family="literal329-incidence",claim="No plane in the literal sixparameter triangular graph chart over any characteristic0 algebraic extension; complete rational unit identity retained.",
  proposed_authority="exact coefficient ideal and independently multiplied polynomial certificate on declared bounded family",
  proofs=["literal329-sixparameter-plane-obstruction-v1.md"],
  checks=["triangular329-receipt-v1.json","triangular329-unit-certificate-v2.json"],
  affected_facets=["t366-literal329-vertical-plane-incidence","t365-standing-target-literal-operand-question"],
  guards=dict(domain="actual pinned cubic329; graph[u,v,w,au+bv+cw,dv+ew,fw]",coefficient="Q",characteristic=0,
   parameters=6,all_cubic_coefficients=10,extensions="all algebraic extensions ofQ",graded_ideal="unit",
   full_Grassmannian=False,full_nine_parameter_chart="120second mod101 attempt inconclusive",
   other_charts_unattempted=19,native_realization="no target coefficient/mark"),
  falsifier="Any failure of the literal substitution or unit identity, or an actual plane in the bounded family.",
  residual="Full9parameter/othercharts/surface families and actual Hodge target correspondences/pairings remain open.",
  reopening="Checked full-chart decomposition, larger exact budget or another literal surface family."),
 dict(id="new-integral-filtered-native-guard-probes",
  family="guard-controls",claim="Exact controls reject automatic filtered complementary projector, integral81averaging, Z9 section and degree9 prime3 inverse casts.",
  proposed_authority="exact arithmetic countercontrols and explicit receiver typing",
  proofs=["advisory-packet-v1.md"],
  checks=["remaining-operand-guard-receipt-v1.json"],
  affected_facets=["t361-source-filtered-localization-strictness","t364-equivariant-averaged-chow-projector-lift","t365-fermat-integral-deck-gluing-question","t365-full-deck-same-affine-SNC-question"],
  guards=dict(coefficient="exact fractions/integers",domain="declared projector/lattice/group controls",native_realization="missing arrows remain missing"),
  falsifier="A supplied actual map satisfying the rejected hypothesis bypasses the corresponding separator; no universal impossibility outside its precise control.",
  residual="Actual full81 physical integral/native/MHS comparisons and target bridges remain open.",
  reopening="Changed allowed coefficient, actual filtered map, physical chain inverse or target correspondence."),
]
for r in resultdef:
    r["proof_pins"]=[ownpin(p) for p in r.pop("proofs")]
    r["check_pins"]=[ownpin(p) for p in r.pop("checks")]
    r["root_review_required"]=True;r["automatic_promotions"]=0
new=write("new-discoveries-v1.json",dict(schema="Theory367GeometryNewResultCandidates-v1",
    frozen_utc=now,automatic_promotions=0,authoritative=False,
    baseline=pin("theory367-baseline.json"),constructor_proposal=ownpin("constructor-choice-v1.json"),
    prospective_feedback=[ownpin("constructor-choice-plane-feedback-v2.json"),ownpin("constructor-choice-DVR-refinement-feedback-v2.json")],
    results=resultdef,training_families=5,
    training_warning="RRparity+saturation share one mathematical family; generated charts/cosets/multipliers are companion receipts, not independent examples.",
    full_coverage=ownpin("full-coverage-applications-v2.json"),full_parent_closures=0))
proofs=["advisory-packet-v1.md","cubic4-all-cycle-parity-and-Hermitian-saturation-v1.md",
        "weighted-CM7-toric-choice-and-nearby-proof-v1.md","genus2-three-boundary-cycle-maps-v1.md",
        "literal329-sixparameter-plane-obstruction-v1.md"]
receipts=["cycle-parity-exact-receipt-v1.json","triangular329-receipt-v1.json",
          "triangular329-unit-certificate-v2.json","weighted-toric-exact-receipt-v1.json",
          "weighted-DVR-refinement-receipt-v2.json","genus2-cycle-check-receipt-v1.json",
          "remaining-operand-guard-receipt-v1.json","full-coverage-check-receipt-v1.json"]
for p in receipts:
    r=json.loads((OWN/p).read_bytes());assert r.get("status")=="PASS"
script_names=sorted(p.name for p in OWN.glob("*.py"))
packet=dict(schema="Theory367GeometryFrozenAuthorAdvisory-v1",frozen_utc=now,
    automatic_promotions=0,authoritative=False,root_review_required=True,
    author_role_status="complete within assigned owner scope; fresh independent skeptic required",
    baseline=pin("theory367-baseline.json"),baseline_commit="f6c172ddf59afee0c76f26f56192ca279e084904",
    owner_context=pin("campaign-code/theory367/scope-design/geometry-context-v1.json"),
    source_before_constructor=[ownpin(n) for n in sources],
    root_gate=construct["root_gate"],
    exact_completed_preselection_queries=construct["actual_preselection_parent_probe_receipts"],
    constructor_choice=ownpin("constructor-choice-v1.json"),
    subsequent_prospective_feedback=[ownpin("constructor-choice-plane-feedback-v2.json"),ownpin("constructor-choice-DVR-refinement-feedback-v2.json")],
    breadth_queries_not_first_origin=True,
    new_results=new,proof_pins=[ownpin(n) for n in proofs],exact_receipts=[ownpin(n) for n in receipts],
    checker_script_pins=[ownpin(n) for n in script_names],
    full_coverage=ownpin("full-coverage-applications-v2.json"),
    counts=coverage["counts"],coverage_check=ownpin("full-coverage-check-receipt-v1.json"),
    preserved_failed_or_inconclusive=[ownpin("cycle-parity-failed-serialization-v1.json"),ownpin("fullchart329-budget-stop-v3.json")],
    superseded_author_working_snapshot=ownpin("full-coverage-applications-v1.json"),
    current_shared_result_inputs=coverage["root_shared_results_read"],
    source_snapshots=[ownpin(str(p.relative_to(OWN))) for p in sorted((OWN/"sources").iterdir())],
    immutable_predecessors=["Theory366CM7nodeandfullnearby","Theory366integralpoint-lineprojector"],
    no_Lean_authority=True,formalization_decision="Do not formalize a finite arithmetic shadow as authority for imported K0/RR/moduli/properness/nearby geometry; stable kernels can be separated after skeptic review.",
    recurrent_lane_owner_boundary="Root and fresh other roles run/freeze blind fourclients, corpus/search245 and verifier-constrained trajectory. This owner contributes geometric discovery and guarded applications, no benchmark discharge.",
    unaffected_clients="No direct Skorokhod/Airy/hydrodynamic/Lucas-sieve theorem or adapter is asserted by this geometry author packet.",
    remaining="Physical integral/native GL10/74/84, same-open MHS/deck/choice maps, actual329/octic/KS correspondence and target coefficients, genus2localization/pairings, independent nonisotrivial logCY multi-Rees.",
    full_parent_closures=0,source_mirrors_mutated=False,authoritative_files_mutated=False)
seal=write("advisory-packet-v1.json",packet)
print(json.dumps(dict(status="SEALED",packet=seal,new_results=new,counts=packet["counts"]),indent=2))
