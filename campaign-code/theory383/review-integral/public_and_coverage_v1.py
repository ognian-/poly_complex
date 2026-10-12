from pathlib import Path
import json,gzip,hashlib,subprocess,copy,collections
R=Path.cwd();D=R/'campaign-code/theory383/review-integral';P=R/'campaign-code/theory383/integral-history'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R))if p.is_absolute()and p.is_relative_to(R)else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def load(n):return json.load(gzip.open(P/n,'rt')if n.endswith('.gz')else open(P/n))
services=load('public-services-v1.json')['services'];rows=[]
for s in services:
 for dep in s['dependencies']:
  actual=pin(dep['path']);assert actual['sha256']==dep['sha256']and actual['bytes']==dep['bytes']
 fixture=s['fixtures'][0];inp=json.load(open(fixture['input']));changed=json.load(open(s['fixtures'][1]['input']));hostile=copy.deepcopy(inp)
 if s['id']=='t383-exterior-second':changed.update(a=18,b=30,power=7,rank=3);hostile['a']=True
 elif s['id']=='t383-fiveary':changed.update(power=3,axes=[1,3]);hostile['axes']=[1,1]
 elif s['id']=='t383-building-chains':changed.update(gamma=[[1,-3,0],[0,1,0],[2,0,1]],delta=[[1,0,0],[0,-7,-2],[0,4,1]],dimension=2);hostile['gamma'][0][0]=True
 elif s['id']=='t383-eml-projective':changed.update(left=[-17,31],right=[29,-7]);hostile['left']=[0,7]
 elif s['id']=='t383-source376-branch':changed.update(radix=99,left_digit=1,read_digit=3,write_digit=1,direction=-1,left=[1,99],right=[4,99]);hostile['left']=[0,1]
 for role,z in [('positive',inp),('changed',changed),('hostile',hostile)]:
  path=D/(s['id']+'-'+role+'-input-v1.json');path.write_text(json.dumps(z,indent=2));cmd=[str(path)if x=='INPUT.json'else x for x in s['public_invocation']];r=subprocess.run(cmd,capture_output=True,text=True,timeout=120,env={**__import__('os').environ,'PYTHONDONTWRITEBYTECODE':'1'});v=json.loads(r.stdout);assert r.returncode==(2 if role=='hostile'else 0),(s['id'],role,r.stderr,v);assert v['status']==('guard-rejected'if role=='hostile'else'checked');op=D/(s['id']+'-'+role+'-output-v1.json');op.write_text(r.stdout);rows.append(dict(service=s['id'],role=role,input=pin(path),output=pin(op),command=cmd,returncode=r.returncode,status=v['status'],stderr=r.stderr))
 print(s['id'],'public PASS',flush=True)
(D/'public-boundary-v1.json').write_text(json.dumps(dict(schema='Theory383IndependentPublicBoundary-v1',status='PASS',services=5,invocations=15,rows=rows,guard='These are direct callable scripts; no native dispatcher integration or duplicate-JSON-key rejection is inferred.',automatic_promotions=0),indent=2))
full=load('full-input-v1.json.gz');bindings=load('all753-binding-passes-v1.json.gz')['rows'];facets=load('all260-facet-passes-v1.json.gz')['rows'];parents=load('all30-parent-passes-v1.json.gz')['rows'];sources=load('all22-source-action-probes-v1.json.gz')['rows'];completed=load('all19-completed-input-uses-v1.json.gz')['rows'];clauses=load('all13-completed-clause-uses-v1.json.gz')['rows']
key=lambda x:(x['commitment_id'],x['facet_id']);assert{key(x)for x in bindings}=={key(x)for x in full['incidences']};assert len(bindings)==len({key(x)for x in bindings})==753
ix={key(x):x for x in full['incidences']}
for x in bindings:
 old=ix[key(x)];assert x['all_historical_context_refs']==old['all_context_refs'];assert x['automatic_promotions']==0 and x['full_parent_closed']==False and x['one_family_not_independent_binding_proofs'];assert x['remaining_operand'] and x['missing_producer'] and x['logical_application'];assert x['literal_latest_receiver']
assert len(facets)==len({x['facet_id']for x in bindings})==260;assert len(parents)==len(full['questions'])==30
assert [x['literal_source_action']for x in sources]==full['source_actions']
assert [x['full_completed_binding']for x in completed]==full['completed_local_inputs']
assert [x['literal_completed_clause']for x in clauses]==full['new_completed_scoped_clause_inputs']
for x in sources:assert not x['full_parent_closed'] and x['remaining_operand']
source_reads=load('source-reread-v1.json.gz');literalreads=load('source376-exact-reads-v1.json.gz');readcount=0
for r in [s for x in source_reads for s in x['spans']]+literalreads:
 p=Path(r['path']);b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'];text='\n'.join(b.decode().splitlines()[r['start_line']-1:r['end_line']]);assert text==r['text'];readcount+=1
counts=dict(bindings=753,facets=260,parents=30,literal_source_actions=22,completed_binding_inputs=19,new_completed_clause_inputs=13,shared_family_count=len({x['shared_math_family']for x in bindings}))
(D/'coverage-integrity-v1.json').write_text(json.dumps(dict(schema='Theory383IndependentCoverageIntegrity-v1',status='PASS',counts=counts,all_binding_pairs_exact=True,all_historical_contexts_exact=True,source_actions_exact=True,completed_inputs_exact=True,completed_clauses_exact=True,source_excerpt_pins_and_lines_verified=readcount,families=dict(collections.Counter(x['shared_math_family']for x in bindings)),automatic_promotions=0),indent=2));print('coverage PASS',counts,flush=True)
