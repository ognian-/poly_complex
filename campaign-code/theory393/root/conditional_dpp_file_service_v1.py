"""File-input adapter for the frozen exact conditional DPP checker."""
from pathlib import Path
import argparse,json,sys
from conditional_dpp_service_v1 import execute,unique

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  result=execute(json.loads(Path(a.input).read_text(),object_pairs_hook=unique))
 except (ValueError,TypeError,KeyError) as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
 print(json.dumps(result,sort_keys=True))
