"""Package bounded independent findings; never alter the primary or atlas."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,gzip,datetime
D=Path(__file__).resolve().parent;ROOT=D.parents[2];P=ROOT/'campaign-code/theory385/integral-history'
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p).resolve();b=p.read_bytes();return dict(path=str(p.relative_to(ROOT))if p.is_relative_to(ROOT)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def write(n,v):
 b=(json.dumps(v,indent=2,ensure_ascii=False,default=str)+'\n').encode();(D/n).write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b)
def flatten(x):
 if isinstance(x,str):return [x]
 if isinstance(x,list):return [z for y in x for z in flatten(y)]
 return [json.dumps(x,sort_keys=True)]
def distinct(xs):return list(dict.fromkeys(x for x in xs if x))

qualified={
'A':('accepted','proved-with-exact-computational-certificates',
 'Only the declared b>a triangle, weighted wall and changed norms are established. The metric observer is the explicit coordinate diagonal metric; original geometric metrics need their own comparison.',
 'On the declared new triangle the global radius is (a+b)/14. The weighted wall has exactly105 minimizing sectors among162, with all residual H-polytopes and integral/real gauge directions. Changed weight radii are9/166 and27/550.'),
'B':('qualified','independently-reconstructed-written-proof-plus-bounded-computation',
 'Use ordinary integral coefficients on the declared lifted cube and all six lower Hom identities. U7 has degree5, Z degree6; retain both split and Koszul signs. A local sign-system contraction need not descend; choose a negative character axis before using -1/2. The power3 stop supplies no nonzero or zero witness.',
 'The seventh ordered defect is closed and admits the integral lifted-carrier filler dZ-Zd=U7. The power2 degree3 probe is zero; the bounded power3 probe remains unresolved. The nontrivial sign quotient has an integral descent obstruction and contracts after inverting2.'),
'C':('accepted','proved-variance-with-exact-cellular-checks',
 'The chain map has source character chi^m and target chi. The sign-local relative sequence has rank81 and index2; it does not preserve the untwisted84/80/81 ranks. The local service contraction prose is conditional on a negative axis and is inapplicable to the all-trivial character.',
 'Actual sign-local X3 power matrices satisfy all degree1..4 chain squares with seam transport. For the chosen sign system H3(X3) is Z^81 and the81 puncture boundaries have cokernel Z/2. Fox derivatives distinguish a commutator from the null attaching word with the same ordinary incidence.'),
'D':('accepted','independently-reconstructed-exact-finite-fibre',
 'The result is for the literal changed period9 cochain and its order6 cellular action. It is not a universal selector or minimum-orbit theorem.',
 'The full minimizer fibre has eight points in orbits2 and6. No invariant correction exists for1/2<=R<1; the invariant integer shift attains radius1. The sharp equivariant loss is2.'),
'E':('accepted','independently-reconstructed-full-integral-image',
 'All3990 weight10 degree3 Lyndon inputs of the declared denominator-cleared integral model were reconstructed;720 nonzero boundaries and the integral XR=I300 certificate establish the full image. The old index8 belongs to its restricted300-column subgroup. No full weight11 kernel/image or all-weight theorem follows.',
 'The full admissible weight10 Moore boundary image equals the saturated rank300 face kernel. Its720 boundary columns have an explicit720x300 integral right inverse, killing all three order2 classes of the old restricted subgroup. Weight11 retains the complete frozen matrix and bounded unsuccessful kernel attempts.'),
'F':('accepted','proved-guarded-map-and-exact-integral-presentation',
 'Retain the actual left exterior multiplication signs and nonunimodular determinantq. The geometric map uses the changed coefficient algebra Z plus Z_chi and the exact parity guards a,b,c(2+q) even; it is nonfaithful and does not preserve ordinary primitive H1.',
 'At(4,6,10,2) the positive-degree quotient torsion is(2,2,120),(2,2,2),(2). The full integral homogeneous kernels are checked. The actual X3 seam class t of order2 supports x,y,z->t exactly under the parity guards, with the stated cochain nullhomotopies and t^2=0.'),
'G':('accepted','proved-initialized-law-and-local-smooth-construction',
 'The probability law is the specified two-atom initialized law, singular and nonstationary. The physical isotopy and cutoff Hamiltonian are local to a single addressed swept tube. No intrinsic source randomness, simultaneous all-branch routing or prescribed global forcing is constructed.',
 'The validated initialized recorder preserves full finite symbols, lengths and ordered history and defines a consistent path-space law. The selected physical control gap admits the stated smooth flat bridge, and actual branch rectangles admit local Hamiltonian isotopies with correct endpoints.'),
'H':('qualified','proved-singular-chain-identity-with-corrected-Stokes-degree',
 'Reject the primary expression integral_P d omega for a1-form: P is a3-chain mapping to the2D physical plane. Correct Stokes uses a2-form beta on its six2faces and gives integral_boundary(P) beta=0, or a1-form on an individual2face and its1boundary. As a planar3-current the pushforward is zero. Retain all lateral faces; no global PDE/metric/state inference.',
 'The actual two addressed transitions give parameterized singular3-prisms with the product boundary signs; their identical shared2face cancels and every lateral2face remains. Local Hamiltonian velocity and acceleration identities hold on the uncut tube. The differential-form statement is only the corrected dimension-compatible Stokes identity.'),
'I':('qualified','independently-reconstructed-jet-identity-and-literal-source-hostile',
 'All chart divisors and source branch domains remain explicit; projective pairs supply only the declared rational signature. The X~2 counterexample targets the literal pinned large-exponential extension rule under the singleton1 condition, not HSI generally or a repaired hypothesis set.',
 'The three validated affine branches between the two nonlinear charts have all ordered third derivatives of N/D given by the symmetric affine numerator/denominator formula. Evaluation atX=2 has singleton1-class but cannot extend to the literal large-exponential rule without identifying4 and9.'),
'J':('qualified','proved-signed-identity-and-guarded-changed-lattice-construction',
 'The kernel/image/cokernel numbers are for scalar multiplication by7 on a declared cyclic Z/n coefficient, not a computation of full signed building coinvariants or homology. L_n needs the explicit cocharacter, punctured frame and reference O-lattice; bare trivial-bundle pullback does not select it. The field is C((t)), notQ2.',
 'The actual seven-coset signed matrices satisfy transpose=inverse and the inherited chain Shapiro identity remains Tdagger=7T^-1. Scalar cyclic tests atZ/14 and changed moduli retain coefficient-dependent torsion. Explicit framed cocharacter/reference-lattice data give L_n=diag(t^n,t^-n,1)O^3 with cocycle and relative length2|a-b|.'),
'K':('qualified','proved-changed-product-carrier-after-explicit-label-correction',
 'Correct the printed point shear to(z,y)->(z*y,y) when retaining the declared matrix[[1,1],[0,1]] and relators[x,z],[x,y]z^-1,[z,y]. The printed(z,z*y) swaps the generator role. Orientation comes from an independent N_H factor; no faithful original-group map toHeisenberg or original top-class transfer follows.',
 'For the declared oriented shear mapping torus with corrected point formula, H1=Z^2,H2=Z^2,H3=Z. The product N_H xQ xX3 retains the original history group and cell labels by retractions and carries a new independent top3cycle with fibre integral1.'),
}

candidates=read(P/'candidate-records-v1.json');records=[]
for c in candidates:
 sec=c['proof_section'];verdict,authority,q,statement=qualified[sec]
 records.append(dict(id=c['id'],verdict=verdict,authority=authority,proof_section=sec,mandatory_qualification=[q],reviewed_statement=statement,retained_residual=c['remaining_operand'],root_adjudicated=False,automatic_promotions=0,native_ports=0,evidence=[pin(D/'reconstruction-v1.md'),pin(D/'independent-checks-v1.json'),pin(D/'public-dispatch-review-v1.json')]+([pin(D/'lie-boundary-reconstruction-v1.json')]if sec=='E'else [])))

family_section={'work2':'A','twist':'B','actual-rank23':'C','coherent-correction':'D','higher-filler-prism':'E','exterior':'F','history':'G','metric':'H','eml':'I','building':'J','group-history':'K'}
additional={
 'analytics':('The new two-atom recorder law can only stress the initialization and randomness premise. An independently adjoined uniform coordinate changes the probability space and is fixed by the recorder transition; a Gamma/CIR generator on it does not intertwine that transition.', 'Exact initialized law and explicit failure of the original generator comparison; use the analytic lane for any normal CP/core/state/entropy conclusion.'),
 'geometry-original':('The sign-local X3 power is a changed coefficient receiver and cannot supply a primitive ordinary H1 map, actual Fermat/SNC/ruled-surface charts, source selection, polarization or native geometric composition.', 'The coefficient change supplies a concrete rank/variance hostile to unguarded transport; original named geometric producers remain required.'),
 'prismatic':('The changed incoming matrix has kernel rank1 and cokernel Z plus Z/2 plus Z/12. Integral kernels, target cokernels and nonflat scalar extension must remain distinct. This is not an actual filtered SL2/Nygaard/Witt/solid receiver.', 'The exact changed Smith matrix and sign/exterior coefficient probes test receiver variance; root prismatic constructions require their own filtered transition and derived-limit data.'),
 'prior':('The normalized density8/(1+x+y)^3 is for the explicit changed triangular event; the graph law conditions on its exact fine event and the recorder law on its initialized atoms. No original Fermat selection or common all-tail law is supplied.', 'The nonlinear two-dimensional change of variables and six-crossedge conditional profiles are new exact changed-event probes, with independent source selection still missing.'),
 'characteristic':('For fullG=(Z/17)^4, N_G^2=83521 N_G;17 is the cyclic-subgroup coefficient only. Characteristic17 permits neither averaging projector. Source field/cover/graded Milnor/Cartier comparison remains missing.', 'The corrected full-group norm and mod2 exterior kernel change reject coefficient and subgroup casts; neither constructs an original inseparable geometric object.'),
 'ats':('Frozen questions, exact dispatcher guard outcomes and full-image/failed-kernel feedback are one set of mathematical families, not independent per-binding training samples. Learned ranking/holdouts/equal-budget claims remain root-owned and no path search proves nonexistence.', 'The current traces expose actual guard/resource outcomes and the correction from restricted to full Lie image; this is no general learned proposal or native action environment.'),
}
families=[]
for family in sorted(set(family_section)|set(additional)):
 if family in family_section:
  sec=family_section[family];q=qualified[sec][2];application=qualified[sec][3]
 else:q,application=additional[family];sec='L/M'
 families.append(dict(family_id=family,proof_section=sec,mandatory_qualification=q,reviewed_receiver_application=application,independent_proof_per_binding=False))
fm={f['family_id']:f for f in families}
bs=read(P/'all753-binding-passes-v1.json.gz')['rows'];fs=read(P/'all260-facet-passes-v1.json.gz')['rows'];ps=read(P/'all30-parent-passes-v1.json.gz')['rows'];ss=read(P/'all22-source-action-probes-v1.json.gz')['rows'];cs=read(P/'all-context-passes-v1.json.gz')['rows'];completed=read(P/'all19-completed-input-uses-v1.json.gz')['rows']
assign=read(ROOT/'campaign-code/theory385/continuity-prep/generated/assignment-integral-history-v1.json');inv=read(ROOT/assign['inventory']['path'])['incidences']
assert {b['inventory_index']for b in bs}==set(assign['owned_incidence_indices'])
assert {f['facet_id']for f in fs}==set(assign['owned_facet_ids'])
assert {p['commitment_id']for p in ps}=={p['commitment_id']for p in assign['full_primary_parent_records']}
assert {r['ordinal']for r in ss}==set(assign['owned_source_action_indices'])
assert {r['inventory_index']for r in completed}==set(assign['completed_local_input_indices'])
expectedcontexts=set()
for b in bs:
 old=inv[b['inventory_index']];assert (old['commitment_id'],old['facet_id'])==(b['commitment_id'],b['facet_id'])
 assert old['context_indices']==b['all_context_indices'];expectedcontexts.update(old['context_indices'])
assert {c['context_index']for c in cs}==expectedcontexts and len(expectedcontexts)==1899
fmap={f['facet_id']:f for f in fs};bq=[]
for b in bs:
 fam=b['shared_mathematical_family'];f=fm[fam];special=b['facet_id']=='t361-source-stein-flat-test'
 q=f['mandatory_qualification'];application=f['reviewed_receiver_application'];classification='bounded-receiver-stress-or-missing-producer-adjudication'
 if special:
  q='The integral ATS family is not a mathematical pass on this Stein expectation question. The pointwise counterexample does not refute the expectation identity. Require the analytic source31 corrected-domain/expectation pass or a new exact weighted derivative/integrability test.'
  application='Receiver mismatch detected: query/resource traces and Lie saturation do not address the actual Stein expectation. The root must cross-bind its analytic source31 receiver-specific evidence before claiming a substantive pass.'
  classification='primary-nominal-mismatch-root-cross-lane-evidence-required'
 residual='\n'.join(distinct([b['prior_root_residual'],b['literal_current_operand']]+flatten(fmap[b['facet_id']]['original_operand'])+[b['remaining_operand'],q]))
 bq.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],family_id=fam,primary_inventory_index=b['inventory_index'],mandatory_qualification=[q,'This is a shared family application, not an independent construction or closure of the literal parent. Preserve the exact original operand and every historical guard.'],reviewed_receiver_application=application,retained_residual=residual,original_operand=b['literal_current_operand'],original_root_residual=b['prior_root_residual'],all_context_indices=b['all_context_indices'],classification=classification,broader_parent_closed=False,automatic_promotions=0))
coverage=dict(schema='Theory385IntegralIndependentCoverageQualifications-v1',families=families,binding_qualifications=bq,counts=dict(bindings=len(bs),facets=len(fs),parents=len(ps),source_actions=len(ss),completed_inputs=len(completed),contexts=len(cs),families=len(families)),all_assignment_equalities_checked=True,primary_coverage_is_not_independent_research_count=True,all_original_operands_and_root_residuals_retained=True,whole_parents_closed=0,automatic_promotions=0)
write('coverage-family-qualifications-v1.json.gz',coverage)

source_notes={
8:('actual-integral-presentation-probe','The integral exterior presentation and parity map are new exact tests. The source field Schreyer/square-ideal/right-versus-left transport is not installed.','Construct the exact source field augmented square-ideal module map into the declared integral receiver without inverting a nonunit.'),
12:('signed-coefficient-and-changed-valued-receiver-probe','The scalar7 cyclic test, signed matrix identity and explicit framed C((t)) lattices are distinct claims; no originalQ2 or full coinvariant torsion computation.','Supply the original valued framing/chain/CP/state/core comparison with actual lattices and coefficient summands.'),
13:('receiver-variance-stress','Changed finite Smith and coefficient tests cannot substitute for source filtration, semilinearity and derived transitions.','Consume the root prismatic receiver only after checking the actual filtered source morphism and coefficient category.'),
15:('actual-coefficient-variance-stress','Actual sign-local relative powers retain labels and expose changed ranks. They do not construct the requested whole-box vertex/overlap source map.','Provide the addressed source/target whole-box maps and overlap identities, retaining the two-component interval relative-homology guard.'),
16:('changed-literal-schedule-probe','The length9 status collision with a five-step continuation is a literal changed observer test, and complete recorder history preserves the missing status.','Extend the distinguished-position observer through the original requested native transition, preserving both tie histories.'),
17:('changed-fine-event-law-probe','The six-crossedge graph event has explicitly enumerated fine profiles and unequal next-block laws; a two-atom recorder measure is a different law.','Construct the true conditional fibre law for the original common coarse event and all declared routing boxes.'),
18:('comparison-sign-and-coefficient-stress','The sevenary lifted-carrier identity checks ordered integer comparison signs; the addressed physical prism adds a local singular map only after the corrected Stokes degree.','Supply the actual source higher resolution and every cubical-to-singular face/address comparison on original integer seam columns.'),
19:('actual-changed-stabilizer-fibre-probe','The changed period9 cochain and complete order6 fibre provide a new sharp equivariant-loss obstruction, not a general volume-controlled integral filling theorem.','Build the requested actual integral filling/lifting-volume comparison and half-unit rounding argument on its marked receiver.'),
20:('incoming-differential-variance-probe','The exact incoming matrix has Smith2,12,0, kernelZ and target cokernel Z plus Z/2 plus Z/12. The source SL2 filtered complex remains absent.','Construct the actual filtered complex, incomingd2 image and target quotient with transition/derived-limit comparison.'),
21:('full-group-coefficient-stress','The full group has order83521, not17; the norm cannot be normalized in characteristic17. This does not supply reduced Artin-Schreier equations or a cover.','Provide the actual field, independent reduced equations, cover degree and prime-to-p observer/dual square.'),
22:('changed-nonlinear-density-probe','The exact triangular chart gives a normalized changed density and Jacobian; source selection and original geometric prior are not inferred.','Supply the original cube-to-geometric event map, normalizer and common selection kernel.'),
23:('prospective-search-and-feedback-input','Queries precede proposals; the full-image correction and bounded failures are useful feedback, not learned-ranker evaluation.','Run the root temporal/lineage holdouts and equal checker budgets with family deduplication and exact guard rejection.'),
24:('literal-source-counterexample','The pinned large-exponential extension sentence fails for evaluationX=2 under its stated singleton1 condition. This does not reject all HSI algebras or a repaired extension theorem.','Retain polynomial markers and the actual DAG under admitted inverse/composition operations; specify additional exponent-compatible hypotheses.'),
25:('review-supplement-changed-signed-circuit-enumeration','The original Work2 wall probe did not execute signed-circuit coverage. The review now enumerates every signed circuit of a changed reoriented two-triangle graph, preserving central/history observers.','Construct the original globally covered signed-circuit-address to marked Work2 chain comparison; local six-circuit enumeration is partial.'),
26:('review-supplement-legal-clique-tree-Tietze-trace','The independent product orientation was not a legal tree move. The review now replays exact definitions/eliminations and permitted clique commutations, with a missing-edge hostile.','Extend the permitted move trace to the actual requested general tree/presentation; AC moves or augmentation inverses need their own legal expansion/section.'),
27:('guarded-local-rational-jet-probe','All third derivatives of actual three-branch rational maps are checked; this does not produce the original EML generator c macrochain. The separate source44 log/power audit uses its own principal semantics.','Freeze the actual EML domain/inverse branch and verify its diagonal/interchange laws plus the full arithmetic/exp/Log macrochain.'),
30:('actual-Fox-attaching-hostile','The sign Fox row distinguishes commutator and null attaching words with identical incidence. It is a concrete necessity test, not a complete elementary expansion/collapse sequence.','Provide actual attaching maps and permitted free-face collapses in the original marked complex with universal-coefficient guards.'),
32:('full-integral-Moore-boundary-probe','The entire weight10 admissible boundary image is now proved. Normalization and retained endpoint labels do not supply a degree-zero augmentation section or general continuous extension.','Construct endpoint-relative degrees0..2 with both constants, actual faces/degeneracies and matching lifts; then prove the requested extension.'),
33:('initialized-law-and-local-route-probe','The true recorder initialized law is explicit and the source17 fine-profile example remains a hostile to coarse routing. Neither is the universal simultaneous common selection law.','Provide the common measurable selection, conditional fine law and next routing distribution on every original box.'),
34:('higher-category-variance-stress','The Moore retraction is surjective as normalized-chain generation; many allowed chains map to the same boundary. This is not Conduche unique factorization or a polygraph comparison.','Construct the actual source higher-category/polygraph functor and test identity, unique composition and direction-sensitive lifts on every original face.'),
43:('review-supplement-actual-affine-cocycle-and-loop','The product orientation did not record the source affine cocycle. The review now retains actualT0 and quarter/half-period lifts, their fourth powers, positive primitive xi observer and chosen logarithm loop lift.','Construct the actual native cell map and original geometric/metric comparison; the half-period changed receiver is not the source quarter-period theorem.'),
44:('review-supplement-literal-tag-full-DAG-domain-audit','The376 recorder is a different source. The review now compiles and audits161 pure log/power nodes for the literal2609.10592v2 tag example at minimal4 and both floor-seam sides; the deleted-bit collision prevents a bare inverse.','Build a general native source-term compiler and retained-history inverse over all valid source machines/seams, with every subterm guard.'),
}
source_rows=[]
for r in ss:
 ordinal=r['ordinal'];status,q,next_action=source_notes[ordinal]
 source_rows.append(dict(ordinal=ordinal,commitment_id=r['commitment_id'],status=status,mandatory_qualification=q,literal_next_action=r['literal_next_action'],retained_residual=next_action,exact_primary_spans=r['exact_primary_spans'],primary_probe_preserved=r['new_probe'],supplemental_evidence=[pin(D/'source-action-supplements-v1.json')]if ordinal in(25,26,43,44)else [],source_theorem_imported=False,action_closed=False,automatic_promotions=0))
write('source-action-review-v1.json',dict(schema='Theory385IntegralIndependentSourceReview-v1',rows=source_rows,all22_actions_retained=True,review_generated_new_bounded_probes=[25,26,43,44],all_original_actions_still_pending=True,automatic_promotions=0))

# Check exact frozen span text and provenance without touching the read-only corpus.
spans=read(P/'source-exact-reads-v1.json.gz');count=0
for r in spans:
 for a in r['spans']:
  f=ROOT/a['path'];b=f.read_bytes();assert sha256(b).hexdigest()==a['sha256']
  actual='\n'.join(b.decode().splitlines()[a['start_line']-1:a['end_line']]);assert actual.strip()==a['text'].strip();count+=1
write('source-span-integrity-v1.json',dict(status='checked',source_actions=len(spans),exact_spans=count,all_source_file_hashes_and_literal_span_text_match=True,corpus_mutations=0,automatic_promotions=0))

review=dict(schema='Theory385IntegralIndependentReview-v1',status='complete-bounded-advisory-review',primary_seal=pin(P/'primary-seal-v1.json'),baseline='c8165ff56db26598f423b0965f8768276d168f59',records=records,record_ids=[r['id']for r in records],verdict_counts=dict(Counter(r['verdict']for r in records)),rejected_subclaims=[dict(proof_section='H',claim='Integral of d omega for a1-form over the3-prism',reason='Form degree2 does not match chain dimension3; correct degree is given explicitly.'),dict(proof_section='K',claim='Point shear(z,z*y) with the simultaneously declared(z,y)-matrix/relators',reason='Coordinate labels are inconsistent; preserve declared matrix/relators and correct point shear to(z*y,y).')],coverage=pin(D/'coverage-family-qualifications-v1.json.gz'),source_actions=pin(D/'source-action-review-v1.json'),source_supplements=pin(D/'source-action-supplements-v1.json'),source_span_integrity=pin(D/'source-span-integrity-v1.json'),checks=[pin(D/'independent-checks-v1.json'),pin(D/'lie-boundary-reconstruction-v1.json'),pin(D/'public-dispatch-review-v1.json'),pin(D/'pin-audit-v1.json')],runtime_contract_qualifications=['Six public changed requests and six malformed requests ran through services_v1.py; all preserved historical parser tests remain pinned.','The law output forcing_integral field retains the dimensionally invalid primary prose; checked status does not validate that field. Use the review correction.','The local coefficient_local_contraction field requires a negative character axis; trivial characters do not admit that contraction.','The transpose scalar7 torsion enumeration is not the complete building coinvariant module.','No separately callable service is a native composition port.'],substantive_effort=dict(estimated_review_and_reconstruction_units=6,estimated_new_source_implementation_units=4,total_estimated_substantive_units=10,protected_fraction='4/10',administration_or_reading_credit=0),root_adjudicated=False,automatic_promotions=0,native_ports=0,whole_parents_closed=0)
review['checks'] += [pin(D/'physical-address-review-v1.json'),pin(D/'dispatch-local-trivial-input-v1.json'),pin(D/'dispatch-local-trivial-output-v1.json')]
write('review-v1.json',review)
write('advisory-v1.json',dict(status='sealed-independent-advisory-pending-root-admission',review=pin(D/'review-v1.json'),readable_review=pin(D/'reconstruction-v1.md'),coverage=review['coverage'],source_actions=review['source_actions'],source_supplements=review['source_supplements'],verdict_counts=review['verdict_counts'],automatic_promotions=0,native_ports=0))
print('Packaged',len(records),'candidate verdicts,',len(bq),'binding qualifications,',len(source_rows),'source actions,',count,'source spans',flush=True)
