"""Use the necessary frozen tangent operand to check new full PT signs."""
from pathlib import Path
import json,itertools
D=Path(__file__).resolve().parent
text=Path('campaign-code/theory415/analytic/npt_full_gradient_v1.py').read_text()
ns={'__file__':str(D/'npt_minor_review_v1.py')}
exec(text[:text.index('step=QQ(1)/10**8')],ns)
QQ,AA,matrix,blocks,state,dirs,R=[ns[k] for k in ['QQ','AA','matrix','blocks','state','dirs','R']]
rows=[]
for step in [QQ(1)/10**7,QQ(1)/10**6,QQ(1)/10**5,QQ(1)/10**4,QQ(1)/10**3]:
    changed=[[A+step*H for A,H in zip(aa,hh)] for aa,hh in zip(state,dirs)]
    positive=all(A.det()>0 and A.trace()>0 for aa in changed for A in aa)
    corners=[]
    for r in range(2):
        C=matrix(AA,3)
        for i in range(3):
            ix=10*i;k=next(k for k,(ids,_) in enumerate(blocks[r]) if ix in ids)
            C[i,i]=changed[r][k][blocks[r][k][0].index(ix),blocks[r][k][0].index(ix)]
        for k,(i,j) in enumerate([(0,1),(0,2),(1,2)]):C[i,j]=C[j,i]=changed[r][k][0,1]
        minors=[C.matrix_from_rows_and_columns(list(ix),list(ix)).det() for k in [1,2,3] for ix in itertools.combinations(range(3),k)]
        corners.append({'all_principal_minor_signs':[int(x.sign()) for x in minors],'negative_determinant':bool(C.det()<0),'positive_definite':all(x>0 for x in minors),'determinant_ball':str(R(C.det()))})
    assert positive
    assert any(c['negative_determinant'] for c in corners) if step==QQ(1)/10**7 else all(c['positive_definite'] for c in corners)
    rows.append({'step':str(step),'state_positive':positive,'actual_PT_corners':corners})
(D/'npt-minor-review-output-v1.json').write_text(json.dumps({'schema':'Theory416IndependentNPTMinorReview-v1','rows':rows,'guard':'Actual inherited partial-transpose decomposition: one3x3 corner and positive singleton blocks in each27-state summand.','conclusion':'First step remains NPT; all four larger displayed steps retain state positivity and have positive-definite actual PT corners. They are not positivity failures.','automatic_promotions':0},indent=2)+'\n')
print('PASS exact all-principal-minor PT review; all5 states positive, only first displayed step NPT')
