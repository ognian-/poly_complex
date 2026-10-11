import json,pathlib,gzip,datetime,hashlib,sys
P=pathlib.Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_search import ReviewedFrontier
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(n,d):b=json.dumps(d,sort_keys=True,separators=(',',':')).encode();(P/n).write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b+b'\n')
F=json.load(open(P/'217-individual-facet-passes-v1.json'))['facets'];Q=[dict(id=f['facet_id'],question=str(f['full_literal_operand'])[:1600],new_proposal_and_evaluated_probe=f['actual_evaluated_receiver_pass'],evidence=f['evidence'])for f in F]
write('after-feedback-question-proposal-probe-freeze-v1.json.gz',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),records=Q,automatic_promotions=0))
o=ReviewedFrontier(json.load(open(ROOT/'theory376-search-current-v1.json')),root=ROOT);R=[]
for q in Q:
 query=(q['question']+' '+q['new_proposal_and_evaluated_probe'])[:4096];res=o.query(query,4);R.append(dict(id=q['id'],actual_query=query,result=res,receiver_feedback=q['new_proposal_and_evaluated_probe'],no_search_promotion=True))
o.verify();o.close();write('after-feedback-217-current-written-v1.json.gz',dict(records=R,actual_library_records=506,config=pin(ROOT/'theory376-search-current-v1.json')))
s=json.load(open(P/'original-action-primary-reads-v1.json'));reads=[]
for r in s['reads']:
 p=pathlib.Path(r['path']);b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==r['sha256'];lines=b.decode().splitlines();text='\n'.join(lines[r['start_line']-1:r['end_line']]);reads.append(dict(path=str(p),sha256=r['sha256'],start_line=r['start_line'],end_line=r['end_line'],actual_re_read_text=text,GLOBAL_actions=sorted(set(u['ordinal']for u in r['uses'])),changed_receiver_reason='Re-read after actual geometric/source guard probes; see each literal action evaluation.'))
write('after-feedback-primary-rechecks-v1.json.gz',dict(reads=reads,actual_new_receiver_results=[pin(P/n)for n in ['CM15-global-good-prime-v1.json','CM19-actual-period-monodromy-v1.json','ruled-third-jet-weight-five-v1.json','cubic329-projective-gluing-mod49-v1.json','auxiliary-receiver-probes-v1.json']],primary_records_changed=False,automatic_promotions=0));print('217 actual after-feedback queries and25 original primary rechecks completed')
