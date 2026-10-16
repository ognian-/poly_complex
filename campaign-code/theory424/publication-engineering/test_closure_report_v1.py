"""Current closure metadata and source/discovery guards, without publication."""
from pathlib import Path
from hashlib import sha256
import ast, copy, json, re, sys
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
E=Path(__file__).parent; P=E.parent/'publication-prep'
sys.path.insert(0,str(P)); cases=[]
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def reject(label,fn):
 try:fn()
 except (ValueError,AssertionError):cases.append(label)
 else:raise AssertionError('Hostile accepted: '+label)
def pure(path,names,ns):
 tree=ast.parse(path.read_text());nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
 assert {n.name for n in nodes}==names
 exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),ns);return ns
def main():
 closure=pure(E/'finish_campaign_v9.py',{'need','zero','trajectory_report_fields','final_state_assertions','merge_final_report'},dict(C=424,NEXT=425,re=re))
 result=dict(status='PASS',automatic_promotions=0,canonical_records=14)
 projected=closure['trajectory_report_fields'](result)
 assert projected['trajectory_check_result'] is result and 'status' not in projected and 'automatic_promotions' not in projected
 for label,change in [('failed-trajectory',{'status':'FAIL'}),('boolean-promotion',{'automatic_promotions':False}),('floating-promotion',{'automatic_promotions':0.0}),('reserved-key',{'trajectory_check_result':{}})]:
  reject(label,lambda change=change:closure['trajectory_report_fields'](dict(result,**change)))
 flags=['clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor']
 state=dict(campaign=424,successor_campaign=425,automatic_promotions=0,head='a'*40,upstream_head='a'*40,remote_head='a'*40,**{k:True for k in flags})
 final=closure['final_state_assertions'](state)
 assert final['campaign_scope_achieved'] and not final['goal_scope_achieved'] and not final['eligible_for_tool_goal_completion'] and final['enclosing_goal_completion_requires_aggregate_review']
 reject('report-shadow',lambda:closure['merge_final_report'](state,final,campaign=424))
 from current_frontier_fields_v1 import current_frontier_fields
 docs={
  'selected':dict(root_adjudicated=True,automatic_promotions=0,records=[dict(id='current',ordinal=1)]),
  'portfolio':dict(root_adjudicated=True,automatic_promotions=0,tests=[dict(ordinal=1,consumes_record_ids=['current'])]),
  'oldportfolio':{},'sources':dict(source_actions=[dict(source_action_ordinal=0)],additional_source_followups=[dict(id='old'),dict(id='new')]),
  'oldsources':dict(source_actions=[dict(source_action_ordinal=0)],additional_source_followups=[dict(id='old')]),
  'probes':dict(rows=[dict(source_kind=k,source_id=s,consumer_test_ordinal=1)for k,s in [('literal',0),('supplemental','old'),('supplemental','new')]]),
  'discoveries':dict(questions=[dict(id='q',tests=[1],mandatory_successor_consumers=True,declared_primary_next_questions_by_consumer={'1':{}})]),
  'oldprobes':dict(rows=[dict(source_kind='literal',source_id=0,consumer_test_ordinal=1)]),'olddiscoveries':dict(questions=[dict(id='q',tests=[1])]),'pointer':{},'backlog':{}}
 def ref(p):return dict(path=p,bytes=1,sha256=sha256(p.encode()).hexdigest())
 docs['portfolio'].update(source_followups=ref('sources'),source_consumer_probes=ref('probes'),new_discovery_handoff=ref('discoveries'))
 docs['oldportfolio'].update(source_followups=ref('oldsources'),new_discovery_handoff=ref('olddiscoveries'),source_consumer_probes=ref('oldprobes'))
 docs['pointer']['complete_new_discovery_frontier']=ref('backlog')
 capture=dict(predecessor_root_inputs=dict(successor_portfolio=ref('oldportfolio')),predecessor_pointer=ref('pointer'))
 def run(data):return current_frontier_fields(capture,ref('portfolio'),ref('selected'),data.__getitem__,ref)
 view=run(docs);assert view['current_source_identity_counts']['appended_supplemental']==1 and view['current_discovery_counts']['current_groups']==1
 mutations=[('source-prefix-change',lambda d:d['sources']['additional_source_followups'][0].update(id='rewritten')),('source-unmapped',lambda d:d['probes']['rows'].pop()),('duplicate-source-consumer',lambda d:d['probes']['rows'].append(copy.deepcopy(d['probes']['rows'][0]))),('lost-discovery',lambda d:d['discoveries']['questions'].clear()),('lost-discovery-consumer',lambda d:d['discoveries']['questions'][0]['declared_primary_next_questions_by_consumer'].clear()),('lost-current-producer',lambda d:d['portfolio']['tests'][0].update(consumes_record_ids=['old'])),('unadmitted-current-selection',lambda d:d['selected'].update(root_adjudicated=False))]
 for label,mutation in mutations:
  bad=copy.deepcopy(docs);mutation(bad);reject(label,lambda bad=bad:run(bad))
 report=dict(schema='Theory424ClosureAndFrontierGuardValidation-v1',status='PASS-ADMINISTRATIVE-GUARDS-ONLY',root_adjudicated=False,automatic_promotions=0,implementation=[pin(E/'finish_campaign_v9.py'),pin(P/'current_frontier_fields_v1.py')],tests=pin(Path(__file__)),hostile_rejections=cases,aggregate_goal_completion_rejected=True,source_prefix_and_discovery_consumer_guards=True,authoritative_paths_written=[],mathematical_execution_credit=0,source_execution_credit=0)
 target=E/'closure-and-frontier-guard-validation-v2.json';raw=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();assert not target.exists()or target.read_bytes()==raw;target.write_bytes(raw)
 print(json.dumps(dict(status=report['status'],hostile_rejections=len(cases))))
if __name__=='__main__':main()
