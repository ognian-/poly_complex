"""Proof-producing rational/square-root construction on the singular chart."""
import sympy as s
from theory304_native import _rational
from theory300_metric import singular_stop
from theory306_deformation import serial

class Trace:
    def __init__(self,allowed):self.allowed=set(allowed);self.rows=[];self.values=[]
    def op(self,name,*args):
        if name not in self.allowed:raise ValueError('permitted operation missing: '+name)
        if name=='rational':value=_rational(args[0]);inputs=list(args)
        else:
            if any(type(i)!=int or not 0<=i<len(self.values) for i in args):raise ValueError('backward address required')
            v=[self.values[i] for i in args];inputs=list(args)
            if name=='add' and len(v)==2:value=v[0]+v[1]
            elif name=='mul' and len(v)==2:value=v[0]*v[1]
            elif name=='div' and len(v)==2:
                if v[1].is_zero is not False:raise ValueError('nonzero divisor guard')
                value=v[0]/v[1]
            elif name=='sqrt' and len(v)==1:
                if v[0].is_nonnegative is not True:raise ValueError('real square root guard')
                value=s.sqrt(v[0])
            else:raise ValueError('unknown operation or arity')
        value=s.simplify(value);self.rows.append({'op':name,'inputs':inputs,'value':str(value)})
        self.values.append(value);return len(self.values)-1

ALLOWED=('rational','add','mul','div','sqrt')
def construct(packet):
    if type(packet)!=dict or set(packet)!={'R','rho','a','b','midpoint','allowed'}:raise ValueError('complete singular-chart packet required')
    allowed=packet['allowed']
    if type(allowed)!=list or any(type(v)!=str or v not in ALLOWED for v in allowed):raise ValueError('declared rational/square-root operations only')
    pars=[_rational(packet[k]) for k in ('R','rho','a','b','midpoint')]
    native=singular_stop(*pars)
    if native['real_lift_count']==0:raise ValueError('no native real placement at supplied singular midpoint')
    tr=Trace(allowed)
    def lit(v):return tr.op('rational',str(v))
    def add(a,b):return tr.op('add',a,b)
    def mul(a,b):return tr.op('mul',a,b)
    def div(a,b):return tr.op('div',a,b)
    one,minus,half=lit(1),lit(-1),lit(s.Rational(1,2))
    R,rho,a,b,t=map(lit,pars);u=add(t,mul(minus,half));v=add(t,half)
    rows=((u,mul(minus,R)),(R,v));M=[[tr.values[j] for j in row] for row in rows]
    w=[div(add(add(mul(u,u),mul(R,R)),a),mul(lit(2),rho)),
       div(add(add(mul(v,v),mul(R,R)),b),mul(lit(2),rho))]
    x0=[add(mul(rows[0][j],w[0]),mul(rows[1][j],w[1])) for j in range(2)]
    defect=add(one,mul(minus,add(mul(x0[0],x0[0]),mul(x0[1],x0[1]))))
    outputs=[]
    if tr.values[defect]==0:outputs=[x0]
    else:
        row=rows[0] if M[0]!=[0,0] else rows[1]
        norm=tr.op('sqrt',add(mul(row[0],row[0]),mul(row[1],row[1])))
        normal=[div(mul(minus,row[1]),norm),div(row[0],norm)]
        alpha=tr.op('sqrt',defect)
        for sign in (minus,one):outputs.append([add(x0[j],mul(sign,mul(alpha,normal[j]))) for j in range(2)])
    actual=[s.Matrix([tr.values[i] for i in out]) for out in outputs]
    assert len(actual)==len(native['directions'])
    assert all(a==b for a,b in zip(actual,native['directions']))
    return {'schema':'Theory306PermittedSingularConstruction-v1','parameters':[str(x) for x in pars],
      'operations':tr.rows,'outputs':outputs,'directions':serial(actual),'permitted_operations':allowed,
      'model':'idealized exact rational arithmetic and real nonnegative square root',
      'physical_continuous_motion_constructed':False,'arbitrary_root_selection':False,'automatic_promotions':0}

def fixture():return {'R':'1/2','rho':'1/2','a':0,'b':-1,'midpoint':0,'allowed':list(ALLOWED)}
def receipt():return construct(fixture())
if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory306-construction.json',json_data(receipt()))
