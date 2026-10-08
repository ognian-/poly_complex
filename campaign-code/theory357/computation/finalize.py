from pathlib import Path
import hashlib,json,sys
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
from mechanism_discovery import digest,append_probe
from theory357_mechanisms import ReviewedMechanismService
import theory357_computation as c

def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
def emit(name,obj):
 p=D/name;assert not p.exists(),p;p.write_text(json.dumps(obj,sort_keys=True,indent=2,default=str)+'\n')
def ref(name,section=None):
 p='campaign-code/theory357/computation/'+name
 r={'path':p,'sha256':sha(p)}
 if section:r['section']=section
 return r
q=json.load(open(D/'questions-before-construction.json'));questions={r['commitment_id']:r for r in q['queries']}
source_specs=[('../openai/math/preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026/build/main.tex',[[198,219],[310,421],[475,574],[573,740]]),('../openai/math/lean/docs/376.md',[[1,55]]),('../poly-assist/sources/arxiv/2609.11210v1/source/EML-diversity.tex',[[318,369],[417,435],[458,526]]),('../poly-assist/sources/arxiv/2609.16922v1/source/IdempotentHSI2.tex',[[731,789]])]
source_pins=[{'path':p,'sha256':sha(p),'read_ranges':ranges,'authority':'bounded actual source reading; no full-paper or full source Lean proof claim'} for p,ranges in source_specs]
emit('source-review.json',{'schema':'Theory357ComputationSourceReview-v1','sources':source_pins,'automatic_promotions':0,'fresh_external_corpus_writes':0,'installed_Lean':'4.33.0','external_source_Lean':'4.34.1','full_external_Lean_build':False})
# Literal Gamma recurrence polynomial check, with absolute convergence separate.
def poly_add(a,b):
 n=max(len(a),len(b));return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def poly_mul(a,b):
 out=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return out
controls=[]
for j in range(1,9):
 p=c.rho_polynomials(j)[-1];actual=[0]
 for m,coef in p.items():
  term=[coef]
  for k in range(m-j-1):term=poly_mul(term,[j+1+k,-1])
  actual=poly_add(actual,term)
 expected=[1]
 for k in range(1,j):expected=poly_mul(expected,[k,-1])
 while actual and actual[-1]==0:actual.pop()
 assert actual==expected
 controls.append({'order':j,'Gamma_recurrence_polynomial':actual,'closed_polynomial':expected,'domain_real_s_less_than':j+1,'exact':True})
emit('gamma-profile-relations.json',{'schema':'Theory357FlatProfileGammaRelations-v1','automatic_promotions':0,'rho_derivative_Mellin_polynomial_checks':controls,'native_scalar_profile':{'rho_a':'exp(-a/t) for t>0','a_positive':True,'Re_s_less_than':0,'Mellin':'a^s Gamma(-s)'},'finite_positive_diagonal_at_s_minus1':{'operator_diagonal':['1','2','3'],'Mellin_output':['1','1/2','1/3'],'normalization':'Gamma(1)=1'},'operator_gap_guard':'A>=kappa>0; derivative seam bound C_jk kappa^(-j-k) t^k','zero_atom_hostile':'rho_0(t)=1 for t>0 and assigned0 at t=0: discontinuity','gapless_norm_hostile':'A=diag(1/n) has sup exp(-1/(nt))=1 for every t>0','infinite_operator_Rdic_cast':False,'full_FoxH_transform_adapter':False})
# Native retained-state conjugacy against the actual125 branch table.
p=c.fixture()['parameters'];m=c.compile_recorder(p['states'],p['alphabet'],{tuple(r[:2]):tuple(r[2:]) for r in p['table']},start=p['start'],halt=p['halt'],blank=p['blank']);g=c.recorder_geometry(m);states=list(g['charts']);conjugacies=[]
for i,b in enumerate(g['branches']):
 x,y=tuple((a+z)/2 for a,z in b['source']);encoded=(c.dispatch_pack(x,states.index(b['rule'].state)),y)
 target=c.dispatch_recorder_transition(g,encoded)
 assert c.dispatch_recorder_transition(g,target,inverse=True)==encoded
 conjugacies.append({'branch':i,'source_encoded':list(map(str,encoded)),'target_encoded':list(map(str,target)),'inverse':True})
emit('dispatch-recorder-comparison.json',{'schema':'Theory357NativeDispatchRecorderComparison-v1','automatic_promotions':0,'case_count':len(conjugacies),'cases':conjugacies,'local_cell':'0<x<1','state_chart_translation':'c0=0;ci=-2^(i-1) for i>=1','Jacobian':'identity2','conjugated_branch_determinant':1,'floor_boundary_continuity':False,'global_analytic_dispatch_cast':False})
emit('generator-laws.json',{'schema':'Theory357GeneratorLawSeparator-v1','automatic_promotions':0,'general_law_family':{'producer':'phi:X bijective toR','M':'phi^-1(phi(x)-phi(y))','neutral':'phi^-1(0)','proof':'transport the three subtraction identities; all inverse/domain fields retained'},'nongenerating_pair':{'M':'x-y','f':'id_R','inverse':'id_R','constant':0,'all_terms':'integer-linear','multiplication_falsifier':{'points':[[1,0],[0,1],[1,1]],'target_values':[0,0,1],'linear_coefficients_forced_by_first2':[0,0],'third_value_from_forced_form':0}},'law_validity_implies_generating_completeness':False,'cos_arccos_reciprocal_supplied':False})
results={
'376-eml-affine-jet':('Actual234-node/230-E values,Jacobian,Hessian executed with every log guard; independent affine comparison succeeds on the declared rational point. Source376 uses a separate B18 full-prefix branch family.',['raw-jet-execution.json','raw-jet-comparison.json','recorder-routing.json'],'Native EMl compilation/jet receipt of arbitrary physical source376 branches with all chart/prefix guards beyond the existing base5 kernel.'),
'376-fold-full-tail-history':('Literal seven-row recorder inverse retains every tape cell and full symbol; full-rectangle inverses prove all independent tail identities;125 branch controls and16-microstep checkpoint computation are separate.',['recorder-routing.json'],'Universal-source concrete table and unbounded precision/observer bridge; retained history does not remove parallel choice.'),
't356-true-recorder':('Actual source alphabet/control table is instantiated and routed as41 rules,125 rectangles,625 pulses, with positive common neighborhood; constructor accepts separately supplied total finite tables.',['recorder-routing.json','smooth-cutoff-execution.json'],'Particular universal machine table, full source observation and forcing adapter, and native original-poly chain comparison.'),
'hsi-polynomial-fibre-fold':('Actual positive term-to-polynomial/exponential fibre homomorphism; all eight HSI/RSI operation controls including unit, plus independent constant-free polynomial-uniqueness proof using prime grids.',['polynomial-fibre-execution.json'],'Multiple shared-atom receiver, unital uniqueness import verification, and native original-Fold/complex-EML map with all added operations.'),
'eml-generator-activation':('Full source activation quotient compiled into413 nodes/411 E calls;1024-bit Arb certifies all positive logs and2^-128 comparisons; positive-real identity follows from exact factorization and explicit EML macros.',['activation-execution.json'],'Complex branch/sheet and removable-denominator-extension ports; complete source-generating classification and trainability.'),
'eml-generator-laws':('Bijection-transport family satisfies source laws; explicit f=id subtraction pair is nongenerating by integer-linear syntax invariant.',['generator-laws.json'],'Characterize generating primitive/inverse pairs beyond the proved nongenerator; actual cos/arccos reciprocal producer.'),
'eml-generator-dispatch':('Native floor/payload macros retain case priority and arithmetic guards; actual state/rho encoding conjugates every recorder branch locally, with floor-boundary and level-erasure hostiles.',['dispatch-execution.json','dispatch-recorder-comparison.json'],'Global smooth/analytic floor realization or changed-receiver comparison at all discontinuity seams; no physical-cost or optimization claim.'),
'eml-raw-jet-execution':('Completed actual234-node raw jet pass and independent exact output comparison; mixed primitive Hessian and forbidden-log controls.',['raw-jet-execution.json','raw-jet-comparison.json'],'Root may adjudicate this narrow executed receipt; broad analytic compiler/generative parents remain pending.'),
'recorder-simultaneous-routing':('Literal all-box parking route with625 native pulses, all stationary clearances and common1/1945555200 neighborhood; separately typed smooth Hamiltonian construction and nonlinear restricted paths.',['recorder-routing.json','smooth-cutoff-execution.json'],'Native nonlinear original-poly chain, observation/forcing/PDE adapter and actual universal-machine table; no endpoint-prism substitution.'),
'eml-flat-cutoff-compilation':('Actual flat-profile polynomial recurrence, all-order factorial seam bounds, reciprocal-denominator and cutoff derivatives compose into the simultaneous smooth Hamiltonian recipe; explicit Mellin/Gamma shifts and spectral-gap hostiles.',['smooth-cutoff-execution.json','recorder-routing.json','gamma-profile-relations.json'],'Global analytic exp/log-only cutoff is obstructed; native spectral/RDIC/FoxH and original-poly flow adapters remain guarded successor producers.'),
}
rows=[]
for cid,qrow in questions.items():
 result,evidence,residual=results[cid]
 rows.append({'schema':'Theory357QuestionProposalProbeFeedback-v1','commitment_id':cid,'question_sha256':qrow['question_sha256'],'original_question':qrow['original_question'],'original_completion_test':qrow['original_completion_test'],'inherited_status':qrow['inherited_status'],'registered_facets':qrow['registered_facets'],'registered_guards':qrow['guards'],'substantive_result':result,'executed_probe_refs':[ref(name) for name in evidence],'proof_ref':{'path':'theory357-computation-advisory.md','sha256':sha('theory357-computation-advisory.md')},'prospective_refs':[ref('questions-before-construction.json'),ref('proposal-rounds.json')],'source_contact_ids':[x['path'] for x in source_pins],'proposal_origin':'frozen original receiver, disclosed inherited suggestions and bounded source review; no blind/first-origin credit','authority':'receiver-local written derivation plus native exact/interval computational evidence; root adjudication required','original_question_closed':False,'status':'attempted-substantive-local-partial; broad-scope-pending-root-adjudication','missing_producer':{'status':'unsupplied-beyond-declared-scope','description':residual,'not_an_impossibility_claim':True},'strongest_successor_question':residual,'source_global_claim_promoted':False,'automatic_promotions':0})
path=D/'attempts.jsonl';assert not path.exists();path.write_text(''.join(json.dumps(row,sort_keys=True)+'\n' for row in rows))
firsts=json.load(open(D/'proposal-rounds.json'))['rounds'];service=ReviewedMechanismService();feedback=[]
for first in firsts:
 cid=first['commitment_id'];state=first['abductive']['state'];row=next(r for r in rows if r['commitment_id']==cid)
 event={'id':'T357.computation.'+cid+'.probe','candidate_id':first['abductive']['portfolio'][0]['id'] if first['abductive']['portfolio'] else questions[cid]['proposed_tests'][0]['test_id'],'outcome':'narrowed-hypothesis','evidence':{'attempt_ref':ref('attempts.jsonl'),'commitment_id':cid,'result':row['substantive_result']},'new_objects':{'T357.local-evidence.'+cid:{'category':'computational-evidence','sort':'Theory357EMLFoldLocalProbeEvidence','authority':'supplied local evidence; original receiver not silently replaced','data':row['executed_probe_refs']}},'guard_updates':{},'non_claim':row['missing_producer']['description']}
 if first['abductive']['portfolio']:
  next_round=service.feedback(first['abductive'],event,round_id=cid+'-actual-feedback')
  mode='reviewed proposal feedback'
 else:
  changed=append_probe(state,event);next_round=service.run(changed,round_id=cid+'-native-probe-feedback',allow_missing=True)
  mode='original frozen native test proposal; reviewed service abstained, append actual probe then rerun without fabricated contract'
 feedback.append({'commitment_id':cid,'event':event,'mode':mode,'next_round':next_round})
emit('feedback-rounds.json',{'schema':'Theory357ComputationActualFeedback-v1','rounds':feedback,'automatic_promotions':0,'automatic_native_source_bindings':0,'guard_promotions':0,'broader_parent_closures':0})
new=[{'candidate_id':'T357.flat-profile-Gamma-Mellin','lines':['eml','Gamma','fox-h','rdic','object-per-dimension'],'question':'Can the actual rho Mellin/Gamma shifts be realized on the current spectral receiver with a certified gap and correct kernel/trace/domain guards?','native_input':'rho polynomials, Mellin sums, positive diagonal example','guards':['Re(s)<minPower','actual spectral gap kappa>0','zero atom and gapless norm-flatness hostile','native functional calculus and RDIC comparison not automatic'],'first_test':'Compile finite positive-spectrum Mellin response and compare Gamma kernel; retain all zero-atom projector fields.'}, {'candidate_id':'T357.generator-law-completeness-separator','lines':['eml','object-per-dimension','fold'],'question':'Which additional primitive/inverse invariant excludes the identity/subtraction nongenerator and supports generating classification?','native_input':'transported law charts and exact integer-linear obstruction','guards':['actual inverse chart','all source laws distinct from generating completeness'],'first_test':'Compare complete exp/log chart with an additional candidate using a syntax-degree or transcendence invariant; revisit cos/arccos division.'},{'candidate_id':'T357.retained-dispatch-recorder-cell','lines':['eml','fold','compiler','object-per-dimension'],'question':'Can the locally affine rho/state conjugacy provide a native compiler transition adapter while explicitly retaining all floor seams and full tape history?','native_input':'125 source branch conjugacies on independent tails','guards':['0<x<1 analytic cell','floor boundaries discontinuous','state level cannot be erased','universal machine not instantiated'],'first_test':'Transport a nontrivial two-symbol machine through the local cell adapter and construct a marked nonlinear chain comparison.'},{'candidate_id':'T357.simultaneous-route-native-chain-force','lines':['poly','work2','compiler','eml','rdic','fold'],'question':'Can the actual all-box smooth route supply the native singular-chain/forcing/observer producer required by the original poly and standing benchmarks?','native_input':'literal625-slot smooth Hamiltonian recipe with exact clearance and derivative budgets','guards':['original receiver C4 and meridian/orientation marks','actual nonlinear isotopy rather than endpoint prism','full forcing and observer avoidance separate'],'first_test':'Construct one literal transported singular simplex/prism and check its complete boundary before attempting force/observer ports.'}]
emit('new-commitment-candidates.json',{'schema':'Theory357AdvisoryPersistentCommitmentCandidates-v1','candidates':new,'automatic_promotions':0,'registration_required_at_root':True})
files=['apoly/theory357_computation.py','tests/test_theory357_computation.py','theory357-computation-advisory.md']+[str(p.relative_to(ROOT)) for p in D.iterdir() if p.is_file() and p.name!='manifest.json']
emit('manifest.json',{'schema':'Theory357ComputationEvidenceManifest-v1','automatic_promotions':0,'baseline':'02a2c5802c5fcb364d11f53bdde9641db1547860','source_pins':source_pins,'files':[{'path':p,'sha256':sha(p),'bytes':(ROOT/p).stat().st_size} for p in sorted(files)],'commitment_ids':list(questions),'substantive_attempts':len(rows),'new_persistent_candidates':len(new),'tests':{'installed_full_suite':15,'installed_additional_fresh_machine_test':1,'passed':16,'failed':0},'parent_closures':0,'native_source_card_casts':0})
print('frozen',len(rows),'substantive attempts',len(new),'new persistent candidates',len(files),'files')
