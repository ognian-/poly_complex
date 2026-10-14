"""Serialize root's current mathematical publication and source decisions."""
import hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D='campaign-code/theory406/';H=D+'root/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,'Frozen output '+p
 else:f.write_bytes(b)
rs=read(H+'selected-records-input-v1.json')['records'];by={r['ordinal']:r for r in rs};cap=read(D+'publication-engineering/opening-capture-advisory-v1.json')
groups=[
 ('Work2 H5, invariant integral fillers and the exact cable domain',[1,37,54,55]),
 ('Original killdisk diagonals, geometric cochains and elliptic comparison',[2,3,7,16,38,46,60,83]),
 ('Actual Q8 LHS collapse and finite representation obstructions',[4,25,67,73]),
 ('Higher signed integral syzygies and the monodromy filtration',[5,39]),
 ('Literal seven-rule recorder and retained physical obstructions',[6,36,40,44,49,53,63,65]),
 ('Thorin full-law identification and same-path CIR clocks',[8,11,13,14,30,41]),
 ('Certified original endpoint periods and retained branch comparison',[52,84,85]),
 ('Actual NPT improvements, fixed encodings and moving metric cores',[9,10,28,45,58,59,62,64,66,70]),
 ('Sharp initial entropy production and repaired AF expectations',[12,34,35,71,74]),
 ('Source recorder composition and positive integral DPP obstruction',[56,61,72,75]),
 ('Actual A5 de Rham, conductor Ext and crystalline comparison',[15,21,22,31,42,51]),
 ('CM15 divisor algebra, quadratic CM19 donor and changed cubic exclusion',[17,18,19,68]),
 ('Moment translation flux and Hamiltonian receiver obstruction',[20]),
 ('Conic Jacobian, original anti8 divisors and retained historical sign',[23,29,76,78,88]),
 ('Chow-equal torsion twists and the same-object deformation frontier',[24,32,33,80,81,86]),
 ('Ordinary W4 annihilation and semiperfect derived cotangent',[26,27,48]),
 ('Actual J7 isogenies, norm63 map and CM11 torsion detectors',[43,47,50,57,69]),
 ('Localized octic excess and exceptional strict-transform charts',[77,79]),
 ('Special-fibre rank14 lines and guarded runtime routing',[82,87]),
 ('Original anti8 class-to-equations constructor and compact successor',[89])]
assert sorted(n for _,ns in groups for n in ns)==list(range(1,90))
family_groups=[[1,54],[2,3,16,38,46,60],[4,73],[5],[6,36],[7],[8,11,30,65],[9,45],[10,34,62,64,71,74],[12,59],[13,14,41,49],[15,22,31,51],[17,68],[18],[19],[20,33],[21,86],[23,29,76,78,83,88,89],[24,32,80,81],[25,67],[26,27,48],[28,58,66],[35],[37,55,61],[39],[40,44,56,63,75],[42],[43,47,69],[50,57],[52,84,85],[53],[70],[72],[77,79],[82],[87]]
assert sorted(n for ns in family_groups for n in ns)==list(range(1,90))
families={by[n]['id']:by[ns[0]]['id']for ns in family_groups for n in ns}
reviews=[D+'review-integral/advisory-packet-v1.json',D+'review-analytic/advisory-packet-v1.json',D+'review-geometry/advisory-packet-v1.json',D+'review-marking/advisory-packet-v1.json',D+'review-runtime/advisory-v1.json',D+'review-publication/evidence-review-v1.json',D+'review-publication/current-selection-review-v1.json']
lanes=[D+'integral-history/advisory-packet-v1.json',D+'analytic/advisory-packet-v1.json',D+'geometry/advisory-packet-v1.json',H+'marking/proposed-records-v1.json']
effspec=[('integral/group/recorder actual source constructions',51,30,D+'integral-history/effort-ledger-v1.json'),('analytic actual source constructions',85,45,D+'analytic/effort-v1.json'),('geometric actual source constructions',32,17,D+'geometry/effort-ledger-v1.json'),('root actual original conic residue and ideal construction',62,32,H+'marking/effort-v1.json'),('fresh integral independent reconstruction',22,0,D+'review-integral/advisory-packet-v1.json'),('fresh analytic independent reconstruction',27,0,D+'review-analytic/effort-v1.json'),('fresh geometry independent reconstruction',24,0,D+'review-geometry/advisory-packet-v1.json'),('fresh marking independent reconstruction',25,0,D+'review-marking/advisory-packet-v1.json'),('runtime and exact trajectory policies',18,0,D+'review-runtime/effort-v1.json'),('complete receiver continuity review',8,0,D+'review-continuity/advisory-packet-v2.json'),('publication integrity and extension review',12,0,D+'review-publication/evidence-review-v1.json'),('root local mathematical adjudication',10,0,H+'mathematical-adjudication-v1.md'),('fresh blind benchmark mathematics',6,0,H+'blind-adjudication-v1.json')]
eff=[dict(lane=name,total=t,protected=p,evidence=pin(path),estimate='Root retrospective normalized substantive research/implementation units, not elapsed-time telemetry or independent samples. Excludes administration, reading alone, unchanged replay and duplicate propagation.')for name,t,p,path in effspec]
assert sum(e['protected']for e in eff)*4>=sum(e['total']for e in eff)
conditioned=read(H+'conditioned-halo-v1.json')
halo=dict(authority='Fresh blind packet precedes all conditioned source work. All four clients receive scoped operand/obstruction receipts; no broad gate is discharged.',blind_before_literature=True,clients=[c['client_id']for c in conditioned['clients']],client_receipts={c['client_id']:c['conditioned_delta']+' Remaining: '+json.dumps(c['residual_after'])for c in conditioned['clients']},conditioned=[pin(H+'conditioned-halo-v1.json'),pin(D+'review-runtime/conditioned-halo-v1.json')],hard_gates=15,hard_gates_closed=0,native_admissions=0)
sourceids={'villaflor-loyola-1812.03964v5-conic-periods':89}
source=dict(literal_source_actions=46,additional_source_followups=59,inherited_supplemental_prefix=58,new_supplemental_sources=list(sourceids),source_consumer_pairs=339,mirrors_read_only=True,authority='All46 literal and58 supplemental records and332 inherited consumer pairs preserved. Append the actual conic residue source with seven consumers. Keep the historical Plateau mislabel correction and new Thorin general-domain qualification. Written results, actual source execution, callable services and native realization remain distinct.',phase_evidence=[pin(p)for p in lanes],orthogonal_surprise='Actual anti8 equations; norm63 delta-annihilating map outside the old two-plane; Q8 LHS collapse; original seven-rule recorder; AF repair; nonzero Witt torsion with cotangentA[1]; inherited Eomega numerical erratum.')
contracts=read(H+'candidate-service-contracts-v1.json');authority='Root-adjudicated separately callable checked instance on the explicit receiver; retains valid partial outputs and all original guards. Not native composition or parent closure.'
j=dict(schema='Theory406PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,predecessor_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),record_count=89,new_checked_services=4,successor_test_count=89,first_work_number=cap['first_work_number'],new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,local_binding_independent_review=pin(D+'review-publication/local-binding-review-v2.json'),local_binding_completion_reason='Retain2302 pending literal pairs and128 completed inputs. The89 current scoped producers are inputs to the complete unfinished original questions; no compound literal predicate closes by shared-producer proximity.',mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),reviews=[pin(p)for p in reviews],lane_advisories=[pin(p)for p in lanes],families=families,family_count=len(family_groups),family_qualification='Conservative shared-producer quotient of mixed consumer rows, not independent experiments or permanent ontology; all96 conics are one family.',work_groups=[dict(number=cap['first_work_number']+i,title=title,record_ids=[by[n]['id']for n in ns])for i,(title,ns)in enumerate(groups)],coordinates=[['test'+str(r['ordinal'])+'-'+r['id'],r['id'],{k:r[k]for k in ['actual_receiver','statement','guards','remaining_operand','next_exact_test','authority_class','automatic_promotions','full_parent_closed','native_composable']}]for r in rs],effort_rows=eff,source_context=source,source_growth_records=sourceids,source_growth_reason='Append one actually executed residue theorem with seven consumer obligations; preserve all old source predicates and every new discovery. No native construction or closed source action is inferred.',halo=halo,runtime_review=pin(D+'review-runtime/review-v1.json'),candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'),checked_service_authorities={s['id']:authority for s in contracts['services']},checked_service_publication_metadata=dict(inherited_services=225,new_services=4,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),optional_search_admission=None)
freeze(H+'publication-decisions-v1.json',j)
print('Root publication decisions:',len(family_groups),'families;',sum(e['protected']for e in eff),'/',sum(e['total']for e in eff),'protected substantive units')
