"""Strict arithmetic on the actual C49 graph projector and elliptic quotient.

The geometric identification is a separately reviewed written proof. This
checker evaluates the pinned actual homology maps; it does not infer an
original in-house marking, a full Hodge class, or inverse existence.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json
import re
import sys

D = Path(__file__).resolve().parent
R = D.parents[2]
RECEIVER = 'actual-C49-positive-complex-integral98-Theory424'

def pairs(items):
    out = {}
    for key, value in items:
        if key in out:
            raise ValueError('Duplicate JSON key')
        out[key] = value
    return out

def fraction(x):
    if type(x) is not str or len(x)>40 or not re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',x):
        raise ValueError('Canonical rational strings required')
    q = Fraction(x)
    if str(q)!=x or abs(q.numerator)>10**12 or q.denominator>10**12:
        raise ValueError('Canonical bounded rational required')
    return q

def pinned_data():
    pins=json.loads((D/'c49-geometric-maps-service-pins-v1.json').read_bytes())
    values={}
    for ref in pins['dependencies']:
        p=(R/ref['path']).resolve()
        if not p.is_relative_to(R.resolve()): raise ValueError('Contained dependency required')
        b=p.read_bytes()
        if len(b)!=ref['bytes'] or sha256(b).hexdigest()!=ref['sha256']:
            raise ValueError('Changed receiver evidence: '+ref['path'])
        values[ref['path']]=b
    return values

def multiply(v, rows):
    return [sum((a*Fraction(row[j]) for a,row in zip(v,rows)),Fraction(0)) for j in range(len(rows[0]))]

def execute(request):
    if type(request) is not dict or set(request)!={'schema','receiver','operation','vector','claim'}:
        raise ValueError('Exact request keys required')
    if request['schema']!='Theory428C49GeometricMapRequest-v1' or request['receiver']!=RECEIVER or request['claim']!='evaluate-declared-geometric-map':
        raise ValueError('Exact actual receiver, schema and scoped claim required')
    op=request['operation']
    if op not in ('algebraic-envelope-projector','elliptic-push','elliptic-transfer'):
        raise ValueError('Unknown literal map')
    v=request['vector']; dim=2 if op=='elliptic-transfer' else 98
    if type(v) is not list or len(v)!=dim: raise ValueError('Exact domain dimension required')
    v=[fraction(x) for x in v]
    data=pinned_data()
    envelope=json.loads(data['campaign-code/theory428/root/c49-projector-envelope-output-v1.json'])
    elliptic=json.loads(data['campaign-code/theory428/root/c49-elliptic-transfer-output-v1.json'])
    matrix=(envelope['projector_matrix'] if op=='algebraic-envelope-projector' else elliptic['push_geometric98_to_E0'] if op=='elliptic-push' else elliptic['transfer_E0_to_geometric98'])
    answer=multiply(v,matrix)
    output=dict(schema='Theory428C49GeometricMapOutput-v1',status='PASS',receiver=RECEIVER,operation=op,
                domain='E0-rational-homology2' if dim==2 else 'C49-rational-homology98',
                codomain='E0-rational-homology2' if op=='elliptic-push' else 'C49-rational-homology98',
                vector=[str(x) for x in answer],integral_output=all(x.denominator==1 for x in answer),
                geometric_identification_requires_written_proof=True,original_in_house_comparison=False,
                existence_certified=False,full_period_matrix=False,native_execution=False,automatic_promotions=0)
    if op=='algebraic-envelope-projector':
        output.update(image_rank=30,projector_denominator=18,integral_lattice_preserved_automatically=False,
                      polarization_type=envelope['envelope_polarization_type'],principal_product=False)
    else: output.update(cover_degree=18,integral_map_smith=[1,2])
    # Detect persistent mutation during the calculation as well as before it.
    if pinned_data()!=data: raise ValueError('Changed evidence during execution')
    return output

def main():
    try:
        if len(sys.argv)!=2: raise ValueError('One request file required')
        raw=Path(sys.argv[1]).read_bytes()
        if len(raw)>20000: raise ValueError('Request size cap')
        q=json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _: (_ for _ in ()).throw(ValueError('Nonfinite JSON')))
        answer=execute(q)
    except (ValueError,KeyError,TypeError,OSError,ZeroDivisionError) as exc:
        answer=dict(status='REFUSED',reason=str(exc),automatic_promotions=0)
    print(json.dumps(answer,sort_keys=True,allow_nan=False))

if __name__=='__main__': main()
