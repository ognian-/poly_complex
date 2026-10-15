"""Explicit419→420 opening adapter changes; never install or open420."""
from pathlib import Path
from hashlib import sha256
import ast,difflib,json
E=Path(__file__).resolve().parent.parent;D=Path(__file__).resolve().parent/'opening-helpers-v1';D.mkdir(exist_ok=True)
R=next(p for p in E.parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir())
changes=[]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def literal_edits(source,mapping):
 # Only whole enumerated string literals are changed; never numeral replacement.
 lines=source.splitlines(keepends=True);offsets=[0]
 for line in lines:offsets.append(offsets[-1]+len(line))
 replacements=[];seen=set()
 for n in ast.walk(ast.parse(source)):
  if isinstance(n,ast.Constant)and type(n.value)is str and n.value in mapping:
   start=offsets[n.lineno-1]+n.col_offset;end=offsets[n.end_lineno-1]+n.end_col_offset
   # AST columns count UTF8 bytes. Campaign literals here can contain Unicode;
   # derive each endpoint from its line's encoded prefix explicitly.
   start=offsets[n.lineno-1]+len(lines[n.lineno-1].encode()[:n.col_offset].decode())
   end=offsets[n.end_lineno-1]+len(lines[n.end_lineno-1].encode()[:n.end_col_offset].decode())
   replacements.append((start,end,repr(mapping[n.value])));seen.add(n.value)
 assert seen==set(mapping),('Unused literal edit',set(mapping)-seen)
 for start,end,value in sorted(replacements,reverse=True):source=source[:start]+value+source[end:]
 return source

def stage(name,mapping={},blocks=[]):
 src=E/name;old=src.read_text();new=literal_edits(old,mapping)
 for before,after,count in blocks:
  assert new.count(before)==count,(name,before,new.count(before),count)
  new=new.replace(before,after)
 ast.parse(new);target=D/name
 assert not target.exists()or target.read_text()==new,'Immutable stage differs'
 target.write_text(new)
 patch=''.join(difflib.unified_diff(old.splitlines(keepends=True),new.splitlines(keepends=True),fromfile=str(src.relative_to(R)),tofile='campaign-code/theory420/publication-engineering/'+name))
 (D/(name+'.patch')).write_text(patch)
 changes.append(dict(source=pin(src),proposed=pin(target),target='campaign-code/theory420/publication-engineering/'+name,whole_literal_edits=mapping,explicit_block_edits=[dict(before=b,after=a,occurrences=n)for b,a,n in blocks],byte_identical=old==new))

stage('opening_completeness_v1.py')
stage('opening_count_partition_v1.py')
stage('prepare_baseline_advisory_v1.py',{
 'Print a419 baseline proposal for campaign two of the same active five-campaign goal.':'Print a420 baseline proposal for campaign three of the same active five-campaign goal.',
 'campaign-code/theory419/publication-engineering/':'campaign-code/theory420/publication-engineering/',
 'Exact actual-clean-closed418 predecessor required':'Exact actual-clean-closed419 predecessor required',
 'Theory418':'Theory419','Theory419CampaignBaseline-v1':'Theory420CampaignBaseline-v1',
 'Actual clean418 predecessor pinned. Same418–422 goal active; root opens complete419 only after fresh frozen blind pass and complete continuity adoption.':'Actual clean419 predecessor pinned. Same418–422 goal active; root opens complete420 only after fresh frozen blind pass and complete continuity adoption.',
 'theory419-baseline.json':'theory420-baseline.json',
 'Immediate predecessor must be campaign one of this batch':'Immediate predecessor must be campaign two of this batch',
},[("pointer['campaign_index']==1","pointer['campaign_index']==2",1),('campaign_index=2,requested_campaign_count=5','campaign_index=3,requested_campaign_count=5',1)])
stage('verify_predecessor_v1.py',{
 'Read-only exact final418 role check; all expected counts come from its capture.':'Read-only exact final419 role check; all expected counts come from its capture.',
 'campaign-code/theory419/publication-engineering/predecessor-input-pins-v1.json':'campaign-code/theory420/publication-engineering/predecessor-input-pins-v1.json',
 'campaign-code/theory419/publication-engineering/predecessor-current-pointer-snapshot-v1.json':'campaign-code/theory420/publication-engineering/predecessor-current-pointer-snapshot-v1.json',
 'Actual418 exact zero-binding closure required':'Actual419 exact zero-binding closure required',
 'Actual418 exact zero native addition required':'Actual419 exact zero native addition required',
 'Actual418 evidence adoption cannot add native authority':'Actual419 zero-native admission key must remain absent',
 'Actual current418 successor portfolio differs':'Actual current419 successor portfolio differs',
 'Closed418 ledger prefix changed':'Closed419 ledger prefix changed',
 'Theory419PredecessorCheck-v1':'Theory420PredecessorCheck-v1',
 'Changed final418 input: ':'Changed final419 input: ',
 'root_theory418_successor_test_portfolio':'root_theory419_successor_test_portfolio',
 'Eight advisory roles plus root contract required':'Actual current runtime advisory roles plus root contract required',
},[("need(adoption['native_composition_admission'] is None,","need('native_composition_admission' not in adoption and 'native_composition_admission' not in decision,",1)])
stage('predecessor_invariants_v1.py',{
 'Read-only invariants for the exact final418 predecessor; no new checker.':'Read-only invariants for the exact final419 predecessor; no new checker.',
 'campaign-code/theory419/publication-engineering/':'campaign-code/theory420/publication-engineering/',
 'campaign-code/theory418/root/official-closure-check-v1.json':'campaign-code/theory419/root/official-closure-check-v1.json',
 'campaign-code/theory418/root/official-successor-check-v1.json':'campaign-code/theory419/root/official-successor-check-v1.json',
 'campaign-code/theory418/publication-engineering/official_commitment_check_v1.py':'campaign-code/theory419/publication-engineering/official_commitment_check_v1.py',
 'Actual418 whole-binding closure must be absent':'Actual419 whole-binding closure must be absent','Actual418 partition differs':'Actual419 partition differs',
 'Theory419OperationalHelperInventory-v1':'Theory420OperationalHelperInventory-v1',
 'Last separate outer freeze/provenance are416 historical inputs;418 actual results use the same sealed397v2 wrapper and 418 invocation shim. No missing418 outer freeze is invented.':'Last separate outer freeze/provenance are416 historical inputs;419 actual results use the same sealed397v2 wrapper and419 invocation shim. No missing419 outer freeze is invented.',
 'campaign-code/theory418/publication-prep':'campaign-code/theory419/publication-prep',
 'campaign-code/theory418/publication-engineering':'campaign-code/theory419/publication-engineering',
 'campaign-code/theory419/root/execution-scope-v1.json':'campaign-code/theory420/root/execution-scope-v1.json',
 'campaign-code/theory419/executed-scope-v1.json':'campaign-code/theory420/executed-scope-v1.json',
 'planning/after-theory419/scope-v1.json':'planning/after-theory420/scope-v1.json',
},[('# Actual418 has zero newly closed bindings; reconstruct occurrences instead\n # of carrying417\'s historical three-closure constants.','# Actual419 has zero newly closed bindings; reconstruct occurrences instead\n # of carrying earlier historical closure constants.',1)])

capture_map={
 'Capture committed Theory418 authority, preserving exact versioned roles.\n\nAdvisory outputs only. Campaign two continues the same active418–422 goal after actual closed418.\n':'Capture committed Theory419 authority, preserving exact versioned roles.\n\nAdvisory outputs only. Campaign three continues the same active418–422 goal after actual closed419.\n',
 'Frozen418 scope header retains opening418 source/discovery counts. Current419 opening derives all counts from actual418 final portfolio and exact consumers; no sealed header is rewritten.':'Frozen419 scope header retains opening419 source/discovery counts. Current420 opening derives all counts from actual419 final portfolio and exact consumers; no sealed header is rewritten.',
 'campaign-code/theory418/publication-engineering/predecessor-input-pins-v1.json':'campaign-code/theory419/publication-engineering/predecessor-input-pins-v1.json',
 'campaign-code/theory418/root/operative-successor-view-v1.json':'campaign-code/theory419/root/operative-successor-view-v1.json',
 'root_theory418_successor_test_portfolio':'root_theory419_successor_test_portfolio',
 'campaign-code/theory418/publication-engineering/finish_campaign_v7.py':'campaign-code/theory419/publication-engineering/finish_campaign_v7.py',
 'campaign-code/theory418/root/execution-scope-v1.json':'campaign-code/theory419/root/execution-scope-v1.json',
 'campaign-code/theory418/root/public-execution-adoption-v1.json':'campaign-code/theory419/root/public-execution-adoption-v1.json',
 'campaign-code/theory418/root/ledger-encoding-admission-v1.json':'campaign-code/theory419/root/ledger-encoding-admission-v1.json',
 'campaign-code/theory418/root/ledger-encoding-validation-v1.json':'campaign-code/theory419/root/ledger-encoding-validation-v1.json',
 'campaign-code/theory418/publication-engineering/compact_ledger_events_v1.py':'campaign-code/theory419/publication-engineering/compact_ledger_events_v1.py',
 'Theory418':'Theory419','Theory419ExactPredecessorInputs-v1':'Theory420ExactPredecessorInputs-v1',
 'The inherited415 noncyclic role map is historical provenance only. Current418 authority is root input-versions-v1, selected-records-input-v1, publication-decisions-v2, continuity-v1, producer-precedence-v1 and explicit current roles; no synthetic418 context role map is asserted.':'The inherited415 noncyclic role map is historical provenance only. Current419 authority comes from the exact published root-role map, contract-pinned publication decisions, explicit continuity advisory, producer precedence and current roles. No synthetic419 context role map is asserted.',
}
stage('capture_predecessor_v1.py',capture_map,[
 ("ap.add_argument('--observation',required=True);args=ap.parse_args()","ap.add_argument('--observation',required=True);ap.add_argument('--continuity-inputs',required=True);args=ap.parse_args()",1),
 ("readiness['campaign']==418 and readiness['successor_campaign']==419","readiness['campaign']==419 and readiness['successor_campaign']==420",1),
 ("decisions=read('campaign-code/theory418/root/publication-decisions-v2.json')\ncontinuity_ref=pin('campaign-code/theory418/review-continuity/advisory-packet-v1.json')","validation=checked(pointer['current_validation']);contract=checked(validation['publication_contract'])\ndecision_ref=contract['root_publication_decisions'];decisions=checked(decision_ref)\nassert args.continuity_inputs.startswith('campaign-code/theory419/review-continuity/advisory-packet-v') and '..' not in Path(args.continuity_inputs).parts\ncontinuity_ref=pin(args.continuity_inputs)",1),
 ("'publication_decisions':pin('campaign-code/theory418/root/publication-decisions-v2.json')","'publication_decisions':decision_ref",1),
 ("assert adoption['native_composition_admission'] is None and decisions.get('native_composition_admission') is None","assert 'native_composition_admission' not in adoption and 'native_composition_admission' not in decisions",1),
 ("checked(pointer['actual_clean_closure'])['campaign']==418","checked(pointer['actual_clean_closure'])['campaign']==419",1),
 ("pointer['campaign_index']==1","pointer['campaign_index']==2",1),
 ('campaign_index=2,requested_campaign_count=5','campaign_index=3,requested_campaign_count=5',1),
])

opening_map={
 'campaign-code/theory419/root/':'campaign-code/theory420/root/',
 'campaign-code/theory419/root/opening/':'campaign-code/theory420/root/opening/',
 'Opening outputs confined to419 root/inventory':'Opening outputs confined to420 root/inventory',
 'campaign-code/theory419/publication-engineering/predecessor-current-pointer-snapshot-v1.json':'campaign-code/theory420/publication-engineering/predecessor-current-pointer-snapshot-v1.json',
 'Theory419BlindRootAdjudication-v1':'Theory420BlindRootAdjudication-v1','Theory419SealedBlindAdvisory-v1':'Theory420SealedBlindAdvisory-v1',
 'historical_theory418_scope_header_counts':'historical_theory419_scope_header_counts','historical_theory418_context_projection':'historical_theory419_context_projection','historical_theory418_assignments':'historical_theory419_assignments',
 'campaign-code/theory418/publication-prep':'campaign-code/theory419/publication-prep',
 'campaign-code/theory419/blind/':'campaign-code/theory420/blind/','campaign-code/theory419/halo/blind/':'campaign-code/theory420/halo/blind/',
 'campaign-code/theory419/halo-blind/':'campaign-code/theory420/halo-blind/','campaign-code/theory419/blind-halo/':'campaign-code/theory420/blind-halo/',
 'campaign-code/theory418/publication-prep/compact_questions_v1.py':'campaign-code/theory419/publication-prep/compact_questions_v1.py',
 'Theory418':'Theory419','Theory419ProspectiveResearchContract-v1':'Theory420ProspectiveResearchContract-v1',
 '.research-frontier-current.theory419.tmp':'.research-frontier-current.theory420.tmp',
 'theory419-complete-execution-v1':'theory420-complete-execution-v1','Theory419':'Theory420',
 'Use the unchanged pinned Theory418 resolver; all original question cores, addenda and context occurrence indices remain unchanged.':'Use the unchanged pinned Theory419 resolver; all original question cores, addenda and context occurrence indices remain unchanged.',
 'Current execution portfolio and routing select every inherited test. Complete current inputs preserve all exact final418 source/discovery/literal consumers, completed clauses and qualification dependencies. Older snapshots remain historical; no synthetic discussion addendum.':'Current execution portfolio and routing select every inherited test. Complete current inputs preserve all exact final419 source/discovery/literal consumers, completed clauses and qualification dependencies. Older snapshots remain historical; no synthetic discussion addendum.',
 'Actual418 postactivation service/manual/native execution is a completed input. Continue each original runtime and mathematical interface; current standalone/registered/native boundaries remain separate. No broad original predicate is closed.':'Actual419 postactivation service/manual/native execution is a completed input. Continue each original runtime and mathematical interface; current standalone/registered/native boundaries remain separate. No broad original predicate is closed.',
 'Only the reconstructed Theory419 scheduling/count view is current. Frozen predecessor scope headers, historical routing rows and earlier projections remain historical inputs. Counts come from the actual complete successor portfolio and operative partition; original context payloads remain unchanged.':'Only the reconstructed Theory420 scheduling/count view is current. Frozen predecessor scope headers, historical routing rows and earlier projections remain historical inputs. Counts come from the actual complete successor portfolio and operative partition; original context payloads remain unchanged.',
 'Theory419 open with every inherited test and consumer; published atlas remains Theory418 until reviewed Theory419 publication.':'Theory420 open with every inherited test and consumer; published atlas remains Theory419 until reviewed Theory420 publication.',
 'theory419-baseline.json':'theory420-baseline.json',
 'campaign-code/theory419/publication-engineering/predecessor-input-pins-v1.json':'campaign-code/theory420/publication-engineering/predecessor-input-pins-v1.json',
 'campaign-code/theory419/publication-engineering/operational-helper-inventory-v1.json':'campaign-code/theory420/publication-engineering/operational-helper-inventory-v1.json',
 'Theory419OpeningHistoricalOwnerCurrentProducerRouting-v1':'Theory420OpeningHistoricalOwnerCurrentProducerRouting-v1',
 'Theory419CompleteOpeningInventory-v1':'Theory420CompleteOpeningInventory-v1','Theory419OpeningInventorySeal-v1':'Theory420OpeningInventorySeal-v1',
 'Theory419OpeningExecutionTestPortfolio-v1':'Theory420OpeningExecutionTestPortfolio-v1','Theory419OpeningRoutingAdjudication-v1':'Theory420OpeningRoutingAdjudication-v1',
 'Theory419OpeningQualification-v1':'Theory420OpeningQualification-v1','Theory419OpeningValidation-v1':'Theory420OpeningValidation-v1',
 'campaign-code/theory419/publication-engineering/prepare_opening_scope_v2.py':'campaign-code/theory420/publication-engineering/prepare_opening_scope_v2.py',
 'Theory419OpeningRoleView-v1':'Theory420OpeningRoleView-v1',
}
carry='''def inherited_discussion_union(scope):
    historical=copy.deepcopy(scope.get('historical_consumed_discussion_supplements',[]))
    current=copy.deepcopy(scope.get('consumed_discussion_supplements',[]))
    merged=[];seen={}
    for ref in historical+current:
        assert type(ref)is dict and set(ref)=={'path','bytes','sha256'}, 'Exact discussion pin required'
        if ref['path'] in seen:assert seen[ref['path']]==ref, 'Conflicting discussion history'
        else:seen[ref['path']]=ref;merged.append(copy.deepcopy(ref))
    return historical,current,merged


'''
stage('prepare_opening_scope_v2.py',opening_map,[
 ("([418,419,420,421,422],5,2)","([418,419,420,421,422],5,3)",2),
 ("predecessor['campaign_index']==1","predecessor['campaign_index']==2",1),
 ("contract['campaign']==419","contract['campaign']==420",1),
 ("Fraction(effort['protected_implementation_units'],effort['total_substantive_units'])>=Fraction(1,4)","Fraction(35,100)<=Fraction(effort['protected_implementation_units'],effort['total_substantive_units'])<=Fraction(40,100)",1),
 ("campaign=419,","campaign=420,",1),
 ('campaign_index=2,','campaign_index=3,',2),
 ('successor_campaign=420,','successor_campaign=421,',1),
 ('complete_theory419_opening_inventory=','complete_theory420_opening_inventory=',1),
 ("def main():\n",carry+"def main():\n",1),
 ("    scope.update(\n","    discussion_historical,discussion_current,discussion_union=inherited_discussion_union(scope)\n    scope.update(\n",1),
 ("historical_consumed_discussion_supplements=scope.get('consumed_discussion_supplements', []),","predecessor_historical_consumed_discussion_supplements=discussion_historical,\n        predecessor_current_consumed_discussion_supplements=discussion_current,\n        historical_consumed_discussion_supplements=discussion_union,",1),
 ('# Preserve inherited schema questions; actual418 adoption has no invented future_schema_question.','# Preserve inherited schema questions; actual419 adoption has no invented future_schema_question.',1),
 ('if 418 not in completed:completed.append(418)','if 419 not in completed:completed.append(419)',1),
 ('assert completed==[418] and len(clean_receipts)==1','assert completed==[418,419] and len(clean_receipts)==2',1),
 ('last_published_campaign=418,','last_published_campaign=419,',1),
 ('theory419_current_execution_scope=scope_ref, theory419_opening_qualification=qualification,','theory420_current_execution_scope=scope_ref, theory420_opening_qualification=qualification,',1),
])
manifest=dict(schema='Theory420MechanicalOpeningHelperStage-v1',root_adjudicated=False,automatic_promotions=0,actual420_opening_performed=False,baseline_assumed=False,mathematical_execution_credit=0,source_execution_credit=0,helpers=changes,limits='Seven opening helpers only. Root must inspect/install after actual clean419 capture; no fresh blind packet, scope or baseline is fabricated.')
p=D.parent/'opening-helper-stage-map-v1.json';b=(json.dumps(manifest,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps(dict(status='STAGED-ADVISORY-ONLY',helpers=len(changes),manifest=pin(p))))
