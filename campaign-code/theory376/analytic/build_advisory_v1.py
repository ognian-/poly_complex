"""Freeze advisory analytic coverage; no atlas, grammar, history or Git mutation."""
from pathlib import Path
import json,gzip,hashlib

D=Path(__file__).resolve().parent
ROOT=D.parents[2]
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def put(name,obj):
 p=D/name;b=(json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
 if name.endswith('.gz'):
  with p.open('wb')as f:
   with gzip.GzipFile(fileobj=f,mode='wb',mtime=0)as z:z.write(b)
 else:p.write_bytes(b)
 return pin(p)
inventory_path=D/'inventory-full-v1.json'
inv=json.loads(inventory_path.read_text() if inventory_path.exists() else gzip.open(str(inventory_path)+'.gz','rt').read())
facets=sorted(set(i['facet_id']for i in inv['incidences']))
assert len(facets)==247 and len(inv['incidences'])==916
assign={
'reset':[27,30,33,36,38,41,47,54,59,60,68,69,77,78,81,83,91,95,98,99,112,117,121,136,139,160,161,166,182,186,191,194,211,212,213,214,218,226,230,233,243],
'cusp':[11,13,15,23,28,31,39,44,46,53,56,57,61,63,65,73,74,76,79,84,89,92,107,118,126,130,137,140,152,154,155,156,158,167,171,178,183,189,195,215,216,229,239],
'stein':[7,29,45,93,109,134,148,179,190,237],
'entropy':[6,17,41,54,77,78,108,112,122,125,131,141,147,204,205,206,227,242,245],
'contact':[4,5,10,16,19,20,37,60,68,69,97,103,104,105,127,128,145,146,151,187,202,203,223,224,234,235,236],
'jet':[14,18,21,22,25,32,34,35,40,42,43,48,52,64,80,110,111,123,138,170,172,173,174,188,240],
'transport':[0,3,12,26,49,50,58,62,67,71,72,75,82,85,86,87,90,94,100,101,106,116,120,135,142,144,153,175,196,200,207,208,219,220,221,222,231,232,238,246],
'module':[1,2,8,9,24,96,114,119,124,129,132,133,143,149,150,159,162,163,164,165,168,169,176,177,180,181,184,192,209,210,228,241],
'damping':[217,225,244],
'integral':[51,55,66,70,88,102,113,115,185,193,197,198,199,201],
'trajectory':[157]}
covered=set(n for ns in assign.values()for n in ns)
assert covered==set(range(247)), sorted(set(range(247))-covered)

families={
'reset':dict(proof='whole-joint-sharp-reset-proof-v1.md',checks=['exact-and-numeric-checks-v1.json','literal-action-checks-v1.json'],
 move='Restrict the universal radial state to the adjacency algebra, prove D_r nu_r=(1-r²)nu_0, localize at the shared negative edge and toral antipode, then integrate the whole original clock.',
 result='Exact optimal CP scalar-trace reset a_u=E[beta(exp(-S_u))k_Su(antipode)] on marked LF570 tensor flat T4; same ancillary marginal entropy bound. Noncommuting 9-by-9 reference defect test separately passes its source bound.',
 guard='The scalar joint expectation differs from coefficient-fixed B and original E81; optimal CP reset does not imply optimal entropy/complete LSI, native state or variable-metric generator map.',
 falsifier='A putative original adapter must preserve its actual expectation and whole generator/core; substituting E_system or tau for E81 fails that typed square.'),
'cusp':dict(proof='cusp-gamma-poisson-physical-proof-v1.md',checks=['exact-and-numeric-checks-v1.json'],
 move='Use the finite positive Thorin mass and bounded rate support to split Gamma(u theta,B) plus a finite compound-Poisson measure, with a loguniform-rate exponential jump sampler.',
 result='Exact ideal changed-law sampler; physical density/score from one-dimensional convolutions, explicit Poisson-tail TV and compact derivative bounds; sharp Mellin strip 1-u theta<Re z<3/2. B can change without changing the law.',
 guard='Continuous-low plus512 atoms is a changed law. Original unbounded rate support, all-u original continued Fox-H/Mellin, finite-bit random syntax, original state ports and original-versus-changed TV are distinct unsupplied operands.',
 falsifier='Finite atoms have all positive moments, while this law has none at order>=1/2. Compact Laplace accuracy and Poisson truncation TV cannot establish equality to the original law.'),
'stein':dict(proof='fractional-characteristic-Stein-proof-v2.md',checks=['primary-exposure-v1.json'],
 move='For each fixed0<r<1 represent the full inverseweighted feature as I_-^r of the damped feature; differentiate before the inverse fractional integral, then use Laplace-ODE uniqueness.',
 result='Characteristic bounded countable RKHS on all half-line probabilities, explicit geometric kernel tail and independent-leg Fubini. The r=0 continuum uniqueness is an inherited369 input, not a new claim.',
 guard='Both shifted legs and k<=1/2 envelope retained; r=1 and arbitrary unsquared-integrable mixtures excluded. Selected fractional operator and native stochastic/RKHS/EML dispatch remain separate.',
 falsifier='An atom at0 makes direct I_-^1 F potentially logarithmically divergent. Differentiation first is required; finite feature truncations remain noncharacteristic.'),
'entropy':dict(proof='unbounded-entangled-entropy-proof-v1.md',checks=['literal-action-checks-v1.json'],
 move='Construct central blocks with weights2^-j, actual Bell entanglement and relative density a_j=2^j/(zeta2 j²); subordinate ratesexp(j) by the original Psi and sum positive conditional energy terms.',
 result='Unbounded normal densities outsideL2 with infinite absolute entropy have exact whole-jump conditional balance and separate1/J endpoint/energy tails; initial energy can be infinite.',
 guard='Changed direct-sum base generator and block/ancilla expectation are explicit. They are not original81, ambient matched-H1 or arbitrary-state diagrams; no absolute infinity-minus-infinity entropy subtraction.',
 falsifier='L1 normality alone does not place sigma inL2, and lower semicontinuity alone gives no equality on a different generator. Require actual endpoint and integrated-energy convergence independently.'),
'contact':dict(proof='contact-conditional-TV-and-tensors-proof-v1.md',checks=['contact-tensor-checks-v1.json','literal-action-checks-v1.json'],
 move='Compare the actual fixedu4 central law with the limiting signed-copy law using midpoint binning and positive clock remainders; construct normal refinement kernels and every local covariant tensor throughorder4.',
 result='Explicit totalvariation rate delta_h(1+e_h)+e_h, retained n/sign/copy marks and Pareto conditional sampler; exact complete local tensor arrays, higher derivative norms and short-geodesic curvature diagnostic.',
 guard='Conditional moving diagonal observables differ from the full state whose central mass isO(1/h); no fixedB(H) normal limit, nativeRDIC map, criticalu3 uniformity, Kähler hypotheses or universalP3/P4 coefficients inferred.',
 falsifier='Gap derivative jump remains−2pi²Psi_prime(gap); period equality or conditional TV cannot repair a globalC1 heat comparison or no-mass-loss requirement.'),
'jet':dict(proof='literal-source-and-receiver-probes-v1.md',checks=['literal-action-checks-v1.json'],
 move='Apply the supplied actual normalized theta overlap Fprime=MF+L to weight10; retain Sym²(M) and every linear/lower-b term, and verify its full composition cocycle. Compare the retained count-stratum chart separately.',
 result='Full weight10 filtered local theta transition on the named nonzero overlap, with exact polynomial cocycle; count-stratum x=g+sum y has an invertible retained chart but loses simplex fibres if marks are dropped.',
 guard='Ordinary derivatives, complex characteristic0, theta normalization/discriminant and cotangent variance retained. This is not global all-weight invariant completeness, full native EML/Fold classification or positive-characteristic coefficient recursion.',
 falsifier='Discarding L preserves a top symbol but changes F1²,F1F2,F2². Scalar output equality and determinant1 do not preserve full jet law, branch/history, metric or operation.'),
'transport':dict(proof='literal-source-and-receiver-probes-v1.md',checks=['literal-action-checks-v1.json'],
 move='On the supplied actual periodic angular density mu define v=mu^-1(partial2psi,−partial1psi,0), psi=sin2pitheta1 sin2pitheta2; construct its conservative flow and compare new retained stochastic chart tensors.',
 result='Exactly weighted-divergence-free, unital, state-preserving normal transport on the given angular carrier; its flat Lie-metric tensor already has11entry8pi² at0. Count-stratum graph determinant is n+2.',
 guard='Conservative transport need not be Killing or intertwine heat. Original prescribed force, pressure/prism seams, initialized observer, cubical metric, integral periods and state/E81/core maps remain individual operands.',
 falsifier='The nonzero Lie metric rejects a heat-isometry cast. Equal Jacobian determinant or equal scalar law does not identify tangent metric, state, operation or retained choice fibre.'),
'module':dict(proof='relative-module-and-damping-probes-v1.md',checks=['literal-action-checks-v1.json'],
 move='Place the four-coordinate Dirac pair on ell2(Z4) tensor B as a HilbertB-module and approximate its diagonal resolvent by finite rankB-module cutoffs; test the scalar quotient with distinct free coefficient modes.',
 result='Regular selfadjoint Dirac with B-compact resolvent, finite-generated Fourier module approximation; ordinary norm compactness fails even moduloB. Finite-band original-Psi derivative/resolvent norms are separately measured.',
 guard='ImageE_N remains a B-module/operator system, not a scalar finite algebra or full original81 operation/core recovery. Bimodule, variance, trace/E, weak-star sector and marked-history maps are unsupplied.',
 falsifier='Mean-zero first Fourier modes with orthogonal free coefficients have commonLipbound and fixed positive pairwiseL2 distance; no scalar compactness or faithful finite-matrix embedding follows.'),
'damping':dict(proof='relative-module-and-damping-probes-v1.md',checks=['exact-and-numeric-checks-v1.json'],
 move='Change the coefficient law explicitly to exp(−a|g|−uPsi(|g|)); at a=log(q)/2 apply the normal whole multiplier to the inherited criticalL1 density and test exact sphere sums and edge resolvents.',
 result='NormalL1 initializer at criticaldamping forallu>0; L2iffu>1; boundediffu>4. Below criticaldamping no bounded reduced coefficient functional; above it bounded normal densities.',
 guard='The exponential damping and marked wordlength are changed; the originala0 coefficient obstruction persists. This is no initialized ordered recorder, Nielsen-equivariant state or original81 clock map.',
 falsifier='Polynomial wholeclock decay cannot offset exponential spheregrowth belowa_c; normality, L2 core membership and boundedness have distinct sharp endpoints.'),
'integral':dict(proof='retained-stochastic-chart-probe-v1.md',checks=['literal-action-checks-v1.json'],
 move='Test the new law/metric chart on each explicit count stratum against the literal integral/variety/Work2/loop request, and inspect the complete current written and Source368 candidate pools with coefficients and map variance intact.',
 result='The actual map is x=g+sumy, with simplex loss fibres and count-dependent full metric; it supplies no integral cellular differential, Laurent action, brane/quilt map, polarization, Chow class or marked global multiplication.',
 guard='The exact requested integral/chain/group/complex-geometry operands are retained in each binding. Positive real probability and shared scalar dimension are incompatible substitutes; changed Moore-loop and formal coordinate carriers remain separate.',
 falsifier='Marginalizing positive marks destroys n-dimensional fibres; equality of this scalar law cannot retain all81 boundaries, fullLaurent attachment, full84 Work2 optimization or original95/Fermat/prism data.'),
'trajectory':dict(proof='retained-stochastic-chart-probe-v1.md',checks=['literal-action-checks-v1.json'],
 move='Export the actual normal/reference/domain guard decisions as advisory proposal-probe records and bind them to root trajectory execution rather than treating mathematical formula strings as native typed transitions.',
 result='Actual independent mathematical families and typed rejection conditions are retained; no model fitting or native opcode is installed by this analytic packet.',
 guard='Root owns trajectory readiness and exact environment validation. Syntax availability, parsing, Boolean-index rejection, totality and cost require an admitted interpreter.',
 falsifier='A proof formula or floating sampler diagnostic is not a callable portable mechanism contract or an independent training example.')}
for f in families.values():
 f['proof']=pin(D/f['proof']);f['checks']=[pin(D/x)for x in f['checks']]
 f['automatic_promotions']=0;f['scope']='advisory only; original broader parents remain pending'

def decode(x):
 if isinstance(x,str)and x.startswith(('{','[')):
  try:return decode(json.JSONDecoder().raw_decode(x)[0])
  except ValueError:pass
 if isinstance(x,dict):return {k:decode(v)for k,v in x.items()}
 if isinstance(x,list):return [decode(v)for v in x]
 return x
def operand(x):
 x=decode(x)
 if isinstance(x,dict):
  for k in ['exact_prepared_pending_mathematics','inherited_typed_remaining_operand','inherited_current_remaining_debt','remaining_operand','current_remaining_operand']:
   if x.get(k):return operand(x[k])
 return x
def canonsha(x):return hashlib.sha256(json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
def exposure(kind,key):
 m=ROOT/f'campaign-code/theory376/root/metadata/queries/{kind}/{key}.json.gz'
 w=ROOT/f'campaign-code/theory376/root/written-proposals/queries/{kind}/{key}.json.gz'
 md=json.loads(gzip.open(m,'rt').read());wd=json.loads(gzip.open(w,'rt').read())
 return {'metadata':pin(m),'written':pin(w),'all_metadata_candidates_read':True,
  'metadata_eligible':md['eligible_count'],'metadata_complete_pool_ids':[r['id']for r in md['complete_ordered_pool']],
  'written_complete_pool_ids':wd['complete_eligible_union_ids'],'full_pool_is_exposure_not_mathematical_admission':True}
facet_exposure={f:exposure('facet',f)for f in facets}
parent_exposure={q['commitment_id']:exposure('parent',q['commitment_id'])for q in inv['questions']}
put('complete-current-exposure-v1.json.gz',{'facets':facet_exposure,'parents':parent_exposure,'automatic_promotions':0})

parent_guard={
'376-rdic-smooth-core':'The new mu-preserving angular flow is unital and conservative, but must be compared to prescribed forcing/pressure, original prism seams and initialized detector; its non-Killing metric derivative blocks heat conjugacy.',
'cosine-metric-gamma-native-adapter':'The scalar cosine remains nonlumpable for its full metric; module compactness and a normal conservative flow supply different operands. Require the actual inverse-chart/full-tensor/E81/generator-domain square.',
'foxh-positive-heat-producer':'The cusp changed-law sampler is positive and has an exact sharp physical Mellin strip. It supplies no original-law Fox-H contour identity, continued logarithmic remainders or native branch interpreter.',
'gamma-diffuse-torus-subordination':'The whole joint reset is sharp on the declared marked flat carrier and the entropy block example has explicit limits; neither substitutes scalar reset for the original coefficient-fixed expectation or ambient matched-face core.',
'gamma-native-finite-ancilla':'Ancilla is kept as the same marginal in the reset, and the Bell block construction is genuinely entangled; actual original81 normal state/E81/core recovery and native port remain additional maps.',
'gamma-relative-optimal-entropy':'The scalar CP reset optimum is proved, but its entropy contraction bound need not be the optimal entropy/completeLSI constant. Original BKM corner, fixed-algebra and full metric domains remain explicit.',
'gamma-stein-charts':'Fixed-r fractional features are characteristic for the original law; the changed cusp has many exact B-reference sampler charts. Neither chart marks nor good transforms identify intrinsic laws without the whole Laplace law.',
'gamma-stein-jump':'Both shifted legs, independent copies and bounded fractional envelopes are retained. Selected fractional operators and native randomized/test execution remain separate even after characteristic-family uniqueness.',
'metric-attachment-response':'The actual weighted conservative flow and count-stratum full tensors separate volume, state, metric and operation. Original attachment, initialized cochain/prism, force and heat maps are still required.',
'object-jacobian-metric-gamma-rdic':'Retained stochastic charts have exact determinant1 and graphdet n+2 with simplex fibres; scalar law equality does not identify the full tensor, prior, original Fermat/cubical receiver or its conditional expectation.',
'object-variety-law-adapter':'The actual theta overlap has a full weight10 filtered transition, and stochastic count strata retain their own fibres; global invariant completeness, actual variety/native law, polarization and ordered operations remain separate.',
'poly-affine-metric-distortion':'Signed/native cover data must be transported on their actual chain/period map. Neither the flatB-module norm nor probability chartJacobian substitutes for the original cellular/fullmetric/prism response.',
'rdic-normalized-diffuse-gamma':'NormalCP, coefficient-density normality, L2 core, Banach analyticity and unit-preserving transport are separately tested; the original RDIC state/E81/core/force diagram is not supplied by their juxtaposition.',
'ricci-integral-period-heat-bridge':'All contact labels and full curvature arrays are retained, but geometricvolume and normalized state remain different; actual integral-period/native chain and original metric/heat maps are not inferred.',
'ricci-normalized-spectral-trace-choice':'Conditional moving central TV converges with explicit rate while unconditional centralmass vanishes; no fixedHilbert normal limit, no-mass-loss Kähler hypothesis or criticalu3 majorant is inferred.',
'ricci-spectral-rdic-bridge':'Contact gap crossing still has a strict derivative jump, and conditional state maps act on diagonal labels; sourceC1/concavity and actual originalRDIC heat/core maps require different guards.',
'semigroup-difference-regularity':'Changeddamping L1/L2/bounded thresholds and finiteFourier probes distinguish spectral facts from uniform Banach/weakstar analyticity; original allnorm/allorder/native regularity remains pending.'}

bindings=[]
for j,row in enumerate(inv['incidences']):
 fid=row['facet_id'];idx=facets.index(fid);names=[k for k,v in assign.items()if idx in v]
 p=row['commitment_id']; par=next((q for q in inv['questions']if q['commitment_id']==p),None)
 scope=parent_guard.get(p,'Secondary-parent binding: retain the full literal parent and original coefficient/domain/variance tests; no analytic producer supplies its missing native map automatically.')
 # All full historical contexts are read here, not a null convenience field.
 contexts=[decode(c)for c in row['complete_context_occurrences']]
 binding={'binding_index':j,'commitment_id':p,'facet_id':fid,'facet_ordinal':idx,
  'original_question_record_ref':row['literal_parent_question_record_ref'],
  'literal_original_operative_row':row['original_operative_row'],
  'literal_original_operand_decoded':operand(row['original_operative_row']),
  'literal_current_context':row['current_context'],
  'complete_historical_current_context_count':len(contexts),
  'complete_context_refs':row['all_context_refs'],'complete_context_canonical_sha256':[canonsha(c)for c in contexts],
  'all_contexts_processed_for_original_receiver_and_guard':True,
  'fresh_probe_families':names,'new_construction_or_source_mechanism_probe':[{k:families[n][k]for k in ['move','result','guard','falsifier','proof','checks']}for n in names],
  'individual_parent_receiver_comparison':scope,
  'exact_missing_original_input_preserved':operand(row['original_operative_row']),
  'current_complete_candidate_exposure_ref':{'path':'campaign-code/theory376/analytic/complete-current-exposure-v1.json.gz','json_pointer':'/facets/'+fid},
  'disposition':'guarded-new-analytic-producer-with-explicit-original-receiver-residual',
  'reopening':'Supply the exact missing original input above with its literal guards; recheck the family falsifier and the individual parent reference/core/metric/variance square.',
  'all_original_scope_claimed_closed':False,'root_adjudicated':False,'automatic_promotions':0}
 bindings.append(binding)
put('binding-passes-v1.json.gz',{'schema':'theory376-analytic-full-binding-probes-v1','bindings':bindings,'automatic_promotions':0})
facetrows=[]
for idx,fid in enumerate(facets):
 bs=[b for b in bindings if b['facet_id']==fid]
 facetrows.append({'facet_ordinal':idx,'facet_id':fid,'binding_indices':[b['binding_index']for b in bs],
  'parents':[b['commitment_id']for b in bs],'families':bs[0]['fresh_probe_families'],
  'original_operands':[b['literal_original_operand_decoded']for b in bs],
  'full_context_count':sum(b['complete_historical_current_context_count']for b in bs),
  'all_bindings_substantive_probe_ref':'binding-passes-v1.json.gz','broad_facet_closed':False})
put('facet-passes-v1.json',facetrows)
parentrows=[]
for qrow in inv['questions']:
 pid=qrow['commitment_id'];bs=[b for b in bindings if b['commitment_id']==pid]
 parentrows.append({'commitment_id':pid,'literal_question':qrow['question'],'literal_completion_test':qrow['completion_test'],
  'literal_next_action':qrow['next_action'],'full_question_record_ref':qrow['full_question_ref'],
  'new_receiver_comparison':parent_guard[pid],'bindings':[b['binding_index']for b in bs],
  'new_probe_families':sorted(set(n for b in bs for n in b['fresh_probe_families'])),
  'successor_status':'pending broader original question','original_test_closed':False,
  'current_pool_exposure':{'path':'complete-current-exposure-v1.json.gz','json_pointer':'/parents/'+pid},'automatic_promotions':0})
put('parent-passes-v1.json',parentrows)
acts=[]
for ordinal,a in zip([3,4,5,6,7,14,28,29,38,39,40,45],inv['source_actions']):
 acts.append({'global_inventory_ordinal':ordinal,'parent':a['commitment_id'],'literal_action_full':a,
 'new_substantive_probe':pin(D/'literal-source-and-receiver-probes-v1.md'),
 'probe_anchor':'GLOBAL'+str(ordinal),'actual_check_receipt':pin(D/'literal-action-checks-v1.json'),
 'primary_exact_source_spans':pin(D/'primary-exposure-v1.json'),
 'parent_specific_guard':parent_guard[a['commitment_id']],
 'status':'substantive new receiver probe; original source-watched action remains pending where full original map missing',
 'source_theorem_promoted':False,'automatic_promotions':0})
put('source-action-passes-v1.json',acts)
put('probe-families-v1.json',families)

scoped=[]
statements=[
('whole-joint-sharp-scalar-reset','reset','The whole original Gamma multiplier on marked LF570 tensor flatT4 has exact maximal scalar CP reset coefficient E[beta(exp(-S_u))k_Su(antipode)].','Optimal entropy/completeLSI, originalE81/fixedB/native histories and variablemetrics remain.'),
('cusp-exact-Gamma-Poisson-physical-law','cusp','The changed continuous-low+512atom law has an exact Gamma+finitePoisson sampler, positive one-dimensional density recursion, compact score/TV tails and sharp physical Mellin strip.','Original law equality/TV, finiteFoxH identity, outward requestedcost and native random/arctan ports remain.'),
('fractional-characteristic-Stein-RKHS','stein','Every fixed0<r<1 inverseweighted original-law damped family yields a characteristic bounded countable RKHS over every half-line probability.','Native execution, selected fractional operator and arbitrary infinite mixtures remain; r0continuum historical369 input.'),
('unbounded-entangled-whole-jump-balance','entropy','An explicit changed direct-sum base with originalPsi has unbounded normal Bell-entangled states, infinite absolute entropy and initial energy, but exact conditional balance and separate1/J tails.','General original81/ambient normal-state equality and actual native/core maps remain.'),
('contact-conditioned-full-label-TV','contact','Actual fixedu4 contact central labels admit explicit binning/refinement normal Markov maps with TV<=delta_h(1+e_h)+e_h and all signed copies retained.','Unconditional centralmass vanishes; fixedHilbert, criticalu3, Kähler/RDIC/native period maps remain.'),
('contact-full-local-tensor-constructor','contact','All contact Riemann/Ricci covariant tensors throughorder4 are exactly constructed with declared curvature convention and homogeneity, supplying arbitrary specified contractions.','Universal sourceP3/P4 coefficients and native geometric/normal-state comparison remain.'),
('relative-B-compact-Dirac-module','module','The actual flat four-coordinateB-linear Dirac has B-compact resolvent, while an explicit Fourier coefficient sequence rules out norm compactness moduloB.','Scalar quantum metric theorem and actual originalE81/fullmetric operation square remain.'),
('critical-damping-normal-initializer-thresholds','damping','At exponentialworddamping a_c=logq/2, originalGamma coefficient law is normalL1 forallpositiveu, L2iffu>1 and boundediffu>4.','Originala0 law obstruction, markedNielsen and initializedhistory maps remain unchanged.'),
('actual-theta-weight10-full-filtered-transition','jet','The actual normalizedtheta overlap has complete weight10 quadratic-generator transition including every lower-b term and exact cocycle.','Fullglobal allweight/invariant/EML law and originalmetric/period objects remain.'),
('weighted-angular-unital-conservative-flow','transport','The supplied actual periodic volume density admits an explicit weighted-Hamiltonian conservative flow, unital state-preserving with exact divergence0 and a non-Killing hostile.','Prescribedforce/pressure/prism/initializedmachine and originalheat/native maps remain.')]
for rid,fam,statement,residual in statements:
 scoped.append({'id':'t376-analytic-'+rid,'statement':statement,'proof':families[fam]['proof'],
 'checks':families[fam]['checks'],'guard':families[fam]['guard'],'residual':residual,
 'authority':'advisory receiver-local written proof; root promotion required',
 'automatic_promotions':0,'original_parent_closed':False,'native_ports_created':0})
put('scoped-records-v1.json',scoped)

trajectory=[]
for name,f in families.items():
 trajectory.append({'family':name,'frozen_question_proposal':pin(D/'question-proposal-freeze-v1.json'),
 'proposal':f['move'],'probe':f['proof'],'check_receipts':f['checks'],'feedback':f['result'],
 'guard_rejection':f['guard'],'hostile':f['falsifier'],'remaining_original_parent_closed':False,
 'first_origin_qualification':'No first-origin r0 characteristic claim; inherited proof inputs distinguished. New family chronology is campaign-local, not a historical-priority claim.',
 'afterfeedback_queries':[pin(p)for p in sorted(D.glob('search-afterfeedback-*.json'))],
 'automatic_promotions':0})
put('question-proposal-probe-feedback-v1.json',trajectory)
put('recurrent-lanes-v1.json',{'blind_gate':pin(ROOT/'campaign-code/theory376/blind/seal-v1.json'),
 'roles':['exact-primary-source-reader','atlas-adapter-reader','orthogonal-historical-reopening'],
 'orthogonal_reopenings':['full universal radial restriction supplies common extrema despite absent reduced state','finitePoisson lawchart from continuous Thorin measure','historical369 ordinarycharacteristic recovered before fractional extension','B-module compactness distinct from normcompactness'],
 'four_benchmark_clients':[{'client':c,'status':'no new native hard gate; changed typed analytic ingredients advisory only'}for c in ['Hodge','discrete-Lie','categorical-Kahler','condensed-perfectoid']],
 'trajectory':'Root owns recurring exact typed environment/export; these eleven family records are advisory trajectory inputs, not independent training examples or policy evaluation.',
 'training_executed':False,'readiness_gate':False,'automatic_promotions':0})
counts={'parents':len(parentrows),'facet_roles':len(facetrows),'operative_bindings':len(bindings),
 'operative_contexts':sum(len(r['complete_context_occurrences'])for r in inv['incidences']),
 'literal_source_actions':len(acts),'completed_local_inputs':len(inv['completed_local_input_indices'])}
assert counts=={'parents':17,'facet_roles':247,'operative_bindings':916,'operative_contexts':1870,'literal_source_actions':12,'completed_local_inputs':11},counts
put('coverage-check-v1.json',{'status':'PASS','counts':counts,'missing_facets':[],'missing_bindings':[],
 'all_original_contexts_preserved':True,'parent_closures':0,'native_ports':0,'automatic_promotions':0,
 'authority_boundary':'Coverage consistency is not proof of all original goals. Root must review each family and individual original receiver guard.'})
print(json.dumps(counts,indent=2))
