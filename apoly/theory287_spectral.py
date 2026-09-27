"""Exact companions for the written spectral argument; no numerical proof."""
from fractions import Fraction as F
import json
from pathlib import Path
import sympy as s
ROOT=Path(__file__).resolve().parents[1]

def weights(k):
    ts=[F(1,2**j) for j in range(k)]
    return [s.prod([tl/(tl-tj) for l,tl in enumerate(ts) if l!=j]) for j,tj in enumerate(ts)]

def build():
    x,t=s.symbols('x t'); rows=[]
    for k in range(1,6):
        ws=weights(k); ts=[t/2**j for j in range(k)]
        expr=sum(w*x/(1+tj*x) for w,tj in zip(ws,ts))-x
        expected=-x**(k+1)*s.prod(ts)/s.prod(1+tj*x for tj in ts)
        assert s.cancel(expr-expected)==0
        assert sum(ws)==1
        assert all(sum(w*F(1,2**(j*a)) for j,w in enumerate(ws))==0 for a in range(1,k))
        rows.append({'order':k,'weights':list(map(str,ws)),'bias_constant':str(F(1,2**(k*(k-1)//2))),
          'noise_constant':str(sum(abs(w)*2**j for j,w in enumerate(ws))),'identity_checked':True})
    # Exact support incidence on reduced words, no spectral discretization.
    letters=(1,-1,2,-2)
    def mul(a,b):
        out=list(a)
        for v in b:
            if out and out[-1]==-v:out.pop()
            else:out.append(v)
        return tuple(out)
    ball={()}; balls=[]
    for r in range(5):
        if r:ball|={mul((a,),w) for w in list(ball) for a in letters}
        assert len(ball)==2*3**r-1
        supports={w:{w:4,**{mul((a,),w):-1 for a in letters}} for w in ball}
        assert all(max(((abs(v),u) for u,v in d.items() if u in ball))[1]==w for w,d in supports.items())
        universe=set().union(*(set(d) for d in supports.values()))
        assert max(sum(v in d for d in supports.values()) for v in universe)<=5
        balls.append({'radius':r,'query_count':len(ball),'previous_sufficient':2*3**(r+1)-1,
          'exact_first_response_lower_bound':(len(ball)-1+4)//5})
    result={'schema':'Theory287Spectral-v1','orders':rows,'address_checks':balls,
      'known_full_frame_noise_factor':2,'known_full_frame_measurement_factor':4,
      'unknown_phase_identifiable':False,'authority':'exact companions plus written proof; not general spectral reconstruction',
      'automatic_promotions':0}
    (ROOT/'theory287-spectral.json').write_text(json.dumps(result,indent=2)+'\n')
    print(rows)
if __name__=='__main__':build()
