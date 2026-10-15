"""Certified bounds for the actual classical head/coupled Gamma-Haar receiver."""
from sage.all import QQ, AA, QuadraticField, RealBallField, matrix, vector, identity_matrix
from pathlib import Path
import json, sys, re
R=RealBallField(220)
def rat(s):
    if type(s) is not str or len(s)>80 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',s) is None:
        raise ValueError('canonical rational string required')
    q=QQ(s)
    if str(q)!=s: raise ValueError('reduced rational required')
    return q
def unique(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError('duplicate key')
        out[k]=v
    return out
def bounds(req):
    if type(req) is not dict or set(req)!={'schema','receiver','time'} or req['schema']!='Theory415ClassicalOrderIntervalRequest-v1' or req['receiver']!='actual-81-head-classical-Gamma-Haar-coupling':
        raise ValueError('strict actual classical receiver required')
    t=rat(req['time'])
    if not QQ(1)/2<t<=16: raise ValueError('time must lie in (1/2,16]')
    K=QuadraticField(1609,'r',embedding=AA(1609).sqrt()); r=K.gen()
    Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
    la=(67+r)/150; other=(67-r)/150
    h=(Q-other*identity_matrix(K,2))*vector(K,[1,1])/(la-other)
    pi=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]); pi/=sum(pi)
    def E(labels):
        return matrix(K,81,lambda i,j: pi[j]/sum(pi[k] for k in range(81) if labels[k]==labels[i]) if labels[j]==labels[i] else 0)
    B=QQ(2)/5*E([i>=40 for i in range(81)])+QQ(3)/5*E([i%3 for i in range(81)])
    B2=B*B; m=min(B2[i,j]/pi[j] for i in range(81) for j in range(81))
    assert m>0 and B*vector(K,[1]*81)==vector(K,[1]*81) and pi*B==pi
    c0=R(QQ(3)/4).log()/2+R.euler_constant(); ratio=2*R(4)**(-t)
    # beta_1 >= log(4)+c0, so this is a genuine kernel floor.
    gamma_floor=1-(-R(t)*(R(4).log()+c0)).exp()
    gamma_upper=1+(-R(t)*c0).exp()*ratio/(2*(1-ratio))
    head_floor=(-R(QQ(5)/2*t)).exp()*R(QQ(5)/2*t)**2/2*R(m)
    lower=gamma_floor*head_floor; upper=gamma_upper/R(min(pi))
    # beta_n <= n log4+c0+1/12, with exp(-t beta_n)<=exp(-t c0)4^(-nt).
    derivative=((-R(t)*c0).exp()/2)*(R(4).log()*ratio/(1-ratio)**2+(c0+R(QQ(1)/12))*ratio/(1-ratio))
    derivative=derivative/R(min(pi))+13*upper
    assert lower>0 and upper>=1 and derivative>0
    def interval(x): return [str(QQ(x.lower())),str(QQ(x.upper()))]
    return {'schema':'Theory415ClassicalOrderIntervalOutput-v1','status':'PASS','request':req,
            'head_two_step_minorization_exact':str(m),'pi_min_exact':str(min(pi)),
            'lower':interval(lower),'upper':interval(upper),'time_derivative_L1_to_Linfinity_upper':interval(derivative),
            'display':{'lower':str(lower),'upper':str(upper),'derivative':str(derivative)},
            'theorem':'For every nonnegative probability density relative to pi x mu, the actual coupled classical output at this time lies between lower and upper. Its time derivative is bounded by the displayed bound.',
            'authority':'Written receiver-local proof plus outward Arb evaluation of its constants.',
            'nonclaims':['No quantum off-diagonal or ancillary smoothing.','No geometric physical-clock identification.','No native execution or caller-supplied density verification.'],
            'automatic_promotions':0,'native_composable':False}
if __name__=='__main__':
    try:
        if len(sys.argv)!=2: raise ValueError('one request file required')
        p=Path(sys.argv[1])
        if p.stat().st_size>4096: raise ValueError('oversized request')
        print(json.dumps(bounds(json.loads(p.read_text(),object_pairs_hook=unique)),indent=2))
    except (ValueError,TypeError,KeyError) as e:
        print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
