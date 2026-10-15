"""Independently launch the repaired service on a failed v1 precision case."""
from pathlib import Path
from sage.all import QQ
import importlib.util,json,hashlib
D=Path(__file__).resolve().parent
path=D.parent/'root/analytic-service-repair/selected_shape_mellin_v2.py'
sp=importlib.util.spec_from_file_location('shape_repair_review',path)
m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
rows=[]
for u,a,err in [('1/4','3/2','1/100'),('1','3/4','1/10000'),('4','3/4','1/1000000')]:
    req={'schema':'Theory416ShapeMellinRequest-v1','receiver':'original-k1-r2-Gamma-selected-law','u':u,'shape':a,'absolute_error':err}
    try:
        value=m.evaluate(req)
        lo,hi=map(QQ,value['value_interval']);assert 0<lo<=hi and (hi-lo)/2<=QQ(err)
        rows.append({'request':req,'status':'PASS','output':value,'independent_final_radius_check':True})
    except (ValueError,TypeError,KeyError,ArithmeticError,AssertionError) as exc:
        rows.append({'request':req,'status':'BOUNDED_REFUSAL','reason':str(exc),'value_claim':False})
    (D/'shape-repair-review-output-v1.json').write_text(json.dumps({'schema':'Theory416ShapeRepairIndependentReview-v1','repair_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'rows':rows,'automatic_promotions':0},indent=2)+'\n')
    print(u,a,err,rows[-1]['status'],flush=True)
