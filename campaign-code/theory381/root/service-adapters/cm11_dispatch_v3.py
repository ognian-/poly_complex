"""Typed dispatcher adapter for the reviewed CM11 mathematical kernels."""
from pathlib import Path
import argparse, hashlib, importlib.util, json, sys
ROOT=Path(__file__).resolve().parents[4]
REVIEW=ROOT/'campaign-code/theory381/review-geometry'
SPECS={
 'lattice':('cm11_divisor_lattice_v2.py','306baeba30f91a36dd676748c9e488e2da8c03de3e3ac25a08673dfc5f7b9bff','CM11DivisorLatticeInput-v1','CM11DivisorLatticeResult-v1'),
 'bar':('cm11_bar_cochains_v2.py','8d33cf3d98400fc49346ce131058720e153212faf029a8bcaaba359d903201d8','CM11BarCochainInput-v1','CM11BarCochainResult-v1')}
def main(kind):
 name,digest,ins,outs=SPECS[kind]
 parser=argparse.ArgumentParser(); parser.add_argument('--input',required=True); args=parser.parse_args()
 try:
  sys.path.insert(0,str(REVIEW))
  from service_guard_v2 import read_bounded_input, DependencyRejected, DEPENDENCY_SHA256
  data=read_bounded_input(args.input)
  if data.get('schema')!=ins:raise ValueError('exact typed receiver schema required')
  payload={k:v for k,v in data.items() if k!='schema'}
  path=REVIEW/name
  if hashlib.sha256(path.read_bytes()).hexdigest()!=digest:raise ValueError('reviewed mathematical kernel digest mismatch')
  spec=importlib.util.spec_from_file_location('cm11_kernel_'+kind,path); module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
  result=module.run(payload)
  result.update(schema=outs,status='checked',service_entrypoint_version=3,dependency_sha256=DEPENDENCY_SHA256,native_composable=False,authority_boundary='Typed wrapper of independently reviewed CM11 computation; local marking and imported geometric descent remain explicit.')
  code=0
 except (OSError,ValueError,TypeError,KeyError,UnicodeError,RecursionError) as exc:
  result=dict(schema=outs,status='guard-rejected',reason=str(exc),automatic_promotions=0);code=2
 print(json.dumps(result,indent=2));sys.exit(code)
