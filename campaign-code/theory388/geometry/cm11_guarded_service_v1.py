"""Callable pairing/metric adapter whose geometric producer is content pinned."""
from sage.all import QQ,ZZ,matrix
from pathlib import Path
import json,hashlib,argparse
P=Path(__file__).parent
EXPECTED_COMPOSITION='f82f64abe82da7e1df12bfa21a0e0d0c538fd6314e33218dcf168ac667045eec'
EXPECTED_ORDER='6e5fb54aec1f3a8ee28ef2fed0c01015525b1c0ddae688a5562c36a29d49e152'

def pairs(items):
 d={}
 for k,v in items:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d

def execute(p):
 req={'schema','producer_sha256','divisor_rows','curve_rows'}
 if type(p)is not dict or set(p)!=req or p['schema']!='theory388-CM11-marked-request-v1':raise ValueError('exact request schema required; no substitute metric accepted')
 raw=(P/'CM11-integral-composition-v1.json').read_bytes();sha=hashlib.sha256(raw).hexdigest()
 if sha!=EXPECTED_COMPOSITION or p['producer_sha256']!=EXPECTED_COMPOSITION:raise ValueError('actual norm-divisor producer digest mismatch')
 order_raw=(P/'CM11-order-pairing-v1.json').read_bytes()
 if hashlib.sha256(order_raw).hexdigest()!=EXPECTED_ORDER:raise ValueError('actual order/curve producer digest mismatch')
 q=json.loads(raw);o=json.loads(order_raw)
 def rows(r):
  if type(r)is not list or not 1<=len(r)<=25 or any(type(v)is not list or len(v)!=25 or any(type(x)is not int or abs(x)>1000 for x in v)for v in r):raise ValueError('1..25 integral25-coordinate rows, |coefficient|<=1000; bool excluded')
  return matrix(ZZ,r)
 D=rows(p['divisor_rows']);C=rows(p['curve_rows']);L=matrix(QQ,q['divisor_norm_lattice_basis']);W=matrix(ZZ,o['curve_pairing_lattice_basis']);H=matrix(QQ,q['norm_gram']);T=matrix(QQ,q['norm_action']);B=C*W*L.transpose()*D.transpose();G=D*H*D.transpose()
 assert B.denominator()==1 and G.denominator()==1
 return {'schema':'theory388-CM11-marked-response-v1','producer_sha256':sha,'pairing':[[int(x)for x in r]for r in B],'rosati_gram':[[int(x)for x in r]for r in G],'divisor_images_frobenius':[[str(x)for x in r]for r in D*T],'metric_rank':int(G.rank()),'curve_theta_degrees':[int(x)for x in (C*W).column(0)],'authority':'separately callable exact actual-producer adapter','native_composable':False,'full_NS_saturation':False,'Chow_descent':False,'automatic_promotions':0}

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);ap.add_argument('--output',required=True);a=ap.parse_args()
 try:
  raw=Path(a.input).read_bytes()
  if len(raw)>100000:raise ValueError('request too large')
  out=execute(json.loads(raw,object_pairs_hook=pairs));code=0
 except(ValueError,TypeError,KeyError)as e:out={'status':'guard-rejected','reason':str(e),'automatic_promotions':0};code=2
 Path(a.output).write_text(json.dumps(out,indent=2)+'\n');raise SystemExit(code)
