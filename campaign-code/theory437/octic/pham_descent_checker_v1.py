"""Strict bounded checker for supplied coordinates in the actual eight-cycle basis."""
import argparse,json,re
from pathlib import Path
from sage.all import QQ,ZZ,vector,prod
import arithmetic_pham_core_v1 as C


def need(condition,message):
    if not condition:raise ValueError(message)


def rational(value):
    need(type(value)is str and re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',value)is not None,
         'Coordinates must be canonical rational strings; booleans and floating point are forbidden')
    q=QQ(value)
    need(str(q)==value and abs(q.numerator())<=2**32 and q.denominator()<=2**16,
         'Coordinate is noncanonical or exceeds exact numerator/denominator bounds')
    return q


def execute(request):
    keys={'schema','receiver','basis','Omega','galois_action','subgroup','coefficients','pham_indices'}
    need(type(request)is dict and set(request)==keys,'Exact request fields required; no extra claims or promotion fields')
    need(request['schema']=='Theory437OcticPhamDescentRequest-v1','Wrong request schema')
    need(request['receiver']==C.RECEIVER,'Wrong geometric receiver')
    need(request['basis']==C.BASIS,'Wrong actual cycle marking')
    need(request['Omega']==C.OMEGA,'Wrong residue orientation')
    need(request['galois_action']==C.ACTION,'Betti coefficient action cannot substitute for arithmetic conjugation')
    H=request['subgroup']
    need(type(H)is list and all(type(a)is int for a in H)and H==sorted(set(H))and 1 in H
         and set(H)<=set(C.GROUP)and all(a*b%8 in H for a in H for b in H),'An exact subgroup of (Z/8)^* is required')
    v=request['coefficients'];need(type(v)is list and len(v)==8,'Exactly eight actual basis coefficients required')
    v=vector(QQ,[rational(q)for q in v])
    aa=request['pham_indices']
    need(type(aa)is list and 1<=len(aa)<=16 and all(type(a)is list and len(a)==5
         and all(type(t)is int and 0<=t<=7 for t in a)for a in aa),'One to sixteen five-tuples with residues 0 through7 required')
    K,z,chars,signs,actions=C.data();N,fixed,smith=C.transfer(H)
    pairings=[str(v*C.basis_pairings(a))for a in aa]
    invariance=all(v*actions[a]==v for a in H)
    return {'schema':'Theory437OcticPhamDescentResponse-v1','accepted':True,
            'receiver':C.RECEIVER,'basis':C.BASIS,'coefficients':list(map(str,v)),
            'actual_Pham_pairings':pairings,'ambient_integral_under_written_period_theorem':all(q in ZZ for q in v),
            'self_intersection':str(1024*v.dot_product(v)),
            'arithmetic_images':{str(a):list(map(str,v*actions[a]))for a in H},
            'fixed_by_requested_subgroup':invariance,'transfer_coefficients':list(map(str,v*N)),
            'fixed_lattice_rank':fixed.nrows(),'trace_index_in_fixed_lattice':int(prod(smith)),
            'authority':'Finite exact checker on supplied actual-cycle coordinates; mathematical proof and root admission are separate.',
            'guards':['Coordinates refer to the actual fixed octic and the written normalized Pham theorem.',
                      'Fixed cohomology class is not a descended individual surface scheme.',
                      'The trace-image index is not the index of all integral Chow classes over the fixed field.',
                      'Coefficient Galois and arithmetic conjugation are distinct.',
                      'No ambient saturation for the rank36 Aoki lattice or all Hodge classes.'],
            'automatic_promotions':0,'native_ports':0,'atlas_mutated':False}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);args=parser.parse_args()
    try:
        p=Path(args.input);need(p.stat().st_size<=16384,'Request byte bound exceeded')
        out=execute(json.loads(p.read_text()));code=0
    except(ValueError,TypeError,KeyError,OSError,OverflowError)as error:
        out={'schema':'Theory437OcticPhamDescentResponse-v1','accepted':False,'status':'rejected',
             'reason':str(error),'automatic_promotions':0,'atlas_mutated':False};code=2
    print(json.dumps(out,indent=2));return code


if __name__=='__main__':raise SystemExit(main())
