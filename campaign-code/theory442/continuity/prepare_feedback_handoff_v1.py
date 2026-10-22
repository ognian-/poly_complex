#!/usr/bin/env python3
"""Validate root feedback dispositions and conserve every unfinished subquestion."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from detour_gate_v2 import read_pin, need

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--disposition',required=True)
 parser.add_argument('--output',required=True)
 args=parser.parse_args()
 source=ROOT/args.disposition
 raw=source.read_bytes();data=json.loads(raw)
 catalog=json.loads((HERE/'feedback-question-supplement-v1.json').read_text())
 expected={q['question_id']:q for q in catalog['questions']}
 rows=data['questions'];actual={q['question_id']:q for q in rows}
 need(data.get('adjudicated_by')=='root' and type(data.get('automatic_promotions')) is int and data['automatic_promotions']==0,
      'Actual root adjudication required')
 need(len(actual)==len(rows) and set(actual)==set(expected),'Complete exact feedback coverage required')
 unfinished=[]
 for qid,q in expected.items():
  row=actual[qid]
  need(all(row[k]==q[k] for k in ('commitment_id','facet','question','completion_test')),
       'Registered question silently narrowed: '+qid)
  need(row['status'] in ('addressed','narrowed','partial','pending') and row.get('result') and row.get('next_action'),
       'Incomplete disposition: '+qid)
  if q['disposition']=='required-revision':
   need(row['status'] in ('addressed','narrowed'),'Required revision lacks repair or explicit narrowing: '+qid)
  if row['status']!='pending':
   need(row.get('evidence'),'Actual evidence required: '+qid)
   for ref in row['evidence']:read_pin(ROOT,ref)
  if row['status']!='addressed':unfinished.append(row)
 result=dict(schema='Theory442FeedbackSuccessorHandoff-v1',status='ROOT-ADJUDICATED-UNFINISHED-SUBQUESTIONS',
             source_disposition=dict(path=args.disposition,bytes=len(raw),sha256=sha256(raw).hexdigest()),
             questions=unfinished,question_count=len(unfinished),adjudicated_by='root',
             no_parent_completion_inferred=True,automatic_promotions=0)
 target=ROOT/args.output
 need(target.resolve().is_relative_to(HERE),'Output must stay within Theory442 continuity')
 out=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode()
 need(not target.exists() or target.read_bytes()==out,'Use a new additive output version')
 target.parent.mkdir(parents=True,exist_ok=True)
 if not target.exists():target.write_bytes(out)
 print(json.dumps(dict(status='PASS',questions=35,unfinished=len(unfinished),output=args.output),indent=2))

if __name__=='__main__':main()
