"""Conditional exact interval recovery from already extracted spectral data.

This is an error-transfer theorem, never a native-realization certificate.
The external premise is that a native separated response lies in the boxes.
"""
from dataclasses import dataclass
import sympy as s
from theory301_metric import rational, positive, codes_checked, forward

@dataclass(frozen=True)
class Box:
    lo: object
    hi: object
    def __post_init__(self):
        object.__setattr__(self,'lo',rational(self.lo))
        object.__setattr__(self,'hi',rational(self.hi))
        if self.lo>self.hi:raise ValueError('ordered rational interval required')
    def __add__(self,other):
        if not isinstance(other,Box):other=Box(other,other)
        return Box(self.lo+other.lo,self.hi+other.hi)
    def __mul__(self,other):
        if not isinstance(other,Box):other=Box(other,other)
        vals=[a*b for a in (self.lo,self.hi) for b in (other.lo,other.hi)]
        return Box(min(vals),max(vals))
    def __truediv__(self,other):
        if not isinstance(other,Box):other=Box(other,other)
        if other.lo<=0:raise ValueError('positive denominator interval required')
        return self*Box(1/other.hi,1/other.lo)
    def contains(self,x):return self.lo<=x<=self.hi
    def json(self):return [str(self.lo),str(self.hi)]

def centered(value,error):
    value,error=rational(value),rational(error)
    if error<0:raise ValueError('nonnegative certified error required')
    return Box(value-error,value+error)

def recover(epsilon,codes,observations):
    """Rows: lambda, lambda_error, residue(2x2), residue_entry_error.

    One row per distinct hidden apex. Disjoint positive pole boxes and
    positive total-residue boxes are required. Ambiguous labels are retained.
    """
    epsilon=positive(epsilon);codes=codes_checked(codes)
    if len(observations)!=len(codes):raise ValueError('one observation per apex required')
    rows=[];poleboxes=[]
    for obs in observations:
        if set(obs)!={'lambda','lambda_error','residue','residue_entry_error'}:
            raise ValueError('exact observation fields required')
        pole=centered(obs['lambda'],obs['lambda_error'])
        if pole.lo<=0:raise ValueError('positive separated pole enclosure required')
        S=s.Matrix(obs['residue'])
        if S.shape!=(2,2):raise ValueError('two-port residue required')
        S=S.applyfunc(rational)
        entry_error=rational(obs['residue_entry_error'])
        if entry_error<0:raise ValueError('nonnegative residue error required')
        r=centered(sum(S),4*entry_error)
        t=centered(S[1,0]+S[1,1],2*entry_error)
        if r.lo<=0:raise ValueError('positive total residue enclosure required')
        mass=r/(pole*pole);code=(mass+(-1))/epsilon
        candidates=[c for c in codes if code.contains(c)]
        rows.append({'pole':pole,'mass':mass,'code':code,'codes':candidates,
                     'p':t/r,'h':pole/(r*2),'a':r/pole})
        poleboxes.append(pole)
    for i,a in enumerate(poleboxes):
        for b in poleboxes[i+1:]:
            if not (a.hi<b.lo or b.hi<a.lo):
                raise ValueError('pole intervals not certified disjoint')
    unique=all(len(row['codes'])==1 for row in rows)
    unique=unique and len({row['codes'][0] for row in rows})==len(codes)
    return {'rows':rows,'address_matching':'unique' if unique else 'unresolved',
            'authority':'conditional error transfer',
            'native_realization_certified':False,'pole_extraction_certified':False,
            'premise':'one native response with prescribed codes lies in these boxes',
            'automatic_promotions':0}

def observations(packet,error=0):
    error=rational(error)
    return [{'lambda':q,'lambda_error':error,'residue':S,
             'residue_entry_error':error} for q,S in packet['poles']]

def small_probe_separator():
    """Exact two passive-equivalent triples; response gap at z=-1 is O(eps)."""
    epsilon=s.symbols('epsilon',positive=True)
    first=[s.Integer(-1),s.Integer(0),s.Integer(1)]
    second=[-s.Rational(5,7),-s.Rational(3,7),s.Rational(8,7)]
    d=[]
    for p,q in zip(first,second):
        w=s.Matrix([1-p,p]);v=s.Matrix([1-q,q]);d.append(w*w.T-v*v.T)
    assert sum(d,s.zeros(2))==s.zeros(2)
    gap=sum((A/(2+epsilon*c) for c,A in enumerate(d,1)),s.zeros(2))
    factored=-epsilon*sum((c*A/(2*(2+epsilon*c)) for c,A in enumerate(d,1)),s.zeros(2))
    assert (gap-factored).applyfunc(s.cancel)==s.zeros(2)
    bound=sum(c*max(abs(v) for v in A) for c,A in enumerate(d,1))/4
    return {'bound':bound,'gap':gap,'fixed_geometry_distance':max(abs(p-q) for p,q in zip(first,second))}

def evidence():
    p=forward([(-1,s.Rational(1,2)),(0,s.Rational(1,2)),(1,s.Rational(1,2))],[1,2,3],1)
    result=recover(1,[1,2,3],observations(p,s.Rational(1,100000)))
    assert result['address_matching']=='unique'
    sep=small_probe_separator()
    return {'schema':'Theory302ConditionalMetric-v1','automatic_promotions':0,
      'certified_example':[{'codes':list(map(str,r['codes'])),'p':r['p'].json(),'h':r['h'].json()} for r in result['rows']],
      'small_probe_bound':str(sep['bound']),'fixed_geometry_distance':str(sep['fixed_geometry_distance']),
      'conditioning':'no uniform inverse Lipschitz bound for the single z=-1 response sample as epsilon tends to zero',
      'authority':'written conditional theorem plus exact rational enclosure checks',
      'native_realization_certified':False,'pole_extraction_certified':False}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory302-metric.json',json_data(evidence()))
