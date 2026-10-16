"""Administrative guard tests; no mathematical execution or publication credit."""
from pathlib import Path
from hashlib import sha256
import argparse,ast,copy,importlib.util,json,re,tempfile,sys
ROOT=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir())
HERE=Path(__file__).parent;ENG=HERE.parent/'publication-engineering';ROWS=[]
sys.path.insert(0,str(HERE))
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def reject(label,fn):
 try:fn()
 except (ValueError,AssertionError,FileNotFoundError):ROWS.append(dict(case=label,result='REJECTED'))
 else:raise AssertionError('Hostile accepted: '+label)
def pure(path,names,ns=None):
 ns={}if ns is None else ns;tree=ast.parse(path.read_text());nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in names];assert{n.name for n in nodes}==names;exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec'),ns);return ns
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--revision',type=int,default=2);args=ap.parse_args();assert args.revision>0
 import campaign_authorization_v1 as auth
 a=dict(authorized_campaigns=[424,425,426,427],requested_campaign_count=4,campaign_index=1)
 assert auth.validate_batch_authorization(a,a,a)['aggregate_review_required']is True
 for key,value in [('authorized_campaigns',[418,419,420,421,422]),('requested_campaign_count',1),('campaign_index',2),('campaign_index',True)]:
  reject('wrong-authorization-'+key,lambda key=key,value=value:auth.validate_batch_authorization(dict(a,**{key:value}),a,a))
 final=pure(ENG/'finish_campaign_v9.py',{'need','zero','final_state_assertions','merge_final_report'},{'C':424,'NEXT':425,'re':re})
 flags=['clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor'];state=dict(campaign=424,successor_campaign=425,automatic_promotions=0,head='a'*40,upstream_head='a'*40,remote_head='a'*40,**{k:True for k in flags});r=final['final_state_assertions'](state)
 assert r['eligible_for_tool_goal_completion']is False and r['goal_complete']is False and r['enclosing_goal_completion_requires_aggregate_review']is True
 for k in flags:reject('missing-final-'+k,lambda k=k:final['final_state_assertions'](dict(state,**{k:False})))
 reject('remote-not-pushed',lambda:final['final_state_assertions'](dict(state,remote_head='b'*40)))
 reject('final-metadata-shadow',lambda:final['merge_final_report'](state,r,campaign=424))
 reject('final-state-collision',lambda:final['merge_final_report'](state,dict(r,automatic_promotions=1)))
 assert final['merge_final_report'](state,r,status='PASS')['status']=='PASS'
 import input_versions_v1 as versions
 with tempfile.TemporaryDirectory(prefix='root-map-',dir=HERE)as tmp:
  root=Path(tmp);refs={}
  for role,stem in versions.ROLE_STEMS.items():
   rel=f'campaign-code/theory424/root/{stem}-v7.json';p=root/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(dict(automatic_promotions=0,root_adjudicated=True,adjudicated_by='root')));b=p.read_bytes();refs[role]=dict(path=rel,bytes=len(b),sha256=sha256(b).hexdigest())
  m=dict(schema='Theory424RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs=refs);assert versions.validate_role_map(m,root)==m
  for label,mut in [('boolean-promotion',lambda q:q.update(automatic_promotions=False)),('wrong-role',lambda q:q['inputs'].update(selected_records=q['inputs']['successor_portfolio'])),('changed-pin',lambda q:q['inputs']['selected_records'].update(sha256='0'*64))]:
   q=copy.deepcopy(m);mut(q);reject(label,lambda q=q:versions.validate_role_map(q,root))
 import callable_metadata_qualification_v1 as cm
 ref=dict(path='campaign-code/theory424/root/selected-records-input-v7.json',bytes=1,sha256='0'*64)
 dec=dict(native_composable=False,entrypoint='candidate.py:main');records=[dict(id='r',ordinal=1,callable_services=['service',copy.deepcopy(dec),copy.deepcopy(dec)])]
 selected=dict(root_adjudicated=True,records=records)
 q=dict(schema='Theory424DirectCandidateMetadataQualification-v2',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,selected_records=ref,selected_records_modified=False,metadata_is_registered_service=False,metadata_is_native_constructor=False,allowed_declarations=[dict(ordinal=1,record_id='r',declaration_index=i,declaration=copy.deepcopy(dec))for i in (1,2)],registered_service_links=[dict(record_id='r',service_id='service')])
 refs={ref['path']:ref,cm.QUALIFICATION:dict(path=cm.QUALIFICATION,bytes=1,sha256='0'*64)}
 def check(value):return cm.validate(records,{'service'},ref,lambda p:selected if p==ref['path']else value,refs.__getitem__)
 assert check(q)['nonregistered_candidate_declarations']==2
 for label,mut in [('duplicate-occurrence',lambda x:x['allowed_declarations'].append(copy.deepcopy(x['allowed_declarations'][0]))),('missing-occurrence',lambda x:x['allowed_declarations'].pop()),('boolean-occurrence',lambda x:x['allowed_declarations'][0].update(declaration_index=True)),('native-metadata',lambda x:x['allowed_declarations'][0]['declaration'].update(native_composable=True)),('no-root-admission',lambda x:x.update(root_adjudicated=False))]:
  bad=copy.deepcopy(q);mut(bad);reject(label,lambda bad=bad:check(bad))
 files=list(HERE.glob('*.py'))+list(ENG.glob('*.py'))
 for p in files:ast.parse(p.read_text());assert not p.is_symlink()
 out=dict(schema='Theory424PublicationHelperGuardValidation-v1',status='PASS-ADMINISTRATIVE-GUARDS-ONLY',tests=pin(Path(__file__)),cases=ROWS,syntax_checked=len(files),authority='No publication or mathematical admission; helper semantic review and actual current runtime adapter validation remain separate.',root_adjudicated=False,automatic_promotions=0,mathematical_execution_credit=0,source_execution_credit=0,authoritative_paths_written=[])
 target=HERE/('helper-guard-validation-v'+str(args.revision)+'.json');b=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();assert not target.exists()or target.read_bytes()==b;target.write_bytes(b);print(json.dumps(dict(status=out['status'],hostile_cases=len(ROWS),syntax_files=len(files))))
if __name__=='__main__':main()
