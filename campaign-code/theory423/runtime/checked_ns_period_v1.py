"""Strict request parser around actual geometric C49 period checker."""
from common_v1 import *
from checked_candidates_v1 import parse
from fractions import Fraction
import sys,subprocess,re
PROGRAM='campaign-code/theory423/root/ns_closed_period_service_v1.py'
def run(p):
 p=Path(p);before=p.read_bytes();r=parse(before.decode())
 if type(r)is not dict or set(r)!={'receiver','radius','orientation','turns','terms','subdivisions'}:raise ValueError('exact period request fields required')
 if r['receiver']!='actual-C49-E0-annular-A':raise ValueError('literal geometric receiver required')
 v=r['radius']
 if type(v)is not str or len(v)>40 or not re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',v)or str(Fraction(v))!=v:raise ValueError('canonical exact rational radius required')
 if any(type(r[k])is not int for k in ['orientation','turns','terms','subdivisions']):raise ValueError('genuine integer controls required')
 cmd=['bash','campaign-code/theory361/run-python.sh',PROGRAM,str(p.resolve())];x=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=120)
 if p.read_bytes()!=before:raise ValueError('request changed')
 out=parse(x.stdout);accepted=x.returncode==0 and out.get('status')=='checked-instance'
 return dict(schema='Theory423CheckedNSPeriod-v1',status='CHECKED-INSTANCE'if accepted else'GUARDED-REFUSAL',result=out,request=pin(p),implementation=pin(PROGRAM),command=cmd,exit_code=x.returncode,native_composable=False,automatic_promotions=0)
if __name__=='__main__':
 try:o=run(sys.argv[1]);print(json.dumps(o,indent=2));sys.exit(0 if o['status']=='CHECKED-INSTANCE'else 2)
 except(ValueError,KeyError,TypeError,OSError,subprocess.TimeoutExpired)as e:print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));sys.exit(2)
