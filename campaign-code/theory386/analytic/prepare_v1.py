from pathlib import Path
import json,hashlib,subprocess,time
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT) if p.is_absolute() and p.is_relative_to(ROOT) else p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def dump(n,x):(P/n).write_text(json.dumps(x,indent=2)+'\n')
a=json.load(open(ROOT/'campaign-code/theory386/continuity-prep/generated/assignment-analytic-v1.json'));portfolio=json.load(open(ROOT/a['documents']['latest_successor_test_portfolio']['path']));tests=[t for t in portfolio['tests'] if t['primary_lane']=='analytic']
dump('questions-frozen-v1.json',dict(schema='Theory385AnalyticProspectiveQuestions-v1',baseline='1b5bec63bb3a65128ddc6cb0cf6b55350150dac1',time=time.time(),assignment=pin(ROOT/'campaign-code/theory386/continuity-prep/generated/assignment-analytic-v1.json'),tests=[dict(id=t['id'],question=t['experiment'],guard=t['exact_current_guard'],hostile=t['hostile_controls']) for t in tests],automatic_promotions=0))
for label,q in [('gamma','positive rational Gamma exact shape decomposition interval normalization DAG'),('dirac','deck equivariant full Clifford return heat displacement gradient estimate'),('thorin','noninteger Thorin positive approximation Mellin boundary Stein composite objective'),('operator','original Bernstein clock weak star sector unbounded diffuse entropy production'),('history','initialized retained history stochastic generator metric chain CIR clock')]:
 for kind,cmd in [('reviewed',[str(ROOT/'campaign-code/theory361/run-python.sh'),str(ROOT/'apoly/current_atlas_search.py'),'query',q,'--reviewed-only','--limit','4']),('source',['python',str(ROOT/'apoly/corpus_card_search.py'),q,'--limit','3'])]:
  start=time.time();r=subprocess.run(cmd,capture_output=True,text=True,cwd=ROOT,timeout=180);dump(f'search-{label}-{kind}-before-v1.json',dict(command=cmd,start=start,finish=time.time(),returncode=r.returncode,stdout=r.stdout,stderr=r.stderr))
old=json.load(open(ROOT/'campaign-code/theory385/analytic/source-exposure-v1.json'))
for s in old['primary']:
 f=ROOT/s['pin']['path'];s['pin']=pin(f);s['literal_excerpt']='\n'.join(f.read_text().splitlines()[s['start_line']-1:s['end_line']])
for action in old['literal_actions']:
 for s in action['fresh_literal_source_spans']:
  f=ROOT/s['path'];s.update(pin(f));s['literal_excerpt']='\n'.join(f.read_text().splitlines()[s['start_line']-1:s['end_line']])
old['fresh_read_time']=time.time();old['chronology']='Fresh frozen questions, actual current reviewed queries and fast source queries precede construction. Exact original spans freshly read; mirror unchanged.';dump('source-exposure-v1.json',old)
print('PREPARED',len(tests))
