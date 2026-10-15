"""Stage419 administrative helpers only; never create419 or mutate global files."""
from pathlib import Path
from hashlib import sha256
import ast,difflib,json,re
R=next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir() and (p/'AGENTS.md').is_file())
E=Path(__file__).parent;S=E/'proposed-419-opening-v1'
rows=[];patches=[]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def exact(s,a,b,n=1):
 assert s.count(a)==n,(a,s.count(a),n);return s.replace(a,b)
def rootfix(s):return s.replace('R=Path(__file__).resolve().parents[3]',"R=next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir() and (p/'AGENTS.md').is_file())").replace('R = Path(__file__).resolve().parents[3]',"R = next(p for p in Path(__file__).resolve().parents if (p/'apoly').is_dir() and (p/'AGENTS.md').is_file())")
def emit(source,name,s):
 ast.parse(s);dest=S/name;dest.parent.mkdir(parents=True,exist_ok=True)
 assert not dest.exists() or dest.read_text()==s,'Sealed proposal differs; use a revision'
 dest.write_text(s);rows.append(dict(source=pin(source),staged=pin(dest),destination='campaign-code/theory419/publication-engineering/'+name))
 patches.append(''.join(difflib.unified_diff(source.read_text().splitlines(True),s.splitlines(True),fromfile=str(source.relative_to(R)),tofile=rows[-1]['destination'])))

# Shared identity functions remain exact copies, not renumbered historical claims.
for name in ('opening_completeness_v1.py','opening_count_partition_v1.py'):
 src=R/'campaign-code/theory417/publication-engineering'/name;emit(src,name,src.read_text())

# Same-active-goal baseline semantics come from417;418's new-batch transition
# is deliberately not reused.
src=R/'campaign-code/theory417/publication-engineering/prepare_baseline_advisory_v1.py';s=src.read_text()
s=re.sub(r'(Theory|theory)(416|417)(?=[^0-9]|$)',lambda m:m[1]+str(int(m[2])+2),s)
s=s.replace('[414,415,416,417]','[418,419,420,421,422]').replace('campaign_index=4,requested_campaign_count=4','campaign_index=2,requested_campaign_count=5').replace("pointer['campaign_index']==3","pointer['campaign_index']==1")
s=s.replace('campaign four of the same active goal','campaign two of the same active five-campaign goal').replace('campaign three of this batch','campaign one of this batch').replace('Same414–417 goal','Same418–422 goal')
needle=" need(goal['status']==prior['status']=='active' and all(goal[k]==prior[k] for k in ('threadId','createdAt','objective')),'Same active enclosing goal required')"
s=exact(s,needle,' validate_goal_transition(goal,prior)')
insert="""def validate_goal_transition(goal,prior):
 need(goal['status']==prior['status']=='active' and all(goal[k]==prior[k] for k in ('threadId','createdAt','objective')),'Same active enclosing goal required')
 need(all(str(n) in goal['objective'] for n in (418,422)),'Existing418–422 goal required')
 return True
"""
s=s.replace('def proposal(',insert+'def proposal(',1);emit(src,src.name,rootfix(s))

# Preserve417's complete identity inventory and idempotent append machinery,
# while selecting the actual418 final roles and retaining all54 discussion pairs.
src=R/'campaign-code/theory417/publication-engineering/prepare_opening_scope_v2.py';s=src.read_text()
s=re.sub(r'(Theory|theory)(416|417|418)(?=[^0-9]|$)',lambda m:m[1]+str(int(m[2])+2),s)
s=s.replace('[414, 415, 416, 417]','[418,419,420,421,422]').replace('[414,415,416,417]','[418,419,420,421,422]')
s=s.replace('],4,4)','],5,2)').replace('requested_campaign_count=4, campaign_index=4','requested_campaign_count=5, campaign_index=2').replace('campaign_index=4, batch_','campaign_index=2, batch_').replace('requested_campaign_count=4, campaign_scope','requested_campaign_count=5, campaign_scope')
s=s.replace("predecessor['campaign_index']==3","predecessor['campaign_index']==1").replace('enclosing_four_campaign_goal','enclosing_five_campaign_goal')
s=exact(s,'if 416 not in completed:completed.append(416)','if 418 not in completed:completed.append(418)')
s=exact(s,'assert completed==[414,415,416] and len(clean_receipts)==3','assert completed==[418] and len(clean_receipts)==1')
s=exact(s,'last_published_campaign=416','last_published_campaign=418')
s=exact(s,"    scope['service_metadata_maintenance_question'] = checked(inventory['complete_inputs']['current_public_execution_adoption'])['future_schema_question']","    # Preserve inherited schema questions; actual418 adoption has no invented future_schema_question.")
line=next(x for x in s.splitlines() if "scope['current_public_execution_input_qualification'] =" in x)
s=exact(s,line,"    scope['current_public_execution_input_qualification'] = dict(test_ordinal=87,completed_input=inventory['complete_inputs']['current_public_execution_adoption'],historical_installation_text_preserved=True,installation_replay_required=False,mathematical_execution_credit=0,source_execution_credit=0,qualification='Actual418 postactivation service/manual/native execution is a completed input. Continue each original runtime and mathematical interface; current standalone/registered/native boundaries remain separate. No broad original predicate is closed.')")
# Add the exact inherited discussion supplement to current complete inputs and
# verify all consumer identities before role construction.
needle="    refs['complete_literal_variants']=continuity['literal_variant_adjudications']"
replacement=needle+"""
    refs['discussion_supplement']=original['mandatory_discussion_supplement']
    refs['mandatory_discussion_consumer_results']=original['mandatory_discussion_consumer_results']
    discussions=checked(refs['discussion_supplement'])['commitments']
    expected={(q['persistent_question_id'],n) for q in discussions for n in q['consumer_test_ordinals']}
    observed=set()
    for t in original['tests']:
        for ref in t['mandatory_discussion_consumer_followups']:
            data=checked(ref['manifest']);node=data
            for key in ref['json_pointer'].strip('/').split('/'):node=node[int(key)] if isinstance(node,list) else node[key]
            assert node['consumer_test_ordinal']==t['ordinal']
            observed.add((node['persistent_question_id'],t['ordinal']))
    assert len(expected)==54 and len(discussions)==5 and observed==expected,'Inherited discussion consumer identities differ'
    assert set(original['mandatory_discussion_question_ids'])=={q['persistent_question_id'] for q in discussions}
"""
s=exact(s,needle,replacement)
s=exact(s,"        consumed_discussion_supplements=[], pending_discussion_supplements=[],","        consumed_discussion_supplements=[], pending_discussion_supplements=[],\n        inherited_mandatory_discussion_supplement=inventory['complete_inputs']['discussion_supplement'],\n        mandatory_discussion_question_ids=original['mandatory_discussion_question_ids'],")
emit(src,src.name,rootfix(s))

# Retain actual417 native identities; only administrative current-role paths move.
src=R/'campaign-code/theory418/publication-engineering/predecessor_invariants_v1.py';s=src.read_text()
s=s.replace("D='campaign-code/theory418/publication-engineering/'","D='campaign-code/theory419/publication-engineering/'")
s=s.replace("'campaign-code/theory417/root/official-","'campaign-code/theory418/root/official-").replace("'campaign-code/theory417/publication-engineering/official_commitment_check_v1.py'","'campaign-code/theory418/publication-engineering/official_commitment_check_v1.py'")
s=s.replace("schema='Theory418OperationalHelperInventory-v1'","schema='Theory419OperationalHelperInventory-v1'")
s=s.replace("'campaign-code/theory418/root/execution-scope-v1.json'","'campaign-code/theory419/root/execution-scope-v1.json'").replace("'campaign-code/theory418/executed-scope-v1.json'","'campaign-code/theory419/executed-scope-v1.json'").replace("'planning/after-theory418/scope-v1.json'","'planning/after-theory419/scope-v1.json'")
s=s.replace("str(R/'campaign-code/theory417/publication-prep')","str(R/'campaign-code/theory418/publication-prep')")
start=s.index('def verify_coverage_qualification(')
s=s[:start]+"""def verify_coverage_qualification(role,checked):
 # Actual418 has zero newly closed bindings; reconstruct occurrences instead
 # of carrying417's historical three-closure constants.
 q=checked(role['count_semantics_qualification'])
 need(q['qualified_coverage']==role['operative_coverage'] and q['qualified_helper']==role['actual_final_closure_implementation'],'Qualified coverage/helper differs')
 need(q['binding_completion_admission']==role['binding_completion_admission'] is None,'Actual418 whole-binding closure must be absent')
 old=checked(q['coverage']);new=checked(q['qualified_coverage'])
 scope=checked(role['opening_execution_scope'])
 sys.path.insert(0,str(R/'campaign-code/theory418/publication-engineering'))
 from finish_campaign_v7 import qualified_coverage_counts
 from compact_questions_v1 import context_inventory
 actual=qualified_coverage_counts(q,old,new,context_inventory(scope),checked(scope['operative_binding_view']),checked(role['local_debt_lifecycle']),None)
 need(actual['new_completed_bindings']==0 and actual['successor_pending_bindings']==2272 and actual['successor_completed_bindings']==158 and actual['historical_contexts']==5353,'Actual418 partition differs')
 return dict(original_coverage=q['coverage'],qualified_coverage=q['qualified_coverage'],exact_rows_preserved=True,derived_counts=actual)
"""
emit(src,src.name,rootfix(s))

src=R/'campaign-code/theory418/publication-engineering/verify_predecessor_v1.py';s=src.read_text()
s=s.replace('theory418/publication-engineering/predecessor-input-pins','theory419/publication-engineering/predecessor-input-pins').replace('theory418/root/predecessor-current-pointer','theory419/root/predecessor-current-pointer').replace('root_theory417_successor_test_portfolio','root_theory418_successor_test_portfolio').replace("schema='Theory418PredecessorCheck-v1'","schema='Theory419PredecessorCheck-v1'")
s=exact(s,"    need(checked(role['binding_completion_admission'])['root_adjudicated'] is True, 'Root completion admission required')","    need(role['binding_completion_admission'] is None and decision['new_whole_binding_closures']==0,'Actual418 exact zero-binding closure required')\n    need(decision['new_native_rules']==decision['new_native_interfaces']==0 and decision.get('native_composition_admission') is None,'Actual418 exact zero native addition required')\n    need(adoption['native_composition_admission'] is None,'Actual418 evidence adoption cannot add native authority')")
emit(src,src.name,rootfix(s))

# Capture still reads committed bytes and checks the actual pushed baseline.
src=R/'campaign-code/theory418/publication-engineering/capture_predecessor_v1.py';s=src.read_text()
s=s.replace('import gzip, json, subprocess','import argparse, gzip, json, subprocess')
s=re.sub(r'(Theory|theory)(417|418)(?=[^0-9]|$)',lambda m:m[1]+str(int(m[2])+1),s)
s=exact(s,"COMMIT='29ea7331d07a737bbf9f784f8464263b10a11704'","""ap=argparse.ArgumentParser();ap.add_argument('--repository-commit',required=True);ap.add_argument('--observation',required=True);args=ap.parse_args()
COMMIT=args.repository_commit
assert len(COMMIT)==40 and all(c in '0123456789abcdef' for c in COMMIT),'Explicit real committed predecessor required'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==COMMIT
assert subprocess.check_output(['git','rev-parse','@{upstream}'],cwd=R,text=True).strip()==COMMIT
observation=json.loads((R/args.observation).read_bytes())
assert observation['clean_at_campaign_baseline_inspection'] is True and observation['repository_commit']==observation['upstream_head']==observation['live_remote_head']==COMMIT
branch=subprocess.check_output(['git','symbolic-ref','--quiet','--short','HEAD'],cwd=R,text=True).strip()
remote=subprocess.check_output(['git','config','--get','branch.'+branch+'.remote'],cwd=R,text=True).strip()
merge=subprocess.check_output(['git','config','--get','branch.'+branch+'.merge'],cwd=R,text=True).strip()
assert remote and remote!='.' and merge.startswith('refs/heads/')
remote_rows=subprocess.check_output(['git','ls-remote','--exit-code',remote,merge],cwd=R,text=True).strip().splitlines()
assert len(remote_rows)==1 and remote_rows[0].split()==[COMMIT,merge],'Actual remote baseline differs'
""")
s=exact(s,"continuity_ref=next(r for r in decisions['reviews'] if r['path'].startswith('campaign-code/theory418/review-continuity/advisory-packet-'))","continuity_ref=pin('campaign-code/theory418/review-continuity/advisory-packet-v1.json')\nassert read(continuity_ref['path'])['root_selected']==rootroles['inputs']['selected_records'],'Explicit continuity proposal differs from actual root selection'")
s=s.replace(" 'actual_goal_completion':pointer['actual_goal_completion'],"," 'predecessor_active_goal':pointer['active_goal'],\n 'opening_execution_scope':pin('campaign-code/theory418/root/execution-scope-v1.json'),\n 'local_debt_lifecycle':rootroles['inputs']['local_debt_lifecycle'],")
s=s.replace("'effort_unit_qualification':pointer['current_effort_unit_qualification']","'effort_unit_qualification':pointer['protected_effort']")
s=exact(s,"assert checked(role['binding_completion_admission'])['root_adjudicated'] is True","assert role['binding_completion_admission'] is None and decisions['new_whole_binding_closures']==0")
s=exact(s,"assert adoption['native_composition_admission']==decisions['native_composition_admission']==role['native_principal_product_admission']","assert adoption['native_composition_admission'] is None and decisions.get('native_composition_admission') is None\nassert decisions['new_native_rules']==decisions['new_native_interfaces']==0\nassert checked(pointer['actual_clean_closure'])['campaign']==418 and checked(pointer['actual_clean_closure'])['clean_tree'] is True\nassert checked(pointer['current_validation'])['status']=='PASS-WITH-EXPLICIT-GUARDS'")
s=exact(s,"assert pointer['active_campaign']=='Theory418' and pointer['active_campaign_status']=='four-campaign-goal-complete'","assert pointer['active_campaign']=='Theory418' and pointer['active_campaign_status']=='actual-clean-closed'")
s=exact(s,"assert pointer['goal_complete'] is True and pointer['enclosing_goal_still_active'] is False","assert pointer['goal_complete'] is False and pointer['enclosing_goal_still_active'] is True")
s=exact(s,"assert checked(pointer['actual_goal_completion'])['goal']['status']=='complete'","assert checked(pointer['active_goal'])['goal']['status']=='active'")
s=exact(s,"assert pointer['authorized_campaigns']==[414,415,416,417] and pointer['campaign_index']==4","assert pointer['authorized_campaigns']==[418,419,420,421,422] and pointer['campaign_index']==1")
s=exact(s,'authorized_campaigns=[418,419,420,421,422],campaign_index=1,requested_campaign_count=5','authorized_campaigns=[418,419,420,421,422],campaign_index=2,requested_campaign_count=5')
s=exact(s,'predecessor_goal_complete=True,new_active_goal_required=True,same_active_enclosing_goal_required=False','predecessor_goal_complete=False,new_active_goal_required=False,same_active_enclosing_goal_required=True')
s=exact(s,"completed_predecessor_goal=pointer['actual_goal_completion']","predecessor_active_goal=pointer['active_goal']")
emit(src,src.name,rootfix(s))

manifest=dict(schema='Theory419OpeningHelperProposal-v1',status='STAGED-NOT-INSTALLED-NOT-OPENED',files=rows,root_adjudicated=False,automatic_promotions=0,source_execution_credit=0,mathematical_execution_credit=0,precondition='Root must finish418 cleanly, push it, record the actual clean/pushed baseline and inspect these adapters before any419 output or opening. No future commit is assumed.',same_active_goal=True,authorized_campaigns=[418,419,420,421,422],campaign_index=2,preserve_completed418=True,no_future_data_or_PASS_fabricated=True)
(E/'successor-opening-helper-proposal-v1.json').write_text(json.dumps(manifest,indent=2)+'\n')
(E/'successor-opening-helper-diff-v1.patch').write_text(''.join(patches))
print(json.dumps(dict(status=manifest['status'],helpers=len(rows),future_commit_assumed=False)))
