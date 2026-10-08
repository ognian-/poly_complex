"""Actual affiliated-operator fibre/dephasing constructor; written domain proof."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[1]
INPUT_SORT='Theory357DiffuseGammaInput'
OUTPUT_SORT='Theory357DiffuseGammaConstruction'

def fixture():
    return dict(schema='Theory357DiffuseGammaInput-v1',a='1',x='1',u='1',
                operator='actual-Theory348-A_a',trace='half matrix trace against exp(-x)dx',
                generator='Psi(ad_A_a squared)',domain='maximal L2 commutator spectral domain',
                coefficient='C',automatic_promotions=0)

def q(v):
    if type(v) is not str or len(v)>64:raise ValueError('canonical rational string')
    z=F(v)
    if str(z)!=v or abs(z.numerator)>10**6 or z.denominator>10**6:raise ValueError('bounded rational')
    return z

def mul(a,b):return [[sum((a[i][k]*b[k][j] for k in range(2)),F(0)) for j in range(2)] for i in range(2)]
def sub(a,b):return [[a[i][j]-b[i][j] for j in range(2)] for i in range(2)]
def comm(a,b):return sub(mul(a,b),mul(b,a))
def enc(a):return [[str(z) for z in row] for row in a]

def receive_packet(packet):
    base=fixture()
    if type(packet) is not dict or set(packet)!=set(base):raise ValueError('exact native diffuse packet fields')
    for k in set(base)-{'a','x','u'}:
        if packet[k]!=base[k] or (k=='automatic_promotions' and type(packet[k]) is not int):
            raise ValueError('changed actual diffuse receiver guard: '+k)
    a,x,u=(q(packet[k]) for k in ('a','x','u'))
    if not 0<=a<=8 or not 0<x<=8 or not 0<=u<=8:raise ValueError('bounded a,u nonnegative; x positive')
    A=[[x*x+a/2,a/2],[a/2,2*x*x+a/2]]
    gap=x**4+a*a
    units=[]
    for i in range(2):
        for j in range(2):
            b=[[F(int(r==i and s==j)) for s in range(2)] for r in range(2)]
            h=comm(A,comm(A,b))
            e=sub(b,[[z/gap for z in row] for row in h])
            assert comm(A,e)==[[0,0],[0,0]]
            assert sub(e,[[z/gap for z in row] for row in comm(A,comm(A,e))])==e
            assert e[0][0]+e[1][1]==b[0][0]+b[1][1]
            units.append(dict(matrix_unit=[i,j],E_a=enc(e),double_commutator=enc(h)))
    proof='theory357-gamma-regularity.md'
    pins={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in
          ('theory348-diffuse.md','theory353-main-integration.md',proof)}
    return dict(output_sort=OUTPUT_SORT,automatic_promotions=0,
                authority='literal exact fibre construction; infinite domain/entropy written proof separate',
                construction=dict(a=str(a),x=str(x),u=str(u),A_a=enc(A),gap_squared=str(gap),
                    matrix_unit_actions=units,carrier=base['trace'],
                    E_a='P_plus B P_plus + P_minus B P_minus',
                    gamma_channel='E_a(B)+exp(-u*Psi(x^4+a^2))*(B-E_a(B))',
                    maximal_domain=base['domain'],relative_decay='exp(-u*Psi(a^2))' if a>0 else 'no positive uniform rate',
                    fixed_algebra='actual diffuse commutant of A_a',
                    multiplier_heat_identified_with_commutator_heat=False,
                    optimal_constant_proved=False),proof=proof,pins=pins)
