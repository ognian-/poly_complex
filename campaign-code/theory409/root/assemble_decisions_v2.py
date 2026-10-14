"""Root's explicit mathematical, source and publication decisions for409."""
import hashlib,json,sys
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory409/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen '+p
 else:f.write_bytes(b)
rs=read(H+'selected-records-input-v2.json')['records'];by={r['ordinal']:r for r in rs};cap=read(D+'publication-engineering/opening-capture-advisory-v1.json')
# Root-reviewed sequence of coherent work records; every selected result exactly once.
groups=[
 ('Work2 two-parameter chamber, H8 and density-corrected cable',[1,37,54,55]),
 ('Integral cap support and actual open Work2 curve comparison',[2,3,7,16,38,46,60,83]),
 ('Quaternionic periodicity, filtered extensions and full-action obstruction',[4,25,67,73]),
 ('Higher signed Moore torsion and actual period-spine map',[5,39]),
 ('Retained physical clock, specialized all-pair recorder and canonical output',[6,36,40,44,49,53,63,65]),
 ('Original bounded Laplace inverse and retained Gamma perpetuity',[8,11,13,14,30,41]),
 ('Actual curve chamber isotopy, closed periods and open-carrier transport',[52,84,85]),
 ('Original M81 domain obstruction, modular square and NPT variation',[9,10,28,45,58,59,62,64,66,70]),
 ('Matrix-valued entropy, reflected AF order and retained detail',[12,34,35,71,74]),
 ('Canonical rational kernels, conditional covariance and derived torsion',[56,61,72,75]),
 ('Conductor tangent, original Nygaard domain and AS3 gluing models',[15,21,22,31,42,51]),
 ('Changed CM donors and the cubic quadric obstruction',[17,18,19,68]),
 ('Nonexact local Floer flux and literal coefficient guards',[20]),
 ('Inverse conic equations, primitive NS and retained target recipes',[23,29,76,78,88]),
 ('Same nonzero W normalization stalks and Atiyah transition',[24,32,33,80,81,86]),
 ('Restricted PD envelope, Nygaard topology and intrinsic precision',[26,27,48]),
 ('Actual CM11 Bloch prechain and twisted arithmetic target',[43,47,50,57,69]),
 ('Thick octic corner and global marked-column residual',[77,79]),
 ('Relative and special comparison plus seven exact routing contracts',[82,87]),
 ('Full fixed integral Hodge40 polynomial cycle equations',[89])]
assert sorted(n for _,ns in groups for n in ns)==list(range(1,90))
family_groups=[[1,54],[2,3,16,38,46,60],[4,73],[5],[6,36],[7],[8,11,30,65],[9,45],[10,34,62,64,71,74],[12,59],[13,14,41,49],[15,22,31,51],[17,68],[18],[19],[20,33],[21,86],[23,29,76,78,83,88,89],[24,32,80,81],[25,67],[26,27,48],[28,58,66],[35],[37,55,61],[39],[40,44,56,63,75],[42],[43,47,69],[50,57],[52,84,85],[53],[70],[72],[77,79],[82],[87]]
assert sorted(n for ns in family_groups for n in ns)==list(range(1,90))
families={by[n]['id']:by[ns[0]]['id']for ns in family_groups for n in ns}
reviews=[D+'review-breadth/advisory-packet-v1.json',D+'review-geometry/advisory-packet-v1.json',D+'review-runtime/advisory-packet-v2.json',D+'review-publication/evidence-review-v2.json',D+'review-publication/current-selection-review-v2.json']
lanes=[D+'integral-history/advisory-packet-v1.json',D+'analytic/advisory-packet-v1.json',D+'geometry/advisory-packet-v1.json',H+'marking/advisory-packet-v1.json']
effspec=[('integral/group/recorder source constructions',60,29,D+'integral-history/effort-ledger-v1.json'),('analytic source constructions',60,29,D+'analytic/effort-v1.json'),('geometric source constructions',68,23,D+'geometry/effort-ledger-v1.json'),('root inverse conic and integral cycle construction',44,14,H+'marking/effort-v1.json'),('fresh breadth independent reconstruction',20,0,D+'review-breadth/advisory-packet-v1.json'),('fresh geometry independent reconstruction',18,0,D+'review-geometry/advisory-packet-v1.json'),('runtime and trajectory evaluation',14,0,D+'review-runtime/advisory-packet-v2.json'),('complete receiver continuity review',8,0,D+'review-continuity/advisory-packet-v2.json'),('publication integrity review',6,0,D+'review-publication/evidence-review-v2.json'),('root mathematical adjudication and integration',12,0,H+'mathematical-adjudication-v1.md'),('fresh blind benchmark mathematics',6,0,H+'blind-adjudication-v1.json')]
eff=[dict(lane=name,total=t,protected=p,evidence=pin(path),estimate='Root retrospective normalized substantive research and implementation estimate; not elapsed-time telemetry or independent samples. Excludes administration, pinning alone, unchanged replay and duplicate propagation.')for name,t,p,path in effspec]
assert sum(e['protected']for e in eff)*4>=sum(e['total']for e in eff)
conditioned=read(H+'conditioned-halo-v1.json')
halo=dict(authority='Fresh blind packet preceded conditioned sources; fixed-object completion and scoped obstructions leave broader native gates open.',blind_before_literature=True,clients=[c['client_id']for c in conditioned['clients']],client_receipts={c['client_id']:c['conditioned_delta']+' Remaining: '+json.dumps(c['residual_after'])for c in conditioned['clients']},conditioned=[pin(H+'conditioned-halo-v1.json'),pin(D+'review-runtime/advisory-packet-v2.json')],hard_gates=15,hard_gates_closed=0,native_admissions=0)
cad=read(D+'review-continuity/advisory-packet-v2.json');src=read(cad['source_followups']['path']);prior=read(read(H+'execution-scope-v1.json')['complete_current_inputs']['source_followups']['path']);added=src['additional_source_followups'][len(prior['additional_source_followups']):]
sourceids={r['id']:r['consumer_test_ordinals'][0]for r in added}
source_pairs=len(read(cad['source_consumer_probes']['path'])['rows'])
source=dict(literal_source_actions=46,additional_source_followups=len(src['additional_source_followups']),inherited_supplemental_prefix=len(prior['additional_source_followups']),new_supplemental_sources=list(sourceids),source_consumer_pairs=source_pairs,mirrors_read_only=True,authority='All46 literal/71 inherited supplemental sources and387 original consumer pairs persist. Append6 actual new source identities; renewed work on3 existing identities is a pinned addendum. Typed analytic results remain annotations, with nine actual new backlog questions. No source proximity, candidate count or receipt duplication promotes a claim.',phase_evidence=[pin(p)for p in lanes],orthogonal_surprise='Primitive integral cycle equations; same-W local normalization; actual open Work2 map; original infinite-moment bounded-observer inverse; CM11 Bloch prechain; signed higher Moore torsion; PD Nygaard topology; specialized recorder uniformity obstruction.')
contracts=read(H+'candidate-service-contracts-v1.json');authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
j=dict(schema='Theory409PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,predecessor_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),record_count=89,new_checked_services=4,successor_test_count=89,first_work_number=cap['first_work_number'],new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,local_binding_independent_review=pin(D+'review-publication/local-binding-review-v2.json'),local_binding_completion_reason='Primitive NSindex1/fullfixed integralHodge40, actualopenWork2H1map and other reviewed subclauses become completed inputs. No full inherited compound literal predicate is closed;2299pendingpairs,131historicalcompletedinputs,562facets,63parents and5353contexts persist with reduced current residuals.',mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),reviews=[pin(p)for p in reviews],lane_advisories=[pin(p)for p in lanes],families=families,family_count=len(family_groups),family_qualification='Conservative shared-producer quotient of mixed consumer rows, not independent experiments or permanent ontology. Basis requests, conic transforms and policy twins are grouped; exact per-family review depth remains in advisory evidence.',work_groups=[dict(number=cap['first_work_number']+i,title=title,record_ids=[by[n]['id']for n in ns])for i,(title,ns)in enumerate(groups)],coordinates=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],{k:r[k]for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test','authority_class','automatic_promotions','full_parent_closed','native_composable']}]for r in rs],effort_rows=eff,source_context=source,source_growth_records=sourceids,source_growth_reason='Append exact consumed mechanisms with actual source/receiver evidence and mandatory successor consumers, retaining all historical source identities and bounds.',halo=halo,runtime_review=pin(D+'review-runtime/review-v2.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'),checked_service_authorities={s['id']:authority for s in contracts['services']},checked_service_publication_metadata=dict(inherited_services=237,new_services=4,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),optional_search_admission=None)
# Exact reviewer qualification of stale immutable peer proof references remains explicit.
qualpath=cad['peer_proof_pin_qualification']['path']
if (R/qualpath).exists():j['peer_proof_pin_qualification']=pin(qualpath)
j['previous_revision']=pin(H+'publication-decisions-v1.json')
j['revision_reason']='Use exact v2 current selected image-ring terminology and its versioned continuity/review projections; constructions, services, counts and authority unchanged.'
freeze(H+'publication-decisions-v2.json',j)
print('Root decisions',len(family_groups),'families,',sum(e['protected']for e in eff),'/',sum(e['total']for e in eff),'protected units')
