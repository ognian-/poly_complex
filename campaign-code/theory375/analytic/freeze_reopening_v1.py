"""Freeze changed-input application and new v2 query inputs before execution."""
from pathlib import Path
import gzip,json,hashlib,datetime
R=Path.cwd();O=R/'campaign-code/theory375/analytic'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):(O/n).write_text(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
V=json.load(open(O/'inventory-read-v1.json'));F=json.load(open(O/'facet-role-passes-v1.json'))['facets'];roles={f['facet_id']:f['role'] for f in F};applications=[]
for i,row in enumerate(V['incidences']):
 if roles[row['facet_id']] not in ['free_reset','entropy','history']:continue
 if row['commitment_id'] not in ['gamma-relative-optimal-entropy','gamma-diffuse-torus-subordination','gamma-native-finite-ancilla','semigroup-difference-regularity','376-rdic-smooth-core','cosine-metric-gamma-native-adapter']:continue
 applications.append(dict(binding=dict(lane_ordinal=i,commitment_id=row['commitment_id'],facet_id=row['facet_id']),question='Does the all-positive-base sharp CPfloor change this receiver, while leaving normal-state and reference guards intact?',proposal='Use the end-oriented Gram floor beta(e^-s) at every actual base s>0, then test '+row['facet_id']+' in '+row['commitment_id']+' against its original expectation/orderedmark/core.',probe='Compare the original coefficient-state requirement with the separate normalCP multiplier. Exact parent-term cone limit proves baseword optimal beta; actual scalar ancillary reference is unchanged by the CP construction.',feedback='The new basefloor removes a sufficient time restriction on the multiplier, not the reduced density threshold. The original fixedB/initializedhistory/native81 producer and original completion test remain pending.',falsifier='No reduced coefficient density before s0, no original completeLSI2 from scalar source, and no native decoder or changed reference silently inferred.',full_original_receiver_ref=dict(manifest=pin(O/'inventory-read-v1.json'),json_pointer='/incidences/'+str(i)),evidence=[pin(O/'free-end-oriented-CP-floor-proof-v1.md'),pin(O/'end-oriented-floor-checks-v1.json')],authority_class='advisory-written-changed-producer-application',automatic_promotions=0,native_ports=0))
save('all-positive-floor-receiver-feedback-v1.json',dict(schema='Theory375AllPositiveBaseFloorReceiverApplications-v1',applications=applications,normal_density_boundary_unchanged=True,word_basefloor_optimal_jointwhole_entropy_optimality_pending=True,automatic_promotions=0))
for old,new in [('receiver-passes-v1.json.gz','receiver-passes-current-freeze-v1.json.gz'),('parent-passes-v1.json','parent-passes-current-freeze-v1.json'),('source-passes-v1.json','source-passes-current-freeze-v1.json')]:
 assert not (O/new).exists();(O/new).write_bytes((O/old).read_bytes())
old=json.load(gzip.open(O/'afterfeedback-search-v1.json.gz','rt'));stale=[]
for p in old['feedback_inputs']:
 current=pin(R/p['path'])
 if p['sha256']!=current['sha256']:stale.append(dict(historical=p,current=current))
save('afterfeedback-v1-timing-qualification.json',dict(schema='Theory375AfterfeedbackV1TimingQualification-v1',historical_query_packet=pin(O/'afterfeedback-search-v1.json.gz'),historical_queries_preserved_unchanged=True,reason='Novel all-positive-base CPfloor and final mathematical corrections changed unsealed proof/evidence pins after the first feedback query batch. The first actual query results remain historical evidence, not the final pin-consistent authority packet.',stale_input_pins=stale,final_batch='afterfeedback-search-v2.json.gz',final_inputs_frozen_before_queries=True,automatic_promotions=0))
src=(O/'afterfeedback_v1.py').read_text().replace("'receiver-passes-v1.json.gz'","'receiver-passes-current-freeze-v1.json.gz'").replace("'parent-passes-v1.json'","'parent-passes-current-freeze-v1.json'").replace("'source-passes-v1.json'","'source-passes-current-freeze-v1.json'").replace("'afterfeedback-search-v1.json.gz'","'afterfeedback-search-v2.json.gz'").replace("Theory375AnalyticAfterActualFeedback-v1","Theory375AnalyticAfterActualFeedback-v2")
addition="""
for a in json.load(open(O/'all-positive-floor-receiver-feedback-v1.json'))['applications']:
 requests.append(dict(kind='changed-floor-binding',address=str(a['binding']['lane_ordinal']),binding=a['binding'],query=a['question']+' '+a['proposal']+' '+a['probe']+' '+a['falsifier'],mathematical_feedback=a['feedback'],full_feedback=pin(O/'all-positive-floor-receiver-feedback-v1.json')))
for a in json.load(open(O/'cross-line-native-power-feedback-v1.json'))['applications']:
 requests.append(dict(kind='changed-native-power-binding',address=str(a['binding']['lane_ordinal']),binding=a['binding'],query=a['question']+' '+a['proposal']+' '+a['guards']+' '+a['falsifier'],mathematical_feedback=a['feedback'],full_feedback=pin(O/'cross-line-native-power-feedback-v1.json')))
"""
src=src.replace('owner=ReviewedFrontier(',addition+'\nowner=ReviewedFrontier(').replace('surprise_queries=7,total_queries=len(qs)','surprise_queries=7,changed_floor_binding_queries='+str(len(applications))+',changed_native_power_binding_queries=19,total_queries=len(qs)')
src=src.replace("'jump-entropy-stein-proof-v1.md','receiver-passes-current-freeze-v1.json.gz'","'jump-entropy-stein-proof-v1.md','free-end-oriented-CP-floor-proof-v1.md','all-positive-floor-receiver-feedback-v1.json','cross-line-native-power-feedback-v1.json','receiver-passes-current-freeze-v1.json.gz'")
assert not (O/'afterfeedback_v2.py').exists();(O/'afterfeedback_v2.py').write_text(src)
print(json.dumps(dict(status='PASS',changed_floor_bindings=len(applications),changed_native_power_bindings=19,new_queries=889+len(applications)+19,input_snapshots_frozen=True)))
