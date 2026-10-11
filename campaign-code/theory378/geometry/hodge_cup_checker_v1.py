"""Exact arithmetic for supplied marked Hodge projectors and four-cup tensors.

Run with campaign-code/theory361/run-python.sh FILE INPUT.json.
This validates finite algebra, never projectivity, geometric realization or cycles.
"""
import argparse,json,re
from pathlib import Path
from sage.all import QQ, CyclotomicField, matrix, vector, identity_matrix, lcm

SCHEMA='MarkedCyclotomicHodgeFourCupInput-v1'
MAX_BYTES=4000000

def rational(x):
    if type(x) is int:
        if abs(x).bit_length()>512: raise ValueError('Rational bit limit')
        return QQ(x)
    if type(x) is not str or len(x)>200 or re.fullmatch(r'-?\d+(?:/[1-9]\d*)?',x) is None:
        raise ValueError('Rationals must be strict integers or p/q strings')
    q=QQ(x)
    if max(abs(q.numerator()).nbits(),q.denominator().nbits())>512: raise ValueError('Rational bit limit')
    return q

def check(data):
    if type(data) is not dict or data.get('schema')!=SCHEMA:raise ValueError('Input schema')
    if not all(k in data for k in ('receiver_projector','sources','four_cup')):raise ValueError('Missing required Hodge/cup fields')
    m=data.get('cyclotomic_order')
    if type(m)is not int or not 3<=m<=60:raise ValueError('Cyclotomic order bound')
    K=CyclotomicField(m);z=K.gen();d=K.degree()
    def element(x):
        if type(x)is list:
            if len(x)>d:raise ValueError('Noncanonical field coordinate count')
            return sum((rational(c)*z**i for i,c in enumerate(x)),K(0))
        return K(rational(x))
    def mat(x,field=K):
        if type(x)is not list or not x or len(x)>32 or type(x[0])is not list or not x[0] or len(x[0])>32:raise ValueError('Matrix dimension bound')
        cols=len(x[0]);f=element if field is K else rational
        if any(type(row)is not list or len(row)!=cols for row in x):raise ValueError('Ragged matrix')
        return matrix(field,[[f(v)for v in row]for row in x])
    def projector(x):
        P=mat(x)
        if P.nrows()!=P.ncols() or P.nrows()%2:raise ValueError('Even square H1 projector required')
        I=identity_matrix(K,P.nrows())
        if P*P!=P or P+P.conjugate()!=I:raise ValueError('Not a weight-one real Hodge projector')
        return P
    R=projector(data['receiver_projector']);n=R.nrows()
    src=data.get('sources')
    if type(src)is not list or len(src)!=4:raise ValueError('Exactly four ordered sources required')
    images=[];denominators=[];types=[]
    for x in src:
        if type(x)is not dict or not all(k in x for k in ('projector','map','alpha')):raise ValueError('Missing source matrix fields')
        P=projector(x['projector']);H=mat(x['map'],QQ)
        if H.dimensions()!=(n,P.nrows()):raise ValueError('Contravariant H1 map dimensions')
        if R*H!=H*P:raise ValueError('Rational linear map fails Hodge compatibility')
        a=x['alpha']
        if type(a)is not list or len(a)!=P.nrows():raise ValueError('Alpha dimension')
        a=vector(K,[element(t)for t in a]);kind=x.get('hodge_type')
        if not a or kind not in ('10','01'):raise ValueError('Nonzero alpha and explicit Hodge type required')
        if P*a!=(a if kind=='10' else 0*a):raise ValueError('Wrong selected Hodge eigenslot')
        b=H*a
        if not b:raise ValueError('Selected H1 image is zero')
        images.append(b);denominators.append(int(lcm([q.denominator()for q in H.list()])));types.append(kind)
    model=data['four_cup']
    if type(model)is not dict:raise ValueError('Cup model object required')
    mode=model.get('kind')
    if mode=='sparse-alternating':
        value=K(0);seen=set()
        entries=model.get('entries')
        if type(entries)is not list or len(entries)>40000:raise ValueError('Cup entry bound')
        for e in entries:
            if type(e)is not dict:raise ValueError('Cup entry object required')
            idx=e.get('indices');v=e.get('value')
            if type(idx)is not list or len(idx)!=4 or any(type(i)is not int or not 0<=i<n for i in idx) or sorted(set(idx))!=idx:raise ValueError('Cup indices must be four sorted distinct basis addresses')
            key=tuple(idx)
            if key in seen:raise ValueError('Repeated cup coefficient')
            seen.add(key);value+=rational(v)*matrix(K,[[images[j][i]for j in range(4)]for i in idx]).det()
        pairing=None
    elif mode=='polarization-pfaffian':
        if not all(k in model for k in ('alternating_pairing','multiplier')):raise ValueError('Missing Pfaffian fields')
        B=mat(model['alternating_pairing'],QQ)
        if B.dimensions()!=(n,n) or B.transpose()!=-B:raise ValueError('Alternating pairing dimension/sign')
        if not B.is_invertible():raise ValueError('Polarization pairing is degenerate')
        # Hodge bilinearity: the (1,0) and (0,1) summands are isotropic.
        if R.transpose()*B*R!=0 or R.conjugate().transpose()*B*R.conjugate()!=0:raise ValueError('Pairing is not of Hodge bidegree (1,1)')
        pairing=matrix(K,4,4,lambda i,j:images[i]*B*images[j])
        value=rational(model['multiplier'])*(pairing[0,1]*pairing[2,3]-pairing[0,2]*pairing[1,3]+pairing[0,3]*pairing[1,2])
    else:raise ValueError('Unsupported finite four-cup model')
    def enc(v):return [str(t)for t in v.list()]
    return dict(schema='MarkedCyclotomicHodgeFourCupResult-v1',status='ARITHMETIC-PASS',coefficient_field=f'Q(zeta_{m})',receiver_H1_dimension=n,all_four_rational_Hodge_matrix_identities=True,ordered_hodge_types=types,denominator_clearings=denominators,ordered_four_cup=enc(value),nonzero_four_cup=bool(value),pairing_matrix=None if pairing is None else [[enc(x)for x in row]for row in pairing.rows()],geometry_verified=False,polarization_positivity_verified=False,source_CM_sign_relation_verified=False,algebraic_cycle_claimed=False,source_surface_criterion_discharged=False,receiver_geometry_and_marking_require_manual_proof=True,automatic_promotions=0,native_ports=0)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input');args=p.parse_args()
    try:
        raw=Path(args.input).read_bytes()
        if len(raw)>MAX_BYTES:raise ValueError('Input byte limit')
        result=check(json.loads(raw))
    except (ValueError, OSError, TypeError) as error:
        print(json.dumps(dict(schema='MarkedCyclotomicHodgeFourCupResult-v1', status='rejected', reason=str(error), automatic_promotions=0),sort_keys=True))
        raise SystemExit(2)
    print(json.dumps(result,sort_keys=True,indent=2))
if __name__=='__main__':main()
