"""Optional manually annotated producer lookup; no native execution or admission."""
from common_v1 import *
import argparse,re

def query(receiver,target,query_text,limit=4):
    if type(limit)is not int or not 1<=limit<=16 or not query_text.strip() or len(query_text)>1000:
        raise ValueError('Nonempty bounded query and integer limit1..16 required')
    registry=read(D/'producer-contracts-v1.json')
    words=set(re.findall('[a-z0-9]+',query_text.casefold()));matches=[]
    for card in registry['records']:
        if card['receiver']!=receiver or target not in card['outputs']:continue
        for evidence in card['evidence']:checked(evidence)
        for record in card['record_refs']:checked(record['record']['manifest'])
        matches.append(dict(contract=card,score=len(words&set(re.findall('[a-z0-9]+',card['summary'].casefold())))))
    matches.sort(key=lambda x:(-x['score'],x['contract']['id']))
    return dict(schema='Theory424BoundedProducerQuery-v1',receiver=receiver,target=target,matches=matches[:limit],registry=pin(D/'producer-contracts-v1.json'),annotation_cost=registry['annotation_cost'],missing_is_bounded=True,root_admission_pending=True,current_default_changed=False,automatic_promotions=0)
if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--receiver',required=True);parser.add_argument('--target',required=True);parser.add_argument('--limit',type=int,default=4);parser.add_argument('query')
    args=parser.parse_args();print(json.dumps(query(args.receiver,args.target,args.query,args.limit),indent=2))
