"""Full-support augmentation anchor; unknown scale and short words included."""
import json
from pathlib import Path
import sympy as s
from theory288_spectral import coefficients,ball,D,I
ROOT=Path(__file__).resolve().parents[1]
def recover(coeffs,R):
    if type(R) is not int or R<0 or R>8:raise ValueError('integer radius 0..8')
    if set(coeffs)!=set(ball(R+1)):raise ValueError('complete addressed coefficient ball required')
    S=s.simplify(sum((A-D.get(v,0)*I for v,A in coeffs.items()),s.zeros(2)))
    scale2=s.simplify(S.trace())
    if scale2.is_positive is not True:raise ValueError('positive scale required')
    P=s.simplify(S/scale2)
    if s.simplify(P*P-P)!=s.zeros(2) or s.simplify(P.conjugate().T-P)!=s.zeros(2) or P.trace()!=1:
        raise ValueError('augmentation anchor is not a rank-one orthogonal projection')
    scores={}
    for v in ball(R):
        Q=s.simplify((I-P)*coeffs[v]*P)
        scores[v]=s.simplify((Q.conjugate().T*Q).trace())
    peak=max(scores.values());ws=[v for v,x in scores.items() if x==peak]
    if len(ws)!=1 or peak!=16*scale2:raise ValueError('receiver peak condition failed')
    return ws[0],scale2,peak
def build():
    V=s.Matrix([[s.Rational(3,5),s.Rational(4,5)],[-s.Rational(4,5),s.Rational(3,5)]])
    rows=[]
    for w in ball(2)+[(1,2,1),(-2,1,2)]:
        for c in (s.Rational(2,3),s.Rational(3,2)):
            for alpha,frame in ((1,V),(s.I,s.diag(s.I,1)*V)):
                data=coefficients(w,c,alpha,frame,len(w)+1)
                got,c2,peak=recover(data,len(w));assert (got,c2,peak)==(w,c*c,16*c*c)
                rows.append({'word':w,'scale':str(c),'phase':str(alpha),'queries':len(data),'recovered':got,'scale_squared':str(c2)})
    hostile=[]
    for label,data in [('zero-scale',coefficients((1,),0,1,I,2)),('missing-address',coefficients((1,),1,1,I,1))]:
        try:recover(data,1)
        except ValueError as e:hostile.append({'label':label,'rejected':str(e)})
        else:raise AssertionError(label)
    noise=[]
    for R in (0,1,2,3):
        m=len(ball(R+1));eps=s.Rational(1,10000);c=s.Rational(2,3)
        eta=m*eps;delta=eta/(c*c-eta);err=eps+(8*c+c*c)*delta
        assert eta<c*c/2 and err<3*c/2
        noise.append({'R':R,'addresses':m,'epsilon':str(eps),'projector_error':str(delta),'score_error':str(err)})
    result={'schema':'Theory289Spectral-v1','reconstructions':rows,'hostiles':hostile,'noise_controls':noise,
      'proof':'theory289-spectral.md','input_to_recovery':'only addressed coefficient matrices and radius; no word, scale, phase or frame',
      'phase_still_unidentifiable':True,'automatic_promotions':0}
    (ROOT/'theory289-spectral.json').write_text(json.dumps(result,indent=2)+'\n');print({'reconstructions':len(rows),'hostiles':len(hostile)})
if __name__=='__main__':build()
