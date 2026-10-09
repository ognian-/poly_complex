"""Finite active-mass inverse in the known addressed triangle-incidence model.

The inverse takes response data, not a hidden copy of the unknown geometry.
Rational inputs are deliberate: no approximate root separation is asserted.
"""
import sympy as s

L=s.Matrix([[1,-1],[-1,1]])
ONE=s.Matrix([1,1])

def rational(x):
    if isinstance(x,bool) or not isinstance(x,(int,s.Integer,s.Rational)):
        raise ValueError('literal exact rational required')
    return s.Rational(x)

def positive(x):
    x=rational(x)
    if x<=0:raise ValueError('positive rational required')
    return x

def codes_checked(codes):
    if not isinstance(codes,(tuple,list)) or not codes:
        raise ValueError('nonempty addressed code list required')
    result=tuple(positive(x) for x in codes)
    if len(set(result))!=len(result):raise ValueError('distinct codes required')
    return result

def matrix_checked(A):
    A=s.Matrix(A)
    if A.shape!=(2,2):raise ValueError('two-port square matrix required')
    return A.applyfunc(rational)

def forward(apices,codes,epsilon):
    codes=codes_checked(codes);epsilon=positive(epsilon)
    if len(apices)!=len(codes):raise ValueError('one code per addressed apex')
    D=s.zeros(2);poles={}
    for (p,h),code in zip(apices,codes):
        p,h=rational(p),positive(h)
        a=1/(2*h);mass=1+epsilon*code;pole=a/mass
        w=s.Matrix([1-p,p]);S=a*a/mass*w*w.T
        poles[pole]=poles.get(pole,s.zeros(2))+S
        D+=a*w*w.T+h*L/2
    return {'epsilon':epsilon,'codes':codes,'constant_block':D,
            'poles':tuple((q,S) for q,S in sorted(poles.items())),
            'simple_separated':len(poles)==len(codes)}

def inverse(epsilon,codes,constant_block,poles):
    """Certify a complete rational response zI-D-sum(S/(z-lambda))."""
    codes=codes_checked(codes);epsilon=positive(epsilon)
    D=matrix_checked(constant_block)
    if len(poles)!=len(codes):raise ValueError('one distinct pole per apex required')
    found={};seen=set();rebuilt=s.zeros(2);normalized=[]
    for pole,S in poles:
        pole=positive(pole);S=matrix_checked(S)
        normalized.append((pole,S))
        if pole in seen:raise ValueError('poles must be distinct')
        seen.add(pole)
        if S!=S.T:raise ValueError('symmetric residue required')
        r=positive((ONE.T*S*ONE)[0])
        w=S*ONE/r
        if S!=r*w*w.T or sum(w)!=1:raise ValueError('native rank-one normalized residue required')
        mass=r/pole**2;code=(mass-1)/epsilon
        if code not in codes or code in found:raise ValueError('residue mass must identify one unused code')
        a=r/pole;h=1/(2*a);p=w[1]
        found[code]=(p,h)
        rebuilt+=a*w*w.T+h*L/2
    if rebuilt!=D:raise ValueError('constant block fails native energy realization')
    apices=tuple(found[c] for c in codes)
    check=forward(apices,codes,epsilon)
    expected=dict(check['poles'])
    if any(expected[q]!=S for q,S in normalized):raise ValueError('full response reconstruction failed')
    return {'apices':apices,'unique_in_known_model':True,
            'numerical_stability_proved':False,'unknown_incidence_recovered':False}

def finite_probe(apices,codes,epsilons=None):
    codes=codes_checked(codes);m=len(codes);bound=m*(m-1)//2+1
    epsilons=tuple(range(1,bound+1)) if epsilons is None else tuple(positive(x) for x in epsilons)
    if len(epsilons)!=bound or len(set(epsilons))!=bound:
        raise ValueError('exactly binomial(m,2)+1 distinct positive probes required')
    rejected=[]
    for epsilon in epsilons:
        packet=forward(apices,codes,epsilon)
        if packet['simple_separated']:
            result=inverse(epsilon,codes,packet['constant_block'],packet['poles'])
            return {'bound':bound,'used':len(rejected)+1,'chosen_epsilon':epsilon,
                    'collision_probes':rejected,'inverse':result,'response_packet':packet}
        rejected.append(epsilon)
    raise AssertionError('pairwise collision bound contradicted')

def evidence():
    half=s.Rational(1,2)
    first=[(-1,half),(0,half),(1,half)]
    second=[(-s.Rational(5,7),half),(-s.Rational(3,7),half),(s.Rational(8,7),half)]
    recovered=[finite_probe(x,[1,2,3]) for x in (first,second)]
    # a1=2,a2=3 gives collision exactly at epsilon=1, separated at2.
    collision=finite_probe([(0,s.Rational(1,4)),(1,s.Rational(1,6))],[1,2])
    assert collision['used']==2 and collision['chosen_epsilon']==2
    assert recovered[0]['inverse']['apices']!=recovered[1]['inverse']['apices']
    return {'schema':'Theory301ActiveMetric-v1','automatic_promotions':0,
            'passive_collision_separated':True,
            'recovered_apices':[[list(map(str,p)) for p in x['inverse']['apices']] for x in recovered],
            'collision_control':{'bound':2,'used':2,'chosen_epsilon':2},
            'finite_probe_bound':'binomial(m,2)+1',
            'authority':'written all-size theorem plus exact native finite reconstructions',
            'non_claims':['unknown incidence inversion','noisy pole extraction stability','arbitrary metric-complex inversion']}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory301-metric.json',json_data(evidence()))
