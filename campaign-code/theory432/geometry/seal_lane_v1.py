from pathlib import Path
from functools import lru_cache
import json,gzip,hashlib
D=Path(__file__).parent
@lru_cache(None)
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
C=read(D/'continuity-coverage-v1.json');keys=['tests','literal_bindings','source_consumers','discovery_consumers','current_discussion_consumers','completed_operands','current_qualifications','active_pending_discovery_questions'];assert [C[k]for k in keys if k!='current_qualifications']==[26,1028,924,3331,38,223,628]
F=read(D/'family-results-v1.json');assert len(F['families'])==14 and sum(x['independent_execution_credit']for x in F['families'].values())==11
assert all(x['id']=='t432-geometry-'+k and x['actual_receiver']and x['original_receiver']['full_original_tests']for k,x in F['families'].items())
assert read(D/'theta-algebraic-h2-output-v1.json')['status'].startswith('PASS')
assert 'Tr' in read(D/'theta-trace-section-map-v1.json')['actual_section_map']
oc=read(D/'octic-pairings-support-output-v1.json');assert len(oc['pairings'])==15 and oc['remaining_character_count']==8 and len(oc['signed_orbits'])==2 and not oc['individual_coefficients_computed']
cc=read(D/'all-pairing-hodge-census-output-v1.json');assert [cc[k]for k in ['plane_primitive_character_union_dimension','rational_Hodge22_primitive_character_dimension','nonplane_Hodge_character_count']]==[3301,5881,2580]
assert len(cc['nonplane_Galois_orbits'])==645
assert read(D/'cm11-expanded-sums-output-v1.json')['necessary_A_symbol_coefficients_zero']
assert read(D/'cm19-divisor-correspondence-output-v1.json')['NS_rank']==18
assert read(D/'sameW-finite-residue-transfer-output-v1.json')['trace_pairing_rank']==8 and not read(D/'sameW-finite-residue-transfer-output-v1.json')['global_Cech_or_Atiyah_trace']
mi=read(D/'mixed-exact-first-component-output-v1.json');assert mi['columns']==mi['rank']+mi['kernel_dimension'] and len(mi['exact_kernel_basis'])==mi['kernel_dimension'] and len(mi['all128_proportional_column_scans'])==128
assert len({max(j for j,c in row)for row in mi['exact_kernel_basis']})==mi['kernel_dimension']
assert all(next(c for j,c in row if j==max(k for k,d in row))=='1'for row in mi['exact_kernel_basis'])
assert read(D/'support-two-linear-output-v1.json')['unit_ideal'] and read(D/'support-two-linear-output-v1.json')['new_supports_completed']==0
assert read(D/'conic116-partner-output-v1.json')['geometric_completed_fibers']==5 and not read(D/'conic116-partner-output-v1.json')['explicit_equations_constructed']
assert len(read(D/'cubic-tangent-output-v1.json')['rows'])==4
assert [x['consumer_test_ordinal']for x in read(D/'CM15-supplement-consumer-passes-v1.json')['rows']]==[17,68]
Q=read(D/'new-persistent-questions-v1.json');assert len(Q['rows'])==14 and all(r['status']=='pending'and r['consumer_test_ordinals']for r in Q['rows']);assert(Q['global_completed_questions_preserved'],Q['global_completed_consumers_preserved'],Q['role_completed_questions'])==(3,8,0)
S=read(D/'source-execution-manifest-v1.json');assert len(S['rows'])==9 and all(type(r['actual_execution'])is bool for r in S['rows'])
for name,count in [('per-test-passes-v1.json.gz',26),('literal-binding-passes-v1.json.gz',1028),('source-consumer-passes-v1.json.gz',924),('discovery-consumer-passes-v1.json.gz',3331),('discussion-consumer-passes-v1.json.gz',38)]:assert len(read(D/name)['rows'])==count
assert len(read(D/'original46-applicability-v1.json')['rows'])==46
np=0
def checkpins(x):
 global np
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   pp=pin(x['path']);assert all(pp[k]==x[k]for k in ['path','bytes','sha256']),x['path'];np+=1
  else:
   for v in x.values():checkpins(v)
 elif isinstance(x,list):
  for v in x:checkpins(v)
for name in ['family-results-v1.json','proposed-records-v1.json','source-execution-manifest-v1.json','service-proposals-v1.json','question-proposal-probe-feedback-v1.json','CM15-supplement-consumer-passes-v1.json','new-persistent-questions-v1.json','conditioned-four-client-receipts-v1.json','trajectory-family-export-v1.json']:checkpins(read(D/name))
for r in C['resolved_references']:
 x=read(r['path'])
 for a in r['json_pointer'].split('/')[1:]:
  a=a.replace('~1','/').replace('~0','~');x=x[int(a)]if isinstance(x,list)else x[a]
 assert hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()==r['body_sha256']
save('validation-v1.json',dict(schema='Theory432GeometryValidation-v1',status='PASS',coverage=pin(D/'continuity-coverage-v1.json'),fresh_pins_checked=np,exact_opening_references_checked=len(C['resolved_references']),all14_families_have_actual_and_original_receivers=True,actual_source_execution_booleans=True,all_original_predicates_preserved=True,global_completed_lifecycle_preserved=[3,8],role_completed_questions=0,full_parent_closures=0,automatic_promotions=0))
exclude=['advisory-packet-v1.json','sealed-manifest-v1.json','seal-run-v1.log'];files=sorted(p for p in D.rglob('*')if p.is_file()and '__pycache__'not in p.parts and p.name not in exclude);assert all(p.stat().st_size<100_000_000 for p in files)
save('sealed-manifest-v1.json',dict(schema='Theory432GeometrySealedAdvisoryFiles-v1',files=[pin(p)for p in files],all_files_under100MB=True,automatic_promotions=0))
save('advisory-packet-v1.json',dict(schema='Theory432GeometryAdvisoryPacket-v1',status='SEALED-READY-FOR-INDEPENDENT-REVIEW',baseline='9ff0c6209d766bea891be86ec9c953f3d5268a53',opening=pin('campaign-code/theory432/root/opening-completion-v1.json'),scope={k:C[k]for k in keys},shared_tests=[79,88],proposed_records=pin(D/'proposed-records-v1.json'),proofs=[pin(D/'geometry-derivations-v1.md')],coverage=pin(D/'continuity-coverage-v1.json'),sources=pin(D/'source-execution-manifest-v1.json'),effort=pin(D/'effort-ledger-v1.json'),feedback=pin(D/'question-proposal-probe-feedback-v1.json'),successors=pin(D/'new-persistent-questions-v1.json'),CM15_inherited_supplement=pin(D/'CM15-supplement-consumer-passes-v1.json'),services=pin(D/'service-proposals-v1.json'),conditioned_clients=pin(D/'conditioned-four-client-receipts-v1.json'),trajectory_export=pin(D/'trajectory-family-export-v1.json'),validation=pin(D/'validation-v1.json'),qualifications=pin(D/'append-only-guard-qualifications-v1.json'),sealed_files=pin(D/'sealed-manifest-v1.json'),distinct_family_views=14,independent_execution_families=11,duplicate_credit_guard='Momenthomotopy sharesmoment; CM15 andPrym are rootpeerinputs. Readingalone, consumerpropagation and companionreceipts earn0.',strongest_results=['Actualh2 rationalrigidifier and coefficient-field algebraic spanningsection map definedbyfinite trace; basisexpansion/analyticcomparison remain.','Unique smoothconic F−116 proved frommarkedNS,RRandcomplete degree1classification; fifthactualreduciblefiber.','All15plane rationalrank3302;2580nonplaneHodgecharacters. Actualsurface swaps reduce14to8possiblecharacters.','Whole66graphunitsum language descendsrationally toconstants; originalCM19 divisorcorrespondencealgebra killsoddcohomology.','Actualfinite8point weightedtracepairing rank8; allscalarfilteredindexobstruction; exactmixedcomponent0kernel.'],remaining=['Individualnonzero octiccoefficients, globalMF and actualnonCIintersection; no source-error adjudication.','Algebraictraceexpansion/basis/products/analyticnormalization and globalstack.','Actualglobal sameFconductorCechd2/Atiyahnumerator/all16trace.','Remaining127mixedkernels/highermaps and120supportequations, conicpartner equation/field/contact.','Nonscalargeometricfilteredrepair and originalfinitePD/Nygaard/solidmaps.','PrimitiveCM15target/index2, originalCM19non-divisorcorrespondence, newCM11outsidegraphunits.','Full98integralQ8marking/oldJacbasis/O(D) andeveryoriginalbroadbenchmarkpredicate.'],automatic_promotions=0,root_adjudicated=False,root_integration_only=True,native_ports_added=0))
print('SEALED',len(files),'files;',np,'freshpins;',len(C['resolved_references']),'exactreferences;26tests;14views/11independentfamilies;sourceestimate60percent;no broadclosures')
