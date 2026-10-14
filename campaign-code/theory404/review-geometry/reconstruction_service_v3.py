"""Reviewed graph-symbol correction of the pinned Theory404 full40 service.

The frozen producer remains untouched. Each ideal carries its own coefficient
symbols; local conic c is never identified with the graph cube root of three.
"""
from pathlib import Path
import hashlib, importlib.util, json, re, sys

P=Path(__file__).resolve().parent
ROOT=P.parents[2]
PINNED={
    'campaign-code/theory404/geometry/reconstruction_service_v2.py': 'ef14d82003d774f139f8c2d4d12d582743c21c01bacf02ad0b6a9345a5a57664',
    'campaign-code/theory404/geometry/equation-portfolio-v2.json': '9f84bad3802a2703e11a9266c5be246e453d63eb5270b415c7c38f52aff86874',
    'campaign-code/theory403/geometry/reconstruction_service_v1.py': 'fd9efa990481d5e63ec2e2c64734b40cab86b6edef45df98f2807d60c6e13861',
    'campaign-code/theory403/geometry/equation-portfolio-v1.json': '904c24c72ce9a5908c6b540fb2abf1dea8be5125f44bf3795bc5ba0e97c9375e',
}
def verify_pins():
    for name,digest in PINNED.items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('changed frozen constructor dependency: '+name)

verify_pins()
spec=importlib.util.spec_from_file_location('frozen_theory404_constructor',ROOT/'campaign-code/theory404/geometry/reconstruction_service_v2.py')
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
SCHEMA=old.SCHEMA;MARK=old.MARK;INVERSE_MARK=old.INVERSE_MARK
strict=old.strict

def run(d):
    verify_pins()
    output=old.run(d)
    if output['status']!='checked':return output
    for row in output['signed_ideal_cycles']:
        if row['cycle_id'] not in ('W0','sigma_W0'):continue
        row['ideal_generators']=[re.sub(r'\bc\b','cube_root_3',equation) for equation in row['ideal_generators']]
        row['coefficient_field']={
            'field':'Q(cube_root_3,i,omega)',
            'defining_relations':['cube_root_3^3=3','i^2=-1','omega^2+omega+1=0'],
            'symbol_binding':'cube_root_3 is exactly the inherited graph coefficient c; conic-local c belongs to its own attached field and is distinct.',
            'embedding':'Retain the same compatible complex embedding as the inherited graph portfolio; the cube root of 3 is positive real.',
            'inherited_graph_portfolio':{'path':'campaign-code/theory403/geometry/equation-portfolio-v1.json','sha256':PINNED['campaign-code/theory403/geometry/equation-portfolio-v1.json']},
        }
    output['equation_symbol_revision']='Theory404ReviewedGraphCoefficientBinding-v1'
    return output

if __name__=='__main__':
    try:
        result=run(strict(sys.stdin.read()))
        print(json.dumps(result,sort_keys=True))
        sys.exit(0 if result['status']=='checked' else 2)
    except (ValueError,TypeError,ZeroDivisionError,KeyError) as error:
        print(json.dumps({'status':'rejected','reason':str(error),'automatic_promotions':0}))
        sys.exit(2)
