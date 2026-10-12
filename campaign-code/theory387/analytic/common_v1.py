from pathlib import Path
from fractions import Fraction as Q
import sys,json,hashlib
from sage.all import RealIntervalField,ComplexBallField,RealBallField,QQ
R=RealIntervalField(320);B=RealBallField(320);C=ComplexBallField(320)
ROOT=Path(__file__).resolve().parents[3];P=Path(__file__).resolve().parent

def rational(x):
 if not isinstance(x,str):raise ValueError('rational must be a string')
 q=Q(x)
 if len(x)>300:raise ValueError('bounded rational')
 return q

def ri(q):return R(QQ(str(q)))
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def integer(x,a,b):
 if type(x)is not int or not a<=x<=b:raise ValueError('bounded integer')
 return x

def strict(d,keys,schema):
 if type(d)is not dict or set(d)!=set(keys.split()) or d['schema']!=schema:raise ValueError('exact schema')

def cli(run):
 import argparse
 a=argparse.ArgumentParser();a.add_argument('--input',required=True);d=a.parse_args()
 try:o=run(json.load(open(d.input)));o.update(automatic_promotions=0,native_ports=0);code=0
 except (ValueError,TypeError,KeyError) as e:o={'status':'rejected','reason':str(e),'automatic_promotions':0};code=2
 print(json.dumps(o,indent=2));sys.exit(code)
