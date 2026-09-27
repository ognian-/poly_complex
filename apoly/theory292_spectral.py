"""Paid conditional long-word recovery with certified perturbation margins."""
import sympy as s
from theory288_spectral import I,ball,mul
from theory291_spectral import sample_oracle
from theory257_adjudication import install,json_data

def recover_noisy(callback,R,budget,c,P,delta):
    if type(R)is not int or not 2<=R<=6:raise ValueError('literal long-word radius2..6')
    if type(budget)is not int or budget<0:raise ValueError('nonnegative literal acquisition budget')
    c,delta=s.sympify(c),s.sympify(delta)
    if c.is_Rational is not True or delta.is_Rational is not True or c.is_positive is not True or delta.is_nonnegative is not True or (c/2-delta).is_positive is not True:
        raise ValueError('certified total amplitude error0<=delta<c/2')
    if not isinstance(P,s.MatrixBase) or P.shape!=(2,2) or P.free_symbols or P.atoms(s.Float) or P*P!=P or P.conjugate().T!=P or s.trace(P)!=1:
        raise ValueError('supplied exact rank-one Hermitian reference projection')
    cache={};events=[]
    def result(status,word=None,error=None):
        return {'status':status,'word':None if word is None else list(word),'queries':events,
          'attempted_addresses':len(events),'returned_addresses':len(cache),'error':error,
          'native_family_and_error_certificate_checked':False,'phase_recovered':False,'automatic_promotions':0}
    class Stop(Exception):pass
    class Invalid(Exception):pass
    def amplitude2(v):
        if v in cache:return cache[v]
        if len(events)>=budget:raise Stop()
        events.append(list(v))
        try:
            A=callback(v)
            if not isinstance(A,s.MatrixBase) or A.shape!=(2,2) or A.free_symbols or A.atoms(s.Float):raise ValueError('response must be numeric exact2x2')
            C=s.simplify((I-P)*A*P);x=s.simplify(s.trace(C.conjugate().T*C))
            if x.is_nonnegative is not True:raise ValueError('exact comparable squared amplitude required')
            cache[v]=x;return x
        except Exception as e:raise Invalid(str(e)) from e
    try:
        for v in sorted(ball(R-1),key=lambda v:(len(v),v)):
            if not v:continue
            if amplitude2(v)<c*c/4:continue
            # The first above-noise contact is the unique shortened neighbor.
            for w in sorted({mul((a,),v) for a in (-2,-1,1,2)
                             if len(mul((a,),v))==len(v)+1 and len(v)+1<=R}):
                if amplitude2(w)>25*c*c/4:return result('recovered',w)
            return result('inconsistent-with-supplied-certificate',error='no center above separation threshold')
        return result('inconsistent-with-supplied-certificate',error='no support contact')
    except Stop:return result('budget-stop')
    except Invalid as e:return result('invalid-response',error=str(e))

def build():
    c=s.Rational(2,3);P=s.diag(0,1);epsilon=c/5
    rows=[]
    for w in ball(3):
        if len(w)<2:continue
        f=sample_oracle(w,c,1,s.eye(2))
        def noisy(v):
            sign=-1 if sum(v)%2 else 1
            return f(v)+s.Matrix([[0,sign*epsilon],[0,0]])
        out=recover_noisy(noisy,max(2,len(w)),2*3**(max(2,len(w))-1)+1,c,P,epsilon)
        assert out['word']==list(w);rows.append({'word':list(w),'result':out})
    malformed=recover_noisy(lambda v:None,2,1,c,P,epsilon)
    assert malformed['status']=='invalid-response' and malformed['attempted_addresses']==1
    bounded=recover_noisy(lambda v:s.zeros(2),2,0,c,P,epsilon)
    assert bounded['status']=='budget-stop' and bounded['attempted_addresses']==0
    # Variable native frames rotate the right projection. Without a frame
    # bound/alignment, all upper blocks can disappear: a genuine hostile.
    w=(1,2);f=sample_oracle(w,c,1,s.eye(2));swap=s.Matrix([[0,1],[1,0]])
    def changed(v):
        return swap*f(v)*swap if v in {w,(2,)} else f(v)
    bad=recover_noisy(changed,2,8,c,P,0)
    assert bad['status']!='recovered'
    install('theory292-spectral.json',json_data({'schema':'Theory292NoisySpectral-v1',
      'rows':rows,'malformed_paid':malformed,'zero_budget':bounded,'unbounded_variable_frame_hostile':bad,
      'longword_bound':'2*3^(R-1)+1; known c and exact reference projection; |w|>=2',
      'certificate_debt':'family, projection reference and uniform amplitude error must be supplied',
      'variable_frame_allowance':'epsilon+2 eta M<c/2 with ||V_v-V||op<=eta, ||A_v||F<=M',
      'automatic_promotions':0}));print({'recoveries':len(rows),'hostiles':3})
if __name__=='__main__':build()
