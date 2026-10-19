"""Lossless advisory normalization. Decisions and canonical events remain root work."""
from common_v1 import *
import argparse

def prepare(version):
 s=Store();scope=s.read(D+'root/execution-scope-v1.json');inventory=s.checked(scope['wave46_registration']['inventory']);sources=[('a',D+'source-sweep/a/advisory-rows-v1.json','rows'),('b',D+'source-sweep/b/advisory-per-facet-v1.jsonl',None),('c',D+'source-sweep/c/advisory-packet-v1.json','records')];byfacet={};counts={}
 for role,path,key in sources:
  p=pin(path);s.observe(p)
  rows=s.checked(p)[key]if key else[parse(line)for line in (ROOT/path).read_bytes().splitlines()if line]
  counts[role]=len(rows)
  for i,row in enumerate(rows):
   fid=row['facet_id'];need(fid not in byfacet,'Duplicate source facet')
   exact=ref(p,'/'+key+'/'+str(i))if key else dict(manifest=p,line=i+1,full_record_preserved=True)
   byfacet[fid]=(role,row,exact,p)
 need(set(byfacet)=={f['facet_id']for f in inventory['facets']},'Source assessments do not cover exact270 facets')
 rows=[];issues=[]
 for f in inventory['facets']:
  role,r,rr,p=byfacet[f['facet_id']];need(r['commitment_id']==f['commitment_id']and r['kind']==f['kind'],'Source receiver binding mismatch')
  ev=[p];bad=[]
  for e in r.get('evidence_pins',r.get('evidencepins',[])):
   try:
    canonicalpin=norm_pin(e);s.observe(canonicalpin);ev.append(canonicalpin)
   except (ValueError,FileNotFoundError,KeyError)as error:bad.append(dict(original_evidence=e,problem=str(error)))
  evidence=list({e['path']:e for e in ev}.values())
  row=dict(facet_id=f['facet_id'],commitment_id=f['commitment_id'],kind=f['kind'],question_addressed=f['question'],completion_test_addressed=f['completion_test'],source_statement_location=r.get('source_statement_location'),source_hypotheses=r.get('source_hypotheses'),actual_receiver=r.get('actual_receiver'),receiver_local_assessment=r.get('receiver_local_assessment'),receiver_guards_addressed=r.get('receiver_guards_addressed'),reopening_conditions=r.get('reopening_conditions'),next_action=r.get('next_action'),evidence=evidence,broader_parent_closed=False,automatic_promotions=0,adjudicated_by=None,root_adjudicated=False,outcome=None,atlas_disposition=None,original_advisory=rr,original_advisory_question=r.get('question_addressed'),original_advisory_completion=r.get('completion_test_addressed'),original_advisory_outcome=r.get('outcome'),concrete_followup_questions=r.get('concrete_followup_questions',[]),existing_registered_producer_ids=r.get('existing_registered_producer_ids',[]),registered_producer_ids=[],registered_receiver_followup_ids=[],exact_missing_input=None,template_only=True)
  if f['kind']=='receiver-transfer':row['transfer_disposition']=None
  else:row['triage_disposition']=None
  rows.append(row)
  issues.append(dict(facet_id=f['facet_id'],role=role,invalid_extra_evidence=bad,canonical_question_differs_from_advisory=r.get('question_addressed')!=f['question'],canonical_completion_differs_from_advisory=r.get('completion_test_addressed')!=f['completion_test'],root_decisions_required=['outcome','atlas_disposition','adjudicated_by','registered_followup_or_precise_bounded_nonmatch','completion_explanation_if_closed','registered_missing_producer_if_blocked']))
 out=OWN+f'paper-templates-v{version}/';assessment=write_owned(out+'paper-facet-root-review-template.json',dict(schema='Theory434PaperFacetRootReviewTemplate-v1',rows=rows,root_adjudicated=False,automatic_promotions=0))
 report=dict(schema='Theory434PaperFacetNormalizationReview-v1',counts=counts,total_facets=len(rows),assessment_template=assessment,issues=issues,root_approval_required=True,canonical_child_attempts_separately_required=True,automatic_promotions=0)
 s.finish();return write_owned(out+'normalization-report.json',report)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);a=p.parse_args();print(json.dumps(prepare(a.version),indent=2))
