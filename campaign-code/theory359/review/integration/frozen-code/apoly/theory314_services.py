"""Literal reviewed receivers; no source-record casts or inferred bindings."""
import json
from copy import deepcopy
from hashlib import sha256
from fractions import Fraction
from theory257_adjudication import ROOT,file_sha

DEPENDENCY_SHA='cbad56d12521b6b9be17859ee513809b384df4415dd2cc49e6697d4cbacea887'

def verify():
    raw=(ROOT/'theory314-runtime-dependencies.json').read_bytes()
    if sha256(raw).hexdigest()!=DEPENDENCY_SHA:
        raise ValueError('changed or unreviewed runtime dependency closure')
    for row in json.loads(raw)['pins']:
        if file_sha(ROOT/row['path'])!=row['sha256']:
            raise ValueError('changed dependency: '+row['path'])

def exact(v,fields,coefficient,receiver):
    if type(v) is not dict or set(v)!=set(fields):
        raise ValueError('exact literal receiver fields required')
    if v['coefficient']!=coefficient or v['receiver']!=receiver:
        raise ValueError('wrong coefficient or native receiver')
    verify()

def nontate(v):
    verify()
    from theory314_hodge import receive_packet
    out=receive_packet(v)
    return {**out,'status':'constructed'}

def nonproduct(v):
    verify()
    from theory314_geometry import receive_cap_packet
    return receive_cap_packet(v)

def hom(v):
    exact(v,['coefficient','receiver','case'],'Q','named-nonminimal-Hom-arity-five')
    if v['case'] not in ('strict-source','transferred-source'):
        raise ValueError('named source required')
    from theory314_hom import receipt
    out=receipt()
    return {**out,'status':'constructed','selected_source':v['case'],
            'selected_five_jet_solvable':v['case']=='strict-source',
            'scope':'finite native classification and canonical witness, not arbitrary user Hom input'}

def boundary_family(v):
    exact(v,['coefficient','receiver','boundary'],'Z','coupled-three-state-integral-pencil')
    n=v['boundary']
    if type(n) is not int or n.bit_length()>256:
        raise ValueError('literal integer boundary with at most256 bits required')
    from theory314_metric import family
    return {'status':'constructed','output_sort':'NativeCoupledBoundaryFamily',
            'coefficient':'Z','receiver':v['receiver'],'boundary':n,
            'physical_lattice':'Z^3','family':deepcopy(family('coupled')),
            'automatic_promotions':0}

def boundary_minimum(v):
    verify()
    if type(v) is not dict or 'boundary' not in v:
        raise ValueError('actual derived boundary family required')
    def literal(x):
        if type(x) is dict:
            return all(type(k) is str and literal(y) for k,y in x.items())
        if type(x) is list:
            return all(literal(y) for y in x)
        return x is None or type(x) in (str,int,bool)
    if not literal(v):
        raise ValueError('literal exact JSON family, without tuple/float aliases, required')
    expected=boundary_family({'coefficient':'Z','receiver':'coupled-three-state-integral-pencil','boundary':v['boundary']})
    # Canonical JSON separates bool/int and float/int aliases at every depth.
    if json.dumps(v,sort_keys=True,allow_nan=False)!=json.dumps(expected,sort_keys=True,allow_nan=False):
        raise ValueError('forged or altered boundary family')
    from theory314_metric import minimum
    return {**minimum(v['boundary']),'status':'constructed','output_sort':'NativeIntegralBoundaryMinimum',
            'coefficient':'Z','receiver':v['receiver'],'physical_lattice':'Z^3'}

def filtered(v):
    exact(v,['coefficient','receiver','case'],'Q','named-Heisenberg-Grushin-filtered-law')
    if v['case'] not in ('heisenberg','grushin'):
        raise ValueError('named filtered case required')
    from theory314_filtered import certificate
    return {'status':'constructed','case':v['case'],'certificate':certificate()[v['case']],
            'scope':'finite bracket/kernel-limit model, not full analytic groupoid calculus','automatic_promotions':0}

def finite(v):
    exact(v,['coefficient','receiver','case'],'Q','named-finite-polynomial-completeness')
    if v['case'] not in ('escape','trace'):
        raise ValueError('named finite polynomial family required')
    from theory314_finite import tropical
    return {'status':'constructed','case':v['case'],'certificate':tropical()[v['case']],
            'scope':'exact family theorem; not finite-sample trace or all-cycle completeness','automatic_promotions':0}

def quotient(v):
    exact(v,['coefficient','receiver','coefficients'],'Q','A2-mu2-Kahler-weight2')
    if type(v['coefficients']) is not list or any(type(x) is not int or abs(x)>10**6 for x in v['coefficients']):
        raise ValueError('bounded literal integer form coefficients required')
    from theory314_finite import quotient_form
    return {**quotient_form(v['coefficients']),'status':'constructed','coefficient':'Q',
            'receiver':v['receiver'],'result_kind':'descent witness or exact cotorsion separator'}
