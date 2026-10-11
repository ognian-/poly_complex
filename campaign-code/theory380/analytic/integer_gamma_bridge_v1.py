"""Retained conditional integer-Gamma bridge via grouped uniform spacings."""
from fractions import Fraction as Q
from pathlib import Path
import argparse,json,random

def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','total','shapes','labels','bits','seed'} or d['schema']!='Theory380IntegerGammaBridgeInput-v1':raise ValueError('schema')
 if isinstance(d['total'],bool) or not isinstance(d['total'],(str,int)):raise ValueError('total rational')
 g=Q(d['total']);sh=d['shapes'];labels=d['labels'];B=d['bits'];seed=d['seed']
 if not 0<g<=2**64 or len(str(d['total']))>150:raise ValueError('total positive bound')
 if not isinstance(sh,list) or not 2<=len(sh)<=64 or any(isinstance(x,bool) or not isinstance(x,int) or x<=0 for x in sh) or sum(sh)>4096:raise ValueError('positive integer shapes and resource bound')
 if not isinstance(labels,list) or len(labels)!=len(sh) or any(not isinstance(x,str) or len(x)>100 for x in labels) or len(set(labels))!=len(labels):raise ValueError('distinct labels')
 if isinstance(B,bool) or not isinstance(B,int) or not 8<=B<=256 or isinstance(seed,bool) or not isinstance(seed,int) or not 0<=seed<2**64:raise ValueError('bits/seed')
 rng=random.Random(seed);prefixes=sorted(rng.getrandbits(B) for _ in range(sum(sh)-1));cuts=[Q(0)];k=0
 for a in sh[:-1]:k+=a;cuts.append(Q(2*prefixes[k-1]+1,2**(B+1)))
 cuts.append(Q(1));xs=[g*(cuts[i+1]-cuts[i]) for i in range(len(sh))];err=g/Q(2**B)
 assert sum(xs)==g and all(x>=0 for x in xs)
 return {'schema':'Theory380IntegerGammaBridgeOutput-v1','status':'checked-conditional-coupling','total':str(g),'shapes':sh,'labels':labels,'retained_sorted_bit_prefixes':prefixes,'masses':[str(x) for x in xs],'coordinate_absolute_error_bound':str(err),'l1_error_bound':str(len(sh)*err),'sum_preserved_exactly':True,'coupling':'For independent fair infinite uniforms, sorted midpoint approximation differs in each order statistic by <=2^(-B-1); grouped spacings have Dirichlet(shapes) law, hence continuous masses are independent common-rate Gammas conditioned on their total g.','source_rate_guard':'common rate cancels from the conditional density; unequal rates do not have this Dirichlet bridge','finite_values_may_have_zero_ties':True,'invertibility_guard':'The exact retained conditional fractions and total invert coarsening; finite rounded prefixes approximate fractions and do not recover independent original samples or discarded histories.','random_source':'seeded PRNG only reproducibility','semantic_executable':False,'native_ports':0,'automatic_promotions':0}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:o=run(json.loads(Path(args.input).read_text()))
 except (ValueError,KeyError,TypeError,ZeroDivisionError) as e:print(json.dumps({'schema':'Theory380IntegerGammaBridgeOutput-v1','status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
 print(json.dumps(o,indent=2))
