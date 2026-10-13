"""Reviewed parameter semantics for the frozen five-scale interval certificate."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,argparse,sys
D=Path(__file__).resolve().parent
AUTHOR=D.parent/'analytic/five_scale_service_v1.py'
AUTHOR_SHA='2953463a25e7afecd57c20d95469f40eaf7d1b8dfdf6a0fd9f08480dc7d306ee'

def unique(pairs):
 out={}
 for k,v in pairs:
  if k in out:raise ValueError('Duplicate JSON key')
  out[k]=v
 return out
def bad(x):raise ValueError('Nonfinite JSON constant')
def execute(z):
 raw=AUTHOR.read_bytes()
 if sha256(raw).hexdigest()!=AUTHOR_SHA:raise ValueError('Pinned primary implementation changed')
 s=importlib.util.spec_from_file_location('frozen_five_scale',AUTHOR);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
 out=m.execute(z)
 out['schema']='Theory398FiveScaleWitness-v2'
 out['matched']=['normalization','first six simple right Mellin residues','requested rational regular p1','requested rational regular p2']
 out['regular_value_semantics']={'matched_parameters':out['parameter_values'],'actual_original_parameters':'The exact original values lie in the certified parameter rectangle; they are not identified with this rational request.','original_law_fibre_exists_in_family':True,'request_identified_as_original_law_fibre':False}
 out['authority']='Instantiation of a frozen interval-contraction theorem at the requested rational parameters; the family contains a fibre at the actual original regular values. No fresh root recomputation or whole-law equality.'
 out['primary_output_semantics_corrected']=True
 return out

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes()
  if len(raw)>2048:raise ValueError('Request exceeds2048bytes')
  out=execute(json.loads(raw,object_pairs_hook=unique,parse_constant=bad));print(json.dumps(out,sort_keys=True));return 0
 except (ValueError,TypeError,KeyError,IndexError,UnicodeError,RecursionError)as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));return 2
if __name__=='__main__':sys.exit(main())
