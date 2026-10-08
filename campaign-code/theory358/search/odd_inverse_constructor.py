"""Actual zero-constant sinh/asinh syntax with a structural oddness checker."""
from fractions import Fraction as F
SCHEMA='Theory358OddInversePrimitive-v1'
def literal_dag():
 nodes=[['zero'],['variable','x'],['variable','y']]
 def gate(a,b):nodes.append(['S',a,b]);return len(nodes)-1
 def f(a):return gate(a,0)
 def g(a):return gate(0,f(gate(0,a)))
 def d(a,b):return gate(g(a),f(b))
 fx=f(1);gx=g(1);difference=d(1,2);negation=d(0,1);addition=d(1,d(0,2))
 return {'nodes':nodes,'outputs':[fx,gx,difference,negation,addition]}
def fixture():return {'schema':SCHEMA,**literal_dag(),'point':{'x':'1/3','y':'-2/5'},'automatic_promotions':0,'source_card_cast':False}
def receive_packet(packet):
 from sage.all import RealBallField,QQ
 if not isinstance(packet,dict) or set(packet)!={'schema','nodes','outputs','point','automatic_promotions','source_card_cast'}:raise ValueError('literal oddinverse packet fields required')
 if packet['schema']!=SCHEMA or type(packet['automatic_promotions']) is not int or packet['automatic_promotions']!=0 or packet['source_card_cast'] is not False:raise ValueError('literal native schema/authority guard')
 if not isinstance(packet['nodes'],list) or not 1<=len(packet['nodes'])<=128 or not isinstance(packet['point'],dict):raise ValueError('finite literal nodes andpoint required')
 R=RealBallField(512);values=[];odd=[]
 for i,node in enumerate(packet['nodes']):
  if node==['zero']:value=R(0);o=True
  elif isinstance(node,list) and len(node)==2 and node[0]=='variable':
   raw=packet['point'].get(node[1])
   if type(raw) not in (str,int):raise ValueError('literal rational point required')
   v=F(raw);value=R(QQ(v.numerator)/v.denominator);o=True
  elif isinstance(node,list) and len(node)==3 and node[0]=='S':
   if any(type(j) is not int or not 0<=j<i for j in node[1:]):raise ValueError('literal topological S addresses required')
   a,b=node[1:];value=values[a].sinh()-values[b].arcsinh();o=odd[a] and odd[b]
  else:raise ValueError('only zero,variable,S sinh/asinh gates admitted')
  values.append(value);odd.append(o)
 if not isinstance(packet['outputs'],list) or any(type(j) is not int or not 0<=j<len(values) for j in packet['outputs']):raise ValueError('literal output addresses required')
 return {'accepted':True,'input_sort':'Theory358OddInversePrimitiveInput','output_sort':'Theory358OddInversePrimitiveConstruction','node_enclosures':list(map(str,values)),'outputs':list(map(str,(values[j] for j in packet['outputs']))),'odd_certificate_by_node':odd,'all_terms_jointly_odd':all(odd),'node_evaluations':len(values),'precision_bits':512,'distinguished_constant':'0','domain':'allreal inputwithliteralfiniteportbounds','generating_completeness':False,'formal_proof':False,'automatic_promotions':0,'source_card_cast':False}
