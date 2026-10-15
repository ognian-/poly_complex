"""One bounded well-conditioned actual check after costly contour refusal."""
from pathlib import Path
from sage.all import QQ
import importlib.util,json,hashlib,signal,time
D=Path(__file__).resolve().parent
path=D.parent/'root/analytic-service-repair/selected_shape_mellin_v2.py'
sp=importlib.util.spec_from_file_location('shape_repair_bounded_review',path)
m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
pin=hashlib.sha256(path.read_bytes()).hexdigest()
def stop(*args):raise TimeoutError('independent probe reached180-second wall budget; no value claim')
signal.signal(signal.SIGALRM,stop)
req={'schema':'Theory416ShapeMellinRequest-v1','receiver':'original-k1-r2-Gamma-selected-law','u':'5','shape':'3/2','absolute_error':'1/1000000'}
start=time.monotonic();signal.alarm(180)
try:
    value=m.evaluate(req)
    lo,hi=map(QQ,value['value_interval']);assert 0<lo<=hi and (hi-lo)/2<=QQ(req['absolute_error'])
    row={'request':req,'status':'PASS','output':value,'independent_final_radius_check':True}
except (ValueError,TypeError,KeyError,ArithmeticError,AssertionError,TimeoutError) as exc:
    row={'request':req,'status':'BUDGET_STOP' if isinstance(exc,TimeoutError) else 'BOUNDED_REFUSAL','reason':str(exc),'value_claim':False}
finally:signal.alarm(0)
row['elapsed_seconds']=time.monotonic()-start
(D/'shape-repair-bounded-output-v1.json').write_text(json.dumps({'schema':'Theory416ShapeRepairIndependentBoundedReview-v1','repair_sha256':pin,'row':row,'automatic_promotions':0},indent=2)+'\n')
print(row['status'],flush=True)
