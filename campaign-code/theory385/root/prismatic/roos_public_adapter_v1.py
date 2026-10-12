"""Strict public-schema adapter for the frozen finite prefix constructor."""
import json,sys
from roos_prefix_certificate_v1 import certificate

def run(q):
 if type(q) is not dict or set(q)!={'schema','r','row','depth'} or q['schema']!='CMReducedSolidPrefixInput-v1':
  raise ValueError('literal CMReducedSolidPrefixInput-v1 schema and exact fields required')
 return certificate({k:q[k] for k in ['r','row','depth']})
if __name__=='__main__':
 try:
  with open(sys.argv[1]) as f:q=json.load(f)
  print(json.dumps(run(q),sort_keys=True,indent=2))
 except (ValueError,TypeError,KeyError,IndexError,OSError,json.JSONDecodeError) as e:
  print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
