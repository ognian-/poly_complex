#!/usr/bin/env python3
"""Finite marked-target specialization of the reviewed-candidate inverse theorem."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
from math import lcm
import argparse
import json
import re
import sys
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent

def need(ok,message):
    if not ok:raise ValueError(message)

def decode(raw):
    def pairs(values):
        result={}
        for k,v in values:
            need(k not in result,'duplicate JSON member');result[k]=v
        return result
    return json.loads(raw,object_pairs_hook=pairs,
        parse_constant=lambda _:need(False,'nonfinite JSON value'))

def dependencies():
    pins=decode((HERE/'service-dependencies-v1.json').read_bytes())['pins']
    for ref in pins:
        raw=(ROOT/ref['path']).read_bytes()
        need(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],
             'changed dependency: '+ref['path'])
    return pins

def rational(value):
    need(type(value)is str and len(value)<=40 and
         re.fullmatch(r'-?[0-9]+(?:/[0-9]+)?',value) is not None,
         'rational coefficients require bounded exact integer/fraction strings')
    result=Fraction(value)
    need(abs(result.numerator)<=10**8 and result.denominator<=10**8,
         'rational coefficient exceeds finite service bound')
    return result

def calculate(request):
    refs=dependencies()
    need(type(request)is dict and set(request)=={'schema','domain','component_delta','p','q'},
         'exact request fields required')
    need(request['schema']=='Theory440MarkedInverseRequest-v1','wrong request schema')
    need(request['domain']=='retained-smooth-marked-plane-and-eight-translates',
         'wrong receiver domain; no singular or unmarked substitution')
    delta=request['component_delta']
    need(type(delta)is int and 0<=delta<8,'component_delta must be a nonboolean integer 0..7')
    p,q=rational(request['p']),rational(request['q'])
    marks=decode((ROOT/'campaign-code/theory439/moving/component-marking-output-v1.json').read_bytes())['components']
    row=marks[delta];matrix=row['original_ABCD_action'];base=[p,q,p+q,-p+q]
    target=[sum(Fraction(matrix[i][j])*base[j] for j in range(4)) for i in range(4)]
    multiplier=lcm((p/8).denominator,(q/8).denominator)
    integral=all((x/8).denominator==1 for x in target)
    need(integral==(multiplier==1),'original ambient marking/integrality disagreement')
    theorem=decode((HERE/'exceptional-coefficients-output-v1.json').read_bytes())
    need(theorem['full_e_character_count']==24 and theorem['zero_Tate_slots']==1024 and
         theorem['zero_surface_divisor_slots']==80,'changed coefficient theorem receiver')
    output=dict(schema='Theory440MarkedInverseOutput-v1',status='PASS',accepted=True,
        automatic_promotions=0,request=request,marked_target_ABCD=list(map(str,target)),
        component=dict(xi_exponent=row['xi_exponent'],target_parameter_sign=row['base_t_sign']),
        original_ambient_integral=integral,least_multiplier_for_integral_Betti_class=multiplier,
        actual_symmetry_actions_on_target=['minus_identity','minus_identity'],
        exceptional_surface_H2_blocks=[dict(center=x['center'],count=x['count'],entire_H2_coefficient='0')
            for x in theorem['exceptional_coefficients'] if x['stage']!=3],
        final_P1_count=512,final_Tate_coefficients_zero=1024,
        graph_norm=64,coefficient_authority='Exact marked instance of separately proved equivariant integral blowup decomposition; root admission remains external',
        graph_norm_identity='Gamma_* Gamma^* delta = 64 delta on the selected smooth sector',
        source_pullback_integrality_certified=integral,source_pullback_nonintegrality_claimed=False,
        integral_cycle_constructed=False,
        uniform_pointwise_integral_algebraic_multiple=4096*multiplier,
        uniform_multiple_is_optimal=False,
        cycle_equations_or_field_descent_supplied=False,
        existing_named_basis_recipe_bound_unchanged=128,
        zero_target=not any(target),native_atlas_constructor=False,
        geometric_proof_required='campaign-code/theory440/moving/exceptional-vanishing-proof-v1.md',
        source_dependencies=refs)
    dependencies()
    return output

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);args=parser.parse_args()
    try:
        raw=Path(args.input).read_bytes();need(len(raw)<=65536,'oversized request')
        result=calculate(decode(raw));code=0
    except (ValueError,KeyError,TypeError,ZeroDivisionError) as exc:
        result=dict(schema='Theory440MarkedInverseOutput-v1',status='REJECT',accepted=False,
            error=str(exc),automatic_promotions=0);code=2
    print(json.dumps(result,indent=2,sort_keys=True));return code

if __name__=='__main__':sys.exit(main())
