"""Optional exact producer lookup with pinned referenced-document visibility."""
from common_v1 import *
from resolve_contract_documents_v1 import restore
import argparse,re
REGISTRY_SHA='f742f6decf72d82ef7444d754300dce0ce358e284320164823ce08c078c0bef8'
def query(receiver,target,text,limit=4):
 if type(limit)is not int or not 1<=limit<=16 or type(text)is not str or not text.strip()or len(text)>1000:raise ValueError('Nonempty bounded query and integer limit1..16 required')
 p=pin(D/'producer-contracts-v1.json')
 if p['sha256']!=REGISTRY_SHA:raise ValueError('Changed manual contract registry')
 registry=read(p['path']);documents,resolved=restore([],registry['records']);visible={d['id']for d in documents};words=set(re.findall('[a-z0-9]+',text.casefold()));matches=[]
 for card in registry['records']:
  if card['receiver']!=receiver or target not in card['outputs']:continue
  for evidence in card['evidence']:checked(evidence)
  if not all(r['id']in visible for r in card['record_refs']):raise ValueError('Missing exact producer document')
  matches.append(dict(contract=card,score=len(words&set(re.findall('[a-z0-9]+',card['summary'].casefold())))))
 matches.sort(key=lambda x:(-x['score'],x['contract']['id']))
 return dict(schema='Theory425BoundedProducerQuery-v1',receiver=receiver,target=target,matches=matches[:limit],registry=p,exact_reference_documents=len(documents),annotation_cost=registry['annotation_cost'],missing_is_bounded=True,mathematical_admission_from_lookup=False,current_default_changed=False,automatic_promotions=0)
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--receiver',required=True);a.add_argument('--target',required=True);a.add_argument('--limit',type=int,default=4);a.add_argument('query');v=a.parse_args();print(json.dumps(query(v.receiver,v.target,v.query,v.limit),indent=2))
