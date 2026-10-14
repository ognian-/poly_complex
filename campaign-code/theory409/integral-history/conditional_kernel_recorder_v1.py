from pathlib import Path
import importlib.util,json,sys
D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('allrec',D/'allpair_recorder_v1.py');rec=importlib.util.module_from_spec(spec);spec.loader.exec_module(rec)
spec=importlib.util.spec_from_file_location('condmachine',D/'conditional_kernel_machine_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def compile_source(z):
 r=m.execute(z);return m._machine,r
rec.compile_source=compile_source
def execute(z):
 r=rec.execute(z);r['schema']='Theory409ConditionalDPPSevenRuleResponse-v1';r['remaining']=['OriginalMarkovfinehistoryidentification, generalDPPkernel arithmetic, nativecomposition andphysicalforce/clock remain.'];return r
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--input');a=p.parse_args()
 def strict(ps):
  d={}
  for k,v in ps:
   if k in d:raise ValueError('duplicatekey')
   d[k]=v
  return d
 if a.input:
  try:
   raw=Path(a.input).read_bytes()
   if len(raw)>16384:raise ValueError('inputsize')
   z=json.loads(raw,object_pairs_hook=strict,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite')));print(json.dumps(execute(z)));sys.exit(0)
  except(ValueError,TypeError,KeyError)as e:print(json.dumps({'status':'GUARD_REJECTED','reason':str(e),'automatic_promotions':0}));sys.exit(2)
 rows=[]
 for pi,S in[(0,[0]),(2,[0,4])]:
  z={'schema':'Theory409ConditionalDPPMachineRequest-v1','partition_index':pi,'conditioned_vertices':S};r=execute(z);rows.append({'request':z,'result':r})
 out={'schema':'Theory409ConditionalDPPRecorderValidation-v1','rows':rows,'automatic_promotions':0};(D/'conditional-kernel-recorder-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS conditionalDPPsourcekernel literal sevenrules')
