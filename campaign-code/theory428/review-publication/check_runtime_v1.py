"""Fresh tiny differential fixture for the changed428 query implementation."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,tempfile,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
paths={'427':R/'apoly/reviewed_frontier_qualified_427.py','428':R/'campaign-code/theory428/runtime/reviewed_frontier_qualified_428.py'}
mods={}
for version,p in paths.items():
 s=importlib.util.spec_from_file_location('review_runtime_'+version,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);mods[version]=m
def pin(p,root=R):
 b=p.read_bytes();return dict(path=str(p.relative_to(root)),bytes=len(b),sha256=sha256(b).hexdigest())
rows=[]
with tempfile.TemporaryDirectory(prefix='runtime-review-',dir=D)as tmp:
 root=Path(tmp)
 def put(name,x):
  p=root/name;p.write_text(json.dumps(x,sort_keys=True));return pin(p,root)
 ep=put('evidence.json',{'scope':'fresh synthetic receiver only'})
 records=[]
 for i in ['gamma','alpha','beta']:
  records.append(dict(id='fixture-'+i,parents=['same-parent'],statement='shared historical term '+i,guards=['historical guard'],actual_receiver='historical '+i,original_receiver='original '+i,record_kind='scoped-result',remaining_operand='broader parent',evidence=[ep,ep],automatic_promotions=0,semantic_executable=False,full_parent_closed=False,native_ports=0))
 rec=put('records.json',{'schema':'ReviewedFrontierRecords-v1','records':records})
 adm=put('admission.json',dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',decisions=[dict(id=r['id'],record_sha256=sha256(mods['428'].canonical(r)).hexdigest())for r in records]))
 man=put('manifest.json',dict(schema='ReviewedFrontierManifest-v1',automatic_promotions=0,libraries=[dict(records=rec,admission=adm)]))
 q=dict(record_id='fixture-beta',historical_record_sha256=sha256(mods['428'].canonical(records[2])).hexdigest(),current_statement='shared current unique_projection',current_guards=['current guard','historical guard'],current_actual_receiver='literal current beta',current_remaining_operand='broader beta parent',native_execution=False,automatic_promotions=0,evidence=[ep])
 qual=put('qualifications.json',dict(schema='ReviewedRecordReceiverQualifications-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,qualifications=[q]))
 owners={v:m.QualifiedReviewedFrontier(dict(reviewed_frontier=dict(entrypoint='apoly/reviewed_frontier_qualified_'+v+'.py',manifest=man,operator_dependencies=[],current_receiver_qualifications=qual,required_qualification_record_ids=['fixture-beta'],automatic_promotions=0,native_execution=False)),root=root)for v,m in mods.items()}
 for query,limit in [('shared',1),('same-parent',2),('unique_projection',4),('fixture-gamma',1),('no_matching_word',16)]:
  outputs={v:o.query(query,limit)for v,o in owners.items()};assert outputs['427']==outputs['428'],query
  if query=='same-parent':assert outputs['428']['full_eligible_order']==['fixture-alpha','fixture-beta','fixture-gamma']
  if query=='unique_projection':assert outputs['428']['matches'][0]['record']['actual_receiver']=='literal current beta'
  rows.append(dict(query=query,limit=limit,full_json_equal=True,full_eligible_order=outputs['428']['full_eligible_order']))
 changed=owners['428'].query('fixture-beta',1);changed['matches'][0]['record']['guards'].append('caller mutation')
 assert 'caller mutation'not in owners['428'].query('fixture-beta',1)['matches'][0]['record']['guards']
 for o in owners.values():o.close()
result=dict(schema='Theory428IndependentRuntimePublicationReview-v1',status='PASS-BOUNDED-SOFTWARE-PUBLICATION-PENDING',modules={v:pin(p)for v,p in paths.items()},complete_fixture_output_comparisons=rows,caller_output_copy_isolation=True,reviewed_diff=pin(R/'campaign-code/theory428/runtime/frontend-diff-v1.patch'),root_prior_review=pin(R/'campaign-code/theory428/root/runtime-independent-review-v1.json'),automatic_promotions=0,root_adjudicated=False,protected_paper_execution_minutes=0,reasoned_guards=['Initial duplicate evidence reads are deduplicated only for identical canonical pins; same literal path/conflicting pins reject.','Final constructor verification and both query boundary verifications reread the full distinct pin set.','Resolved-path prefix ends in separator; absolute, parent/symlink escapes remain rejected.','Ranking still uses current qualified full rows, score and deterministic ID tie breaks; deferred result copy does not change the full eligible order.','Historical bytes and explicit current receiver projections remain distinct.'],publication_requirements=['Install both428 modules and pin their exact installed bytes in actual428 configuration.','Run both standalone and combined reviewed-only actual428 queries against new records and qualifications.','Keep no-path/retrieval misses bounded to frozen data and literal query.'],limitations=['Synthetic differential fixture is software evidence, not mathematical execution.','No atomic filesystem snapshot or transient A-B-A guarantee.','Did not replay the already reviewed29 controls or old mathematical computations.'])
(D/'runtime-review-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS five fresh complete-output comparisons; caller copy isolated')
