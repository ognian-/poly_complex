"""Strict small rational JSON boundary shared by Theory383 analytic checkers."""
from fractions import Fraction as Q
from pathlib import Path
import json,re,argparse
from sage.all import RealIntervalField, RealBallField, ComplexBallField, QQ
R=RealIntervalField(320); B=RealBallField(320); C=ComplexBallField(320)
def rational(x):
 if isinstance(x,bool) or not isinstance(x,(str,int)): raise ValueError('exact rational string or integer required')
 if isinstance(x,str) and (len(x)>120 or re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',x) is None): raise ValueError('rational syntax')
 q=Q(x)
 if abs(q.numerator).bit_length()>256 or q.denominator.bit_length()>256: raise ValueError('rational size')
 return q
def integer(x,lo,hi):
 if isinstance(x,bool) or not isinstance(x,int) or not lo<=x<=hi: raise ValueError('integer bound')
 return x
def ri(q):
 q=Q(q);return R(QQ(q.numerator)/q.denominator)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d: raise ValueError('duplicate key')
  d[k]=v
 return d
def cli(run):
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>100000:raise ValueError('input byte bound')
  d=json.loads(f.read_text(),object_pairs_hook=unique);o=run(d);o.setdefault('schema',d['schema'].replace('-v1','Output-v1'));o.update(native_ports=0,automatic_promotions=0)
 except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError,OSError,UnicodeError,RecursionError) as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
 print(json.dumps(o,indent=2))
