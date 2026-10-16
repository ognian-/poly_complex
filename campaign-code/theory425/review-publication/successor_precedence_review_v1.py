from pathlib import Path
from hashlib import sha256
import json,sys
ROOT=Path(__file__).resolve().parents[3];OWN=ROOT/'campaign-code/theory425/review-publication';D='campaign-code/theory425/publication-engineering/'
base=sys.argv[1]if len(sys.argv)>1 else D+'assembled-v2/';cache={};pins={};checks=[]
def read(p):
 if type(p)is str:
  b=(ROOT/p).read_bytes();p=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 path=p['path']
 if path not in cache:
  b=(ROOT/path).read_bytes();assert len(b)==p['bytes']and sha256(b).hexdigest()==p['sha256'];cache[path]=json.loads(b);pins[path]=p
 return cache[path]
def ref(r):
 x=read(r['manifest'])
 for t in r['json_pointer'].split('/')[1:]:x=x[int(t)]if type(x)is list else x[t.replace('~1','/').replace('~0','~')]
 return x
def check(n,c):assert c,n;checks.append(dict(name=n,status='PASS'))
p=read(base+'successor-test-portfolio.json');old=read(p['inherited_complete_portfolio']);inp=read(read(base+'assembly-report.json')['input_manifest'])
for o in p['test_occurrences']:
 x=dict(ref(o['exact_inherited_test']),**o['overrides']);r=ref(x['current_record']);n=x['ordinal'];pr=x['current_scoped_input_ref']
 check('canonical next/residual/guards/current producer '+str(n),x['next_exact_test']==x['test']==r['next_exact_test']and x['current_exact_residuals']==[r['remaining_operand']]and x['current_qualified_guards']==r.get('guards',[])and ref(pr)==r)
 check('canonical qualification precedence '+str(n),x['current_operative_qualification']==x['operative_qualification']and x['mandatory_current_receiver_qualifications']==inp['root_qualification']and x['required_current_qualification_refs']==[p for p in [inp['root_qualification'],*inp['independent_reviews']]if p is not None])
 check('actual receiver current '+str(n),x['actual_receiver']==r.get('actual_receiver'))
check('all158 completed literals exact',p['completed_literal_inputs']==old['completed_literal_inputs']and len(p['completed_literal_inputs'])==158)
for k in ['mandatory_recurrent_lanes','mandatory_discussion_question_ids','protected_paper_implementation_budget','recurrent_runtime_successor_required','mathematical_scope']:
 check('persistent portfolio metadata '+k,p[k]==old[k])
check('all5353 contexts referenced',len(read(p['complete_context_inventory'])['contexts'])==5353)
out=dict(schema='Theory425IndependentSuccessorPrecedenceReview-v1',status='PASS-STRUCTURAL-CURRENT-FIELDS',checks=checks,pins=list(pins.values()),automatic_promotions=0,source_execution_credit=0,root_adjudication_inferred=False,qualifications='Current fields are equal to candidate/root-selected producers. Mathematical content and root admission are independently required.')
name='precedence-review-'+base.rstrip('/').split('/')[-1]+'.json';(OWN/name).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],checks=len(checks),output=name)))
