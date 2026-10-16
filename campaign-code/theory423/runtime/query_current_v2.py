"""Optional bounded, manually annotated current-producer query. Advisory only."""
from common_v1 import *
import argparse,re

def query(receiver,target,question,limit):
 if any(type(v)is not str or not v or len(v)>4096 for v in [receiver,target,question]):raise ValueError('bounded nonempty receiver, target and query required')
 if type(limit)is not int or not 1<=limit<=16:raise ValueError('integer limit1..16 required')
 frozen=pin(D/'producer-contracts-v2.json');registry=read(D/'producer-contracts-v2.json');checked(registry['qualification']);terms=set(re.findall('[a-z0-9]+',question.casefold()));out=[]
 for c in registry['records']:
  if c['receiver']!=receiver or target not in c['outputs']:continue
  for e in c['evidence']:checked(e)
  first=c['record_refs'][0]['record'];checked(first['manifest']);r=read(first['manifest']['path'])
  for k in first['json_pointer'].strip('/').split('/'):r=r[int(k)]if type(r)is list else r[k]
  out.append(dict(score=len(terms&set(re.findall('[a-z0-9]+',c['summary'].casefold()))),contract=c,complete_record=r,record_sha256=sha256(canonical(r)).hexdigest()))
 out.sort(key=lambda x:(-x['score'],x['contract']['id']));assert frozen==pin(D/'producer-contracts-v2.json')
 return dict(schema='Theory423CurrentProducerQuery-v2',receiver=receiver,target=target,question=question,matches=out[:limit],registry=frozen,qualification=registry['qualification'],manual_annotation=True,mathematical_authority='Advisory exact contracts and pinned records; root adjudication required.',default_backend_changed=False,native_composable=False,automatic_promotions=0,empty_result_bound='Seven pinned current families and exact literal receiver/output types only; reopen upon a supplied producer contract.')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--receiver',required=True);p.add_argument('--target',required=True);p.add_argument('--limit',type=int,default=4);p.add_argument('question');a=p.parse_args()
 try:print(json.dumps(query(a.receiver,a.target,a.question,a.limit),indent=2))
 except(ValueError,AssertionError,OSError,KeyError)as e:print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
