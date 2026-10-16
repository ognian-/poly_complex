"""Checked integral combinations in the literal six-loop rational span.

Separately callable candidate. Mathematical admission is external to this
arithmetic checker; it never mutates the atlas or asserts a native port.
"""
from fractions import Fraction
from pathlib import Path
import json,hashlib,math
D=Path(__file__).resolve().parent
PINS={
    'ns-old-loop-coordinates-output-v1.json':'8f0a96be76a1ac34c08765ce93e654162df4dcc61226bb460f42e684dc38bacb',
    'ns-old-loop-saturation-output-v1.json':'8bf2bd4bb00fb1031825f2663a5a48bffdfcf87ee60c9054712eb0d09a6735fe'}

def fractions(x):
    if type(x)is not list or len(x)!=6:raise ValueError('Six rational coefficient pairs required')
    out=[]
    for row in x:
        if type(row)is not list or len(row)!=2 or any(type(v)is not int for v in row):raise ValueError('Integer numerator/denominator pairs required')
        a,b=row
        if not(abs(a)<=1000000 and 1<=b<=1000000 and math.gcd(a,b)==1):raise ValueError('Canonical bounded rational coefficients required')
        out.append(Fraction(a,b))
    return out

def evaluate(request):
    if type(request)is not dict or set(request)!={'schema','receiver','left','right'}:raise ValueError('Exact request keys required')
    if request['schema']!='Theory425C49OldLoopRequest-v1' or request['receiver']!='actual-C49-old-six-loop-span-in-geometric98':raise ValueError('Wrong original geometric receiver or schema')
    rows={}
    for name,h in PINS.items():
        raw=(D/name).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=h:raise ValueError('Changed geometric dependency')
        rows[name]=json.loads(raw)
    data=rows['ns-old-loop-coordinates-output-v1.json'];M=data['coordinates'];G=data['gram']
    a,b=fractions(request['left']),fractions(request['right'])
    coords=[];projection=[]
    for v in [a,b]:
        c=[sum(v[i]*M[i][j]for i in range(6))for j in range(98)]
        if any(x.denominator!=1 for x in c):raise ValueError('Rational six-loop combination is not integral in geometric98')
        coords.append([int(x)for x in c]);pr=[6*sum(v[:3]),6*sum(v[3:])]
        if any(x.denominator!=1 for x in pr):raise ValueError('Unexpected nonintegral elliptic pushforward')
        projection.append([int(x)for x in pr])
    pairing=sum(a[i]*G[i][j]*b[j]for i in range(6)for j in range(6))
    if pairing.denominator!=1:raise ValueError('Unexpected nonintegral intersection')
    return dict(schema='Theory425C49OldLoopResponse-v1',status='checked-instance',receiver=request['receiver'],
        left_geometric98=coords[0],right_geometric98=coords[1],integral_intersection=int(pairing),
        left_in_original_six_lattice=all(x.denominator==1 for x in a),right_in_original_six_lattice=all(x.denominator==1 for x in b),
        elliptic_pushforwards=projection,prym_kernel_flags=[not any(v)for v in projection],
        literal_span_rank=6,saturation_index=2,automatic_promotions=0,native_composable=False,
        guards=['Exact six geometric lifts and pinned integral98 only; root mathematical admission remains separate.',
        'No arbitrary rational class, full period matrix, original18/84/134 or Work2/K3 comparison.',
        'Prym kernel flag means only zero homological pushforward to E0, not effectivity or a Hodge cycle.'])
