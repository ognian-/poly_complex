"""Checked marked-cycle recipe on the retained V1 branch, plus central marking."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
from itertools import product
import argparse,json,sys
from marking_checker_v1 import calculate as marking,need
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3]
SEED='campaign-code/theory418/root/octic/native-source-graph-output-v1.json'

def calculate(request):
    need(type(request) is dict,'object request required')
    base=dict(request);target=base.pop('target',None)
    need(base.get('schema')=='Theory437MarkedCycleRecipeRequest-v2','wrong recipe schema')
    base['schema']='Theory437CurveCorrespondenceMarkingRequest-v1'
    out=marking(base);out['schema']='Theory437MarkedCycleRecipeOutput-v2'
    out['cycle_recipe']=None
    if target is not None:
        need(type(target) is dict and set(target)=={'p','q'},'exact rational target fields')
        need(base['m']==-2 and base['n']==1 and base['c_sheet']==0,'recipe requires actual moving branch and sheet zero')
        coefficients=[]
        for key in ['p','q']:
            s=target[key];need(type(s) is str and len(s)<=30,'rational target must be a bounded string')
            try:r=Fraction(s)
            except (ValueError,ZeroDivisionError):raise ValueError('invalid rational target')
            need(abs(r.numerator)<=1024 and r.denominator<=1024,'target exceeds exact finite bound')
            coefficients.append(r)
        p,q=coefficients;r=(q-p)/16;s=-(p+q)/16
        terms=[]
        for B,D,Q,H in product(range(8),repeat=4):
            if (2*(Q+H)-B-D)%8:continue
            for shift,value in [(0,r),(2,-r),(1,s),(3,-s)]:
                if value:terms.append(dict(coefficient=str(value/1024),coordinate_pullback=[0,0,(Q+shift)%8,B,D,H]))
        need(len({tuple(t['coordinate_pullback']) for t in terms})==len(terms),'unexpected duplicate action')
        z=[Fraction(x) for x in out['coordinates_in_original_A_B_C_D']]
        zr=[Fraction(x) for x in out['rho_q_coordinates']]
        actual=[r*x+s*y for x,y in zip(z,zr)]
        wanted=[p,q,p+q,-p+q];need(actual==wanted,'marked target residual')
        raw=(ROOT/SEED).read_bytes()
        out['cycle_recipe']=dict(seed_ideal_specification=dict(path=SEED,bytes=len(raw),sha256=sha256(raw).hexdigest()),
            base_component='Theory418 retained smooth finite cover; ell0=-1-omega, lambda0=omega-2, c0=1+i',
            ideal_operation='Substitute x_j by zeta8^phase_j*x_j in the seed equations and its saturation denominator; take the same projective closure.',
            target=dict(p=str(p),q=str(q)),target_old_coordinates=list(map(str,wanted)),
            coefficients_of_Z_and_rho_Z=[str(r),str(s)],terms=terms,
            geometric_proof_required='campaign-code/theory437/root/curved/marked-cycle-derivation-v1.md',
            native_atlas_constructor=False,minimal_denominator_claimed=False)
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
    try:out=calculate(json.loads(Path(a.input).read_text()));code=0
    except (ValueError,TypeError,KeyError) as e:
        out=dict(schema='Theory437MarkedCycleRecipeOutput-v2',status='REJECT',accepted=False,error=str(e),automatic_promotions=0);code=2
    print(json.dumps(out,indent=2));return code
if __name__=='__main__':sys.exit(main())
