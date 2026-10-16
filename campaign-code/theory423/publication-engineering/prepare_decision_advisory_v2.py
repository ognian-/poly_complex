"""Propose explicit publication decisions from actual current root inputs.

No root or global writes. Coordinates copy exact admitted rows. Work grouping
and labels are editorial proposals, and all scientific authority remains in
the root mathematical adjudication and named independent reviews.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import argparse,json
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
D='campaign-code/theory423/';H=D+'root/';E=D+'publication-engineering/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def check(r):assert pin(r['path'])=={k:r[k] for k in ('path','bytes','sha256')}
def save(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 assert not f.exists() or f.read_bytes()==b,'Use an appended revision'
 f.write_bytes(b);return pin(p)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--revision',type=int,default=2);ap.add_argument('--selected',default=H+'selected-records-input-v1.json');ap.add_argument('--continuity',default=D+'review-continuity/advisory-packet-v1.json');ap.add_argument('--independent-continuity',default=D+'review-publication/independent-assembly-validation-v1.json');ap.add_argument('--registry',default=D+'runtime/proposed-service-registry-v1.json');ap.add_argument('--runtime-advisory',default=D+'runtime/advisory-v1.json');ap.add_argument('--precedence',default=H+'current-producer-precedence-v1.json');ap.add_argument('--effort',default=H+'research-effort-final-v1.json');ap.add_argument('--independent-review-packet',required=True);ap.add_argument('--local-binding-independent-review',required=True);a=ap.parse_args()
 selected_path=a.selected;selected=read(selected_path);rows=selected['records'];by={r['ordinal']:r for r in rows}
 assert selected['root_adjudicated'] is True and selected['automatic_promotions']==0 and len(by)==len(rows)
 support=read(H+'publication-support-v1.json');capture_ref=support['capture'];check(capture_ref);capture=read(capture_ref['path'])
 cont_path=a.continuity;cont=read(cont_path)
 assert cont['root_selected']==pin(selected_path) and cont['status']=='PASS-ADVISORY'
 indep_path=a.independent_continuity;indep=read(indep_path)
 assert indep['schema']=='Theory423IndependentPublicationAssemblyValidation-v1' and indep['status']=='PASS-ADVISORY' and indep['continuity_advisory']==pin(cont_path) and indep['selected_records']==pin(selected_path) and indep['independent_of_primary'] is True
 independent_packet=read(a.independent_review_packet);assert independent_packet['status']=='PASS-ADVISORY' and independent_packet['reviewed_packet']==pin(cont_path) and independent_packet['selected_records']==pin(selected_path)
 local_review=read(a.local_binding_independent_review);assert local_review['schema']=='Theory423IndependentExactBindingReview-v1' and local_review['status']=='PASS-ADVISORY' and local_review['selected_records']==pin(selected_path) and local_review['independent_of_primary'] is True and local_review['automatic_promotions']==0
 assert local_review['new_whole_binding_closures']==cont['new_whole_binding_closures'] and local_review['accepted_bindings']==[] and local_review['broad_parent_closures']==0
 adoption_path=H+'publication-evidence-adoption-v1.json';adoption=read(adoption_path);roles=adoption['roles']
 assert adoption['root_adjudicated'] is True
 for ref in roles.values():check(ref)
 services=read(roles['root_contracts']['path'])['services'];reviewed=read(roles['reviewed_contracts']['path'])['services'];assert services==reviewed
 registry=read(a.registry);old_registry=read(capture['checked_service_prefix']['path']);old_services=old_registry['services']
 assert registry['services']==old_services+services and len(old_services)==capture['previous_checked_service_count']
 titles={
  'integral-history':'Integral lower contraction, polarized divisor, Work2 chamber and building boundary',
  'analytic':'Normal-state entropy, actual Haar periods, positive ports and rational Gamma kernels',
  'geometry':'Higher moment coherence, exact syzygies, conic fields and geometric descent guards',
  'root-octic':'Selected octic boundary equations, stable tails, cycle multiplicities and monodromy',
  'root-marking':'Actual C49 closed cycles, certified periods, integral intersections and marking frontiers',
  'runtime':'Five guarded services and current receiver-aware trajectory evaluation'}
 first=capture['first_work_number']
 works=[dict(number=first+i,title=title,record_ids=[r['id'] for r in rows if r['lane']==lane])for i,(lane,title)in enumerate(titles.items())]
 assert all(w['record_ids'] for w in works) and sorted(x for w in works for x in w['record_ids'])==sorted(r['id']for r in rows)
 coordinate_labels=[('work2-current-chamber',1),('octic-selected-boundary-cycle',77),('ns-closed-geometric-periods',89),('mixed-syzygies-and-conic-marking',76),('cubic-flat-equation-family',19),('original-crystalline-actions',15),('normal-state-entropy',45),('guarded-runtime-authority',87)]
 coordinates=[[label,by[n]['id'],dict(actual_receiver=by[n]['actual_receiver'],current_statement=by[n]['statement'],remaining_operand=by[n]['remaining_operand'],native_composable=False)]for label,n in coordinate_labels]
 family_ref=cont['current_family_quotient'];check(family_ref);fam=read(family_ref['path']);families=fam['root_decision_fields']['record_family_quotient']
 assert families==fam['families'] and set(families)=={r['id'] for r in rows} and set(families.values())<=set(families)
 assert len(set(families.values()))==fam['component_count']==fam['root_decision_fields']['family_quotient_count']
 reviews=cont['operative_reviews']+[pin(indep_path),pin(a.independent_review_packet),pin(a.local_binding_independent_review)]
 reviews=list({r['path']:r for r in reviews}.values())
 lanes=[pin(D+p)for p in ['analytic/advisory-v1.json','integral-history/advisory-v1.json','geometry/advisory-packet-v1.json',a.runtime_advisory[len(D):]]]+[pin(H+'mathematical-adjudication-v1.md')]
 for ref in reviews+lanes:check(ref)
 effort_path=a.effort;audit=read(effort_path)
 assert audit['schema']=='Theory423RootFinalResearchEffortAudit-v1' and audit['status']=='PASS' and audit['root_adjudicated']is True
 effort=audit['rows'];total=sum(Fraction(str(r['total']))for r in effort);protected=sum(Fraction(str(r['protected']))for r in effort)
 assert total==Fraction(audit['total']) and protected==Fraction(audit['protected']) and protected/total==Fraction(audit['protected_fraction'])>=Fraction(1,4)
 for row in effort:check(row['evidence'])
 source_ref=cont['source_followups'];check(source_ref);sources=read(source_ref['path'])
 previous_portfolio=read(capture['predecessor_root_inputs']['successor_portfolio']['path']);previous_source_ref=previous_portfolio['source_followups'];check(previous_source_ref);previous_sources=read(previous_source_ref['path'])
 old_suffix=previous_sources['additional_source_followups'];assert sources['additional_source_followups'][:len(old_suffix)]==old_suffix and sources['source_actions']==previous_sources['source_actions']
 added=sources['additional_source_followups'][len(old_suffix):];growth={r['id']:r['consumer_test_ordinals'][0]for r in added}
 halo_path=H+'conditioned-halo-v1.json';halo_packet=read(halo_path)
 assert halo_packet['root_adjudicated']is True and halo_packet['hard_gates_closed']==0
 halo=dict(clients=halo_packet['clients'],hard_gates=halo_packet['hard_gates'],hard_gates_closed=0,blind_before_literature=halo_packet['blind_before_literature'],blind_exposure_qualification=halo_packet['blind_exposure_qualification'],conditioned_evidence=pin(halo_path),client_receipts=halo_packet,authority=halo_packet['authority'])
 historical_path=H+'historical-qualification-admission-v1.json'
 historical_ref=pin(historical_path) if (R/historical_path).exists() else dict(required_root_path=historical_path,engineering_proposal=pin(E+'historical-qualification-admission-proposal-v1.json'))
 current_authority='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
 d=dict(schema='Theory423PublicationDecisions-v1',root_adjudicated=False,root_adjudication_required=True,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,draft_status='ADVISORY-ROOT-REVIEW-REQUIRED',predecessor_capture=capture_ref,publication_evidence_adoption=pin(adoption_path),mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),continuity_authority=pin(H+'continuity-authority-v1.md'),continuity_independent_validation=pin(indep_path),continuity_advisory=pin(cont_path),successor_primary_frontier=pin(H+'successor-primary-frontier-v1.txt'),record_count=len(rows),successor_test_count=cont['successor_tests'],first_work_number=first,work_groups=works,work_grouping='Six coherent producer-lane work records; all current fine-grain evidence rows remain individually addressable.',coordinates=coordinates,families=families,family_count=fam['component_count'],family_quotient_evidence=family_ref,family_qualification='Conservative connected shared-provenance components of the actual current selected records; full argument catalog retained. These components are not independent experiments, discoveries or trajectory effective sample size.',reviews=reviews,lane_advisories=lanes,current_producer_precedence=pin(a.precedence),new_checked_services=len(services),new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=cont['new_whole_binding_closures'],new_exact_local_discharges=cont['new_exact_local_discharges'],binding_completion_admission=cont['binding_completion_admission'],local_binding_independent_review=pin(a.local_binding_independent_review),local_binding_completion_reason='All original compound predicates remain pending; inherited completed inputs and historical contexts remain. Current completed local operands are carried with their exact guards without closing broader parents.',runtime_review=roles['runtime'],candidate_service_contracts=roles['root_contracts'],checked_service_authorities={r['id']:current_authority for r in services},checked_service_publication_metadata=dict(inherited_services=len(old_services),new_services=len(services),previous_registry=capture['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),optional_search_admission=None,historical_qualification_admission=historical_ref,effort_unit=audit['unit'],effort_rows=effort,effort_audit=pin(effort_path),halo=halo,source_growth_records=growth,source_growth_reason='The actual append-only current source suffix determines new canonical identities. Reused sources and new consumer applications retain their canonical identity and do not imply additional source implementation credit.',source_context=dict(literal_source_actions=len(sources['source_actions']),inherited_supplemental_prefix=len(old_suffix),additional_source_followups=len(sources['additional_source_followups']),new_supplemental_sources=list(growth),identity_qualification=cont['source_identity_merge_audit'],phase_evidence=lanes+reviews,mirrors_read_only=True,authority='All inherited source identities and consumer applications are preserved by exact continuity pins; written results, separately callable checked instances and native composition retain separate authority.',orthogonal_surprise=halo_packet['orthogonal_surprise']),publication_outline='Current scoped results, repaired separately callable services, and the complete unopened Theory424 frontier. All broad benchmark gates and remaining original receiver obligations retain their guards.')
 assert d['new_whole_binding_closures']==d['new_exact_local_discharges']==0
 decision=save(E+f'publication-decisions-advisory-v{a.revision}.json',d)
 validation=dict(schema='Theory423PublicationDecisionProposalValidation-v1',status='PASS-ADVISORY-STRUCTURE',root_adjudicated=False,automatic_promotions=0,decisions=decision,selected_records=pin(selected_path),continuity=pin(cont_path),independent_continuity=pin(indep_path),record_count=len(rows),work_count=len(works),work_record_counts=[len(w['record_ids'])for w in works],coordinate_count=len(coordinates),family_count=fam['component_count'],new_checked_services=len(services),old_checked_services=len(old_services),final_checked_services=len(registry['services']),new_source_identities=len(growth),current_counts=independent_packet['counts'],effort_total=str(total),effort_protected=str(protected),effort_fraction=str(protected/total),pending_root_admissions=[] if 'path'in historical_ref else [historical_path],full_operational_preview_required_after_root_adoption=True,mathematical_execution_credit=0,source_execution_credit=0,authoritative_paths_written=[])
 report=save(E+f'publication-decisions-advisory-validation-v{a.revision}.json',validation)
 print(json.dumps(dict(proposal=decision,validation=report,pending_root_admissions=validation['pending_root_admissions']),indent=2))
if __name__=='__main__':main()
