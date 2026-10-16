"""Exact rational combinations of the proved pole-space basis on original C49.

This constructs differential expressions. It computes no geometric periods.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import argparse,json,re
import sympy as S
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file())
BASIS='campaign-code/theory422/root/ns-elliptic-rr-output-v2.json'
DIGEST='29b23a20fccaa78e0eb94c52bcca92d4e907f7df621fafc0ec491bd749c7d511'
RECEIVER='original-NS-C49-holomorphic-character-block'
def rat(x):
    if type(x) is not str or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x):
        raise ValueError('Canonical exact rational strings required')
    q=Fraction(x)
    if str(q)!=x:raise ValueError('Reduced rational strings required')
    return S.Rational(q.numerator,q.denominator)
def construct(value):
    if type(value) is not dict or set(value)!={'receiver','epsilon','j','k','coefficients'}:
        raise ValueError('Exact receiver, three character indices and coefficients required')
    if value['receiver']!=RECEIVER:raise ValueError('Only the original named C49 receiver is supported')
    for name,allowed in [('epsilon',[0,1]),('j',[0,1,2]),('k',[0,1,2])]:
        if type(value[name])is not int or value[name]not in allowed:raise ValueError('Invalid character index')
    raw=(ROOT/BASIS).read_bytes()
    if sha256(raw).hexdigest()!=DIGEST:raise ValueError('Pinned basis changed')
    data=json.loads(raw)
    b=next(b for b in data['blocks'] if (b['epsilon'],b['s_exponent'],b['p_exponent'])==(value['epsilon'],value['j'],value['k']))
    if type(value['coefficients'])is not list or len(value['coefficients'])!=b['dimension']:
        raise ValueError('Coefficient vector must have the exact named block dimension')
    coefficients=[rat(q) for q in value['coefficients']]
    v=S.Symbol('v');A=S.Integer(0);B=S.Integer(0);den=S.Integer(1)
    for q,row in zip(coefficients,b['basis']):
        # Only pinned, repository-produced polynomial strings enter this parser.
        a=S.sympify(row['a'].replace('^','**'),locals={'v':v})
        c=S.sympify(row['b'].replace('^','**'),locals={'v':v})
        d=S.sympify(row['denominator'].replace('^','**'),locals={'v':v})
        if den!=1 and S.expand(den-d)!=0:raise ValueError('Inconsistent pinned denominator')
        den=d;A+=q*a;B+=q*c
    A=S.expand(A);B=S.expand(B)
    return dict(schema='Theory422NSDifferentialRecipe-v1',automatic_promotions=0,
        input=value,block_dimension=b['dimension'],a=str(A),b=str(B),denominator=str(den),
        differential='h^epsilon*s^j*p^k*(a(v)+b(v)*w)/denominator * dv/w',
        base_equation='w^2=(v^2+1)*(v^2+9)',
        field_relations=['t=((v^2+1)*w-8*v)/(16*v)','h^2=(t+1)/v','s^3=1/t','p^3=(2*t+1)/t'],
        zero_differential=bool(A==0 and B==0),compact_divisor_bounds=b['divisor_lower_orders'],
        basis_pin=dict(path=BASIS,bytes=len(raw),sha256=DIGEST),
        proof='campaign-code/theory422/root/ns-elliptic-derivation-v1.md',
        authority='Exact expression constructor candidate; independent/root and callable-registry admission remain separate.',
        native_composable=False,geometric_periods_computed=False,
        remaining=['Actual98 oriented geometric periods','Integral/Prym gluing and original geometric marking comparison'])
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--input',required=True);a=p.parse_args()
    print(json.dumps(construct(json.loads(Path(a.input).read_text())),indent=2,sort_keys=True))
