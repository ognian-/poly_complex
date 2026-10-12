from pathlib import Path
import json,gzip,hashlib,subprocess
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT) if p.is_absolute() and p.is_relative_to(ROOT) else p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(n,x):
 b=(json.dumps(x,indent=2)+'\n').encode();(P/n).write_bytes(gzip.compress(b,mtime=0) if n.endswith('.gz') else b)
a=json.load(open(ROOT/'campaign-code/theory384/continuity-prep/generated/assignment-analytic-v1.json'));inv=json.load(open(ROOT/a['inventory']['path']));scope=json.load(open(ROOT/a['documents']['opening_scope']['path']));coverage=json.load(open(ROOT/a['documents']['latest_complete_coverage']['path']));portfolio=json.load(open(ROOT/a['documents']['latest_successor_test_portfolio']['path']))
def resolve(doc,ref):
 z=doc
 for k in ref.strip('/').split('/'):z=z[int(k)] if isinstance(z,list) else z[k]
 return z
rows=[inv['incidences'][i] for i in a['owned_incidence_indices']]
# Full original records and actual current rows are inputs, not metadata-only substitutes.
payload=dict(assignment=a,incidences=rows,original_parents=[resolve(scope,r['question_record']['json_pointer']) for r in a['full_primary_parent_records']],actual_previous_coverage=coverage,newest_tests=[portfolio['tests'][i-1] for i in [10,11,12,13,14,15,16,33]],completed_inputs=[inv['incidences'][i] for i in a['completed_local_input_indices']],source_actions=[json.load(open(ROOT/a['literal_source_action_inventory']['path']))['source_actions'][i] for i in a['owned_source_action_indices']],actual_residual_decisions=json.load(open(ROOT/a['documents']['latest_residual_decisions']['path'])),actual_residual_handoff=json.load(open(ROOT/a['documents']['latest_residual_handoff']['path'])),later70_recheck=json.load(open(ROOT/'campaign-code/theory383/review-integral/later-history-analytic-recheck-v1.json')))
dump('assigned-payload-v1.json.gz',payload)
dump('questions-frozen-v1.json',dict(campaign=384,baseline=json.load(open(ROOT/'theory384-baseline.json'))['repository_commit'],questions=[dict(id=t['id'],question=t['experiment'],guard=t['exact_current_guard']) for t in payload['newest_tests']],frozen_before_constructor=True,automatic_promotions=0))
for word in ['Gamma Fisher noninteger','Dirac normal CP quotient','Thorin Stein continuous','retained history law']:
 p=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),str(ROOT/'apoly/current_atlas_search.py'),'query',word,'--reviewed-only','--limit','4'],capture_output=True,text=True,cwd=ROOT)
 dump('search-'+word.split()[0].lower()+'-before-v1.json',dict(command=p.args,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr))
# Read exact primary mirror spans independently; retain old ranges but re-read actual files and add following material.
old=json.load(open(ROOT/'campaign-code/theory383/analytic/new-source-exposure-v1.json'));sp=[]
for s in old['selected_primary_source_spans']:
 f=ROOT/s['pin']['path'];lines=f.read_text().splitlines();lo=s['start_line'];hi=min(len(lines),s['end_line']+35)
 sp.append(dict(pin=pin(f),start_line=lo,end_line=hi,literal_excerpt='\n'.join(lines[lo-1:hi]),hypothesis_to_recheck=s['mechanism']))
lit=json.load(open(ROOT/'campaign-code/theory383/analytic/literal-source-exposure-v1.json'))
for a0 in lit:
 for s in a0['fresh_literal_source_spans']:
  f=ROOT/s['path'];s['sha256']=pin(f)['sha256'];s['literal_excerpt']='\n'.join(f.read_text().splitlines()[s['start_line']-1:s['end_line']])
dump('source-exposure-v1.json',dict(primary=sp,literal_actions=lit,mirror_read_only=True,chronology='Questions and prospective current-backend retrieval frozen before selecting implementations; actual mirror spans read before local adapters.',automatic_promotions=0))
print(len(rows),len({r['facet_id'] for r in rows}),len(payload['original_parents']),len(payload['source_actions']))
