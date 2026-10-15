"""Exact fair-bit sampler on pinned original history/DPP joint laws.
Finite prefixes may need more bits. The probability theorem requires an
independent infinite fair-bit input; this CLI checks retained prefixes only.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import lcm
import json,argparse,hashlib
SOURCE=Path('campaign-code/theory413/integral-history/dpp-history-couplings-v1.json')
DIGEST='ba0f94885eb6d62483469859377e19e8186583e1e5870715f5a38c2d8d7a2f2b'
def table(which):
 raw=SOURCE.read_bytes()
 if hashlib.sha256(raw).hexdigest()!=DIGEST:raise ValueError('receiver digest changed')
 row=json.loads(raw)['rows'][which];J=[[Q(x)for x in r]for r in row['coupling']['joint']];den=lcm(*(x.denominator for r in J for x in r));weights=[(i,j,int(x*den))for i,r in enumerate(J)for j,x in enumerate(r)if x];assert sum(w for i,j,w in weights)==den
 return row,J,den,weights
def execute(z):
 if type(z)is not dict or set(z)!={'schema','receiver','fair_bit_prefix'}or z['schema']!='Theory414RetainedCouplingSamplerRequest-v1':raise ValueError('exact request schema')
 k,bits=z['receiver'],z['fair_bit_prefix']
 if type(k)is not int or k not in range(3):raise ValueError('receiver integer 0..2')
 if type(bits)is not str or len(bits)>65536 or any(b not in '01'for b in bits):raise ValueError('binary prefix <=65536')
 row,J,den,ws=table(k);width=(den-1).bit_length();trials=[]
 for start in range(0,len(bits)-width+1,width):
  n=int(bits[start:start+width],2);trials.append(n)
  if n>=den:continue
  pos=0
  for i,j,w in ws:
   if pos<=n<pos+w:
    return {'schema':'Theory414RetainedCouplingSamplerResponse-v1','status':'SAMPLED','receiver':k,'left_vertex':row['right_vertex_labels'][i],'right_vertex':row['right_vertex_labels'][j],'joint_probability':str(J[i][j]),'accepted_integer':n,'integer_interval':[pos,pos+w],'denominator':den,'trial_bit_width':width,'retained_trial_integers':trials,'consumed_bits':start+width,'unconsumed_prefix':bits[start+width:],'source_law':'independent fair bits on {0,1}^N; finite checked prefix alone is not evidence of randomness','native_composable':False,'physical_clock_identified':False,'automatic_promotions':0}
   pos+=w
 return {'schema':'Theory414RetainedCouplingSamplerResponse-v1','status':'NEEDS_MORE_BITS','receiver':k,'denominator':den,'trial_bit_width':width,'retained_trial_integers':trials,'consumed_rejected_bits':len(trials)*width,'pending_suffix':bits[len(trials)*width:],'automatic_promotions':0}
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  def obj(items):
   z={}
   for k,v in items:
    if k in z:raise ValueError('duplicate key')
    z[k]=v
   return z
  raw=Path(a.input).read_bytes()
  if len(raw)>66000:raise ValueError('input byte budget')
  out=execute(json.loads(raw,object_pairs_hook=obj));print(json.dumps(out));return 0
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps({'status':'GUARD_REJECTED','reason':str(e),'automatic_promotions':0}));return 2
if __name__=='__main__':raise SystemExit(main())
