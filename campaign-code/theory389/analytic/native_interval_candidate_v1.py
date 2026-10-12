"""Root-review candidate exposing the reviewed interval rules; no automatic install."""
from pathlib import Path
import runpy,sys,json,hashlib
ROOT=Path(__file__).resolve().parents[3];P=ROOT/'campaign-code/theory388/analytic';sys.path.insert(0,str(P))
SOURCE=P/'interval_lowering_v1.py'
EXPECTED='84b04b2181e08e99ce81f9a44af30d4a7025e1cedca03c239f3242508006515b'
if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=EXPECTED:raise RuntimeError('reviewed producer dependency changed')
impl=runpy.run_path(str(SOURCE));RULES=impl['RULES'];INTERFACES=impl['INTERFACES'];RAW_TYPES={'EulerRequest388'}
def run(d):
 if set(d)!= {'schema','request','checker_budget'} or d['schema']!='Theory389NativeIntervalCandidate-v1':raise ValueError('strict candidate schema')
 request=d['request'];result=impl['run']({'schema':'Theory388IntervalLowering-v1','request':request,'checker_budget':d['checker_budget']})
 return {'status':result['status'],'root_registration_required':True,'global_native_install_performed':False,'candidate_rule_names':[r.name for r in RULES],'result':result,'automatic_promotions':0}
if __name__=='__main__':print(json.dumps(run(json.load(open(sys.argv[1]))),indent=2))
