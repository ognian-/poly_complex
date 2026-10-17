"""Changed direct-sequence comparison and isolated hostile dependency check."""
from pathlib import Path
import json,sys,importlib.util,tempfile,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def load(name,p):
 spec=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
pipeline=load('pipeline431',D/'dgr_pipeline_v1.py')
first=load('flex431',ROOT/'campaign-code/theory431/root/dgr_flex_service_v1.py')
sys.path.insert(0,str(ROOT/'campaign-code/theory431/analytic'))
second=load('trace431',ROOT/'campaign-code/theory431/analytic/cm_trace_v1.py')
from service_common_v1 import check_inputs
saved=json.loads((D/'changed-exceptional-output-v1.json').read_text());assert saved['status']=='PASS'
check_inputs();a=first.execute(saved['children'][0]['request']);b=second.evaluate(saved['children'][1]['request']);check_inputs()
assert a==saved['children'][0]['result'] and b==saved['children'][1]['result']
original=pipeline.D
with tempfile.TemporaryDirectory(prefix='theory431-hostile-pins-')as tmp:
 p=Path(tmp);pins=json.loads((D/'implementation-pins-v1.json').read_text());pins['dependencies'][0]['sha256']='0'*64;(p/'implementation-pins-v1.json').write_text(json.dumps(pins));pipeline.D=p
 refused=False
 try:pipeline.guard()
 except ValueError as e:refused='changed child dependency' in str(e)
 assert refused
pipeline.D=original;pipeline.guard()
out=dict(schema='Theory431TrajectoryDirectBaseline-v1',status='PASS',changed_profile='exceptional',direct_checker_calls=2,pipeline_checker_calls=2,first_output_exact_equal=True,second_output_exact_equal=True,changed_dependency_refused_in_isolated_manifest=True,authoritative_inputs_mutated=False,automatic_promotions=0)
(D/'baseline-and-guard-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
old=json.loads((D/'evaluation-v1.json').read_text());old['schema']='Theory431TrajectoryEvaluation-v2';old['direct_baseline']=out;old['hostile']=8
old['review_note']='V1 covers12CLIcases. V2adds actualindependentdirectsequence onexceptionalfiber andanisolateddigesthostile; no duplicatedfamilycredit.'
(D/'evaluation-v2.json').write_text(json.dumps(old,indent=2)+'\n');print('PASS directbaseline anddigesthostile')
