#!/usr/bin/env python3
"""Review actual root serialization in memory. Never apply authoritative outputs."""
from pathlib import Path
from fractions import Fraction
import copy,gzip,hashlib,importlib.util,json,sys,time
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
s=importlib.util.spec_from_file_location('preview_serializer',R/'campaign-code/theory398/publication-engineering/assemble_authorized_inputs_v1.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
p=m.Plan(selection_path=m.H+'selected-records-input-v2.json',continuity_inputs=m.C+'advisory-packet-v1.json',decisions_path=m.H+'publication-decisions-v1.json')
checks=[]
def need(ok,msg):
 if not ok:raise AssertionError(msg)
def record(name,ok):need(ok,name);checks.append(dict(name=name,status='PASS'))
def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
inputs=[p.pin(p.selected_path),p.pin(p.decisions_path),p.pin(p.continuity_inputs)]
print('Building actual root inputs',flush=True);m.prepare_inputs(p)
print('Building exact continuity',flush=True);m.prepare_continuity(p)
print('Building checked registry and source growth',flush=True);m.prepare_services(p)
print('Checking output fields',flush=True)
summary=p.summary();dec=p.read(p.decisions_path);sel=p.read(p.selected_path)['records'];byid={r['id']:r for r in sel};capture=p.capture
record('explicit-counts-and-no-native-or-whole-closure',dec['record_count']==75 and dec['new_checked_services']==2 and dec['successor_test_count']==75 and all(type(dec[k])is int and dec[k]==0 for k in ['new_native_rules','new_native_interfaces','new_whole_binding_closures','new_exact_local_discharges']))
record('37-conservative-idempotent-family-classes',len(set(dec['families'].values()))==37 and set(dec['families'])==set(byid) and all(dec['families'][v]==v for v in dec['families'].values()))
record('14-consecutive-work-groups-exact75recordpartition',[g['number']for g in dec['work_groups']]==list(range(42161,42175))and sorted(i for g in dec['work_groups']for i in g['record_ids'])==sorted(byid))
record('75-coordinate-statements-guards-match-current-selection',len(dec['coordinates'])==75 and all(spec=={k:byid[rid][k]for k in ['actual_receiver','guards','remaining_operand','statement']}for cid,rid,spec in dec['coordinates']))
eff=p.read(m.H+'paper-execution-effort-v1.json')
record('paper-floor-arithmetic151over434',Fraction(eff['protected_implementation_units'])==151 and Fraction(eff['total_substantive_units'])==434 and Fraction(eff['protected_fraction'])==Fraction(151,434)>Fraction(1,4))
record('four-clients-and15unchanged-hardgates',set(dec['halo']['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}and dec['halo']['hard_gates']==15 and dec['halo']['hard_gates_closed']==0)
# Compare parsed before/after coverage row values, permitting only explicit root adoption fields.
ad=p.read(p.continuity_path('complete_binding_supplement'));cov=p.read(m.H+'complete-receiver-coverage-v1.json');opening=p.read(p.read(m.D+'execution-scope-v1.json')['operative_binding_view']['path']);expected=set(map(tuple,opening['operative_pairs']))
record('actual-current2288-exactpairs555facets63parents',len(cov['rows'])==len({(r['commitment_id'],r['facet_id'])for r in cov['rows']})==2288 and {(r['commitment_id'],r['facet_id'])for r in cov['rows']}==expected and len({r['facet_id']for r in cov['rows']})==555 and len({r['commitment_id']for r in cov['rows']})==63)
record('historical-index-gaps-and-current-index-distinct',{r['binding_index']for r in cov['rows']}==set(range(2290))-{195,1209}and all(r['current_array_index']==i for i,r in enumerate(cov['rows'])))
allowed={'adjudicated_by','root_substantive_attempt_adjudication_required','prospective_attempt_accepted','root_attempt_authority','root_mathematical_qualification'}
record('all2288-full-advisory-rows-preserved-except-root-adoption',all({k:v for k,v in a.items()if k not in allowed}=={k:v for k,v in b.items()if k not in allowed}for a,b in zip(ad['rows'],cov['rows'])))
record('all2288parents-and-facets-remain-open',all(r['broader_parent_closed']is False and r['facet_closed']is False and type(r['automatic_promotions'])is int and r['automatic_promotions']==0 for r in cov['rows']))
record('allreceiver-current-selection-pins-v2',cov['current_selected']==p.pin(p.selected_path))
life=p.read(m.H+'local-debt-lifecycle-v1.json');oldlife=p.prior('local_debt_lifecycle')
record('96-completed-input-prefix-unchanged',len(life['completed_bindings'])==96 and life['completed_bindings']==oldlife['completed_bindings'])
record('75-scoped-clauses-not-wholeclosures',life['new_completed_scoped_clauses']==75 and life['new_whole_binding_closures']==0 and life['new_exact_local_discharges']==[])
res=p.read(m.H+'root-residual-decisions-v1.json');record('75residualtargets-retain-root-guarded-operands',set(res['residual_targets'])==set(byid)and all(t['remaining_operand']==byid[rid]['remaining_operand']and t['next_action']==byid[rid]['next_exact_test']and t['full_parent_closed']is False for rid,t in res['residual_targets'].items()))
port=p.read(m.H+'successor-test-portfolio-v1.json');oldport=p.prior('successor_portfolio')
record('successor399-frozen-unopened75tests',port['successor_campaign']==399 and port['successor_opened']is False and len(port['tests'])==75)
record('all74-inherited-tests-carried',{t['id']for t in oldport['tests']}<={rid for t in port['tests']for rid in t['predecessor_test_ids']}and {n for t in port['tests']for n in t['inherited_original_ordinals']}==set(range(1,75)))
record('all75-currentrecords-consumed',{rid for t in port['tests']for rid in t['consumes_record_ids']}==set(byid))
oldsrc=p.read(oldport['source_followups']['path']);newsrc=p.read(port['source_followups']['path'])
record('46literal-sourceactions-and25supplemental-prefix-exact',newsrc['source_actions']==oldsrc['source_actions']and len(newsrc['source_actions'])==46 and newsrc['additional_source_followups'][:25]==oldsrc['additional_source_followups'])
record('two-new-sourceapplications-exactly-record75',len(newsrc['additional_source_followups'])==27 and dec['source_growth_records']=={'1212.4375-first-order-lumpability':75,'2609.21271v1-block-inversion':75})
growth=p.read(m.H+'source-growth-admission-v1.json');record('newsourcegrowth-targets-current-memory-and-successor',len(growth['accepted'])==2 and all(r['record_id']==sel[74]['id']and r['successor_test_id']==port['tests'][74]['id']for r in growth['accepted']))
reg=p.read('atlas-deltas/theory398/checked-source-services-v1.json');oldreg=p.read(capture['checked_service_prefix']['path']);runtime=p.read(dec['runtime_review']['path']);candidate=p.read(runtime['proposed_service_registry']['path'])
record('198-old-checked-service-records-bytewise-parsed-preserved',reg['services'][:198]==oldreg['services']and len(reg['services'])==200)
record('newcandidatecheckers-only-authority-field-changes',all(after==dict(before,authority=dec['checked_service_authorities'][before['id']])for before,after in zip(candidate['services'][198:],reg['services'][198:])))
record('newcheckers-separately-callable-no-native',all(s['native_source_port']is False and s['automatic_promotions']==0 and s['authority']==m.CURRENT_SERVICE_AUTHORITY for s in reg['services'][198:]))
record('fifth-scale-serviceuses-corrected-v2',[r for r in reg['services'][198:]if r['id']=='t398-five-scale-thorin-certificate'][0]['implementation']['path']=='campaign-code/theory398/root/five_scale_service_v2.py')
record('only-current-rootinputs-and-one-registry-output',all(q.startswith(m.H)and Path(q).parent==Path(m.H)or q=='atlas-deltas/theory398/checked-source-services-v1.json'for q in p.outputs))
record('allindividualplannedoutputs-under100000000',all(len(b)<100_000_000 for b in p.outputs.values()))
record('root-previewinputs-unchanged-through-review',inputs==[p.pin(p.selected_path),p.pin(p.decisions_path),p.pin(p.continuity_inputs)])
# Root's independently launched exact same engine must produce this same output manifest.
root_preview=Path('/tmp/theory398-authorized-preview.json')
comparison='not yet available'
if root_preview.exists()and root_preview.stat().st_size:
 other=json.loads(root_preview.read_text());record('independent-plan-equals-root-preview-summary',other==summary);comparison='exact parsed summary equality'
(D/'actual-preview-summary-v1.json').write_text(json.dumps(summary,indent=2)+'\n')
out=dict(schema='Theory398ActualAuthorizedPreviewIntegrityReview-v1',status='PASS-ADVISORY',automatic_promotions=0,authoritative_writes_performed=False,root_apply_performed=False,source_inputs=inputs,preview_summary=pin(str((D/'actual-preview-summary-v1.json').relative_to(R))),root_preview_comparison=comparison,output_count=len(p.outputs),total_planned_bytes=sum(map(len,p.outputs.values())),largest_outputs=sorted([p.pin(q)for q in p.outputs],key=lambda r:r['bytes'],reverse=True)[:5],checks=checks,authority='Exact serialization, guard and continuity preservation review. Root remains sole authority; no public activation or whole-parent completion performed.')
(D/'actual-preview-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items()if k not in ['checks','largest_outputs']},indent=2));print('checks',len(checks))
