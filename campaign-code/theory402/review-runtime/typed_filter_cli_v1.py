"""Strict typed transport adapter; root conditional-probability mathematics unchanged."""
from pathlib import Path
import argparse,json,runpy,sys
R=Path(__file__).resolve().parents[3]
SCHEMA='Theory402Work2RetainedFilterResponse-v1'
def pairs(items):
 out={}
 for key,value in items:
  if key in out:raise ValueError('Duplicate JSON key: '+key)
  out[key]=value
 return out
def output(status,reason=None,**kw):
 z=dict(schema=SCHEMA,status=status,automatic_promotions=0,native_ports=0,**kw)
 if reason is not None:z['reason']=reason
 print(json.dumps(z,sort_keys=True,allow_nan=False))
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 # Missing files and unexpected implementation failures remain operational failures.
 try:
  with open(a.input,'rb')as f:raw=f.read(16385)
 except OSError as e:output('execution-failed',str(e));return 1
 try:
  if len(raw)>16384:raise ValueError('Input exceeds 16384 bytes')
  z=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda s:(_ for _ in ()).throw(ValueError('Non-JSON number')))
 except(ValueError,TypeError,UnicodeError,RecursionError)as e:output('guard-rejected',str(e));return 2
 try:
  impl=runpy.run_path(str(R/'campaign-code/theory402/root/retained_filter_cli_v1.py'))
  out=impl['execute'](z)
 except(ValueError,TypeError,KeyError,ZeroDivisionError)as e:output('guard-rejected',str(e));return 2
 except(Exception)as e:output('execution-failed',type(e).__name__+': '+str(e));return 1
 if type(out)is not dict or out.get('schema')!=SCHEMA or out.get('status')!='PASS' or type(out.get('automatic_promotions'))is not int or out['automatic_promotions']!=0:output('execution-failed','Unexpected mathematical response');return 1
 out=dict(out,status='checked',native_ports=0);print(json.dumps(out,sort_keys=True,allow_nan=False));return 0
if __name__=='__main__':raise SystemExit(main())
