"""Bounded prototype: exact DGR section basis and selected quadratic witnesses.

Invoke with the repository Sage launcher and one JSON file. This is not yet an
atlas-registered service or a native constructor. Source pole-order membership
is a separate written hypothesis; exact quotient certificates are returned.
"""
from pathlib import Path
import hashlib, json, sys
from sage.all import *

SOURCE=Path(__file__).resolve().with_name('dgr_sections_probe_v2.py')
SOURCE_SHA='0950c864b93a3c552a6c161a64de1c3ba4029906b375b315d362348a3b1eb1b7'
def need(ok,reason):
    if not ok: raise ValueError(reason)
def distinct(pairs):
    d={}
    for k,v in pairs:
        need(k not in d,'duplicate JSON key');d[k]=v
    return d
def run(path):
    raw=Path(path).read_bytes();need(len(raw)<=2048,'input exceeds2048bytes')
    a=json.loads(raw,object_pairs_hook=distinct,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
    need(type(a)is dict and set(a)=={'schema','receiver','h','g','flow','pairs'},'exact fields required')
    need(a['schema']=='Theory430DGRSectionRequest-v1'and a['receiver']=='DGR-a0-repaired-2L','wrong schema or receiver')
    h,g=a['h'],a['g'];need(type(h)is int and type(g)is int and abs(h)<=8 and abs(g)<=8,'integer parameters bounded by8')
    need(g*(3*h*h+2*g)!=0,'source smoothness discriminant vanishes')
    need(a['flow']in ['H','G'],'flow must be H or G')
    pairs=a['pairs'];need(type(pairs)is list and 1<=len(pairs)<=8,'one through eight pairs required')
    need(all(type(z)is list and len(z)==2 and all(type(i)is int for i in z)and 0<=z[0]<z[1]<24 for z in pairs),'invalid section pair')
    need(len({tuple(z)for z in pairs})==len(pairs),'duplicate section pair')
    body=SOURCE.read_bytes();need(hashlib.sha256(body).hexdigest()==SOURCE_SHA,'formula dependency changed')
    ns={'__file__':str(SOURCE)};exec(compile(body.decode().split('# Preserve')[0],str(SOURCE),'exec'),ns)
    R,H,G,phi,products,P,extra,bracket=[ns[k]for k in ['R','H','G','phi','products','P','extra','bracket']]
    psi=products+[P,extra[2],-bracket(H,phi[4])];I=R.ideal(H-h,G-g)
    nf=[I.reduce(z)for z in psi];rank=ns['rank'](nf)
    need(I.dimension()==2 and rank==24,'repaired basis not certified on this input')
    labels=[(i,j)for i in range(24)for j in range(i,24)]
    pol=[I.reduce(psi[i]*psi[j])for i,j in labels]
    mons=sorted({m for f in pol for m in f.monomials()},key=str)
    M=matrix(QQ,[[f.monomial_coefficient(m)for m in mons]for f in pol])
    piv=M.transpose().pivots();B=M.matrix_from_rows(piv);need(len(piv)==96,'quadratic span rank differs from96')
    F=H if a['flow']=='H'else G;answers=[]
    for i,j in pairs:
        w=I.reduce(bracket(F,psi[i])*psi[j]-bracket(F,psi[j])*psi[i])
        need(set(w.monomials())<=set(mons),'Wronskian outside known monomial support')
        v=vector(QQ,[w.monomial_coefficient(m)for m in mons])
        need(v in B.row_space(),'Wronskian outside quadratic span')
        c=B.solve_left(v);need(c*B==v,'coefficient certificate failed')
        terms=[dict(product=list(labels[piv[k]]),coefficient=str(z))for k,z in enumerate(c)if z]
        check=I.reduce(sum(QQ(t['coefficient'])*psi[t['product'][0]]*psi[t['product'][1]]for t in terms)-w)
        need(check==0,'polynomial reconstruction failed')
        answers.append(dict(pair=[i,j],terms=terms,exact_reconstruction=True))
    need(SOURCE.read_bytes()==body and Path(path).read_bytes()==raw,'input or dependency changed during execution')
    return dict(schema='Theory430DGRSectionCertificate-v1',status='constructed',receiver=a['receiver'],h=h,g=g,flow=a['flow'],source_discriminant=g*(3*h*h+2*g),section_rank=24,quadratic_rank=96,variables=['q','Q','p','P'],sections=[str(z)for z in psi],answers=answers,source_formula_sha256=SOURCE_SHA,guards=['Exact quotient identities on this particular smooth fiber.','Section membership uses the source Laurent pole bound; no original-marked comparison or full-parameter theorem.','Prototype only: not registered in the18-service430 atlas registry, not native composition.'],automatic_promotions=0)
if __name__=='__main__':
    try:
        need(len(sys.argv)==2,'one JSON file required');result=run(sys.argv[1]);code=0
    except Exception as e:
        result=dict(schema='Theory430DGRSectionCertificate-v1',status='refused',reason=str(e),automatic_promotions=0);code=2
    print(json.dumps(result,sort_keys=True));sys.exit(code)
