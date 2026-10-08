"""Four bounded reviewed constructions; exact envelopes, never source bindings."""
import json
from fractions import Fraction
from hashlib import sha256
from theory257_adjudication import ROOT, file_sha

DEPENDENCY_SHA = '4105991c33f5398f3af574313a933fdc9232b6f53dcf011a1cbc6329a68ebc80'

def verify():
    raw=(ROOT/'theory313-runtime-dependencies.json').read_bytes()
    if sha256(raw).hexdigest()!=DEPENDENCY_SHA:
        raise ValueError('changed runtime dependency closure')
    for row in json.loads(raw)['pins']:
        if file_sha(ROOT/row['path'])!=row['sha256']:
            raise ValueError('changed dependency: '+row['path'])

def exact(v,fields,coefficient,receiver):
    if type(v) is not dict or set(v)!=set(fields):
        raise ValueError('exact literal fields required')
    if v['coefficient']!=coefficient or v['receiver']!=receiver:
        raise ValueError('wrong coefficient or receiver')
    verify()

def nontate(v):
    exact(v,['coefficient','receiver','beta','left','right','left_u','right_u','map'],
          'Q','native-varying-varying-nonTate-N2222-special')
    if v['left_u']!='7/9' or v['right_u']!='7/9':
        raise ValueError('both literal branch invariants must be 7/9')
    from theory313_hodge import native_recipe
    out=native_recipe(v['beta'],left_channel=v['left'],right_channel=v['right'],
                      left_u=Fraction(7,9),right_u=Fraction(7,9),map_kind=v['map'])
    status=out.pop('status')
    return {**out,'status':'constructed','recipe_status':status}

def thom(packet):
    verify()
    from theory313_geometry import receive_graph_square
    out=receive_graph_square(packet)
    status=out.pop('status')
    return {**out,'status':'constructed','receiver_status':status}

def hom(v):
    exact(v,['coefficient','receiver','case'],'Q','named-nonminimal-Hom-arity-three')
    if v['case'] not in ('strict-source','transferred-source'):
        raise ValueError('named source required')
    from theory313_hom import native_receipt
    out=native_receipt()
    return {**out,'status':'constructed','selected_source':v['case'],
            'selected_arity_three_solvable':v['case']=='strict-source',
            'scope':'fixed f1=id; complete f2 moduli; no higher morphism automatically supplied'}

def spectral(v):
    exact(v,['coefficient','receiver','frequency'],'Q','coupled-three-state-integral-pencil')
    from theory313_metric import response_at
    return {**response_at(v['frequency']),'status':'constructed',
            'boundary_one_integral_minimum':25,'boundary_one_continuous_minimum':'50/19',
            'integral_state_lattice':'Z^3','integral_dual_port':[4,-2,1],
            'scope':'exact named pencil, no CW or general integral Schur realization'}
