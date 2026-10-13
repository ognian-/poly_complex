"""Changed nonzero Hom defects on all16 actual completed torus chain receivers.

This verifies the SDR homotopy-lifting algebra, not an original fine diagonal.
"""
from pathlib import Path
from hashlib import sha256
import json,gzip
from sage.all import ZZ,matrix
OUT=Path(__file__).parent;ROOT=OUT.parents[2]
p=ROOT/'campaign-code/theory401/integral-history/relative-cellular-sdr-v2.json.gz'
x=json.load(gzip.open(p,'rt'));cases=[]
def block(degrees,blocks,shift):
    n=sum(degrees);M=matrix(ZZ,n,n,sparse=True);offset=[sum(degrees[:i]) for i in range(4)]
    for k,B in blocks.items():
        for (a,b),v in B.dict().items(): M[offset[k+shift]+a,offset[k]+b]=v
    return M
for row in x['all16_torus_sign_contractions']:
    ns=row['old_dimensions'];rs=row['reduced_dimensions']
    d=block(ns,{k:matrix(ZZ,row['actual_full_differentials'][k-1]) for k in range(1,4)},-1)
    e=block(rs,{k:matrix(ZZ,row['differentials'][k-1]) for k in range(1,4)},-1)
    h=block(ns,{k:matrix(ZZ,row['homotopy'][k]) for k in range(3)},1)
    def rectangular(key,outs,ins):
        A=matrix(ZZ,sum(outs),sum(ins),sparse=True)
        for k,B in enumerate(row[key]):
            for (a,b),v in matrix(ZZ,B).dict().items():A[sum(outs[:k])+a,sum(ins[:k])+b]=v
        return A
    i=rectangular('inclusion',ns,rs);pr=rectangular('projection',rs,ns)
    assert d*d==0 and e*e==0 and d*i==i*e and pr*d==e*pr
    assert i*pr+d*h+h*d==matrix.identity(ZZ,sum(ns))
    seed=block(ns,{k:matrix(ZZ,ns[k+1],ns[k],{((3*j+2)%ns[k+1],j):(-1)**j for j in range(ns[k])},sparse=True) for k in range(3)},1)
    delta=d*seed+seed*d
    reduced=pr*delta*i;k=pr*seed*i
    assert reduced==e*k+k*e
    lift=h*delta+i*k*pr+i*pr*delta*h
    assert d*lift+lift*d==delta and delta!=0
    # Omitting the reduced obstruction is not a general valid gluing algorithm.
    omitted=h*delta+i*pr*delta*h
    cases.append(dict(character=row['character'],nonzero_defect_rank=int(delta.rank()),
        reduced_defect_rank=int(reduced.rank()),lifted_homotopy_exact=True,
        dropping_reduced_homotopy_fails=bool(d*omitted+omitted*d!=delta)))
assert any(r['dropping_reduced_homotopy_fails'] for r in cases)
out=dict(schema='Theory401RelativeHomLifting-v1',automatic_promotions=0,
    input=dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest()),
    cases=cases,formula='Given delta:X->Y a chain map, SDRs(ip+dh+hd=1), and reduced homotopy k with dbarY k+k dbarX=pY delta iX, lift H=hY delta+iY k pX+iY pY delta hX. Then dYH+HdX=delta.',
    tensor_target='For C_alpha tensor C_beta use i=i_alpha tensor i_beta, p=p_alpha tensor p_beta, h=h_alpha tensor1+(i_alpha p_alpha) tensor h_beta with Koszul sign (-1)^degree on the second term.',
    source_coefficient='An original ordered diagonal must have source character alpha*beta; arbitrary scalar chain matrices do not manufacture local-system morphisms.',
    actual_original_KL_supplied=False,
    remaining='Construct the actual fine cellular-to-singular comparison and its reduced diagonal defects; only then can the displayed lift consume the original175 linking K/L. The SDR eliminates contractible directions but does not force the reduced obstruction to vanish.',
    native_composable=False,whole_parent_closed=False)
q=OUT/'relative-hom-lifting-output-v1.json';assert not q.exists();q.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS16 actual integral Hom lifts and a hostile omitted-reduced-obstruction witness')
