"""Exit-code and response-schema adapter; original mathematics is unchanged."""
from pathlib import Path
import argparse,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[3]
SERVICES={
 'perpetuity':('campaign-code/theory401/root/strict_perpetuity_cli_v1.py',['--input'],'Theory401OriginalThorinTailResponse-v1'),
 'cech':('campaign-code/theory401/geometry/cech_frobenius_service_v1.py',[],'Theory401OriginalCechFrobeniusResponse-v1')}
def main():
 p=argparse.ArgumentParser();p.add_argument('--service',choices=SERVICES,required=True);p.add_argument('--input',required=True);a=p.parse_args()
 implementation,arguments,schema=SERVICES[a.service]
 try:
  child=subprocess.run([sys.executable,'-B',implementation,*arguments,a.input],cwd=ROOT,capture_output=True,text=True,timeout=110)
  if child.returncode!=0 or child.stderr:raise ValueError('Underlying calculator failed without a checked response')
  out=json.loads(child.stdout)
  if type(out)is not dict or out.get('status')not in ('checked','guard-rejected') or type(out.get('automatic_promotions'))is not int or out['automatic_promotions']!=0 or out.get('native_ports')!=0:raise ValueError('Unexpected calculator response')
  out['schema']=schema
 except (ValueError,TypeError,OSError,subprocess.SubprocessError)as e:out={'schema':schema,'status':'guard-rejected','reason':str(e),'automatic_promotions':0,'native_ports':0}
 print(json.dumps(out,sort_keys=True,allow_nan=False));return 0 if out['status']=='checked'else 2
if __name__=='__main__':raise SystemExit(main())
