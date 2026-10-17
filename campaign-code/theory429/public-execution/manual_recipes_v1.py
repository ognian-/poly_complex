"""Actual documented corpus/ledger commands; no native execution or installation."""
from run_public_v1 import *
def main():
 cases=[('corpus',['python3','-B','apoly/corpus_card_search.py','quaternion period reconstruction','--library','literature/october-2026-high-value','--limit','2']),('ledger',['python3','-B','campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py','validate'])]
 rows=[]
 for name,argv in cases:
  receipt,value,error=command('manual-v1/commands',name,argv)
  if name=='corpus':
   checks=dict(schema=value and value.get('schema')=='CorpusCardSearchResult-v1',literal_query=value and value.get('question')=='quaternion period reconstruction',library=value and [r['library']for r in value['libraries']]==['literature/october-2026-high-value'],limit=value and value.get('bounds',{}).get('per_library_card_limit')==2,authority=value and value.get('automatic_promotions')==0 and value.get('composable')is False and value.get('source_claims_verified')is False and value.get('no_path_claimed')is False)
  else:checks=dict(status=value and value.get('status')=='PASS',commitments=value and value.get('commitments')==78,pending=value and value.get('pending')==63,all_pending=value and value.get('all_pending_in_scope')is True,authority=value and value.get('automatic_promotions')==0)
  receipt.update(checks=checks,pass_check=receipt['exit_code']==0 and all(checks.values()));put('manual-v1/receipts/'+name+'.json',receipt);rows.append(receipt)
 result=put('manual-v1/review.json',dict(schema='Theory429DocumentedManualRecipes-v1',status='PASS'if all(r['pass_check']for r in rows)else'FAIL',current_configuration=pin(CONFIG),current_manual=pin('theory429-search-manual-v1.md'),commands=rows,native_recipe='Root executes separately after alias activation.',automatic_promotions=0,protected_paper_credit=0));print(json.dumps(result))
if __name__=='__main__':main()
