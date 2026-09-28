"""Literal reviewed comparison receivers; no atlas-record-to-port casts."""
import json
import re
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha

DEPENDENCY_SHA='a0a82adf14bdf8055eae96e6b5e156d9bc74a379820941ab4969aa20e58f5670'

def verify():
    raw=(ROOT/'theory315-runtime-dependencies.json').read_bytes()
    if sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('unreviewed runtime closure')
    for r in json.loads(raw)['pins']:
        if file_sha(ROOT/r['path'])!=r['sha256']:raise ValueError('changed runtime dependency: '+r['path'])

def exact(v,fields,coefficient,receiver):
    if type(v) is not dict or set(v)!=set(fields) or v['coefficient']!=coefficient or v['receiver']!=receiver:
        raise ValueError('exact literal fields, coefficient and receiver required')
    verify()

def hodge(v):
    verify()
    from theory315_hodge import receive_packet
    return receive_packet(v)

def geometry(v):
    verify()
    from theory315_geometry import receive_packet
    return receive_packet(v)

def rational(s):
    if type(s) is not str or len(s)>100:raise ValueError('bounded canonical rational string')
    if re.fullmatch(r'-?(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',s) is None:
        raise ValueError('literal integer/fraction syntax; exponents and expressions forbidden')
    try:q=Q(s)
    except (ValueError,ZeroDivisionError):raise ValueError('rational syntax')
    if str(q)!=s:raise ValueError('canonical rational required')
    return q

def hom(v):
    exact(v,['coefficient','receiver','f1','theta','gauges','through'],'Q','actual-S-T-varying-linear-Hom')
    from theory315_hom import continue_family
    from theory313_hom import HomMap,native_pair
    from theory314_hom import encode
    labels=native_pair()['labels']
    def decode(rows,n,degree):
        if type(rows) is not list or len(rows)>5000:raise ValueError('bounded sparse Hom rows')
        entries={}
        for row in rows:
            if type(row) is not dict or set(row)!={'inputs','output','coefficient'}:raise ValueError('exact Hom row')
            w=row['inputs'];o=row['output']
            if type(w) is not list or len(w)!=n or any(type(k) is not str or k not in labels for k in w) or type(o) is not str or o not in labels:
                raise ValueError('named native Hom coordinates')
            key=(tuple(labels.index(k) for k in w),labels.index(o))
            if key in entries:raise ValueError('duplicate sparse coordinate')
            entries[key]=rational(row['coefficient'])
        return HomMap(n,degree,entries)
    def family(rows,degree):
        if type(rows) is not dict or any(k not in ('2','3','4','5') for k in rows):raise ValueError('arity-indexed family')
        return {int(k):decode(r,int(k),degree) for k,r in rows.items()}
    result=continue_family(decode(v['f1'],1,0),family(v['theta'],0),family(v['gauges'],-1),v['through'])
    from theory314_hom import contraction
    return {'schema':'NativeVaryingLinearHomAnalysis-v1','input':deepcopy(v),
      'positive_comparison':result['first_obstructed_arity'] is None and result['solved_through']==v['through'],
      'solved_through':result['solved_through'],
      'first_obstructed_arity':result['first_obstructed_arity'],
      'components':{str(n):encode(f) for n,f in result['components'].items()},
      'obstructions':{str(n):encode(contraction().include(f)) for n,f in result['obstructions'].items()},
      'scope':'constructed analysis certificate; positive_comparison distinguishes a full requested comparison from a partial lower family and obstruction; 5000 sparse rows per component; later obstruction need not exclude other choices',
      'automatic_promotions':0}

def transfer(v):
    exact(v,['coefficient','receiver','phi','max_power','weights','hodge','word','path_object','cone_object'],
          'Q','filtered-same-object-interval')
    from theory315_transfer import FilteredPathContraction
    for k in ('phi','weights','hodge','word'):
        if type(v[k]) is not list:raise ValueError('literal lists required')
    if not 2<=len(v['phi'])<=9:raise ValueError('path polynomial degree budget1..8')
    c=FilteredPathContraction(tuple(rational(x) for x in v['phi']),v['max_power'],tuple(v['weights']),
      tuple(v['hodge']),v['path_object'],v['cone_object'])
    w=tuple(v['word']);b=c.b(w);coefficient_power=sum(x//3 for x in w)
    lift=c.scalar_lift(tuple(x%3 for x in w))
    return {'schema':'NativeFilteredPathOperation-v1','input':deepcopy(v),'operation':list(map(str,b)),
      'path_inclusion':{'coefficient_power':coefficient_power,'zero_in_truncated_A':coefficient_power>c.max_power,
        'form_degree':lift.degree,'total_degree':2*coefficient_power+lift.degree,
        'polynomial':list(map(str,lift.coefficients))},
      'filtration_checked':c.filtration_checked(w),'same_object':c.path_coefficient_object,
      'phi':v['phi'],'naturality':'all-arity supplied reparametrization family theorem; not arbitrary MHS',
      'automatic_promotions':0}

def metric_family(v):
    verify()
    from theory315_metric import receive_family
    return receive_family(v)
def metric_minimum(v):
    verify()
    from theory315_metric import receive_minimum
    return receive_minimum(v)
def rdic(v):
    verify()
    from theory315_rdic import trace_module
    return trace_module(v)
def rdic_residual(v):
    verify()
    from theory315_rdic import multiplication_residual
    return multiplication_residual(v)
def filtered(v):
    exact(v,['coefficient','receiver','fourier_mode','hermite_index'],'Q','Grushin-Friedrichs-cylinder')
    n,k=v['fourier_mode'],v['hermite_index']
    if type(n) is not int or n==0 or abs(n).bit_length()>32 or type(k) is not int or not 0<=k<=32:
        raise ValueError('nonzero 32-bit Fourier mode and Hermite index0..32 operational budget')
    from theory315_filtered import modal
    return {**modal(n,k),
      'operator':'declared Friedrichs Grushin operator on R x circle, epsilon=0','zero_mode_omitted_explicitly':True,
      'norm_resolvent_bound':'epsilon² for supplied regularization','automatic_promotions':0}
def finite(v):
    exact(v,['coefficient','receiver','degree_bound'],'Q','normalized-Ju-to-Ei-kernel-map-system')
    if type(v['degree_bound']) is not int or v['degree_bound']!=3:raise ValueError('named degree3 system only')
    from theory315_hodge import finite_audit
    return finite_audit()
