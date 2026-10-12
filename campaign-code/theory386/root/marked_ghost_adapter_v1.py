"""Typed transport for the independently reviewed finite marked-complex checker."""
from pathlib import Path
import argparse,json,runpy,sys
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'apoly'))
from checked_source_service_qualified import strict_input

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  b=Path(a.input).read_bytes()
  if len(b)>4096:raise ValueError('Input byte bound4096')
  q=strict_input(b)
  if type(q)is not dict or q.get('schema')!='MarkedDerivedGhostInput-v1':raise ValueError('Literal MarkedDerivedGhostInput-v1 required')
  q=dict(q);q.pop('schema')
  check=runpy.run_path(str(R/'campaign-code/theory386/geometry/marked_ghost_v1.py'))['check']
  result=check(q)
  print(json.dumps(dict(schema='MarkedDerivedGhostOutput-v1',status='checked',result=result,automatic_promotions=0,native_composable=False)))
  return 0
 except(ValueError,TypeError,KeyError,AssertionError,OSError,UnicodeError,RecursionError)as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));return 2
if __name__=='__main__':sys.exit(main())
