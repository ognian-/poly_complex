"""Finite marked cycle-ideal specification on the selected smooth octic branch.

This produces exact saturation instructions, not expanded Groebner bases.
Mathematical and public service admission are separate from this constructor.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from math import lcm
import importlib.util,json,argparse

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file())
PRIOR=ROOT/'campaign-code/theory421/root/octic_marked_recipe_v2.py'
spec=importlib.util.spec_from_file_location('theory421_octic_recipe',PRIOR)
prior=importlib.util.module_from_spec(spec);spec.loader.exec_module(prior)
RECEIVER='smooth-selected-octic-isogeny-branch-V1'
def pin(path):
    p=ROOT/path; b=p.read_bytes()
    return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())

def construct(value):
    if type(value) is not dict or set(value)!={'receiver','r','s','sigma','tau'}:
        raise ValueError('Exact receiver, rational coordinates and both retained branch signs required')
    if value['receiver']!=RECEIVER:
        raise ValueError('Only the named smooth selected branch is supported')
    old=dict(value,receiver='Fermat-octic-original-V1-equation-cycle')
    result=prior.construct(old)
    r,s=Fraction(value['r']),Fraction(value['s'])
    D=lcm(r.denominator,s.denominator)
    parameters=json.loads((ROOT/'campaign-code/theory418/root/octic/exact-moving-isogeny-output-v1.json').read_text())['parameters']
    result['schema']='Theory422MarkedOcticFamilyRecipe-v2'
    result['input']=value
    result.pop('specialized_parameters')
    result.pop('parameter_namespace')
    result['family_parameters']=dict(ell='coordinate on U',u=parameters['u'],u_t=parameters['target_u'],
        r_iso=parameters['r'],lambda_squared=parameters['lambda2'],
        d_s_equation='d_s^8*(u^2-1)=4',d_t_equation='d_t^8*(u_t^2-1)=4',
        native_s='u*d_s^4',native_t='u_t*d_t^4',
        origin='ell=-1-omega; omega=zeta8+zeta8^3; lambda=omega-2; d_s=d_t; d_s^2=1+tau*i',
        original_marking_origin='a_native^2=sigma*omega; original native V1 classes at the Fermat point',
        selected_component='Connected component of the finite etale parameter cover through the retained origin',
        base_guard='ell finite; (ell+1)*(ell-3)*(2*ell+3)*(ell^2-3)*(ell^2+12*ell+9) != 0')
    result['parameter_namespace']='input.r,input.s are class coordinates; native_s,native_t are deformation parameters; r_iso is the target-isogeny translation.'
    result['moving_ideal_recipe']='Use the inherited moving graph coefficient lists and source triples with the displayed family parameters. Form projective horizontal closures over the normalized selected base: generic ideal contracted to each base chart, implemented by clearing a finite Groebner denominator product and saturating by it. Retain fiber scheme multiplicities.'
    result['proof']=pin('campaign-code/theory422/root/octic-family-derivation-v2.md')
    result['bounds']=dict(raw_support_terms_at_most=65536,support_degree=896,
        clears_every_displayed_coefficient=2**19*D,
        absolute_rational_degree_at_most=str(112*max(abs(r),abs(s))),
        cleared_integral_degree_at_most=int(58720256*max(abs(r*D),abs(s*D))),
        bound_is_integral_saturation_index=False)
    result['authority']='Exact finite recipe candidate on the specified smooth branch, subject to independent/root admission. No native atlas composition is implied.'
    result['remaining']=['Expanded minimal Groebner bases and execution-complexity bounds',
        'Original24 integral/Pham comparison and optimal saturation',
        'Singular-fiber cycle ideals and limiting marking (local boundary topology is separately computed), full monodromy/descent and unrestricted Chow inverse',
        'General marked Hodge-class reconstruction and period-precision bounds']
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--input',required=True)
    args=parser.parse_args();print(json.dumps(construct(json.loads(Path(args.input).read_text())),indent=2,sort_keys=True))
