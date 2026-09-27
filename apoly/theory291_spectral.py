"""Lazy addressed recovery: find a shortened support contact, then its center."""
from pathlib import Path
import json
import sympy as s
from theory288_spectral import I,D,L,ball,mul,inv
ROOT=Path(__file__).resolve().parents[1]

class AcquisitionStop(Exception):pass

class PaidOracle:
    def __init__(self,callback,budget):
        if type(budget)is not int or budget<0:raise ValueError('literal nonnegative address budget')
        self.callback=callback;self.budget=budget;self.cache={};self.events=[]
    def get(self,v):
        v=tuple(v)
        if v in self.cache:return self.cache[v]
        if len(self.cache)>=self.budget:raise AcquisitionStop('address budget exhausted before acquisition')
        A=self.callback(v)
        if not isinstance(A,s.MatrixBase) or A.shape!=(2,2):raise ValueError('exact2x2 matrix response required')
        self.cache[v]=A;self.events.append(list(v));return A

def sample_oracle(w,c,alpha,V):
    """One addressed coefficient per call; no ball/dictionary materialization."""
    w=tuple(w);f={mul(a,w):v for a,v in L.items()}
    def callback(v):
        A=s.Matrix([[D.get(v,0),c*alpha*f.get(v,0)],
            [c*s.conjugate(alpha)*f.get(inv(v),0),D.get(v,0)+c*c*int(v==())]])
        return s.simplify(V.conjugate().T*A*V)
    return callback

def recover(callback,R,budget):
    if type(R)is not int or not 0<=R<=8:raise ValueError('literal radius0..8')
    oracle=PaidOracle(callback,budget)
    def result(status,word=None,branch=None,c2=None):
        return {'status':status,'word':None if word is None else list(word),'branch':branch,
            'scale_squared':None if c2 is None else str(c2),'acquired_addresses':len(oracle.cache),
            'inspected_addresses':len(oracle.cache),'queries':oracle.events,
            'receiver_precondition_checked':False,'phase_recovered':False,'automatic_promotions':0}
    try:
        B=s.simplify(oracle.get(())-20*I);c2=s.simplify(s.trace(B))
        if c2.is_positive is not True:raise ValueError('positive scale required')
        g=s.simplify(-B.det()/c2)
        if g==16:return result('recovered',(),'identity',c2)
        if g==1:
            if R<1:raise ValueError('word exceeds stated radius')
            for v in sorted(ball(1),key=lambda v:(len(v),v)):
                if not v:continue
                C=s.simplify(oracle.get(v)-D[v]*I)
                mass=s.simplify(s.trace(C.conjugate().T*C))
                if mass!=16*c2:continue
                P=s.simplify(C.conjugate().T*C/mass)
                if P*P==P and P.conjugate().T==P and s.simplify(s.trace(P*B))==c2:
                    return result('recovered',v,'short',c2)
            raise ValueError('native short-word contact absent')
        if g!=0 or R<2:raise ValueError('native long-word invariant/radius mismatch')
        P=s.simplify(B/c2)
        if P*P!=P or P.conjugate().T!=P or s.trace(P)!=1:raise ValueError('invalid native projection')
        def score(v):
            C=s.simplify((I-P)*oracle.get(v)*P)
            return s.simplify(s.trace(C.conjugate().T*C))
        for v in sorted(ball(R-1),key=lambda v:(len(v),v)):
            if not v:continue
            a=score(v)
            if a==0:continue
            if a==16*c2:return result('recovered',v,'direct-center',c2)
            if a!=c2:raise ValueError('contact score outside native support')
            # Under the family hypothesis, the first contact is the unique
            # shortened neighbor. All longer three candidates retain v as suffix.
            centers=sorted({mul((h,),v) for h in (-2,-1,1,2)
                            if len(mul((h,),v))==len(v)+1 and len(v)+1<=R})
            for w in centers:
                if score(w)==16*c2:return result('recovered',w,'shortened-contact',c2)
            raise ValueError('contact lacks a native center')
        raise ValueError('no native contact inside shortened ball')
    except AcquisitionStop:
        return result('budget-stop')

def build():
    V=s.Matrix([[s.Rational(3,5),s.Rational(4,5)],[-s.Rational(4,5),s.Rational(3,5)]])
    rows=[]
    for w in ball(3):
        R=max(2,len(w));bound=2*3**(R-1)+2
        out=recover(sample_oracle(w,s.Rational(2,3),s.I,V),R,bound)
        assert out['status']=='recovered' and out['word']==list(w)
        assert out['acquired_addresses']<= (1 if not w else 5 if len(w)==1 else bound)
        rows.append({'w':list(w),'R':R,'old_candidate_ball':2*3**R-1,'result':out})
    callback=sample_oracle((1,2,1),s.Rational(5,3),1,s.diag(s.I,1)*V)
    budget_stop=recover(callback,3,1);assert budget_stop['status']=='budget-stop'
    fake=lambda v:20*I+s.Matrix([[0,4],[4,1]]) if v==() else s.zeros(2)
    fake_result=recover(fake,3,1);assert fake_result['status']=='recovered'
    queries={str(r):max(x['result']['acquired_addresses'] for x in rows if x['R']==r) for r in (2,3)}
    data={'schema':'Theory291LazySpectral-v1','reconstructions':rows,'maximum_observed':queries,
        'longword_upper_bound':'2*3^(R-1)+2, R>=2','inherited_lower_bound':'ceil((2*3^R-7)/10)',
        'budget_stop':budget_stop,'hostile_nonfamily_decodes':fake_result,
        'native_family_membership':'assumed; not a universal validator',
        'upstream_oracle_cost':'one exact coefficient per address; producer arithmetic not normalized to address count',
        'automatic_promotions':0}
    (ROOT/'theory291-spectral.json').write_text(json.dumps(data,indent=2)+'\n')
    print({'reconstructions':len(rows),'maximum_addresses':queries})
if __name__=='__main__':build()
