"""Root's exact mathematical and publication decisions for Theory410."""
import ast, hashlib, json
from pathlib import Path
R=Path(__file__).resolve().parents[3]; D='campaign-code/theory410/'; H=D+'root/'
def read(p): return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode(); f=R/p
 if f.exists(): assert f.read_bytes()==b,'Frozen '+p
 else: f.write_bytes(b)
rs=read(H+'selected-records-input-v1.json')['records']; by={r['ordinal']:r for r in rs}
cap=read(D+'publication-engineering/opening-capture-advisory-v1.json')
# The inherited grouping is a conservative shared-producer quotient, not ontology.
tree=ast.parse((R/'campaign-code/theory409/root/assemble_decisions_v2.py').read_text())
inherited={node.targets[0].id:ast.literal_eval(node.value) for node in tree.body if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ['groups','family_groups']}
titles=[
 'Transverse Work2 release, exact energy gain and geometric cable domains',
 'Complement-supported cap obstruction and actual curve-to-Work2 comparison',
 'Quaternionic filtered products and a larger-algebra CP action',
 'Signed higher torsion repair and actual ribbon cup polarization',
 'Retained initialized clock, uniform input dispatcher and finite arithmetic',
 'Original bounded-observer inverse and certified selected clock densities',
 'Actual cyclic-curve de Rham blocks and geometric quotient differentials',
 'Heat-sandwich smooth actions and actual M81 entanglement boundary',
 'Complete entropy contraction, AF ordered obstruction and retained detail',
 'Uniform rational-kernel recording and derived residual DGA',
 'Semilinear unramified inverses, nodal theta and AS3 gluing guards',
 'Actual CM15 maps, CM19 residue restriction and cubic linkage obstruction',
 'Moment-Lagrangian universal holonomy and derived specialization',
 'Fixed catalog Chow equality and primitive geometric cycle receivers',
 'Same nonzero W local Ext1, double-dual defects and graph-chart overlap',
 'Intrinsic PD Nygaard precision and graded derived comparison',
 'Actual CM11 Kummer cover and odd-degree isogeny recipe',
 'Thick octic resolution and retained global marked-column residual',
 'Relative/special comparison and eight literal routing contracts',
 'Two retained target classes reconstructed as individual conic ideals']
groups=[(title,ns) for title,(_,ns) in zip(titles,inherited['groups'])]
family_groups=inherited['family_groups']
assert len(groups)==20 and sorted(n for _,ns in groups for n in ns)==list(range(1,90))
assert sorted(n for ns in family_groups for n in ns)==list(range(1,90))
families={by[n]['id']:by[ns[0]]['id'] for ns in family_groups for n in ns}
cadpath=D+'review-continuity/advisory-packet-v2.json'; cad=read(cadpath)
reviews=[D+'review-breadth/advisory-packet-v1.json',D+'review-breadth/final-supplement-v1.json',D+'review-geometry/advisory-packet-v1.json',D+'review-publication/independent-runtime-review-v1.json',D+'review-publication/selected-records-review-v1.json',D+'review-publication/root-evidence-adoption-review-v1.json']
lanes=[D+'integral-history/advisory-packet-v1.json',D+'analytic/advisory-packet-v1.json',D+'geometry/packet-v1.json',H+'marking/advisory-packet-v1.json',H+'marking/elliptic-bridge-supplement-v2.json']
effspec=[
 ('integral/group/recorder source constructions',89,38,D+'integral-history/effort-ledger-v1.json'),
 ('analytic source constructions',90,32,D+'analytic/effort-v1.json'),
 ('geometric source constructions',83,32,D+'geometry/effort-ledger-v1.json'),
 ('root conic, Chow and elliptic construction',56,22,H+'marking/effort-v2.json'),
 ('fresh breadth independent reconstruction',24,0,D+'review-breadth/advisory-packet-v1.json'),
 ('fresh geometry independent reconstruction',22,0,D+'review-geometry/advisory-packet-v1.json'),
 ('runtime and trajectory evaluation',28,0,D+'runtime/effort-v2.json'),
 ('complete receiver continuity review',8,0,cadpath),
 ('fresh runtime/publication reconstruction',12,0,D+'review-publication/independent-runtime-review-v1.json'),
 ('historical TV current-view verification',8,0,H+'historical-qualification-admission-v1.json'),
 ('root mathematical adjudication and integration',16,0,H+'mathematical-adjudication-v1.md'),
 ('fresh blind benchmark mathematics',6,0,H+'blind-adjudication-v1.json')]
eff=[dict(lane=name,total=t,protected=p,evidence=pin(path),estimate='Root retrospective normalized substantive research and implementation estimate, not elapsed-time telemetry or independent samples. Excludes administrative serialization, pinning alone, unchanged replay and duplicate propagation.') for name,t,p,path in effspec]
assert sum(e['protected'] for e in eff)*4>=sum(e['total'] for e in eff)
conditioned=read(H+'conditioned-halo-v1.json')
halo=dict(authority='Fresh blind packet preceded conditioned sources; current fixed-receiver constructions and scoped obstructions retain broader benchmark gates.',blind_before_literature=True,clients=[c['client_id'] for c in conditioned['clients']],client_receipts={c['client_id']:c['conditioned_delta']+' Remaining: '+json.dumps(c['residual_after']) for c in conditioned['clients']},conditioned=[pin(H+'conditioned-halo-v1.json'),pin(D+'runtime/advisory-packet-v2.json')],hard_gates=15,hard_gates_closed=0,native_admissions=0)
src=read(cad['source_followups']['path']); prior=read(read(H+'execution-scope-v1.json')['complete_current_inputs']['source_followups']['path'])
added=src['additional_source_followups'][len(prior['additional_source_followups']):]
sourceids={r['id']:r['consumer_test_ordinals'][0] for r in added}
source_pairs=len(read(cad['source_consumer_probes']['path'])['rows'])
source=dict(literal_source_actions=46,additional_source_followups=len(src['additional_source_followups']),inherited_supplemental_prefix=len(prior['additional_source_followups']),new_supplemental_sources=list(sourceids),source_consumer_pairs=source_pairs,mirrors_read_only=True,authority='All46 literal and77 inherited supplemental sources and432 inherited consumer pairs persist. Append six actual new source mechanism identities; four aliases become explicit addenda. Current129 sources/489 consumer pairs retain exact source and receiver guards. No proximity or receipt count promotes claims.',phase_evidence=[pin(p) for p in lanes],orthogonal_surprise='Conic equations yield four independent primitive-six elliptic maps; fixed-catalog cohomological equality becomes Chow equality; original total-variation theorem is recovered without new proof credit; CM15 genuine H1 maps still have a zero exceptional switch; AF ordered K0 blocks extending the desired F2 action.')
contracts=read(H+'candidate-service-contracts-v1.json')
authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
j=dict(schema='Theory410PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,predecessor_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),record_count=89,new_checked_services=3,successor_test_count=89,first_work_number=cap['first_work_number'],new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,local_binding_independent_review=pin(D+'review-publication/selected-records-review-v1.json'),local_binding_completion_reason='Individual conic ideals, explicit normalized elliptic maps, fixed catalog Chow comparison and a uniform recorder become completed local inputs. No whole inherited compound predicate is closed:2299 pending bindings,131 historical completed inputs,562 facets,63 parents and5353 contexts persist with current qualified residuals.',mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),reviews=[pin(p) for p in reviews],lane_advisories=[pin(p) for p in lanes],families=families,family_count=len(family_groups),family_qualification='Conservative inherited shared-producer grouping of current mixed consumer records. These are not independent experiments; exact family review depth is retained. The grouping is revisable and does not freeze ontology.',work_groups=[dict(number=cap['first_work_number']+i,title=title,record_ids=[by[n]['id'] for n in ns]) for i,(title,ns) in enumerate(groups)],coordinates=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],{k:r[k] for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test','authority_class','automatic_promotions','full_parent_closed','native_composable']}] for r in rs],effort_rows=eff,source_context=source,source_growth_records=sourceids,source_growth_reason='Append exact consumed mechanisms and mandatory successor consumers, retain every historical identity and bound, and record aliases as addenda.',halo=halo,runtime_review=pin(D+'review-runtime/review-v1.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'),checked_service_authorities={s['id']:authority for s in contracts['services']},checked_service_publication_metadata=dict(inherited_services=241,new_services=3,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),optional_search_admission=None,historical_qualification_admission=pin(H+'historical-qualification-admission-v1.json'))
qualpath=cad['peer_proof_pin_qualification']['path']; j['peer_proof_pin_qualification']=pin(qualpath)
freeze(H+'publication-decisions-v1.json',j)
print('Root decisions:',len(family_groups),'shared-producer groups;',sum(e['protected'] for e in eff),'/',sum(e['total'] for e in eff),'protected substantive units')
