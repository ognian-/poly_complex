from common_v1 import *
from interval_lowering_v1 import primitive

def run():
 bits=96;one=primitive('literal',['1'],bits);zero=primitive('literal',['0'],bits);negative=primitive('literal',['-1'],bits);tiny=primitive('literal',['1/1000000'],bits);cases=[]
 for name,op,vs,b in [('zero_divisor','div',[one,zero],bits),('negative_log','log',[negative],bits),('wrong_grid','add',[one,dict(one,bits=128)],bits),('wrong_arity','exp',[one,one],bits),('forged_non_dyadic','mul',[one,dict(one,lo='1/3',hi='2/3')],bits)]:
  try:primitive(op,vs,b);raise AssertionError('hostile accepted '+name)
  except ValueError as e:cases.append(dict(case=name,rejected=True,reason=str(e)))
 inv=primitive('div',[one,tiny],bits);l,h=map(Q,[inv['lo'],inv['hi']]);assert l<=10**6<=h
 return dict(status='checked-primitive-direct-guards',hostile_cases=cases,changed_positive_reciprocal=inv,analytic_rounding_obstruction_retained=True,automatic_promotions=0)
if __name__=='__main__':print(json.dumps(run(),indent=2))
