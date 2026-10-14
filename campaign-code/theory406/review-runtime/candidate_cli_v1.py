"""Strict public adapters for four separately callable Theory406 receivers.

The adapter normalizes JSON schemas and rejection exit codes. It changes no
producer mathematics and grants no native capability. Original recorder
requests preserve their predecessor input schema, with a distinct output.
"""
from pathlib import Path
from hashlib import sha256
import argparse, importlib.util, json, sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
SPECS = {
 'recorder': ('Theory405BinaryFilterMachineRequest-v1', 'Theory406OriginalSevenRuleLoweringResponse-v1', 16384,
   'campaign-code/theory406/integral-history/recorder_lowering_v1.py', 'execute', {
    'campaign-code/theory406/integral-history/recorder_lowering_v1.py':'166e5d5a966d8ecd4eb5e36a255c6fc5a48d19ff3cbd1f9973ac789e2594471f',
    'campaign-code/theory405/review-integral/binary_filter_machine_v2.py':'de1f83a54082c18455273a8c4905468fc56314fa240b9c8bbdadca4fcbbddc08',
    'campaign-code/theory403/root-cantor/integer_filter_v1.py':'df54f18b7342bc8f5906babf0c5548135b24b4f2fa4423e1d03a2c5b11cf10ce'}),
 'af': ('Theory406AFExpectationRepairRequest-v1','Theory406AFExpectationRepairResponse-v1',4096,
   'campaign-code/theory406/review-analytic/af_strict_service_v1.py','check_request',{
    'campaign-code/theory406/review-analytic/af_strict_service_v1.py':'d9711250463764eb1522db829a69647535f7de1e649a9d5343dbfd0002334b04',
    'campaign-code/theory406/analytic/af_repair_v1.py':'10403f3a0ebe2ad8a23f6d892df9637f01b9aa3a78d136fa1b1b838cdeea5672',
    'campaign-code/theory403/root-cantor/af-intertwining-v1.json':'812f3031539d6ff175425053eaef7037c821541eacbf813547a9662f0fe2e8f0'}),
 'anti': ('Theory406OriginalAntiDivisorRequest-v1','Theory406OriginalAntiDivisorResponse-v1',16384,
   'campaign-code/theory406/root/marking/original_anti_divisor_service_v1.py','check',{
    'campaign-code/theory406/root/marking/original_anti_divisor_service_v1.py':'a6e6c780640c103e9657f7060da73beda3149da8e617b1b13f992087df64359b',
    'campaign-code/theory406/root/marking/conic-service-dependencies-v1.json':'1ff2f7baff7c5956ab451d3c3bb8f85fe7a3ba0d5576e25cc6e92fc58dbc89f4',
    'campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json':'083a644b06d2a90e87e48e7d286f901a45f372213585ecf2b816408d55cdbb8b'}),
 'hermitian': ('Theory406HermitianTripleRequest-v1','Theory406HermitianTripleResponse-v1',4096,
   'campaign-code/theory406/geometry/hermitian_triple_service_v1.py','run',{
    'campaign-code/theory406/geometry/hermitian_triple_service_v1.py':'b6789e4756bf12cc56a720dd64f92bcf4717eed8a3d6f1eaf06c19198b987bed',
    'campaign-code/theory406/geometry/Hermitian-all2-output-v1.json':'b5ffef030661fb0e2e78843c5fb1bf20fb910a478d0be9cff2ba7d16f77dfd36'}),
}

def no_duplicates(items):
 result={}
 for k,v in items:
  if k in result: raise ValueError('Duplicate JSON key: '+k)
  result[k]=v
 return result

def no_constant(value):
 raise ValueError('Nonfinite JSON constant: '+value)

def check(family, request):
 schema,response,limit,path,function,pins=SPECS[family]
 if type(request)is not dict or request.get('schema')!=schema:
  raise ValueError('Exact supplied receiver schema required')
 required={'recorder':{'schema','partition','counts','history'},'af':{'schema','receiver','transition','rotation'},'anti':{'schema','original16','embedding'},'hermitian':{'schema','receiver','shifts'}}[family]
 if set(request)!=required: raise ValueError('Exact required request fields only')
 for relative,digest in pins.items():
  if sha256((ROOT/relative).read_bytes()).hexdigest()!=digest:
   raise RuntimeError('Changed pinned dependency: '+relative)
 spec=importlib.util.spec_from_file_location('theory406_checked_'+family,ROOT/path)
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 q={k:v for k,v in request.items()if k!='schema'}if family in('af','hermitian')else request
 result=getattr(module,function)(q)
 if type(result)is not dict or result.get('automatic_promotions')!=0:
  raise RuntimeError('Producer returned unexpected authority')
 if family=='anti' and result.get('complete_requested_class')is False:
  if not any(v!='0'for v in result['remaining_original16']):raise RuntimeError('Missing nonzero invariant residual')
 # PASS for anti certifies its projection. The complete flag is retained and
 # must be inspected before interpreting the supplied full class as realized.
 return dict(result,schema=response)

def main():
 parser=argparse.ArgumentParser();parser.add_argument('--family',required=True,choices=tuple(SPECS));parser.add_argument('--input',required=True);a=parser.parse_args()
 try:
  with Path(a.input).open('rb')as stream:raw=stream.read(SPECS[a.family][2]+1)
  if len(raw)>SPECS[a.family][2]:raise ValueError('Input byte bound exceeded')
  request=json.loads(raw,object_pairs_hook=no_duplicates,parse_constant=no_constant)
  out=check(a.family,request);code=0
 except(ValueError,UnicodeDecodeError,RecursionError,OverflowError)as error:
  out=dict(status='rejected',reason=str(error),automatic_promotions=0);code=2
 except(OSError,RuntimeError,AssertionError,KeyError,TypeError)as error:
  out=dict(status='execution-error',reason=str(error),automatic_promotions=0);code=3
 print(json.dumps(out,allow_nan=False));return code

if __name__=='__main__':raise SystemExit(main())
