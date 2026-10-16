"""Strict candidate envelope for four current mathematical checkers.
No registry mutation, native composition, implicit receiver conversion or proof promotion.
python checked_candidates_v1.py SERVICE REQUEST.json
"""
from common_v1 import *
from fractions import Fraction
import sys,subprocess,re
SPECS={
 'moment5':dict(path='campaign-code/theory423/geometry/moment_arity5_service_v1.py',keys=['receiver','coefficient_ring','g','arity'],receiver='original-moment-cellular',rationals=['g']),
 'gamma-quantile':dict(path='campaign-code/theory423/analytic/gamma_quantile_v1.py',keys=['schema','receiver','shape','probability','width'],receiver='positive-Gamma-selection-external-iid',schema='Theory423GammaQuantileRequest-v1',rationals=['shape','probability','width']),
 'gem-rational':dict(path='campaign-code/theory423/analytic/gem_rational_v1.py',keys=['schema','receiver','alpha','selection_shape','attempt','global_error','prefixes'],receiver='original-Gamma-GEM-external-iid',schema='Theory423GEMIntervalRequest-v1',rationals=['alpha','selection_shape','global_error']),
 'central-divisor':dict(path='campaign-code/theory423/integral-history/central_divisor_check_v1.py',keys=['schema','receiver','map','a','b'],receiver='actual-central-122-GxF',schema='Theory423CentralDivisorRequest-v1',rationals=[])}
def pairs(ps):
 d={}
 for k,v in ps:
  if k in d:raise ValueError('duplicate JSON key: '+k)
  d[k]=v
 return d
def parse(s):
 if len(s)>100000:raise ValueError('request byte cap100000')
 return json.loads(s,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON literal: '+x)))
def contract(service,req):
 if service not in SPECS:raise ValueError('unknown service')
 sp=SPECS[service]
 if type(req)is not dict or set(req)!=set(sp['keys']):raise ValueError('exact service fields required')
 if req['receiver']!=sp['receiver']:raise ValueError('literal receiver mismatch; no implicit cast')
 if 'schema'in sp and req['schema']!=sp['schema']:raise ValueError('exact mathematical schema required')
 for k in sp['rationals']:
  v=req[k]
  if type(v)is not str or not re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',v) or len(v)>120:raise ValueError('canonical bounded rational string required: '+k)
  if str(Fraction(v))!=v:raise ValueError('reduced canonical rational string required: '+k)
 if service=='moment5':
  if type(req['arity'])is not int or req['arity']!=5 or req['coefficient_ring']!='Q':raise ValueError('exact arity5 overQ required')
 elif service=='gem-rational':
  if type(req['attempt'])is not int or not 1<=req['attempt']<=32:raise ValueError('integer attempt1..32 required')
  if type(req['prefixes'])is not list or len(req['prefixes'])>20002:raise ValueError('bounded prefix list required')
  for z in req['prefixes']:
   if type(z)is not list or len(z)!=2 or any(type(v)is not int for v in z):raise ValueError('exact integer prefix pairs required')
 elif service=='central-divisor':
  if req['map']!='phi-2mu-dualeta-degree72' or any(type(req[k])is not int for k in ['a','b']):raise ValueError('fixed actual map and integer coefficients required')
 return sp

def run(service,request_path):
 p=Path(request_path);before=p.read_bytes();req=parse(before.decode());sp=contract(service,req);command=['bash','campaign-code/theory361/run-python.sh',sp['path']]+(['--request']if service=='central-divisor'else[])+[str(p.resolve())]
 result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=120)
 if p.read_bytes()!=before:raise ValueError('request changed during execution')
 try:out=parse(result.stdout)
 except Exception:raise RuntimeError('mathematical checker did not return valid JSON; '+result.stderr[-300:])
 accepted=result.returncode==0 and out.get('status')in ['PASS','accepted']
 return dict(schema='Theory423CheckedCandidateResponse-v1',service=service,status='CHECKED-INSTANCE' if accepted else 'GUARDED-REFUSAL',request=pin(p),implementation=pin(sp['path']),command=command,exit_code=result.returncode,result=out,automatic_promotions=0,native_composable=False,registry_admission=False,root_adjudicated=False)
if __name__=='__main__':
 try:
  if len(sys.argv)!=3:raise ValueError('service and request path required')
  out=run(sys.argv[1],sys.argv[2]);print(json.dumps(out,indent=2));sys.exit(0 if out['status']=='CHECKED-INSTANCE' else 2)
 except (ValueError,KeyError,TypeError,OSError,RuntimeError,subprocess.TimeoutExpired)as e:
  print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0,native_composable=False)));sys.exit(2)
