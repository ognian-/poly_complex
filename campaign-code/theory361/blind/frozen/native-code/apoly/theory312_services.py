"""Supplied constructive receivers; no implicit source-record bindings."""
import json
from hashlib import sha256
from theory257_adjudication import ROOT, file_sha

DEPENDENCY_SHA = 'e71d5d13fdf76f91ac7788c3cf7aafe473aac340bdfd5505b19f16a65642f89f'

def verify():
    raw=(ROOT/'theory312-runtime-dependencies.json').read_bytes()
    if sha256(raw).hexdigest()!=DEPENDENCY_SHA:
        raise ValueError('changed runtime dependency closure')
    for pin in json.loads(raw)['pins']:
        if file_sha(ROOT/pin['path'])!=pin['sha256']:
            raise ValueError('changed dependency: '+pin['path'])

def exact(value,fields,coefficient,receiver):
    if type(value) is not dict or set(value)!=set(fields):
        raise ValueError('exact literal fields required')
    if value['coefficient']!=coefficient or value['receiver']!=receiver:
        raise ValueError('wrong coefficient or receiver')
    verify()

def square(value):
    exact(value,['coefficient','receiver','endpoints'],'Z','P1-times-P1-graph-square')
    p=value['endpoints']
    if type(p) is not list or len(p)!=4 or any(type(x) is not int or abs(x)>100 for x in p):
        raise ValueError('four literal bounded integer endpoints required')
    from theory312_geometric_work2 import witness
    return {'status':'constructed',**witness(*p),'output_kind':'literal algebraic graph-square recipe',
            'automatic_promotions':0}

def interchange(value):
    exact(value,['coefficient','receiver','horizontal','vertical','unit'],
          'finite-set','common-unit-interchange')
    h,v=value['horizontal'],value['vertical']
    if type(h) is not list or type(v) is not list or not 1<=len(h)<=8:
        raise ValueError('literal finite tables, size1..8 required')
    if any(type(row) is not list for table in (h,v) for row in table):
        raise ValueError('literal table rows required')
    from theory312_rank_laws import derive_eckmann_hilton
    out=derive_eckmann_hilton(tuple(map(tuple,h)),tuple(map(tuple,v)),value['unit'])
    return {'status':'constructed',**out,'typed_scope':'only the supplied common carrier',
            'automatic_promotions':0}

def fold(value):
    exact(value,['coefficient','receiver','case'],'Q','named-DGA-contraction')
    from theory312_rank_laws import square_zero_ideal_example,heisenberg_contraction,ternary_obstruction
    if value['case']=='ideal-kernel':
        out=square_zero_ideal_example().strict_descent()
    elif value['case']=='Heisenberg-times-circle':
        out=heisenberg_contraction()[0].strict_descent()
        out['full_ternary_obstruction']=ternary_obstruction()
    else: raise ValueError('named native finite rational DGA required')
    return {'status':'constructed',**out,'automatic_promotions':0}

def graph(value):
    exact(value,['coefficient','receiver','beta','map','left','right'],
          'Q','native-varying-graph-Tate-surface-block')
    if any(type(value[k]) is not str for k in ('map','left','right')):
        raise ValueError('literal branch and channels required')
    from theory312_graph_arithmetic import native_recipe
    out=native_recipe(value['beta'],map_kind=value['map'],left_channel=value['left'],
                      right_channel=value['right'])
    recipe_status=out.pop('status')
    return {**out,'status':'constructed','recipe_status':recipe_status,
            'output_kind':'guarded correspondence recipe; not arbitrary class inversion'}

def integral(value):
    exact(value,['coefficient','receiver'],'Z','nested-three-state-integral-fold')
    from theory312_integral_composition import certificate
    return {'status':'constructed',**certificate()}
