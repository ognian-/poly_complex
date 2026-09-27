"""Candidate-ball reconstruction, with a separate exact short-word classifier."""
from pathlib import Path
import json
import sympy as s
from theory288_spectral import coefficients, ball, D, I

ROOT=Path(__file__).resolve().parents[1]

def result(word,c2,branch,inspected,data):
    return {'word':word,'scale_squared':str(c2),'branch':branch,
            'used_addresses':inspected,'inspected_addresses':inspected,
            'acquired_addresses':len(data),'receiver_precondition_checked':False}

def recover(data,R):
    if type(R)is not int or not 0<=R<=8:
        raise ValueError('literal radius 0..8')
    if set(data)!=set(ball(R)):
        raise ValueError('complete candidate ball, no support-completion assumption')
    B=s.simplify(data[()]-20*I)
    c2=s.simplify(s.trace(B))
    if c2.is_positive is not True:
        raise ValueError('positive exact scale')
    length_gate=s.simplify(-B.det()/c2)
    if length_gate==16:
        return result((),c2,'identity',1,data)
    if length_gate==1:
        if R<1:raise ValueError('short-word support exceeds radius')
        matches=[]
        for v in ball(1):
            if not v:continue
            C=s.simplify(data[v]-D.get(v,0)*I)
            mass=s.simplify(s.trace(C.conjugate().T*C))
            if mass!=16*c2:continue
            P=s.simplify(C.conjugate().T*C/mass)
            if P*P==P and P.conjugate().T==P and s.simplify(s.trace(P*B))==c2:
                matches.append(v)
        if len(matches)!=1:raise ValueError('short-word orientation not unique')
        return result(matches[0],c2,'oriented-short',5,data)
    if length_gate!=0:raise ValueError('identity invariant incompatible with native receiver')
    P=s.simplify(B/c2)
    if P*P!=P or P.conjugate().T!=P or s.trace(P)!=1:
        raise ValueError('long-word projection invalid')
    scores={}
    for v,A in data.items():
        C=s.simplify((I-P)*A*P)
        scores[v]=s.simplify(s.trace(C.conjugate().T*C))
    peak=max(scores.values());matches=[v for v,k in scores.items() if k==peak]
    if len(matches)!=1 or peak!=16*c2:
        raise ValueError('long-word unique peak missing')
    return result(matches[0],c2,'long',len(data),data)

def build():
    V=s.Matrix([[s.Rational(3,5),s.Rational(4,5)],[-s.Rational(4,5),s.Rational(3,5)]])
    rows=[]
    for w in ball(2)+[(1,2,1),(-2,1,2)]:
        for c in (s.Rational(2,3),s.Rational(3,2)):
            for phase,frame in ((1,V),(s.I,s.diag(s.I,1)*V)):
                R=len(w);result=recover(coefficients(w,c,phase,frame,R),R)
                assert result['word']==w and s.sympify(result['scale_squared'])==c*c
                rows.append({'source_word':list(w),'result':result,'candidate_addresses':len(ball(R)),
                             'old_complete_support_addresses':len(ball(R+1))})
    rejects=[]
    for name,data,R in [('zero-scale',coefficients((1,),0,1,I,1),1),
                        ('missing-candidate',coefficients((1,2),1,1,I,1),2)]:
        try:recover(data,R)
        except ValueError as e:rejects.append({'name':name,'error':str(e)})
        else:raise AssertionError(name)
    # Center and inverse have equal coefficient norms but opposite orientation.
    d=coefficients((1,),s.Rational(2,3),s.I,V,1)
    norms=[s.simplify(s.trace((d[v]-D[v]*I).conjugate().T*(d[v]-D[v]*I))) for v in [(1,),(-1,)]]
    assert norms[0]==norms[1]
    fake={v:s.zeros(2) for v in ball(2)}
    fake[()]=20*I+s.Matrix([[0,4],[4,1]])
    conditional=recover(fake,2)
    assert conditional['word']==() and not conditional['receiver_precondition_checked']
    out={'schema':'Theory290Spectral-v1','reconstructions':rows,'hostile_rejections':rejects,
         'inverse_norm_collision':list(map(str,norms)),
         'family_membership_control':{'nonreceiver_data_decodes':conditional,
             'scope':'conditional reconstruction only; not a validator of native family membership'},
         'fixed_basis_point_query_lower_bound':'ceil((2*3^R-7)/10), R>=2; deterministic worst case',
         'new_noise_theorem':False,'phase_identifiable':False,'automatic_promotions':0}
    (ROOT/'theory290-spectral.json').write_text(json.dumps(out,indent=2)+'\n')
    print({'reconstructions':len(rows),'rejects':len(rejects)})

if __name__=='__main__':build()
