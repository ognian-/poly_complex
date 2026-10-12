"""Public bounded subprocess dispatcher; exposes checked instances, no atlas mutation."""
from pathlib import Path
import argparse,json,subprocess,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
SERVICES={'local':'local_coefficients_v1.py','law':'source_law_prism_v1.py','jets':'jets_v1.py','exterior':'exterior_nonunimodular_v1.py','transpose':'transpose_framing_v1.py','sevenary':'sevenary_v1.py'}
def main():
 p=argparse.ArgumentParser();p.add_argument('--service',required=True,choices=SERVICES);p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>5000:raise ValueError('Input byte limit5000')
  z=json.loads(f.read_text())
  if type(z)is not dict:raise ValueError('Public dispatcher requires JSON object')
  cmd=[str(ROOT/'campaign-code/theory361/run-python.sh'),str(D/SERVICES[a.service]),'--input',str(f.resolve())]
  r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,timeout=190 if a.service=='sevenary'else 130)
  if len(r.stdout)>4000000:raise ValueError('Output byte limit4000000')
  out=json.loads(r.stdout)
  if type(out)is not dict or out.get('status')not in('checked','guard-rejected','bounded-resource-stop'):raise ValueError('Invalid checked-instance output')
  print(json.dumps(out));return r.returncode
 except subprocess.TimeoutExpired:print(json.dumps(dict(status='bounded-resource-stop',reason='Public dispatcher wall limit',automatic_promotions=0)));return 3
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
if __name__=='__main__':sys.exit(main())
