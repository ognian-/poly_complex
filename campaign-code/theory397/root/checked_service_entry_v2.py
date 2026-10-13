"""Strict bounded JSON entrance for the two current root checked services."""
from pathlib import Path
import argparse,importlib.util,json,sys
D=Path(__file__).resolve().parent
def unique(pairs):
 result={}
 for key,value in pairs:
  if key in result:raise ValueError('Duplicate JSON key')
  result[key]=value
 return result
def invalid_constant(value):raise ValueError('Nonfinite JSON constant')
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--service',choices=['zeta','nativebar','damping'],required=True);parser.add_argument('--input',required=True);a=parser.parse_args()
 try:
  raw=Path(a.input).read_bytes()
  if len(raw)>65536:raise ValueError('Request exceeds65536bytes')
  request=json.loads(raw,object_pairs_hook=unique,parse_constant=invalid_constant)
  name={'zeta':'af_zeta_extension_v1.py','nativebar':'native_itinerary_bar_v1.py','damping':'../analytic/damping_service_v1.py'}[a.service]
  spec=importlib.util.spec_from_file_location('current_checked_receiver',D/name);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
  evaluator=module.execute if a.service=='damping' else module.evaluate
  print(json.dumps(evaluator(request),sort_keys=True));return 0
 except (ValueError,TypeError,KeyError,IndexError,UnicodeError,RecursionError) as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));return 2
if __name__=='__main__':sys.exit(main())
