"""Changed retained-mark guards on the actual original periodic3 complex."""
from pathlib import Path
from itertools import product,combinations
from hashlib import sha256
import json,sys
from sage.all import QQ,ZZ,matrix,vector

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_metric as C


def main():
    source='campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'
    raw=(ROOT/source).read_bytes()
    M=matrix(ZZ,json.loads(raw)['full_marked_comparison']['columns'])
    assert M.dimensions()==(324,85) and M.rank()==84
    origins=list(product(range(3),repeat=4))
    rank4axes=list(combinations(range(4),3))
    H=matrix(QQ,81,81,lambda i,j:QQ(1)/81)
    P=matrix(QQ,81,81,lambda i,j:QQ(sum(a==b for a,b in zip(origins[i],origins[j]))-1)/27)
    Q=matrix.identity(QQ,81)-H
    assert P*P==P and P.transpose()==P and P.rank()==9
    assert Q*Q==Q and Q.transpose()==Q and Q.rank()==80
    ones=vector(QQ,[1]*81)
    assert P*ones==ones and Q*ones==0
    def lift(A):
        B=matrix(QQ,324)
        for axes in rank4axes:
            for i,o in enumerate(origins):
                for j,p in enumerate(origins):
                    B[C.cells._address(o,axes),C.cells._address(p,axes)]=A[i,j]
        return B
    fixed=[]
    for name,A in [('four-torus-unital-signed',P),('all81-boundaries-nonunital',Q)]:
        B=lift(A)
        inds=[j for j in range(85) if B*M.column(j)==M.column(j)]
        assert inds==(list(range(81,85)) if name.startswith('four') else list(range(81)))
        fixed.append(dict(receiver=name,fixed_literal_mark_indices=inds,
                          vertex_rank=int(A.rank()),degree3_rank=int(4*A.rank()),
                          unital=bool(A*ones==ones),
                          smallest_entry=str(min(A.list()))))
    code=[(a,b,(a+b)%3,(a-b)%3) for a,b in product(range(3),repeat=2)]
    ids=[origins.index(c) for c in code]
    K=P.matrix_from_rows_and_columns(ids,ids)
    assert K==matrix.identity(QQ,9)/9 and K.det()==QQ(1)/9**9
    # The complementary rank80 projection samples every81-vertex set with one
    # vertex deleted. The determinant lemma gives1/81; verify one actual minor.
    assert Q.matrix_from_rows_and_columns(range(80),range(80)).det()==QQ(1)/81
    f=vector(QQ,[int(o[0]==0) for o in origins])
    g=vector(QQ,[int(o[1]==0) for o in origins])
    fg=vector(QQ,[x*y for x,y in zip(f,g)])
    assert P*f==f and P*g==g
    defect=P*fg-fg
    assert defect[0]==-QQ(4)/9
    assert P[0,origins.index((1,1,1,1))]==-QQ(1)/27
    result=dict(schema='Theory396ActualMarkedObservationGuards-v1',
        status='EXACT-CHANGED-GUARD-PROBE-PASS',automatic_promotions=0,
        actual_marks=dict(path=source,bytes=len(raw),sha256=sha256(raw).hexdigest()),
        rows=fixed,four_torus_kernel='(number of matching coordinates minus1)/27',
        algebraic_correspondence='Sum_i average over the other3coordinate translations minus3times full81translation average, on the actual invariant punctured-torus receiver when supplied.',
        positive_dpp_configuration=dict(vertices=[list(c) for c in code],probability=str(QQ(1)/9**9)),
        boundary_dpp_configuration=dict(deleted_vertex=list(origins[-1]),probability='1/81'),
        mixed_cup_defect_at_origin=str(defect[0]),
        negative_entry='-1/27',
        all_flat_prisms_and_adjoint_guard='Both are translation convolutions tensor identity on exterior grades, hence commute with each flat creation prism, adjoint and boundary by the inherited actual classification.',
        proof_receivers_distinguished=['Orthogonal projection kernels are positive semidefinite; they need not preserve the coordinatewise positive cone.',
            'Unital four-torus projector fixes4literal torus marks but no literal boundary mark.',
            'Nonunital complement projector fixesall81literal boundary marks but no torus mark.',
            'The source-surprise axis0 conditional expectation fixes3torus marks and is coordinatewise positive.',
            'No projection simultaneously fixesall85marks under the all-prism guards.'],
        native_composition=False,whole_parent_closed=False)
    (OUT/'marked-observation-guards-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print('PASS two actual projection families,all85marks,exact DPP minors and mixedcup/positivity controls')


if __name__=='__main__':main()
