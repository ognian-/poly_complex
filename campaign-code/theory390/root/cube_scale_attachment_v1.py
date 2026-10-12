"""Tensor average/detail transport through actual addressed Work2 cube cells."""
import json
import sys
from itertools import product
from pathlib import Path
from sage.all import QQ, ZZ, matrix
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT/'campaign-code/theory389/root'))
import theory348_integral as C
from cantor_chain_service_v1 import haar
from metric_profile_service_v1 import encode


def run(axes,origin):
    dim=len(axes);top=C.cell_address(origin,tuple(axes));cells={dim:{top}}
    for k in range(dim,0,-1):
        cells[k-1]={b for a in cells[k] for b in C.boundary(k,{a:1})}
    labels=[(k,a) for k in range(dim+1) for a in sorted(cells[k])]
    ix={a:i for i,a in enumerate(labels)};n=len(labels)
    D=matrix(QQ,n)
    decoded=[C.decode_cell(k,a) for k,a in labels]
    for col,(k,a) in enumerate(labels):
        if k:
            for b,c in C.boundary(k,{a:1}).items():D[ix[k-1,b],col]=c
    assert D*D==0 and n==3**dim
    # Each cell direction is e (degree1), or a/d in degree0. The original
    # addressed signed boundary, not a reconstructed abstract tensor, decides.
    symbols=sorted(product(('a','d','e'),repeat=dim),key=lambda s:(s.count('e'),s))
    A=matrix(ZZ,n,n)
    for j,s in enumerate(symbols):
        e_axes=tuple(axes[q] for q,x in enumerate(s) if x=='e')
        for i,(o,cellaxes) in enumerate(decoded):
            if tuple(cellaxes)!=e_axes:continue
            value=1
            for q,ax in enumerate(axes):
                if s[q]=='d':value*=(-1 if o[ax]==origin[ax] else 1)
            A[i,j]=value
    transformed=A.change_ring(QQ).inverse()*D*A
    assert all(x in ZZ for x in transformed.list())
    levels=[max([q+1 for q,s in enumerate(word) if s!='a'],default=0) for word in symbols]
    projections=[]
    for k in range(dim+1):
        E=A*matrix.diagonal(QQ,[int(l<=k) for l in levels])*A.change_ring(QQ).inverse()
        assert E*E==E and D*E==E*D
        ranks=[]
        for j in range(dim+1):
            ids=[i for i,w in enumerate(symbols) if w.count('e')==j and levels[i]==k]
            incoming=[i for i,w in enumerate(symbols) if w.count('e')==j+1 and levels[i]==k]
            outgoing=[i for i,w in enumerate(symbols) if w.count('e')==j-1 and levels[i]==k]
            b=transformed.matrix_from_rows_and_columns(outgoing,ids)
            c=transformed.matrix_from_rows_and_columns(ids,incoming)
            ranks.append(len(ids)-b.rank()-c.rank())
        assert ranks==([1]+[0]*dim if k==0 else [0]*(dim+1))
        projections.append(dict(level=k,rank=int(E.rank()),scale_homology=ranks,projector=encode(E)))
    perdegree=[]
    for j in range(dim+1):
        rows=[i for i,(k,_) in enumerate(labels) if k==j]
        cols=[i for i,s in enumerate(symbols) if s.count('e')==j]
        block=A.matrix_from_rows_and_columns(rows,cols)
        perdegree.append(dict(degree=j,rank=len(rows),smith=[int(abs(x)) for x in block.smith_form()[0].diagonal()],index=str(abs(block.det()))))
    augmentation=matrix(QQ,1,n,lambda i,j:int(labels[j][0]==0))
    constant=next(j for j,s in enumerate(symbols) if set(s)=={'a'})
    assert (augmentation*A)[0,constant]==2**dim
    # Actual historical metric is diagonal within each cell direction block;
    # this makes the above basis orthogonal on the pinned 3-cube.
    previous=json.loads((ROOT/'campaign-code/theory387/root/native-cell-metric-v1.json').read_text())
    same=labels==[tuple(x) for x in previous['cell_labels']]
    if same:
        assert D==matrix(QQ,previous['signed_boundary'])
        G=matrix(QQ,previous['declared_chain_metric'])
        assert (A.transpose()*G*A).is_diagonal()
        assert all(matrix(QQ,e['projector']).transpose()*G==G*matrix(QQ,e['projector']) for e in projections)
    return dict(schema='Theory390ActualCubeScaleAttachment-v1',axes=axes,origin=origin,
                actual_cells=[list(x) for x in labels],boundary=encode(D),synthesis=encode(A),
                symbol_labels=[''.join(x) for x in symbols],transformed_boundary=encode(transformed),
                projections=projections,degree_lattices=perdegree,
                total_index=str(abs(A.det())),H0_image_index=2**dim,
                same_pinned_27_cell_receiver=same,original_diagonal_metric_checked=same,
                all_positive_scales_rationally_acyclic=True,automatic_promotions=0,
                guards=['Tensor local average/detail is Walsh on vertex bits, not the hierarchical Haar synthesis lattice.',
                        'This is the actual addressed Work2 cube and its own boundary, not the full85/95 compact attachment.',
                        'Rational acyclic detail differs from the genuine H0 detail of interval times Cantor.',
                        'The symmetric integral subcomplex maps H0 by2^dimension and is not an integral quasi-isomorphism.',
                        'Metric conclusion uses the pinned block-constant diagonal cube metric; changed metrics need new checks.'])


if __name__=='__main__':
    out=[run([0,1,2],(0,0,0,0)),run([1,2,3],(0,0,0,0))]
    path=Path(__file__).with_name('experiments')/'actual-cube-scale-attachment-v1.json'
    path.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print(json.dumps([dict(axes=x['axes'],index=x['total_index'],H0_image_index=x['H0_image_index'],same=x['same_pinned_27_cell_receiver']) for x in out]))
