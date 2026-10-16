from pathlib import Path
import datetime,hashlib,json
O=Path(__file__).resolve().parent
R=O.parents[2]
def write(name,doc):
    p=O/name;assert not p.exists();p.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
def pin(p):
    p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
plan=json.loads((O/'prospective-plan-v1.json').read_text())
receipts=[];outputs={}
for p in plan['probes']:
    receipt=json.loads((O/'runs'/(p['id']+'.receipt.json')).read_text())
    assert receipt['exit_code']==0 and not receipt['timed_out']
    outputs[p['id']]=json.loads((O/'runs'/(p['id']+'.stdout.json')).read_text())
    assert outputs[p['id']]['automatic_promotions']==0 and outputs[p['id']]['atlas_mutated'] is False
    receipts.append(receipt)
findings={
 'classical-hodge':{
    'disposition':'baseline-no-change; scoped pre-existing cycle input and orientation residual retained',
    'observations':['Exact-address retrieval returns t420-root-octic-77 with four sign alternatives and no selected marking. Its current qualification retains original24 integral/Pham, bad-fiber, unrestricted Chow and arbitrary-input precision obligations.','P40351 declares a conditional CycleClassMap from SplitOcticCyclePacket, SelectedHodgeClass and RationalCycleBasis, with residual same-object-square-open. Its historical semantic_executable=true does not admit a current execution binding.'],
    'hypothesis':'Actual oriented pairings could select the two signs on this named V1 plane, but would not by themselves cover every rational Hodge class or original24 integral marking.',
    'receiver_local_argument':'For each epsilon,eta in {+1,-1}, M=8[[epsilon,-eta],[eta,epsilon]] obeys transpose(M)M=128I. The unsigned Gram equation therefore does not distinguish these four alternatives. Retain the published column convention when inverting the cycle basis.',
    'falsifiers':['Using unsigned Gram data to select either sign.','Treating the two-cycle span or a conditional declaration as unrestricted Chow-to-filtered-period comparison.'],
    'reopening_condition':'Supply the actual two oriented intersection signs on the original octic receiver, or an admitted native same-object CycleClassMap with its required literal inputs.',
    'typed_deep_trigger':'No new producer in this pass; pre-existing scoped sign question remains available to root.'},
 'categorical-kahler':{
    'disposition':'bounded-retrieval-miss; benchmark unchanged in this finite probe',
    'observations':['The literal query tracefree cellular bracket Jacobi has382 eligible written records, but its top4 share only two terms each. It retrieves graph/contact moves, a refinement diamond and two arithmetic cup records, not the specified full tracefree bracket receiver.','Exact output-sort SameObjectComparison matches0 declarations in the pinned inherited grammar chain. This is neither a full-library absence nor a native no-path certificate.','The arithmetic quotient-equivariant cup result retains the full cellular lift and nine other H2 directions; a modular quotient is not a positive complex PF channel.'],
    'hypothesis':'The strict bracket obstruction should be matched to an exact current record address before proposing any higher operation; nearby cellular/cup records do not supply that adapter.',
    'falsifiers':['Declaring all-order or geometric naturality from the retrieved finite cup/chain data.','Inferring absence of the known tracefree bracket record from this lexical top4 miss.'],
    'reopening_condition':'An exact original-carrier higher-operation producer, its naturality/identity checks, or an exact record-address query that improves the receiver-local evidence.',
    'typed_deep_trigger':'None: lexical neighbors and empty exact declaration selector do not justify deep/native search.'},
 'discrete-lie':{
    'disposition':'baseline-no-change; pre-existing full-word boundary producer retained with original-receiver debt',
    'observations':['The top4 include current420 records stating an actual rational GL3(Q2) compatible full-word cylinder Gram constructor and cyclic unitary orbit. Their qualifications explicitly retain the original ordered rank3 building metric/labels, PF state and physical clock comparison.','P40354 declares a conditional GlobalBuildingMorphism from CongruenceResidualChainMap, RankTwoResidue and ApartmentOverlapData with residual globalization-open. No current execution binding is admitted by the grammar command.','The same retrieved portfolio retains a historical obstruction to transporting the old bilateral counting orbit into a strongly continuous unitary PGL3(Q2) representation; changing the receiver or quotient loses information and must be declared.'],
    'hypothesis':'The completed boundary word producer can be an input to a future explicit original-building comparison, provided its stabilizers, metric/labels, coefficients and state/clock guards survive.',
    'falsifiers':['Identifying the boundary orbit with the original PF/cable/building receiver by dimension or spectral data alone.','Treating a global output-sort declaration as executed apartment gluing.'],
    'reopening_condition':'Supply an original-object comparison commuting with the named actions, incidence, state and clock, or an exact obstruction with its retained hypotheses.',
    'typed_deep_trigger':'No newly supplied original-receiver adapter; no native attack run.'},
 'condensed-perfectoid':{
    'disposition':'baseline-no-change; finite/derived and solid-layer witnesses remain distinct from full tower comparison',
    'observations':['The top4 recover finite-free nullhomotopy/congruence certificates, compatible ordinary p-adic finite-rank homotopies, a completed-Witt comparison failure and finite solid Witt layers. They all retain explicit geometric/solid/completed-tensor receiver debt.','P44469 declares TensorLimitExchange only from FixedBESolidReceiver, CompactDualPresentation and IndependentDerivedAB6. It has executor=null, semantic_executable=false and no native binding from declaration matching.','The displayed finite solid layers have nonzero derived residue layers while specialized-stage limit vanishes, so silently exchanging specialization/tensor and limit is specifically unsupported.'],
    'hypothesis':'A concrete compact-dual presentation with independently verified derived AB6 and the chosen completion functor could support a guarded exchange on that receiver; finite-rank compatibility alone is insufficient.',
    'falsifiers':['Replacing completed tensor by ordinary tensor.','Promoting finite stage F,V, Smith profiles or existence of some inverse-limit witness to a solid geometric comparison with effective descent.'],
    'reopening_condition':'Produce the named original geometric maps plus actual solid/topological completion and tower hypotheses, or an independently checked counterexample on the requested receiver.',
    'typed_deep_trigger':'No new exact exchange producer; retained historical mismatch is a guard, not universal impossibility.'}}
standing=[]
for client,details in findings.items():
    spec=json.loads((O/(client+'-spec-extract-v1.json')).read_text())
    reviewed=outputs[client+'-reviewed']['result']['reviewed_frontier']
    grammar=outputs[client+'-grammar']['result']
    assert reviewed['native_checker_calls']==0 and reviewed['Source_instances']==0
    standing.append(dict(client_id=client,spec_version=31,baseline_spec=pin(R/f'benchmark-clients/{client}-v31.json'),
        target_interface=spec['target_interface'],guards=spec['type_guards'],residuals_before=spec['normalized_residuals'],residuals_after=spec['normalized_residuals'],
        reviewed_result={'library_records':reviewed['library_records'],'eligible_records':reviewed['eligible_records'],'limit':4,'record_ids':[x['id'] for x in reviewed['matches']],'authority':'retrieved historical reviewed evidence; no new theorem verification'},
        grammar_result={'matched_before_cap':grammar['matched_before_cap'],'record_ids':[x['declaration']['id'] for x in grammar['matches']],'authority':grammar['authority']},
        benchmark_gate_closures=0,**details))
orth=outputs['orthogonal-q8-reviewed']['result']['reviewed_frontier']
orthogonal={
    'role':'orthogonal historical reopening; integral Q8 orientation and coefficient-sensitive higher comparisons',
    'query':'Q8 twisted tensor cup','library_records':orth['library_records'],'eligible_records':orth['eligible_records'],'limit':4,
    'retrieved_record_ids':[x['id'] for x in orth['matches']],
    'observation':'Top1 t411-integral-history-73 retains an exact order8 degree-four Q8 cocycle and order4 restrictions to the three C4, while orientation is undetermined up to an odd unit until an oriented periodic-resolution/original section-cell comparison. Top4 is not a current420 exhaustion.',
    'candidate_sharpening':'Order4 cyclic restrictions cannot distinguish u from5u in a cyclic order8 source, even if all three restrictions are checked exactly.',
    'receiver_local_derivation':['Assume the retained source is a cyclic group generated by u of order8, and each restriction is a group homomorphism to a group in which the image of u has order4.','Every such restriction kills4u. Hence restriction(5u)=restriction(u)+restriction(4u)=restriction(u) for every C4 target.','Both u and5u have order8, and u differs from5u because4u is nonzero. Thus these cyclic restriction tests alone cannot select the original generator orientation.'],
    'authority':'Elementary independent advisory argument conditional on the retrieved cyclic-order hypotheses; no atlas promotion and no reconstruction of the original Q8 cochains.',
    'guards':['Original integral generator, orientation, prescribed relative support, diagonal and coefficient/variance conventions must be retained.','The statement is about these restriction homomorphisms; it does not assert impossibility of an oriented comparison.'],
    'falsifiers':['An asserted orientation selection using only these order4 restriction values.','Applying the ambiguity argument after an additional independently oriented degree-four pairing or periodic-resolution comparison is supplied.'],
    'residual':'Construct an original oriented periodic/section-cell comparison or another full order8-sensitive observable; keep full120, higher-cell and weight11 coefficient obligations separate.',
    'reopening_condition':'A receiver-local full order8-sensitive comparison can break the +4u ambiguity; changed support or an unsigned order calculation cannot.',
    'deep_attack_executed':False,'automatic_promotions':0}
write('orthogonal-advisory-v1.json',orthogonal)
advisory={
    'schema':'Theory421SealedBlindAdvisory-v1','campaign':'Theory421','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'baseline_commit':plan['baseline_commit'],'baseline_attestation':plan['baseline_attestation'],'blind_ledger':str((O/'prospective-plan-v1.json').relative_to(R)),
    'blind_ledger_pin':pin(O/'prospective-plan-v1.json'),'baseline_pins':plan['pins'],'blindness':plan['blindness'],
    'corpus_reads':0,'source_role_effort_credit':0,'automatic_promotions':0,'native_calls':0,'native_checker_calls':0,'new_policy_views':0,
    'runtime':'Current documented frontend apoly/current_atlas_search_417.py with frozen theory420-search-current-v1.json, direct nonnative reviewed-only and exact declaration commands. No native invocation, policy substitution, Git command, sibling view or source federation query.',
    'standing_clients':standing,'orthogonal_advisory':pin(O/'orthogonal-advisory-v1.json'),'probe_receipts':receipts,
    'bounded_conclusions':['All9 planned probes completed with exit0, empty stderr and no timeout.','All15 standing-client hard obligations remain pending in this advisory. No received declaration is counted as a native construction.','Reviewed library size3554; each displayed portfolio has limit4. Historical exact grammar selectors query the configured368 chain, not an exhaustive search of every possible future construction.','One categorical lexical miss and one orthogonal historical ranking result expose finite retrieval limitations, not mathematical impossibility.','Existing current420 octic and GL3 boundary operands remain baseline inputs. The orthogonal C4-restriction argument sharpens an orientation diagnostic without discharging its original cochain comparison.'],
    'hypotheses_are_advisory':True,'benchmark_closure_claimed':False,'atlas_or_grammar_mutated':False,'deep_attacks':{'count':0,'reason':'No new receiver-valid producer was supplied by this fixed baseline retrieval. Proposed next tests are returned to root only.'},
    'substantive_effort_estimate':{'unit':'agent-minutes','point':12,'range':[8,18],'uncertainty':'Coarse self-estimate; parallel human/tool time is not a measured labor clock.','includes':['Choosing independent receivers and hostile guards','Inspecting nine bounded search outputs and authority distinctions','Receiver-local comparison and elementary C4-restriction ambiguity argument'],'excludes':['Administrative pin/seal creation','Waiting for subprocesses','Rerunning historical proofs','Paper/source intake'],'source_role_effort':0},
    'nonclaims':plan['nonclaims'],'seal':'campaign-code/theory421/blind-halo/seal-v1.json'}
write('advisory-v1.json',advisory)
files=sorted(p for p in O.rglob('*') if p.is_file())
write('seal-v1.json',{'schema':'Theory421BlindHaloSeal-v1','sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'baseline_commit':plan['baseline_commit'],'automatic_promotions':0,'corpus_reads':0,'owned_root':str(O.relative_to(R)),'files':[pin(p) for p in files],'excluded_self':'campaign-code/theory421/blind-halo/seal-v1.json','stop_writing_after_seal':True})
print(json.dumps({'advisory':pin(O/'advisory-v1.json'),'seal':pin(O/'seal-v1.json'),'sealed_file_count':len(files),'probe_count':len(receipts),'all_exit_zero':True}))
