"""Guarded source adapter: actual CI cycles in the fixed signed Fermat octic.
Run with the glibc-local-run Sage Python interpreter; see README-v1.md.
This is a separately callable exact checker, not an atlas mutation or proof kernel.
"""
from sage.all import *
from pathlib import Path
import json,sys

FIELD_MODEL='Q(zeta8,c): zeta8^4+1=0, c^2=zeta8+zeta8^3'
RECEIVER='signed-Fermat-octic-fourfold:x0^8+x1^8-x2^8+x3^8+x4^8-x5^8'
SOURCE='https://arxiv.org/pdf/1812.03964v5#page=1'

def setup():
    K=CyclotomicField(8);z=K.gen();P=PolynomialRing(K,'v');v=P.gen()
    Rel=K.extension(v**2-z-z**3,'c');L=Rel.absolute_field('a');emb=L.structure()[1]
    z=emb(Rel(z));c=emb(Rel.gen());s=z-z**3
    R=PolynomialRing(L,6,'x');x=R.gens()
    F=x[0]**8+x[1]**8-x[2]**8+x[3]**8+x[4]**8-x[5]**8
    return L,R,x,F,z,c,s

def check(req):
    if not isinstance(req,dict) or set(req)!={'schema','receiver','field_model','f','g'}:
        raise ValueError('Strict input schema requires exactly schema,receiver,field_model,f,g')
    if req['schema']!='Theory435CompleteIntersectionInput-v1':raise ValueError('Wrong schema')
    if req['receiver']!=RECEIVER:raise ValueError('Wrong receiver')
    if req['field_model']!=FIELD_MODEL:raise ValueError('Wrong exact coefficient field model')
    if any(not isinstance(req[k],list)or len(req[k])!=3 or any(not isinstance(v,str)for v in req[k])for k in ['f','g']):
        raise ValueError('f and g must each contain three polynomial strings')
    L,R,x,F,z,c,s=setup()
    fs=[R(v)for v in req['f']];gs=[R(v)for v in req['g']]
    if any(not p or not p.is_homogeneous()for p in fs+gs):raise ValueError('Nonzero homogeneous factors required')
    if any(f.degree()+g.degree()!=8 or f.degree()<1 or g.degree()<1 for f,g in zip(fs,gs)):
        raise ValueError('Complementary positive degrees summing to eight required')
    if sum(f*g for f,g in zip(fs,gs))!=F:raise ValueError('Exact factorization F=sum f_i*g_i failed')
    I=R.ideal(fs)
    if I.dimension()!=3:raise ValueError('Not a half-dimensional complete intersection')
    if I.saturation(R.ideal(x))[0]!=I:raise ValueError('Homogeneous ideal not saturated')
    if I.radical()!=I:raise ValueError('Reduced complete-intersection guard failed')
    H=[p for fg in zip(fs,gs)for p in fg]
    det=matrix(R,[[p.derivative(v)for v in x]for p in H]).det()
    jac=R.ideal([v**7 for v in x]);normal=jac.reduce(det)
    deg=prod(f.degree()for f in fs);hp=I.hilbert_polynomial()
    assert 2*hp[2]==deg
    socle=prod(v**6 for v in x);square=jac.reduce(normal**2)
    square_coeff=square.monomial_coefficient(socle)
    assert square==square_coeff*socle
    primitive_square=-square_coeff/8**7
    total_square=deg**2/QQ(8)+primitive_square
    return dict(schema='Theory435CompleteIntersectionOutput-v1',status='PASS',receiver=RECEIVER,
        field_model=FIELD_MODEL,field_polynomial=str(L.defining_polynomial()),source=SOURCE,
        checked=['exact factorization','homogeneous complementary degrees','dimension3','saturated','reduced'],
        degree=int(deg),Hilbert_polynomial=str(hp),ordered_H=list(map(str,H)),
        determinant_mod_JF=str(normal),primitive_class_polynomial=str(-normal/4),
        residue_convention='Omega=sum(-1)^i*x_i*dx_0 wedge...omit dx_i...wedge dx_5; ordinary Griffiths residue, pole3; source algebraic cycle class normalization',
        primitive_square=str(primitive_square),self_intersection=str(total_square),
        authority='exact computational certificate plus Villaflor1812.03964v5 Theorem1.1 and Corollary8.1; not formal verification',
        atlas_mutations=0,automatic_promotions=0)

if __name__=='__main__':
    try:
        req=json.loads(Path(sys.argv[1]).read_text());out=check(req)
    except Exception as exc:
        out=dict(schema='Theory435CompleteIntersectionOutput-v1',status='REJECT',error=str(exc),atlas_mutations=0,automatic_promotions=0)
    text=json.dumps(out,indent=2)+'\n'
    if len(sys.argv)>2:
        p=Path(sys.argv[2])
        with p.open('x')as fh:fh.write(text)
    print(text,end='')
    if out['status']!='PASS':sys.exit(2)
