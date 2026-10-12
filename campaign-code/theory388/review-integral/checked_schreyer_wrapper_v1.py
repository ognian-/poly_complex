"""Strict bounded public contract around the pinned Q degree-three lift kernel.

Input relation coefficients are literal integers; the executed reductions are
over Q. Integral Smith/Tor comparison remains a separate checked construction.
"""
from pathlib import Path
import argparse,hashlib,importlib.util,json,sys
sys.dont_write_bytecode=True
KERNEL=Path(__file__).resolve().parents[1]/'integral-history/schreyer_service_v1.py'
KERNEL_SHA256='0711881a71848a0fd4e86154b5670b2c215d698714eea5d5552db4f8bf0a5754'
def need(ok,reason):
 if not ok:raise ValueError(reason)
def unique(pairs):
 out={}
 for k,v in pairs:
  need(k not in out,'duplicate JSON key: '+k);out[k]=v
 return out
def strict_run(raw):
 need(type(raw)is bytes and len(raw)<=100000,'100000 byte input bound')
 d=json.loads(raw,object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
 need(type(d)is dict and set(d)=={'schema','coefficient','relations','square_ideal','odd_sign'},'exact input fields')
 need(type(d['schema'])is str and d['schema']=='Theory388LeftSchreyer-v1','Theory388LeftSchreyer-v1 required')
 need(type(d['coefficient'])is str and d['coefficient']=='Q','coefficient Q required')
 need(type(d['square_ideal'])is bool and d['square_ideal']is True,'literal true square_ideal required')
 need(type(d['odd_sign'])is int and d['odd_sign']==-1,'literal integer odd_sign=-1 required')
 R=d['relations'];need(type(R)is list and len(R)==2 and all(type(r)is list and len(r)==2 for r in R),'two by two relation coefficient table')
 need(all(type(a)is int and abs(a).bit_length()<=256 for r in R for a in r),'literal integer relation coefficients of at most256bits; no bool,float,string')
 need(R[0][0]*R[1][1]-R[0][1]*R[1][0]!=0,'independent relation block')
 need(hashlib.sha256(KERNEL.read_bytes()).hexdigest()==KERNEL_SHA256,'pinned kernel digest mismatch')
 spec=importlib.util.spec_from_file_location('pinned_schreyer_kernel',KERNEL);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 out=mod.run(d);out['input_sha256']=hashlib.sha256(raw).hexdigest();out['wrapper_schema']='Theory388StrictLeftSchreyerContract-v1';out['kernel_sha256']=KERNEL_SHA256
 out['authority']='Bounded degree3 Q lift from two literal integer xy/xz relations; separate integral Smith/Tor calculation required.'
 out['native_composable']=False;out['automatic_promotions']=0
 return out
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  raw=Path(args.input).read_bytes();out=strict_run(raw);print(json.dumps(out,default=str,sort_keys=True))
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError,OSError,RecursionError,AssertionError)as e:
  print(json.dumps({'status':'guard-rejected','reason':str(e),'automatic_promotions':0},sort_keys=True));raise SystemExit(2)
if __name__=='__main__':main()
