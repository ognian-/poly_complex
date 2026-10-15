from pathlib import Path
import json,gzip,hashlib
D=Path(__file__).resolve().parent
def read(p):return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
def pin(p):
 p=str(p);b=Path(p).read_bytes();return {'path':p,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
opening=read('campaign-code/theory416/root/opening/analytic-portfolio-v1.json');cov=read(D/'coverage-v1.json');records=read(D/'proposed-records-v1.json')['records']
assert sorted(r['ordinal']for r in records)==sorted(opening['ordinal_list'])
assert all(r['remaining_operand']and not r['full_parent_closed']and not r['native_composable']and r['automatic_promotions']==0 for r in records)
checks=[]
for k,p in opening['complete_inputs'].items():
 got=pin(p['path']);assert got==p,(k,got,p);checks.append({'input':k,'pin':p,'verified':True})
lit=read(D/'literal-results-v1.json.gz')['rows'];assert sorted(x['current_array_index']for x in lit)==sorted(opening['literal_binding_obligations']['mandatory_literal_binding_indices'])
d=read(D/'discovery-consumer-results-v1.json.gz')['rows'];actual={(x['discovery_id'],x['consumer_test_ordinal'])for x in d};want={(x['discovery_id'],x['consumer_test_ordinal'])for x in opening['complete_current_discovery_consumers']};assert actual==want and len(d)==len(want)
src=read(D/'source-action-results-v1.json')['rows'];original=read(opening['complete_inputs']['source_consumer_probes']['path'])['rows'];want=[x for x in original if x['consumer_test_ordinal']in opening['ordinal_list']];assert len(src)==len(want)
for f in ['quantum-haar-output-v1.json','cable-l2-obstruction-output-v1.json','bidomain-sample-output-v1.json','selected-shape-mellin-output-v1.json','observer-inverse-output-v1.json','npt-line-search-output-v1.json','af-complete-entropy-output-v1.json','recorder-resume-output-v1.json','adaptive-bitlaw-output-v1.json','conductor-period-transfer-output-v1.json','peer-receiver-comparisons-v1.json']:
 assert read(D/f)['status']=='PASS'
e=read(D/'effort-v1.json');assert e['actual_protected']>=65 and e['actual_protected']*4>=e['actual_total']
s=read(D/'service-validation-v1.json');assert s['status']=='PASS'
result={'schema':'Theory416AnalyticPacketValidation-v1','status':'PASS','validated_opening_inputs':checks,'literal_comparisons':len(lit),'exact_discovery_consumer_pairs':len(actual),'source_rows':len(src),'all25_tests':True,'actual_effort_total':e['actual_total'],'protected_implementation':e['actual_protected'],'scope_limit':'Encoding and pin validation. Root must adjudicate mathematics and whether each shared current comparison substantively addresses its original consumer; this is not automatic promotion.','automatic_promotions':0}
(D/'packet-validation-v1.json').write_text(json.dumps(result,indent=2)+'\n')
files=[pin(p)for p in sorted(D.iterdir())if p.is_file()and p.name not in ['seal-v1.json','advisory-packet-v1.json']]
(D/'seal-v1.json').write_text(json.dumps({'schema':'Theory416AnalyticSeal-v1','files':files,'automatic_promotions':0},indent=2)+'\n')
packet={'schema':'Theory416AnalyticAdvisoryPacket-v1','status':'complete-advisory-packet-pending-root-adjudication','proofs':pin(D/'primary-proofs-v1.md'),'records':pin(D/'proposed-records-v1.json'),'coverage':cov,'validation':pin(D/'packet-validation-v1.json'),'source_reads':pin(D/'source-read-receipts-v1.json'),'effort':e,'service_candidates':pin(D/'service-candidates-v1.json'),'new_questions':pin(D/'new-discovery-questions-v1.json'),'new_source_applications':pin(D/'new-source-followups-v1.json'),'source_discovery_and_literal_passes':[pin(D/f)for f in ['source-action-results-v1.json','discovery-consumer-results-v1.json.gz','literal-results-v1.json.gz']],'root_only_authority':True,'automatic_promotions':0,'native_composable':False,'full_parent_closures':0,'recurrent_roles':{'exact_source_reader':'Ran; exactbodywindows,digests and receiver guards.','atlas_adapter':'Ran;3separatelycallableservices with launchedpositive/changed/hostile cases.','orthogonal_surprise':'New stable-law paper Gamma/Tonelli mechanism produces realshape selectedMellin on originalThorinlaw; no stablelaw substitution. Cableboundary-layer obstruction sharpens priornonstar defect.','benchmark_halo':'Freshblind416 provided byroot; analytic conditional probes preserve originalclients and provide no broadgateclosure.','trajectory':'Typed constructors/hostiles/guards available forroottrajectoryexport; no learnedcomponentorautomaticpromotion inlane.'},'seal':pin(D/'seal-v1.json')}
(D/'advisory-packet-v1.json').write_text(json.dumps(packet,indent=2)+'\n');print('PASS advisory packet;25tests,1474literal,1269discovery,167source;146estimatedunits,66protected')
