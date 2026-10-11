import datetime,hashlib,json
from pathlib import Path
B=Path(__file__).resolve().parent

def load(p):return json.loads((B/p).read_text())
def digest(p):return hashlib.sha256((B/p).read_bytes()).hexdigest()
def write(p,x):
 target=B/p
 assert not target.exists(),p
 target.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')

a=load('input-pin-manifest-v1.json')
queries=[load(f'query-{i}-v1.json') for i in range(1,9)]
records={m['id']:m['record'] for q in queries for m in q['result']['matches']}

def route(identifier,source,target,residual,checker):
 r=records[identifier]
 return {'record_id':identifier,'statement':r['statement'],'typed_source':source,'typed_target':target,'type_declaration_authority':'sentinel description of the written receiver; not a new native sort declaration','inherited_authority':r['authority_class'],'guards':r['guards'],'remaining_operand_literal':r['remaining_operand'],'benchmark_residual':residual,'proposed_checker':checker,'native_realization':{'semantic_executable':False,'native_ports':0,'receiver_scope_binding':False,'checker_executed_in_this_sentinel':False},'evidence_pins':r['evidence'],'automatic_promotions':0}

portfolios={
'classical-hodge':[
 route('t375-CM19-smaller-elliptic-nine-divisor-span',
 'The actual smaller elliptic product C^3 with coordinate divisors and CM-kernel graph divisors',
 'A rational rank-nine divisor span NS_Q(C^3)',
 'The target B is a different carrier. A proper marked C-to-B correspondence with full ordered Betti/Tate/polarization data is absent; the six exceptional cycle images and full benchmark class span remain unproduced.',
 'Supply actual proper rational correspondences, verify cycle support and full cohomological push/pull matrices, then test target-span rank and filtered comparison on the same B.'),
 route('t375-CM19-full-ordered-ninepair-H6-module',
 'The ordered wedge-square of the determinant module D with all 15 exterior signs and 18 conjugate Hodge tests',
 'An injective written map wedge^2 D to H^6(B) with nine balanced directions',
 'The three ordinary opposite pairs and six exceptional cohomology supports do not produce CH^3(B). Actual proper elliptic CH^2 transfer and six algebraic cycle images remain missing.',
 'Check actual cycle-class images against every ordered target coordinate and rational descent; retain the exceptional directions as unresolved unless corresponding cycles are supplied.')],
'categorical-kahler':[
 route('369-geometry-moment-spin-Maslov4-source-adapter',
 'Actual positive compact Hamiltonian spin ruled Y with period-one circle action and retained brane/product-spin choices',
 'The signed moment-graph carrier and source-scoped Maslov-four Floer prerequisites',
 'No named categorical response object, disk/quilt products, continuation, Nielsen spin-torsor coherence or support-descent functor is supplied. The benchmark geometric arrow and full off-diagonal/nonlinear response remain absent.',
 'Check the literal compact action, symplectic sign and brane/spin choices; require actual natural response/Floer morphisms on the original carrier.'),
 route('t372-cubic-exact-cotangent-Kahler-normal-graph',
 'The actual cubic F_t on each retained w-leaf and its cotangent lift',
 'An exact graph with Maslov zero and a complete flat Kahler complex structure I_g=D^{-1}I_0D on a changed receiver',
 'Changed metric/complex structure, noncompact support choices and a time-dependent path do not identify the original categorical carrier or supply a compact moment action and Floer response.',
 'Test the same-object comparison including original metric, complex structure, spin torsor, support and full response; reject a mere normal-coordinate identification.')],
'discrete-lie':[
 route('t369-nonextendable-SL3-subgroup-sign-and-induced-rank7',
 'The actual inherited index-seven SL3 subgroup correspondence with nonextendable subgroup sign chi',
 'The transported sign and rank-seven induced signed module with 1008 checked Schreier cocycles and central apartment mark',
 'An actual equivariant flag/building chain comparison with these coefficients is still missing; neither measurable boundary realization, all-panel globalization nor ambient rigidity follows from the module.',
 'Supply chain maps on a named building/flag complex; check incidence, augmentation, every action/stabilizer, central apartment marking and overlap/opposition coherences.'),
 route('t372-actual-curved-cube-integral-chain-prism',
 'Actual nonlinear whole-cell maps F_t on the retained finite cube K with physical vertex/time addresses',
 'A signed Kuhn singular chain map into singular R^3 and full prism satisfying dP+Pd=F1#-F0#',
 'This unrelated finite singular receiver has no native torus degree-four cell or named lattice/building action; its chain identity cannot discharge the Lie equivariant-map gate.',
 'If an adapter is proposed, require an actual deck-equivariant map to the named cellular/building receiver with stabilizers; reject vertex-only interpolation.')],
'condensed-perfectoid':[
 route('t379-finite-free-derived-comparison-and-squarezero-ghost-ideal',
 'Supplied bounded finite free cochain complexes and a cochain map over the explicit prime-power ring Z/p^n',
 'A fully checked nullhomotopy or exact modular congruence obstruction; separately a scalar two-term square-zero ghost ideal theorem',
 'The separately callable finite solver consumes a supplied map. It constructs no geometric Frobenius, condensed comparison, solid base-change map or coherent infinite tower. The named benchmark finite-free comparison is still a different receiver.',
 'When an actual finite-stage geometric comparison map is supplied, verify d^2=0 and df=fd and every homotopy equation over its ring; then separately prove topology, completed tensor and tower/descent coherence.'),
 route('t378-coupled-specialization-derived-ghost',
 'The coupled finite free complex at p=3,q=9 over Z/729, diagonalized by a determinant-one basis change',
 'A cohomologically zero map f0=diag(27,0,0), f1=0 which is not nullhomotopic',
 'Cohomology equality and Smith data do not determine derived comparison. Actual chain maps/homotopies are mandatory before geometric or solid/infinite-limit transport.',
 'Use the mutually inconsistent necessary equations 27*h11=27 and 27*h11=0 modulo 729 as the inherited hostile; require explicit chain-level witnesses for any claimed comparison.')]
}

falsifiers={
'classical-hodge':['A target class has a nonzero exceptional component outside the produced cycle-image span.','A proposed map changes the carrier, rational coefficients, codimension/Tate grading or proper-push/flat-pull variance.','A same-family filtered comparison fails even when a local period matches.'],
'categorical-kahler':['The proposed arrow is only a free filler or compares equal-dimensional but different carriers.','Changing to I_g erases the existing standard-complex commutator hostile (15/4).','Finite jets or diagonal response agree while the full off-diagonal response/naturality square fails.'],
'discrete-lie':['The subgroup sign is silently replaced by a rank-one character of perfect Gamma, contradicting its nonextension.','The proposed quotient erases stabilizers or the central apartment mark.','A single apartment or finite chain identity lacks action compatibility, overlap/opposition coherence or a.e. measurable boundary equivariance.'],
'condensed-perfectoid':['The cohomologically zero non-nullhomotopic map over Z/729 is incorrectly accepted as derived zero.','Ordinary tensor is substituted for completed tensor, or finite-stage agreements are promoted without uniform continuity/completeness.','Local/descent cocycle data are asserted to give effective global gluing without a target-category comparison.']}
triggers={
'classical-hodge':['A new proper rational algebraic correspondence has explicitly checked nonzero exceptional target cycle images.','A same-object coefficient-correct cycle-class map and filtered-period commuting square are supplied.'],
'categorical-kahler':['A new full off-diagonal response or actual geometric/categorical morphism has the original carrier, brane/spin/support data and naturality directions.','A compact action and nonlinear moment/Floer correspondence directly consume the existing guarded moment graph.'],
'discrete-lie':['A new output is an actual EquivariantChainMap on the named lattice/building with all registered actions and stabilizers.','A boundary or panel-gluing construction supplies measurable equivariance and complete overlap/opposition coherence under the lattice/field hypotheses.'],
'condensed-perfectoid':['Actual geometric/Frobenius finite-stage chain maps are supplied to the existing finite-free homotopy checker.','A completed tensor/base-change or tower adapter has exact solid/condensed coefficient and continuity/completeness hypotheses, reducing one named gate.']}
clients=[]
for client in portfolios:
 spec_path=f'frozen/benchmark-clients/{client}-v31.json';s=load(spec_path)
 obs=s['hard_obligations'];res=s['normalized_residuals']
 clients.append({'client_id':client,'spec_version':31,'spec_digest':s['digest'],'spec_file_sha256':digest(spec_path),'initial_interfaces':s['initial_interfaces'],'target_interface':s['target_interface'],'type_guards':s['type_guards'],'obligations':obs,'residual_before':res,'residual_after':res,'changed_typed_inputs':[],'blind_result':'unchanged-open; existing written routes and exact residuals inventoried','conditioned_result':'not run; campaign frontier deliberately invisible','existing_routes':portfolios[client],'falsifiers':falsifiers[client],'structural_deep_triggers':triggers[client],'trigger_status':'watch only; no new producer or changed dependency inspected in this blind pass','deep_attack_run':False,'hard_discharges':[],'hostile_control_execution':'written type/guard comparison against retained counterexamples; no new mathematical checker or native execution','query_files':[f'query-{i+1}-v1.json' for i,q in enumerate(queries) if q['client']==client],'bounded_conclusion':'No listed hard obligation is discharged by the displayed retrieved records. This is not an exhaustive no-path claim about the atlas or mathematics.','automatic_promotions':0})

advisory={'schema':'Theory380BlindHaloAdvisory-v1','campaign':'Theory380','role':'fresh-blind-benchmark-sentinel','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline_commit':a['repository_commit'],'input_manifest':{'path':'input-pin-manifest-v1.json','sha256':digest('input-pin-manifest-v1.json')},'query_plan':{'path':'questions-before-proposals-v1.json','sha256':digest('questions-before-proposals-v1.json')},'atlas_semantic_digest':a['atlas_semantic_digest'],'grammar_target_digest':a['grammar_target_digest'],'execution':{'kind':'reviewed-written-retrieval plus manual type-and-guard comparison','method':'ReviewedFrontier.query with the frozen Theory379 config and its hash-verified admitted library','native_composition':False,'native_selector_calls':0,'native_checker_calls':0,'separately_callable_service_execution_calls':0,'learned_policy_calls':0,'mathematical_promotions':0,'Source_instances':0,'query_count':len(queries),'display_limit':4,'library_records':579,'native_selectors_replayed':False,'native_non_replay_reason':'No changed native dependency, schema migration, explicit selector audit or concrete failure signal was supplied. Existing 427-rule/439-interface backend retained.'},'blindness':{'campaign_scope_or_goal_read':False,'next_campaign_after_theory379_read':False,'other_Theory380_packets_read':False,'literature_suggestions_read':False,'source_paper_or_corpus_read':False,'existing_search_configuration_and_manual_read':True,'qualification':'The existing operator manual names inherited guarded results; these are baseline documentation, not campaign conclusions. Hash-only verification reads admitted evidence bytes without exposing paper content.'},'clients':clients,'cross_client_synthesis':{'shared_form':'All four clients need actual maps with receiver-specific markings and coefficients; observer agreement is insufficient.','shared_adapter_promoted':False,'type_warning':'No common adapter is inferred: Chow cycle maps, categorical response morphisms, equivariant building chains and solid/tower comparisons have different receiver obligations.','orthogonal_surprise':'Literal retrieval surfaced finite singular prisms and Fourier completion controls near unrelated benchmark keywords; their receiver mismatches are retained as false-positive controls, not fabricated connections.'},'hard_gates_total':sum(len(c['obligations']) for c in clients),'hard_gates_open':sum(len(c['obligations']) for c in clients),'bounded_no_path_claim':False,'new_theorems_claimed':False,'automatic_promotions':0}
write('advisory-v1.json',advisory)

# Shape checks verify packet coverage and provenance only, not the inherited mathematics.
assert len(clients)==4 and advisory['hard_gates_total']==15
for c in clients:
 assert c['residual_before']==c['residual_after']
 for r in c['existing_routes']:
  assert r['record_id'] in records and r['native_realization']['native_ports']==0
for row in a['input_files']:
 assert digest(str(Path('frozen')/row['path']))==row['sha256']
write('packet-validation-v1.json',{'schema':'Theory380BlindPacketValidation-v1','result':'pass','clients':4,'hard_gates':15,'unchanged_residuals':15,'query_count':8,'input_snapshot_digests_checked':len(a['input_files']),'candidate_record_provenance_checked':8,'authority':'artifact integrity and coverage checks only; no mathematical or native-checking authority','automatic_promotions':0})
files=[]
for p in sorted(B.rglob('*')):
 if p.is_file() and p.name!='seal-v1.json':
  rel=str(p.relative_to(B));raw=p.read_bytes();files.append({'path':rel,'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)})
write('seal-v1.json',{'schema':'Theory380BlindSeal-v1','sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline_commit':a['repository_commit'],'advisory_sha256':digest('advisory-v1.json'),'files':files,'frozen_before_campaign_or_literature_exposure':True,'automatic_promotions':0})
print(json.dumps({'status':'sealed','files':len(files),'clients':4,'hard_gates_open':15,'advisory_sha256':digest('advisory-v1.json'),'seal_sha256':digest('seal-v1.json')}))
