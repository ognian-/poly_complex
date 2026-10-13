"""Exit-code and response-schema adapter; original mathematics is unchanged."""
from pathlib import Path
import argparse,json,subprocess,sys,runpy,io,contextlib
ROOT=Path(__file__).resolve().parents[3]
SERVICES={
 'perpetuity':('campaign-code/theory401/root/strict_perpetuity_cli_v1.py',['--input'],'Theory401OriginalThorinTailResponse-v1'),
 'cech':('campaign-code/theory401/geometry/cech_frobenius_service_v1.py',[],'Theory401OriginalCechFrobeniusResponse-v1')}
def pairs(items):
 out={}
 for k,v in items:
  if k in out:raise ValueError("Duplicate JSON key")
  out[k]=v
 return out
def main():
 p=argparse.ArgumentParser();p.add_argument('--service',choices=SERVICES,required=True);p.add_argument('--input',required=True);a=p.parse_args()
 implementation,arguments,schema=SERVICES[a.service]
 try:
  with open(a.input,'rb')as stream:raw=stream.read(2049)
  if len(raw)>2048:raise ValueError('Request exceeds 2048 bytes')
  request=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('Nonfinite JSON')))
  if type(request)is not dict:raise ValueError('JSON object required')
 except (ValueError,TypeError,UnicodeError,RecursionError)as e:
  print(json.dumps({'schema':schema,'status':'guard-rejected','reason':str(e),'automatic_promotions':0,'native_ports':0},sort_keys=True));return 2
 try:
  capture=io.StringIO();old_argv=sys.argv
  try:
   sys.argv=[implementation,*arguments,a.input]
   with contextlib.redirect_stdout(capture):runpy.run_path(str(ROOT/implementation),run_name='__main__')
  finally:sys.argv=old_argv
  out=json.loads(capture.getvalue())
  if type(out)is not dict or out.get('status')not in ('checked','guard-rejected') or type(out.get('automatic_promotions'))is not int or out['automatic_promotions']!=0 or out.get('native_ports')!=0:raise ValueError('Unexpected calculator response')
  out['schema']=schema
 except (ValueError,TypeError,OSError,subprocess.SubprocessError)as e:out={'schema':schema,'status':'execution-failed','reason':str(e),'automatic_promotions':0,'native_ports':0}
 print(json.dumps(out,sort_keys=True,allow_nan=False));return 0 if out['status']=='checked'else 2 if out['status']=='guard-rejected'else 1
if __name__=='__main__':raise SystemExit(main())
