"""Read-only structural suggestions from exact root-selected Theory399 records.

Only this advisory folder is writable; no executable root decision is created.
"""
from pathlib import Path
from hashlib import sha256
import json,ast
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
SELECT='campaign-code/theory399/root/selected-records-input-v4.json'
EXPECTED='e84e28a9284644445c662cfcd7cf5635eb6cf49cf7871b1134cd7d6a2fb5b0ef'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,value):
 p=D/name;assert not p.exists();p.write_text(json.dumps(value,indent=2,sort_keys=True,ensure_ascii=False)+'\n');return pin(p)
def main():
 sr=pin(SELECT);assert sr['sha256']==EXPECTED
 selected=read(SELECT);by={r['ordinal']:r for r in selected['records']};assert set(by)==set(range(1,76));rid=lambda n:by[n]['id']
 capturemap=read('campaign-code/theory399-402/engineering/captures-v2/theory399/capture-manifest-v1.json');capture=capturemap['outputs']['campaign-code/theory399/prep/predecessor-capture-v1.json']['preview'];cap=read(capture['path']);assert cap['first_work_number']==42175
 specs=[
 ('Work2 next full chamber, sector certificate and marked metric bifurcation',[1,54,55]),
 ('Integral linking diagonals, higher fillers and signed syzygies',[2,3,5,16,46,60]),
 ('Original Fox rows, arithmetic nerve coherence and guarded building transport',[4,25,37,38,39,58,73]),
 ('Initialized native histories, algebraic event boundaries and fold transport',[6,40,44,53,63]),
 ('Full marked cable energy, nonlinear jets and changed metric clocks',[7,36,52,56,61]),
 ('Six-scale Mellin fibres, source-law separation and bounded Gamma primitives',[8,13,14,30,41,49,65]),
 ('PF core and noise domains, qualified entropy and charged transfer clocks',[9,10,11,12,28,34,35,45,59,62]),
 ('Actual AF boundary state, separated block heat and buffered norm resolvents',[64,67,70,71,74]),
 ('Continuous Frobenius transition maps and singular completed coefficients',[26,27,48]),
 ('Full finite-field curve detectors, retained Chow torsion and slope barriers',[31,42,43,47,50,51,57,66,68,69]),
 ('Mixed-Hodge puncture torsion, exceptional CM donors and Schubert support',[15,17,18,19]),
 ('Reduced K3 correspondence, algebraic projector and compatible deformation',[23,24,29,32,33]),
 ('Hamiltonian product response, conductor collision and nearby cup guards',[20,21,22]),
 ('Minimal retained Work2 memory and conditional-projection chain obstruction',[72,75])]
 assert sorted(n for _,ns in specs for n in ns)==list(range(1,76))
 groups=[dict(number=42175+i,title=t,record_ids=[rid(n)for n in ns])for i,(t,ns)in enumerate(specs)]
 # Proposed conservative shared-carrier quotient, distinct from editorial works.
 # It is advisory and provides no training/generalization independence claim.
 family_groups=[[1,54,55],[2,16,46,60],[3,37,38,39],[4],[25],[73],[5],
  [6,8,11,40,49,65],[44],[7,52],[9],[10,12,28,58,59,67],[34,62,70],
  [13,41],[14],[15],[17],[18],[19],[20],[21],[22],[23,24,29,32,33],
  [26,27,48],[30,36],[31],[35],[42],[43,50,51,57,66,68,69],[45],[47],
  [53,63],[56,61,72,75],[64,71,74]]
 assert sorted(n for ns in family_groups for n in ns)==list(range(1,76))
 grouping=save('proposed-grouping-v4.json',dict(schema='Theory399AdvisoryWorkGrouping-v1',root_adjudicated=False,automatic_promotions=0,selected=sr,first_work_number=42175,last_work_number=42188,work_groups=groups,ordinal_groups=[dict(number=g['number'],ordinals=ns)for g,(_,ns)in zip(groups,specs)],families={rid(n):rid(ns[0])for ns in family_groups for n in ns},family_groups=family_groups,family_count=len(family_groups),family_authority='Conservative suggested shared-carrier quotient for root review, not an assertion of statistically independent training families. Multiple-observer records remain single records; all original evidence and receiver guards remain attached.',coordinates=[['test'+str(n)+'-'+rid(n),rid(n),{k:by[n][k]for k in ['actual_receiver','statement','guards','remaining_operand']}]for n in range(1,76)]))
 contracts=read('campaign-code/theory399/root/candidate-service-contracts-v1.json');authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
 metadata=dict(inherited_services=200,new_services=5,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES')
 candidate=dict(schema='Theory399PublicationDecisions-v1',automatic_promotions=0,predecessor_capture=capture,record_count=75,new_checked_services=5,first_work_number=42175,new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,new_whole_binding_closures=0,mathematical_adjudication=pin('campaign-code/theory399/root/mathematical-adjudication-v4.md'),candidate_service_contracts=pin('campaign-code/theory399/root/candidate-service-contracts-v1.json'),work_groups=groups,families={rid(n):rid(ns[0])for ns in family_groups for n in ns},coordinates=read(grouping['path'])['coordinates'],reviews=selected['fresh_reviews'],checked_service_publication_metadata=metadata,checked_service_authorities={s['id']:authority for s in contracts['services']},local_binding_completion_reason='All2288 inherited pending literal pairs and555 facets remain pending;96 historical completed inputs remain exact. Current75 scoped results and five checked services supply producers and bounded obstructions without independently satisfying any full remaining compound predicate. All63 broader parents and15 benchmark hard gates remain open; retain current operands and next tests.')
 missing=dict(root_adjudicated='Root alone chooses true after adopting the exact decisions.',continuity_authority='Pin the root versioned continuity-authority-vN.md accepting exact final advisory and zero whole-binding closures.',successor_test_count='Use the exact final continuity successor portfolio length; do not infer75 from the current record count.',lane_advisories='Pin actual primary geometry/analytic/integral-history, AF, fresh surprise, continuity and runtime packets chosen by root; retain every source/review qualification.',effort_rows='Actual retrospective substantive total/protected rows and evidence; sum protected/total≥1/4. No inherited or speculative budget, duplicated consumer credit or operational serialization credit.',source_context='46 literal actions; inherited_supplemental_prefix27; final additional_source_followups count and new IDs exactly from continuity; actual phase_evidence/source_packets and source association≠execution.',halo='All four exact client IDs, actual fresh blind/conditioned receipts, captured hard_gates15, hard_gates_closed0; do not substitute runtime native abstention for mathematical halo review.',runtime_review='Pin installed review-runtime/review-v1.json after exact documentary copy/review.',source_growth_records='Map exactly each source ID appended after the old27 prefix to a selected ordinal whose same-ordinal successor consumes that selected record; empty mapping if no source additions.',source_growth_reason='Current actual source applications and retained hypotheses; use a no-growth reason if no new sources appended.')
 save('decision-field-guide-v4.json',dict(schema='Theory399AdvisoryPublicationDecisionGuide-v1',root_adjudicated=False,automatic_promotions=0,selected=sr,grouping=grouping,not_an_executable_root_decision=True,resolved_field_candidates=candidate,root_required_fields=missing,binding_completion_admission='Omit or null for zero closures; existing validate_admission rejects a non-null completion admission with zero closures.',authority_note='Nested proposed publication metadata are exact required future field values, not current admissions. Only root may adopt these values into its versioned decision file.'))
 consumers=['campaign-code/theory399/publication-engineering/assemble_authorized_inputs_v1.py','campaign-code/theory399/publication-prep/run_publication_v16.py','campaign-code/theory399/publication-prep/preflight_v6.py','campaign-code/theory399/publication-engineering/finish_campaign_v7.py','campaign-code/theory399/closure-extension/whole_binding_closure_v1.py']
 save('structural-validation-v4.json',dict(schema='Theory399PublicationFollowupStructuralCheck-v1',status='PASS-ADVISORY',automatic_promotions=0,selected=sr,consumers=[pin(p)for p in consumers],complete_record_partition=True,unique_record_count=75,consecutive_work_numbers=list(range(42175,42189)),coordinate_count=75,coordinates_retain_exact_selected_values=True,family_partition_count=len(family_groups),family_representatives_are_selected=True,actual_capture_first_work=cap['first_work_number'],mathematical_admission_performed=False,passed_runtime_controls_repeated=False))
 print('PASS advisory grouping:75 records,14 works42175–42188,',len(family_groups),'suggested conservative families; root decisions remain incomplete by design')
if __name__=='__main__':main()
