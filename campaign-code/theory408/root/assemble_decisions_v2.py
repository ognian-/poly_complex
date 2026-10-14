"""Serialize root's current mathematical publication and source decisions."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory408/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen output '+p
 else:f.write_bytes(b)
rs=read(H+'selected-records-input-v1.json')['records'];by={r['ordinal']:r for r in rs};cap=read(D+'publication-engineering/opening-capture-advisory-v1.json')
groups=[
 ('Work2 H7, off-ray phases, sharper fillings and nonconstant cable resolvent',[1,37,54,55]),
 ('Original killdisk diagonals, geometric cochains and elliptic comparison',[2,3,7,16,38,46,60,83]),
 ('Q8 H4 additive group, H6 exponent and full-action obstruction',[4,25,67,73]),
 ('Higher signed integral syzygies and the monodromy filtration',[5,39]),
 ('Rational seven-rule tape output and retained physical obstructions',[6,36,40,44,49,53,63,65]),
 ('Four-cumulant local inverse and retained Brownian approximation costs',[8,11,13,14,30,41]),
 ('Moving-root period derivatives and actual geometric positive metric',[52,84,85]),
 ('Actual M81 lift, NPT descent and retained measurable cores',[9,10,28,45,58,59,62,64,66,70]),
 ('Correlated commutative entropy, shifted Gamma clock and full AF calibration',[12,34,35,71,74]),
 ('Literal rational normalization, Green separators and DPP torsion',[56,61,72,75]),
 ('A5 graded fibre, nonlinear conductor family and AS3 polarization',[15,21,22,31,42,51]),
 ('CM15 all-endomorphism obstruction, changed CM19 and residual cubic surfaces',[17,18,19,68]),
 ('Local exact cotangent Floer comparison with original response guards',[20]),
 ('Inverse mixed conics, actual index-two pencils and integral gluing',[23,29,76,78,88]),
 ('Same nonzero W boundary charts and reduced obstruction frontier',[24,32,33,80,81,86]),
 ('Canonical inverse perfection and actual PD crystalline guards',[26,27,48]),
 ('Twisted F3 odd-isogeny target and CM11 detector rejection',[43,47,50,57,69]),
 ('Octic corner excess and multiplicity-eight rank-drop boundary',[77,79]),
 ('Named special84 equations and six exact routing contracts',[82,87]),
 ('Integral divisor-product equations and the two missing conic generators',[89])]
assert sorted(n for _,ns in groups for n in ns)==list(range(1,90))
family_groups=[[1,54],[2,3,16,38,46,60],[4,73],[5],[6,36],[7],[8,11,30,65],[9,45],[10,34,62,64,71,74],[12,59],[13,14,41,49],[15,22,31,51],[17,68],[18],[19],[20,33],[21,86],[23,29,76,78,83,88,89],[24,32,80,81],[25,67],[26,27,48],[28,58,66],[35],[37,55,61],[39],[40,44,56,63,75],[42],[43,47,69],[50,57],[52,84,85],[53],[70],[72],[77,79],[82],[87]]
assert sorted(n for ns in family_groups for n in ns)==list(range(1,90))
families={by[n]['id']:by[ns[0]]['id']for ns in family_groups for n in ns}
reviews=[D+'review-integral/advisory-packet-v1.json',D+'review-analytic/advisory-packet-v1.json',D+'review-geometry/advisory-packet-v1.json',D+'review-runtime/advisory-v2.json',D+'review-publication/evidence-review-v1.json',D+'review-publication/current-selection-review-v1.json']
lanes=[D+'integral-history/advisory-packet-v1.json',D+'analytic/advisory-packet-v1.json',D+'geometry/advisory-packet-v1.json',H+'marking/proposed-records-v1.json']
effspec=[
 ('integral/group/recorder source constructions',70,39,D+'integral-history/effort-ledger-v1.json'),
 ('analytic source constructions',124,62,D+'analytic/effort-v1.json'),
 ('geometric source constructions',105,38,D+'geometry/effort-ledger-v1.json'),
 ('root integral marking and inverse conic construction',72,37,H+'marking/effort-v1.json'),
 ('fresh integral independent reconstruction',11,0,D+'review-integral/effort-v1.json'),
 ('fresh analytic independent reconstruction',22,0,D+'review-analytic/effort-v1.json'),
 ('fresh geometry and original marking reconstruction',24,0,D+'review-geometry/effort-ledger-v1.json'),
 ('runtime and exact trajectory policies',10,0,D+'review-runtime/effort-v1.json'),
 ('complete receiver continuity review',12,0,D+'review-continuity/advisory-packet-v1.json'),
 ('publication integrity and extension review',14,0,D+'review-publication/evidence-review-v1.json'),
 ('root local mathematical adjudication',12,0,H+'mathematical-adjudication-v1.md'),
 ('fresh blind benchmark mathematics',6,0,H+'blind-adjudication-v1.json')]

eff=[dict(lane=name,total=t,protected=p,evidence=pin(path),estimate='Root retrospective normalized substantive research/implementation units, not elapsed-time telemetry or independent samples. Excludes administration, reading alone, unchanged replay and duplicate propagation.')for name,t,p,path in effspec]
assert sum(e['protected']for e in eff)*4>=sum(e['total']for e in eff)
conditioned=read(H+'conditioned-halo-v1.json')
halo=dict(authority='Fresh blind packet precedes all conditioned source work. All four clients receive scoped operand/obstruction receipts; no broad gate is discharged.',blind_before_literature=True,clients=[c['client_id']for c in conditioned['clients']],client_receipts={c['client_id']:c['conditioned_delta']+' Remaining: '+json.dumps(c['residual_after'])for c in conditioned['clients']},conditioned=[pin(H+'conditioned-halo-v1.json'),pin(D+'review-runtime/conditioned-halo-v1.json')],hard_gates=15,hard_gates_closed=0,native_admissions=0)
src=read(D+'review-continuity/source-followups-v1.json');prior=read(read(H+'execution-scope-v1.json')['complete_current_inputs']['source_followups']['path']);added=src['additional_source_followups'][len(prior['additional_source_followups']):]
sourceids={r['id']:r['consumer_test_ordinals'][0] for r in added}
sourceids.update({'2609.27916-polarized-lattice':42,'2609.33826-integral-transfer':39,'2609.19115v1-Green-separator':28,'numerical-Cartan-2609.29598v1-polarized-integral-lattice':83,'entropy-average-2609.20753v1-actual-nonnested':35,'t408-tate-weil-explicit':43,'t408-neighbor-pencil-labels':23,'t408-filtered-obstruction-global':24,'t408-floer-cotangent-global':20,'t408-compactified-cusp':21,'t408-cm15-all-endomorphisms':17})
assert set(sourceids)=={r['id']for r in added}, 'New source identity differs'
assert all(sourceids[r['id']] in r['consumer_test_ordinals'] for r in added)
source_pairs=len(read(D+'review-continuity/source-consumer-probes-v1.json')['rows'])
source=dict(literal_source_actions=46,additional_source_followups=len(src['additional_source_followups']),inherited_supplemental_prefix=len(prior['additional_source_followups']),new_supplemental_sources=list(sourceids),source_consumer_pairs=source_pairs,mirrors_read_only=True,authority='All46 literal and60 inherited supplemental records and341 consumer pairs persist. Append only actually consumed new mechanism/source follow-ups with exact source and current receiver evidence. Written results, source implementation, separately callable services and native realization remain distinct.',phase_evidence=[pin(p)for p in lanes],orthogonal_surprise='Marked inverse conic producer and index4 NS lattice; named special84 equations; twisted F3 odd-isogeny target; all-endomorphism CM15 obstruction; actual geometric M81 quantum lift; correlated entropy and shifted clock; Work2 off-ray phases; canonical perfection and AS3 polarization. Historical plane and FoxH exclusions restored with zero new proof credit.')

contracts=read(H+'candidate-service-contracts-v2.json');authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
j=dict(schema='Theory408PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,predecessor_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),record_count=89,new_checked_services=4,successor_test_count=89,first_work_number=cap['first_work_number'],new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,local_binding_independent_review=pin(D+'review-publication/local-binding-review-v1.json'),local_binding_completion_reason='New integral gluing, restricted inverse conic, special84, cable, Q8 and selected rational normalization subclauses become completed inputs. No full inherited compound literal predicate is closed. Retain2299 pending pairs,131 completed inputs,562 facets, all63 parents and5353 contexts with precise current residuals.',mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),reviews=[pin(p)for p in reviews],lane_advisories=[pin(p)for p in lanes],families=families,family_count=len(family_groups),family_qualification='Conservative shared-producer quotient of mixed consumer rows, not independent experiments or permanent ontology; companion conics, basis requests and repeated service policies are grouped rather than counted as independent discoveries.',work_groups=[dict(number=cap['first_work_number']+i,title=title,record_ids=[by[n]['id']for n in ns])for i,(title,ns)in enumerate(groups)],coordinates=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],{k:r[k]for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test','authority_class','automatic_promotions','full_parent_closed','native_composable']}]for r in rs],effort_rows=eff,source_context=source,source_growth_records=sourceids,source_growth_reason='Append the exact new consumed source mechanisms from all four research lanes, preserving all inherited source predicates and every new discovery/consumer. Source proximity gives no promotion or broad closure.',halo=halo,runtime_review=pin(D+'review-runtime/review-v2.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v2.json'),publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'),checked_service_authorities={s['id']:authority for s in contracts['services']},checked_service_publication_metadata=dict(inherited_services=233,new_services=4,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),optional_search_admission=None)
j['previous_revision']=pin(H+'publication-decisions-v1.json')
j['revision_reason']='Use the exact reviewed publication authority string; service rows, arithmetic, guards, scope and counts are unchanged.'
freeze(H+'publication-decisions-v2.json',j)
print('Root publication decisions:',len(family_groups),'families;',sum(e['protected']for e in eff),'/',sum(e['total']for e in eff),'protected substantive units')
