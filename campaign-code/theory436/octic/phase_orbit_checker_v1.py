"""Strict supplied-phase checker for actual octic cycles; separately callable."""
from sage.all import ZZ, matrix
from pathlib import Path
import argparse, json, sys
import orbit_core_v1 as core

SCHEMA='Theory436OcticPhaseOrbitInput-v1'
OUTPUT='Theory436OcticPhaseOrbitOutput-v1'


def check(request):
    fields={'schema','receiver','field_model','omega_convention','seed','phases','class_part'}
    if type(request)is not dict or set(request)!=fields:
        raise ValueError('Exactly schema,receiver,field_model,omega_convention,seed,phases,class_part required')
    if request['schema']!=SCHEMA:raise ValueError('Wrong schema')
    if request['receiver']!=core.RECEIVER:raise ValueError('Wrong actual receiver')
    if request['field_model']!=core.FIELD_MODEL:raise ValueError('Wrong exact coefficient field')
    if request['omega_convention']!=core.OMEGA:raise ValueError('Wrong Omega convention; determinant factor is mandatory')
    if request['seed'] not in ('S','Z_c'):raise ValueError('Seed must be S or Z_c')
    if request['class_part'] not in ('primitive','full'):raise ValueError('class_part must be primitive or full')
    phases=request['phases']
    if type(phases)is not list or not 1<=len(phases)<=128:raise ValueError('Between1 and128 supplied phases required')
    for w in phases:
        if type(w)is not list or len(w)!=6 or any(type(a)is not int or not 0<=a<=7 for a in w):
            raise ValueError('Each phase must have six literal integer entries0..7; booleans rejected')
        if w[0]!=0:raise ValueError('Canonical projective phase must have first entry0')
    if len({tuple(w)for w in phases})!=len(phases):raise ValueError('Duplicate supplied phase')
    chars,_=core.terms(request['seed']);vectors=[core.phase_vector(request['seed'],w)for w in phases]
    degree=128 if request['seed']=='S' else 16
    GP=matrix(ZZ,core.gram(vectors,chars))
    G=GP if request['class_part']=='primitive' else GP+matrix(ZZ,len(vectors),len(vectors),[degree**2//8]*len(vectors)**2)
    # The h^2 coefficient is included when full classes are requested.
    rows=[]
    for v in vectors:
        row=list(core.flatten(v)/1024)
        if request['class_part']=='full':row=[degree//8]+row
        rows.append(row)
    M=matrix(ZZ,rows);H,U=M.hermite_form(transformation=True,include_zero_rows=False)
    if U*M!=H:raise ArithmeticError('Hermite witness failed')
    lattice=H.row_module();C=matrix(ZZ,[lattice.coordinate_vector(row)for row in M.rows()])
    GB=U*G*U.transpose()
    if C*H!=M or C*GB*C.transpose()!=G:raise ArithmeticError('Generated-lattice reconstruction failed')
    if GB.rank()!=H.nrows():raise ArithmeticError('Pairing degeneracy on claimed class span')
    return {'schema':OUTPUT,'status':'PASS','accepted':True,'receiver':core.RECEIVER,
        'field_model':core.FIELD_MODEL,'omega_convention':core.OMEGA,'seed':request['seed'],
        'class_part':request['class_part'],'phases':phases,'phase_determinant_exponents':[sum(w)%8 for w in phases],
        'source_normalization':'P is the interleaved determinant combination; class_primitive=Res(-P*Omega/(4F^3)); pairing=-socle(PQ)/8^7',
        'ambient_h2_coefficient':degree//8 if request['class_part']=='full' else 0,
        'characters':chars,'coefficient_basis':'c^j*zeta8^k, j=0,1 and k=0,1,2,3',
        'determinant_coefficients_divided_by1024':[core.as_int_rows(matrix(ZZ,[core.flatten(v)/1024]))[0]for v in vectors],
        'primitive_Gram':core.as_int_rows(GP),'Gram':core.as_int_rows(G),
        'generated_lattice_rank':int(H.nrows()),'lattice_basis_in_supplied_generators':core.as_int_rows(U),
        'supplied_generators_in_lattice_basis':core.as_int_rows(C),'lattice_Gram':core.as_int_rows(GB),
        'lattice_smith':list(map(int,GB.elementary_divisors())),'lattice_determinant':str(GB.det()),
        'checked':['literal source factorization','six-by-six Jacobian and factored determinant equality','Omega determinant phase','exact socle intersection','integral generated-lattice basis and reconstruction'],
        'authority':'exact supplied-instance computation plus pinned Villaflor source formula; no formal proof or native composition',
        'guards':['Results concern these supplied actual cycle translates','No ambient H4 integral saturation inferred','No new original24 marking inferred','Finite orbit count is not a count of distinct surface schemes'],
        'native_composable':False,'automatic_promotions':0,'atlas_mutations':0}


def strict_pairs(items):
    out={}
    for key,value in items:
        if key in out:raise ValueError('Duplicate JSON key:'+key)
        out[key]=value
    return out


def read_request(path):
    raw=Path(path).read_bytes()
    if len(raw)>65536:raise ValueError('Request exceeds65536-byte bound')
    return json.loads(raw,object_pairs_hook=strict_pairs,
        parse_constant=lambda value:(_ for _ in ()).throw(ValueError('Nonfinite JSON constant:'+value)))


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);parser.add_argument('--output')
    args=parser.parse_args()
    try:out=check(read_request(args.input))
    except Exception as exc:out={'schema':OUTPUT,'status':'REJECT','accepted':False,'error':str(exc),'automatic_promotions':0,'atlas_mutations':0,'native_composable':False}
    raw=json.dumps(out,indent=2)+'\n'
    if args.output:
        with Path(args.output).open('x')as fh:fh.write(raw)
    else:sys.stdout.write(raw)
    raise SystemExit(0 if out['accepted'] else 2)
