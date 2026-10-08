"""Exact rectangular factor retraction; no geometric input inferred."""
import sympy as s
from theory307_characters import rat,encode
def rectangular(v):
 if type(v) is not list or not 1<=len(v)<=16 or type(v[0]) is not list or not 1<=len(v[0])<=16:
  raise ValueError('literal bounded rectangular matrix required')
 n=len(v[0])
 if any(type(row) is not list or len(row)!=n for row in v):raise ValueError('rectangular literal rows required')
 return s.Matrix([[rat(x) for x in row] for row in v])
def retract(u,v):
 if u.cols!=v.rows or u.rows!=v.cols:raise ValueError('opposite maps on named carriers required')
 e=u*v
 if e*e!=e:raise ValueError('actual composite idempotence required')
 a=e*u;b=v*e;q=b*a
 assert a*b==e and b*a==q and q*q==q
 assert e*a==a and a*q==a and q*b==b and b*e==b
 return e,q,a,b
def certificate(value):
 if type(value) is not dict or set(value)!={'u','v','coefficient','receiver'}:raise ValueError('exact factor-retraction fields required')
 if value['coefficient']!='Q' or value['receiver']!='rational-rectangular-factor-retraction':raise ValueError('wrong receiver or coefficient')
 u,v=(rectangular(value[k]) for k in ('u','v'))
 e,q,a,b=retract(u,v)
 return {'status':'constructed','target_idempotent':encode(e),'source_idempotent':encode(q),
  'forward':encode(a),'backward':encode(b),'target_rank':int(e.rank()),'source_rank':int(q.rank()),
  'source_raw_composite_idempotent':v*u*v*u==v*u,
  'scope':'literal rational factor maps only; geometric supports and correspondence degrees require a separate producer',
  'geometric_Chow_realization_claimed':False,'automatic_promotions':0}
