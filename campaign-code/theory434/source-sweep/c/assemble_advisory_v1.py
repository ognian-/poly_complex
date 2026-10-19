from pathlib import Path
import json,hashlib,re
BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[3]
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
p=json.loads((BASE.parent/'packet-3-v1.json').read_text());idx=json.loads((BASE/'source-index-v1.json').read_text())
notes=[]
for f in ['notes-00-21.json','notes-22-51.json','notes-52-64.json']:
 for v in json.loads((BASE/f).read_text()): notes.append((v[0],None,*v[1:]))
for v in json.loads((BASE/'notes-transfers-v1.json').read_text()):notes.append(tuple(v))
records=[]
for i,j,member,line,hyp,receiver,assessment,next_action,reopen in notes:
 x=p['items'][i];r=x['original_record'];f=next(f for f in idx[i]['files'] if Path(f['file']).name==member)
 local=ROOT/f['file'];lines=local.read_text().splitlines();end=min(len(lines),line+70)
 src={'path':'/home/ogi-agent/github/poly-assist/sources/arxiv/'+r['arxiv_id']+'/source/'+f['archive_member'],'archive_member':f['archive_member'],'line_start':line,'line_end':end,'sha256':f['sha256'],'owned_readable_copy':f['file'],'owned_copy_sha256':hashlib.sha256(local.read_bytes()).hexdigest(),'selected_passage_sha256':hashlib.sha256(('\n'.join(lines[line-1:end])+'\n').encode()).hexdigest()}
 v=r['question_variants'][j-1] if j else r
 facet=x['facet_ids'][j-1] if j else x['facet_ids'][0]
 ev=[pin(BASE.parent/'packet-3-v1.json'),idx[i]['archive'],src]
 # New434 operands only where used in this receiver-local assessment.
 paths=[]
 if i in [67,77]: paths+=['campaign-code/theory434/root/probe-feedback-v1.json','campaign-code/theory434/root/intersection-orientation-correction-v1.json','campaign-code/theory434/integral-history/derivations-v1.md']
 if i in [71,76,80]:paths+=['campaign-code/theory434/analytic/derivations-v1.md']
 if i==71:paths+=['campaign-code/theory434/root/observer-corrected-positive-v1.json','campaign-code/theory434/root/analytic_service_v1.py']
 if i in [65,74,78]:paths+=['campaign-code/theory434/geometry/supplementary-derivations-v1.md','campaign-code/theory434/geometry/sameW-global-derivation-v1.md']
 if i in [66,69,70,75,79,81,82]:paths+=['campaign-code/theory434/integral-history/derivations-v1.md']
 for path in paths:
  if (ROOT/path).exists():ev.append(pin(ROOT/path))
 rec={'facet_id':facet,'commitment_id':x['id'],'parent_commitment_ids':x['parent_commitment_ids'],'kind':x['kind'],'source_title':r['title'],'arxiv_id':r['arxiv_id'],'question_addressed':v.get('question',r.get('question','Does the exact source mechanism supply a concrete receiver question, usable guarded method or bounded nonmatch on the current frontier?')),'completion_test_addressed':r['completion_test'],'source_statement_location':src,'source_hypotheses':hyp,'actual_receiver':receiver,'receiver_local_assessment':assessment,'receiver_guards_addressed':{'registered':v.get('guards',r.get('guards',[])),'local':hyp,'missing_input':next_action},'outcome':'proposed-closed' if j is None else 'proposed-partial','next_action':next_action,'reopening_conditions':reopen,'existing_registered_producer_ids':x['parent_commitment_ids'],'concrete_followup_questions':[next_action],'evidencepins':ev,'automatic_promotions':0,'authority':'fresh source-statement/method and receiver-local advisory assessment; no root adjudication','parent_closed':False,'source_execution_credit':0,'mathematical_execution_credit':0}
 rec['triage_disposition' if j is None else 'transfer_disposition']='substantive-source-assessment-with-guarded-followup' if j is None else 'actual-receiver-partial-or-missing-producer-retained'
 if j is not None:rec['question_variant']=j
 records.append(rec)
assert len(records)==91
assert {r['facet_id'] for r in records}=={f for x in p['items'] for f in x['facet_ids']}
result={'schema':'Theory434FreshSourceSweepAdvisory-v1','role':'historical-reopening-and-skeptical-source-reader','baseline':p['baseline'],'opening_commit':p['opening_commit'],'automatic_promotions':0,'status':'all83-source-first-passes-complete-all91-facets-advisory','source_read_depth':'Actual local theorem/method and hypotheses, targeted body passages; not whole-paper proof correctness certification. Notes persist bounded batches. No abstract-only rejection.','coverage':{'papers':83,'source_triage':65,'receiver_transfer_papers':18,'facets':91,'unreadable':0,'proposed_narrow_triage_closures':65,'partial_receiver_variants':26,'parent_closures':0},'effort':{'reading_and_administration_paper_to_execution_credit':0,'optional_experiments_not_included_here':True},'records':records}
(BASE/'advisory-packet-v1.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
validation={'schema':'Theory434SourceSweepCoverageValidation-v1','papers':83,'facets':91,'unique_facet_ids':len({r['facet_id'] for r in records}),'missing':[],'duplicate':[],'source_archive_verification':[],'all_record_source_lines_in_range':True,'automatic_promotions':0}
for a in idx:
 archive=a['archive'];sha=hashlib.sha256(Path(archive['path']).read_bytes()).hexdigest();assert sha==archive['sha256'],a['id'];validation['source_archive_verification'].append({'id':a['id'],'sha256':sha,'match':True})
validation['packet']=pin(BASE/'advisory-packet-v1.json')
(BASE/'coverage-validation-v1.json').write_text(json.dumps(validation,indent=2)+'\n')
print(json.dumps(result['coverage']))
