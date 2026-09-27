"""Exact unknown-frame coefficient recovery on the declared F2 receiver."""
import json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
I=s.eye(2)
def mul(a,b):
    out=list(a)
    for v in b:
        if out and out[-1]==-v:out.pop()
        else:out.append(v)
    return tuple(out)
def inv(w):return tuple(-x for x in reversed(w))
def ball(R):
    out={()}
    for _ in range(R):out|={mul((a,),w) for w in list(out) for a in (1,-1,2,-2)}
    return sorted(out)
L={():4,**{(a,):-1 for a in (1,-1,2,-2)}}
D={}
for a,c in L.items():
    for b,d in L.items():D[mul(a,b)]=D.get(mul(a,b),0)+c*d
def coefficients(w,c,alpha,V,R):
    f={mul(a,w):v for a,v in L.items()};out={}
    for v in ball(R):
        A=s.Matrix([[D.get(v,0),c*alpha*f.get(v,0)],
          [c*s.conjugate(alpha)*f.get(inv(v),0),D.get(v,0)+c*c*int(v==())]])
        out[v]=s.simplify(V.conjugate().T*A*V)
    return out
def recover(coeffs,c):
    P=(coeffs[()]-20*I)/(c*c)
    if P*P!=P or P.trace()!=1 or P.conjugate().T!=P:raise ValueError('identity coefficient fails long-word anchor')
    scores={():s.Integer(0)}
    for v,A in coeffs.items():
        if not v:continue
        Q=(I-P)*A*P
        scores[v]=s.simplify((Q.conjugate().T*Q).trace())
    largest=max(scores.values());ws=[w for w,v in scores.items() if v==largest]
    if len(ws)!=1:raise ValueError('nonunique center')
    return ws[0],largest
def build():
    R=s.Matrix([[s.Rational(3,5),s.Rational(4,5)],[-s.Rational(4,5),s.Rational(3,5)]])
    frames=[R,s.diag(s.I,1)*R];words=[(1,1),(1,2),(1,-2),(2,1),(1,2,1),(1,2,-1),(2,2,1),(-1,2,2),
      (1,2,1,2),(1,1,2,-1),(2,-1,2,-1),(-2,1,2,1)]
    rows=[]
    for w in words:
        for c in (1,2):
            for alpha in (s.Integer(1),s.I):
                for i,V in enumerate(frames):
                    coeff=coefficients(w,c,alpha,V,len(w));got,score=recover(coeff,c)
                    assert got==w and score==16*c*c
                    rows.append({'word':w,'c':c,'phase':str(alpha),'frame':i,'queries':len(coeff),'recovered':got,'score_squared':str(score)})
    rejected=[]
    for w in [(),(1,),(-2,)]:
        try:recover(coefficients(w,1,s.I,R,2),1)
        except ValueError as e:rejected.append({'word':w,'reason':str(e)})
        else:raise AssertionError(w)
    w=(1,2);assert coefficients(w,1,s.I,I,2)==coefficients(w,1,1,s.diag(-s.I,1),2)
    eps=s.Rational(1,16);budget=[]
    for c in (1,2,3,4):
        error=eps+8*c*eps/(c*c-eps);assert error<s.Rational(3,2)*c
        budget.append({'c':c,'epsilon':str(eps),'score_error_bound':str(error),'peak_separated':True})
    (ROOT/'theory288-spectral.json').write_text(json.dumps({'schema':'Theory288Spectral-v1','reconstructions':rows,
      'short_word_rejections':rejected,'phase_indistinguishability':True,'noise_controls':budget,
      'receiver':'fixed F2 coordinates; unknown constant scalar frame; longword2..R',
      'automatic_promotions':0},indent=2)+'\n');print({'exact_reconstructions':len(rows),'hostiles':len(rejected)})
if __name__=='__main__':build()
