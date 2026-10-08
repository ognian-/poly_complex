"""Literal principal-real cosine primitive; bounds are syntax guards only."""
from fractions import Fraction as F

SCHEMA='Theory358StrictCosinePrimitive-v1'
def fixture(mode='small-reciprocal-separator'):
 if mode=='small-reciprocal-separator':
  return {'schema':SCHEMA,'nodes':[['variable','x'],['one'],['S',0,1]],'outputs':[2],'point':{'x':'1/2'},'automatic_promotions':0,'source_card_cast':False}
 if mode=='two-constant-zero':
  return {'schema':SCHEMA,'nodes':[['one'],['a'],['S',1,0],['S',2,0],['S',1,3]],'outputs':[2,4],'point':{},'automatic_promotions':0,'source_card_cast':False}
 raise ValueError('known literal fixture required')

def receive_packet(packet):
 import sympy as s
 if not isinstance(packet,dict) or set(packet)!={'schema','nodes','outputs','point','automatic_promotions','source_card_cast'}:raise ValueError('literal cosine native packet fields required')
 if packet['schema']!=SCHEMA or type(packet['automatic_promotions']) is not int or packet['automatic_promotions']!=0 or packet['source_card_cast'] is not False:raise ValueError('literal native schema/authority guard')
 if not isinstance(packet['nodes'],list) or not 1<=len(packet['nodes'])<=128 or not isinstance(packet['point'],dict):raise ValueError('finite literal nodes and point required')
 values=[];guards=[]
 for i,node in enumerate(packet['nodes']):
  if node==['one']:value=s.S.One
  elif node==['a']:value=s.acos(s.Rational(1,4))
  elif isinstance(node,list) and len(node)==2 and node[0]=='variable':
   raw=packet['point'].get(node[1]);
   if type(raw) not in (str,int):raise ValueError('literal real rational variable required')
   v=F(raw);value=s.Rational(v.numerator,v.denominator)
  elif isinstance(node,list) and len(node)==3 and node[0]=='S':
   if any(type(j) is not int or not 0<=j<i for j in node[1:]):raise ValueError('topological literal S addresses required')
   left,right=(values[j] for j in node[1:])
   if s.simplify(1-right).is_nonnegative is not True or s.simplify(1+right).is_nonnegative is not True:raise ValueError('principal real arccos argument must be proved in[-1,1]')
   value=s.simplify(s.cos(left)-s.acos(right))
   guards.append({'node':i,'right_value':str(right),'domain':'[-1,1]','output_bound':'[-1-pi,1]','authority':'local primitive range, no deeper generating claim'})
  else:raise ValueError('only one,a,variable,S literal gates admitted')
  values.append(value)
 if not isinstance(packet['outputs'],list) or any(type(j) is not int or not 0<=j<len(values) for j in packet['outputs']):raise ValueError('literal output addresses required')
 return {'accepted':True,'input_sort':'Theory358StrictCosinePrimitiveInput','output_sort':'Theory358StrictCosinePrimitiveConstruction','node_values':list(map(str,values)),'outputs':list(map(str,(values[j] for j in packet['outputs']))),'range_certificates':guards,'node_evaluations':len(values),'primitive_evaluations':len(guards),'formal_proof':False,'unprovided_multiplication_term_claim':False,'unprovided_reciprocal_term_claim':False,'automatic_promotions':0,'source_card_cast':False}
