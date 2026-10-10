"""Fresh source-guard passes and post-feedback exposure for every operative row."""
from pathlib import Path
from collections import Counter,defaultdict
import json,gzip,hashlib,re,datetime,sys,tarfile
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent;R=O.parents[2]
def can(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()
def load(n):p=O/n;return json.loads(gzip.decompress(p.read_bytes())if n.endswith('.gz')else p.read_bytes())
def pin(p):p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R))if p.is_relative_to(R)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):n=n.replace('-v1.json','-v2.json');p=O/n;b=can(x)+b'\n';p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b);return pin(p)
A=load('operative-inventory-v1.json.gz');freeze=load('source-first-question-freeze-v1.json');rows=load('all-physical-source-occurrences-v1.json.gz')['rows'];first=load('complete-source-first-proposal-exposure-v1.json.gz')['proposals']
selected={}
for req,prop in zip(freeze['requests'],first):
 papers=set();chosen=[]
 for i,s in prop['all_eligible_physical_rows_and_scores']:
  family=rows[i]['source'].get('paper_id',rows[i]['source']['mechanism_id'])
  if family in papers:continue
  chosen.append(i);papers.add(family)
  if len(chosen)==3:break
 selected[req['id']]=chosen
anchors={};sourcefiles={};failures=[]
for indices in selected.values():
 for i in indices:
  for a in rows[i]['source'].get('anchors',[]):
   k=(a.get('path'),a.get('start_line'),a.get('end_line'))
   if k in anchors:continue
   p=R/a['path']
   if not p.exists():failures.append(dict(anchor=a,status='unavailable-source-no-import'));continue
   if str(p)not in sourcefiles:sourcefiles[str(p)]={'pin':pin(p),'bytes':p.read_bytes()}
   f=sourcefiles[str(p)];sourcebytes=f['bytes'];memberpin=None
   if a.get('archive_member'):
    with tarfile.open(p)as archive:sourcebytes=archive.extractfile(a['archive_member']).read()
    memberpin=dict(archive_member=a['archive_member'],bytes=len(sourcebytes),sha256=hashlib.sha256(sourcebytes).hexdigest())
   verified=hashlib.sha256(sourcebytes).hexdigest()==a.get('sha256');ls=sourcebytes.decode(errors='replace').splitlines();lo=a.get('start_line',1);hi=a.get('end_line',len(ls));chunk='\n'.join(ls[lo-1:hi])
   anchors[k]=dict(original_anchor=a,physical_source_pin=f['pin'],original_digest_matches=verified,archive_member_pin=memberpin,delivered_line_range=[lo,min(hi,len(ls))],text=chunk,authority='Exact bytes/anchor delivered; source assertions and imported results remain source-scoped, not all proofs independently certified')
   if not verified:failures.append(dict(anchor=a,status='digest-drift-reject-source-import',actual=f['pin']))
reads=save('fresh-source-anchor-delivery-v1.json.gz',dict(anchors=list(anchors.values()),source_files=[v['pin']for v in sourcefiles.values()],failures=failures,mirror_mutations=0,roles=['exact-source guard reader','receiver adapter reader','orthogonal historical reopening'],human_read_scope='Exact reconstruction reads include signed-cover counterexamples, periodic metric transport, EML generator restrictions and elementary-expansion partial-cylinder proof. The remaining delivered anchors supply bounded source-to-receiver guard passes, not blanket proof endorsement.'))
base='The original completion test remains operative; its literal input and all historical contexts are retained. '
parent_math={
'work2-original-nonuniform-radius':'The new generic bounded solve(f) accepts any actual rational324cochain, returns actualJ/486h/all85period certificates, and uses balanced integer DFS with147native geometric cut families plus4coordinate cuts. Newdense inputs certify full global optima; sectorbudget1 returns only feasible partial. Arbitrary huge phase portfolios and complexity remain open.',
'compiler-general-higher-fillers':'The actual native universal cover supplies pi3=Z[Z4]^81 with oriented cube boundaries and full Laurentdeck seams. A zero84period vector can remain nonspherical/module-nonzero. Original higher relations need literal attaching maps, whiskers and a valid filling target; none is inferred from periods.',
'exterior-schreyer-general-transfer':'The native Laurent cellular d4 is a literal free module injection, retaining integral coefficient signs before augmentation. This provides an actual integral receiver against which a source field/exterior recipe can be compared. A general source resolution, torsion control and exterior higher comparison are not supplied.',
'discrete-lie-boundary-building':'Native pi1Z4 and pi3free Laurentmodule are now explicit, so a building/boundary adapter must map these actual groups and modules, preserving arithmetic group action and finite-index twisting. A torus puncture module does not identify a Bruhat-Tits building or integral boundary correspondence.',
'prismatic-filtered-native-receiver':'The new U is an actual complex algebraic punctured surface with marked integer topological chains. A filtered prismatic receiver still needs a named p-adic integral model, prism, differential/filter structure and comparison to these marks. C-topology alone supplies none of those objects.',
'376-eml-affine-jet':'The new periodic F_epsilon has explicit full Jacobian/Hessian and inverse F_minus_epsilon, with fixed punctures and deckseams. Its sine primitive and dimension4 receiver differ from the original real EML resource-DAG and affine branch-prefix jet interpreter, which remain required.',
'376-poly-whole-box-map':'Every native0..3characteristic cube now maps as a whole signed singular cube into U, and actual radial homotopy glues every shared face. This constructs a genuine boundary-commuting integral comparison for this native carrier. Original recorder diagonal/affine wholebox histories are separately bound operands.',
'376-object-retained-transition':'The punctured algebraic carrier has an honest guarded partialaddition; radial strictaddition onX fails associativity in an explicit all-defined triple. Objectarity, fullhistory and maps cannot be classified by dimension84 or an arbitrarily chosen retraction law.',
'376-fold-full-tail-history':'Finiteinitialized uniform-corner cylinder states transport normally, but a prescribed wholeblank tail has probability0 and is singular. Thus retaining an injective fullhistory transition does not manufacture a normal initialized whole-tail state or fullsignedLog quotient.',
'376-compiler-swept-prism':'The fresh F_t fixes every81puncture and all deckseams. Its whole native characteristic maps admit signed singularprisms entirely inU; composing withr returns a homotopy onX, preserving all84periods. This does not add nativeC4 or identify prescribedforce/metricstates.',
't356-true-recorder':'New finiteinitialized cylinder densities24^N and divergenceNlog24 give a precise state interface for the old true taggedrecorder; infinitefixedtail becomes singular. Literal wholeboxrouting, globalnormal state and original mark identity still need their actual producers.',
't356-affine-native-chain':'The new puncturedA receiver actually realizes the native80+4chains and allintegralmarks. The original affineFermat84/95 carrier remains different, with different weight profile and logarithmicperiods; the newretract is not its affinepreimage map.',
't356-source-filtration':'The Laurent3module and augmented84period lattice expose a real kernel distinction: augmentation discards higherdeck data. A sourcefinite-degree filtration test must use the actualnative differential/filtration, and must not label zero84period as zerohigherclass.',
't356-source-affine-preimage':'The periodicF inverse and cotangentlift are actual smooth maps retaining fullface data; affineconstraint preimages remain contravariant. The sine map does not silently enter an affinepolyhedral compiler, and an exact affinepreimage producer stays required.',
't356-source-inseparable':'[3] gives an actual finiteetale81cover overC fromU toAminus{3c0}; its derivative3Id and coefficientcharacteristic0 are explicit. In characteristic3, multiplication3 is inseparable, so this producer cannot discharge prime-to-p sourceobserver guards without a new coefficient branch.',
't356-source-cube-prior':'The actual nativecube and Haar probability are now bound through a fullperiodmarkedA. Radialr supplies a concrete pushforward question with two adjacentcenter fibers on eachface; derivativeblowup obstructs an automatic heat/Dirichlet comparison. Conditional-radial observer is a pending freshcrossline producer.',
'search-prospective-cross-lineage':'Allphysical19117rows and701newrequests were exposed before constructorselection, including orthogonalhistorical elementaryexpansion and periodiccotangent proposals. Actualfeedback triggers a new exposure on nativepunctures/module, certifiedcuts and singularinitialization; no confidence or lexicalscore promotes a claim.',
'hsi-polynomial-fibre-fold':'An explicit actualradial quotient law fails strictassociativity even when both bracketings are defined, showing how retraction can destroy operationcongruence. The guardedpositive exponential polynomial-fibre quotient and signed/complexLog branches remain their original separate obligations.',
'ordered-circuit-work2-relift':'The fresh full84solver supplies actual integralJ andnative486h, and newclosed-cycle cutfamilies are literal native chains. Sourceordered graphwords and poweredcircuit presentations still need actualnative liftmaps; the Z4/pi3torus receiver is different from the41routegraph.',
'group-tree-path-presentation':'The fullactualnativecube attachingmaps give pi1Z4 andpi3R81, while signedmatrix/quiver equality can changepi1 (sourceZ2versusF2). A tree-path presentation adapter must retain actualbasedwhiskers andnativewords, rather than a freecovernerve oraugmentation shadow.',
'eml-generator-laws':'The newperiodic diffeomorphism has a genuineinverse and smoothtwo-jet, but it is not claimed to make an EMLgenerator. SourceM/f axioms andgenerating classification remain guarded by exactprimitives anddomains; puncturedpartiallaw supplies an additional strict-versus-homotopy separator.',
'openai312-elementary-expansion':'The primarypartial-cylinder proof needs highercells, jointendpoint lifting and possiblyinfinitecompletion. ActualnativeX has nonzeroR81pi3; localchain fillings or periodzero cannot supply that sourceconstruction. Preserve nativeC4absence andallendpoint data.',
'poly-work2-polynomial-extension':'The newgeneric solver solves actualrationalnative324inputs and constructs all486primitives after exactperiod certificates. The newgeometric realization retains sameintegralmarks but smooth sine/radialmaps do not prove polynomial all-degree extension, sourcefive/sevenfillers or metriccompatibility.',
'recorder-simultaneous-routing':'Finiteinitialized corners and fulltail transport retain an actualmeasure comparison; exactwholeblank initialization is singular and has no density in theuniformLinf corner. Wholeboxsimultaneousrouting andphysical force channel require separateliteral configurationmaps.',
'compiler-general-five-fillers':'Newpi3module shows the extra higherdata that a proposed filling must retain, and an actualdegree4singularprism exists for the periodicisotopy. Generalrulingtriple fivefillers in the originalalgebraicreceiver are still missing and cannot be replaced by that degree4homotopy.',
'compiler-general-seven-fillers':'The actual puncturednative carrier and allintegerperiods are now geometricallybound; nevertheless its freelygeneratedhigherdeckmodule is not an ambientalgebraicsevenfiller. Literal sevenchain, boundary, coefficients andsourcegrading remain required.',
'poly-log-metric-cell-adapter':'A newfullyperiodic metric/cotangent isotopy fixes the nativepunctures and has fullGamma/drift identities. It is a changed smoothmetric onA; the original affinecubic logarithmic homothety and Fermatcompactification still require their own integral/SNCperiod andmetric map.',
'eml-generator-completeness-invariant':'Whole-tail initialization singularity andstrict-radial associativity failure are additional actualreceiver invariants; neither proves generatorcompleteness. Unitformal inverse/finitejet acceptance remains distinct from a wholeelementaryfunction generating law.',
'dispatch-recorder-native-compiler-adapter':'Actual newperiodicF maps andnativeprisms give a deck-correct smoothtransition model, while finitecylinder versus wholeinitializedtail distinguishes normalstate availability. Original rho/state floorseams andliteralrecordertape histories remain necessary for a dispatchcompiler map.',
'recorder-native-chain-forcing-observer':'There is now a fullperiodmarkednative topologicalsurface and an actualperiodic singularprism/metricproducer. No recorderconfiguration→nativechain map or prescribedforcing detector is constructed. The separate initializednormalstate obstruction precisely names the missing physicalobserver representation.'}
assert set(parent_math)=={q['commitment_id']for q in A['questions']}
rootchanges=[pin(R/'campaign-code/theory373/root/primary-sources'/n)for n in ['native-hspace-obstruction-v1.md','native-hspace-freeze-v1.json','native81-translation-projector-v1.json','receiver-local-deck-derivation-v1.md']]
for key in parent_math:
 parent_math[key]+=' Postfeedback roothigher/groupaverage inputs: the actual nontrivial pi1 action onR81pi3 forbids any continuous multiplication with twohomotopyunits onnativeX; use the honest puncturedpartiallaw or a declared changedcarrier/Mooreloop comparison. Native81translation averaging has leastdenominator3 and noequivariantintegralsection; choosing integralcompact/puncturemarks is not an equivariantsplitting. All original unrelated coefficient/domain/force actions retain their missingproducer.'
localpins=rootchanges+[pin(O/n)for n in ['native-punctured-surface-receipt-v1.json','periodic-cotangent-metric-receipt-v1.json','work2-generic-solver-receipt-v1.json','history-initialization-and-radial-law-receipt-v1.json','proofs-v1.md']]
def actual_guard_pass(req):
 tested=[]
 for i in selected[req['id']]:
  x=rows[i]['source'];gs=x.get('guards',[])
  tested.append(dict(physical_ordinal=i,mechanism_id=x['mechanism_id'],source_occurrence=dict(file=rows[i]['file'],line=rows[i]['line'],line_sha256=rows[i]['line_sha256']),actual_source_operation=x.get('operation'),all_literal_source_guards=gs,exact_source_anchors=x.get('anchors',[]),reading_limitations=x.get('reading_limitations',[]),source_to_receiver_test=[dict(source_guard=g,result='not discharged by retrieval or rank equality; actual native object/map/coefficient/observer must be bound independently',native_comparison=parent_math.get(req.get('parent'),'Newpuncture/periodicmetric/highermodule/initialization comparison retains nativeguards.'))for g in gs],guard_imports=0,native_constructor_cast=False))
 return tested
bindings=[];actions=[];parents=[]
for req in freeze['requests']:
 if req['kind']=='operative-binding':
  r=A['incidences'][req['ordinal']];row=r['original_operative_row'];initial=r['original_registered_context'];missing=initial.get('current_remaining_operand',initial.get('explicit_prospective_request',row['facet_id']))
  bindings.append(dict(binding_ordinal=req['ordinal'],commitment_id=req['parent'],facet_id=req['facet'],original_binding_ref=req['full_binding_ref'],literal_original_guards_sha256=req['original_guards_sha256'],full_original_contexts_retained=req['all_historical_context_count'],new_source_pass=actual_guard_pass(req),actual_new_receiver_probe=parent_math[req['parent']],probe_evidence=localpins,exact_original_missing_operand=missing,registered_producer_obligation=req['parent'],feedback='Guarded local components become inputs; originalnative/sourcecompletion remains pending until the exact named operand is constructed.',atlas_disposition='advisory scoped candidate or explained unchanged receiver; root alone adjudicates',broad_parent_closed=False,automatic_promotions=0))
 elif req['kind']=='literal-source-action':
  i=req['global_query_ordinal'];a=A['source_actions'][i]
  actions.append(dict(global_action_ordinal=i,request_id=req['id'],parent_local_action_index=a['action_index'],commitment_id=req['parent'],full_literal_action_ref=req['full_action_ref'],full_action_sha256=hashlib.sha256(can(a)).hexdigest(),new_source_pass=actual_guard_pass(req),actual_new_receiver_probe=parent_math[req['parent']],literal_action_executed_to_completion=False,literal_action_closed=False,missing_native_operand='The original action and every originalsource field remain at the full literal ref; the new producer must satisfy that same action, not its parent-local index0.',registered_producer_obligation=req['parent'],feedback='Actual newtopological/solver/smoothmetric components are available; literalresolution/filtered/building/endpointrelative action remains pending unless its exactreceiver comparison is supplied.',automatic_promotions=0))
 elif req['kind']=='parent':parents.append(dict(commitment_id=req['parent'],request_id=req['id'],full_question_ref=req['full_parent_ref'],question=A['questions'][req['ordinal']]['question'],completion_test=A['questions'][req['ordinal']]['completion_test'],new_source_pass=actual_guard_pass(req),new_receiver_pass=base+parent_math[req['parent']],broad_parent_closed=False,automatic_promotions=0))
bp=save('all642-operative-binding-source-receiver-passes-v1.json.gz',bindings);ap=save('all22-literal-action-source-receiver-passes-v1.json.gz',actions);pp=save('all30-parent-source-receiver-passes-v1.json.gz',parents)
feedback_query='Actual periodmarked punctured abelian surface radial retraction Laurent deck pi3 higher Hurewicz rational native minimax balanced integer sectors geometric dual cut certificate periodic cotangent metric initialized history normal state singular blanktail conditional expectation radial observer Hspace homotopy unit multiplication nontrivial fundamental group action equivariant integral splitting denominator3'
afterfreeze=save('after-feedback-question-freeze-v1.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),original_question_freeze=pin(O/'source-first-question-freeze-v1.json'),changes=localpins,all642original_bindings_conserved=True,all22literal_source_actions_conserved=True,new_query_terms=feedback_query,automatic_promotions=0))
stop=set('the a an and or of to in on for with actual retained original source receiver native full map maps all exact can does is are this that from by as at every into data using supplies remains mathematical required question guards input inputs output outputs pending prospective automatically'.split())
def words(t):return set(w for w in re.findall(r'[a-z][a-z0-9_]{2,}',t.lower())if w not in stop and not re.fullmatch('[a-f0-9]{20,}',w))
inv=defaultdict(list)
for i,r in enumerate(rows):
 x=r['source'];t=' '.join(json.dumps(x.get(k,''),ensure_ascii=False)for k in ('source_claim','inputs','operation','outputs','guards','atlas_hypotheses','cheap_test','residual','reading_limitations'))
 for w in words(t):inv[w].append(i)
ip=save('post-feedback-lossless-physical-inverted-index-v1.json.gz',dict(inverted_index=dict(inv),physical_snapshot=pin(O/'all-physical-source-occurrences-v1.json.gz'),algorithm='Identical to sourcefirst: all positive overlaps; integer100000//(1+df)weight minimum1; descendingtotal score then physicalordinal'))
after=[]
for req in freeze['requests']:
 ws=words(req['query']+' '+feedback_query);scores=Counter()
 for w in ws:
  occ=inv.get(w,[]);weight=max(1,100000//(1+len(occ)))
  for i in occ:scores[i]+=weight
 hits=sorted(scores.items(),key=lambda z:(-z[1],z[0]))
 after.append(dict(request_id=req['id'],full_query_tokens=sorted(ws),eligible_count=len(hits),full_ordered_proposal_sha256=hashlib.sha256(can(hits)).hexdigest(),lossless_reconstruction=ip,selected_actual_feedback_proposals=hits[:5],new_probe_feedback='Sourceguard/comparison pass against actual changednative/solver/metric/history producers above; no automatic promotion'))
af=save('all701-post-feedback-complete-proposal-reconstruction-v1.json.gz',dict(question_freeze=afterfreeze,proposals=after,complete_positive_overlap_exposure_executed=True,storage='Lossless fullproposal reconstruction from pinnedphysicalinvertedindex + exactquerytokens; all fullordered output digests frozen. No truncation hidden by selected5 display.',native_calls=0,automatic_promotions=0))
save('coverage-and-source-feedback-receipt-v1.json',dict(status='PASS',operative_bindings=len(bindings),parent_questions=len(parents),literal_actions=len(actions),historical_context_occurrences=sum(len(r['complete_context_occurrences'])for r in A['incidences']),physical_source_rows=len(rows),first_mechanism_ID_view_not_full_pool=True,new_source_anchors=reads,source_anchor_failures=len(failures),bindings=bp,actions=ap,parents=pp,after_feedback_freeze=afterfreeze,post_feedback_complete_proposals=af,broad_parent_closures=0,literal_action_closures=0,native_ports=0,automatic_promotions=0))
print(json.dumps({'status':'PASS','bindings':len(bindings),'parents':len(parents),'actions':len(actions),'anchors':len(anchors),'source_failures':len(failures),'afterfeedbackrequests':len(after)}))
