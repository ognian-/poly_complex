"""Uniform guarded service envelope for public-registry review; root admission pending."""
from common_v1 import *
from checked_candidates_v1 import parse,run as run_four
from checked_ns_period_v1 import run as run_ns
import sys,tempfile,subprocess

def execute(service,p):
 p=Path(p);raw=p.read_bytes();r=parse(raw.decode())
 if type(r)is not dict or set(r)!={'schema','service','parameters'}or r['schema']!='Theory423CheckedServiceRequest-v1'or r['service']!=service or service not in ['moment5','gamma-quantile','gem-rational','central-divisor','ns-period']:raise ValueError('exact outer service envelope required')
 with tempfile.TemporaryDirectory(prefix='.theory423-candidate-',dir=D)as temp:
  q=Path(temp)/'request.json';q.write_text(json.dumps(r['parameters'],sort_keys=True));result=run_ns(q)if service=='ns-period'else run_four(service,q)
  result.pop('request',None);result['parameter_digest']=sha256(canonical(r['parameters'])).hexdigest();result['canonical_parameters']=r['parameters']
  # Temporary canonical path is implementation detail, not persistent evidence.
  result.pop('command',None)
 if p.read_bytes()!=raw:raise ValueError('outer request changed during execution')
 return dict(schema='Theory423PublishedCandidateResponse-v4',status=('CHECKED-INSTANCE' if result['status']=='CHECKED-INSTANCE' else 'guard-rejected'),service=service,request=dict(bytes=len(raw),sha256=sha256(raw).hexdigest(),origin='caller bytes frozen before execution'),result=result,root_admission_pending=True,native_composable=False,automatic_promotions=0)
def safe_execute(service,p):
 try:return execute(service,p)
 except (RuntimeError,subprocess.TimeoutExpired)as e:return dict(schema='Theory423PublishedCandidateResponse-v4',status='guard-rejected',reason_kind='bounded-operational-refusal',reason=str(e),mathematical_obstruction=False,automatic_promotions=0)
 except (ValueError,KeyError,TypeError,OSError)as e:return dict(schema='Theory423PublishedCandidateResponse-v4',status='guard-rejected',reason_kind='request-or-guard-refusal',reason=str(e),mathematical_obstruction=False,automatic_promotions=0)
if __name__=='__main__':
 o=safe_execute(sys.argv[1],sys.argv[2]);print(json.dumps(o,indent=2));sys.exit(0 if o['status']=='CHECKED-INSTANCE'else 2)
