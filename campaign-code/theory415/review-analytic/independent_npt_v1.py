"""Independent dense-matrix differential diagnostic on the exact inherited state.

This is floating-point reconstruction, explicitly not an interval certificate.
The primary actual state is a necessary input; no primary gradient is executed.
"""
from pathlib import Path
import json
import numpy as np
D=Path(__file__).resolve().parent
src=Path('campaign-code/theory415/analytic/npt_full_gradient_v1.py').read_text()
ns={'__file__':str(D/'independent_npt_v1.py')}
exec(src[:src.index('E,P=evaluate(state);grad=[];logs=[]')],ns)
state,blocks=ns['state'],ns['blocks']
def dense(arr):
    out=[]
    for r in range(2):
        A=np.zeros((27,27),dtype=complex)
        for k,(ids,_) in enumerate(blocks[r]):
            for i,a in enumerate(ids):
                for j,b in enumerate(ids):A[a,b]=float(arr[r][k][i,j])
        out.append(A)
    return out
X=dense(state);probs=[.4,.6];lam=1.7
def quantities(X,gradient=False):
    ell=[];spectra=[];Gs=[]
    for r,A in enumerate(X):
        w,V=np.linalg.eigh(A);assert np.min(w)>0
        ell.append((V*np.log(w))@V.conj().T-np.log(probs[r]/27)*np.eye(27))
        spectra.append((w,V))
        Gs.append(lam*(A-np.diag(np.diag(A)))+A-probs[r]*(X[0]+X[1]))
    entropy=sum(np.trace(A@L).real for A,L in zip(X,ell))
    prod=sum(np.trace(G@L).real for G,L in zip(Gs,ell))
    if not gradient:return prod/entropy
    grad=[]
    for r,(w,V) in enumerate(spectra):
        divided=np.empty((27,27))
        for i in range(27):
            for j in range(27):
                divided[i,j]=1/w[i] if abs(w[i]-w[j])<1e-15 else (np.log(w[i])-np.log(w[j]))/(w[i]-w[j])
        dl=V@(divided*(V.conj().T@Gs[r]@V))@V.conj().T
        gp=lam*(ell[r]-np.diag(np.diag(ell[r])))+(1-probs[r])*ell[r]-probs[1-r]*ell[1-r]+dl
        grad.append((entropy*gp-prod*(ell[r]+np.eye(27)))/entropy**2)
    return prod/entropy,grad
ratio,grad=quantities(X,True)
receipt=json.loads(Path('campaign-code/theory415/analytic/npt-full-gradient-output-v1.json').read_text())
primary=[]
for r in range(2):
    A=np.zeros((27,27))
    for k,(ids,_) in enumerate(blocks[r]):
        for i,a in enumerate(ids):
            for j,b in enumerate(ids):A[a,b]=float(receipt['all_gradient_blocks'][r][k][i][j].replace('?',''))
    primary.append(A)
discrepancy=max(float(np.max(np.abs(a-b))) for a,b in zip(grad,primary));assert discrepancy<2e-8
directions=[]
def blank():return [np.zeros((27,27),dtype=complex) for _ in range(2)]
H=blank();H[0][0,0]=1;H[1][0,0]=-1;directions.append(('reset-corner-mass',H))
a,b=blocks[0][0][0];H=blank();H[0][a,b]=1j;H[0][b,a]=-1j;directions.append(('within-block-imaginary',H))
a=blocks[0][0][0][0];b=blocks[0][1][0][0];H=blank();H[0][a,b]=H[0][b,a]=1;directions.append(('off-block-real',H))
H=blank();H[0][a,a]=1;H[0][b,b]=-1;directions.append(('within-corner-mass',H))
raw=[[ns['matrix'](ns['QQ'],[[ns['QQ'](z) for z in row] for row in B]) for B in rr] for rr in receipt['rational_direction']]
HD=dense(raw);directions.append(('primary-rational-full-descent',HD))
tests=[]
for label,H in directions:
    analytic=sum(np.trace(A@B).real for A,B in zip(grad,H))
    eps=1e-9
    difference=(quantities([a+eps*b for a,b in zip(X,H)])-quantities([a-eps*b for a,b in zip(X,H)]))/(2*eps)
    assert abs(analytic-difference)<.002
    tests.append({'direction':label,'analytic_pairing':float(analytic),'central_difference':float(difference),'absolute_discrepancy':float(abs(analytic-difference))})
changed=[a+1e-8*b for a,b in zip(X,HD)]
gain=ratio-quantities(changed);assert gain>1.4368e-5
out={'schema':'Theory415IndependentDenseNPTDiagnostic-v1','status':'PASS','authority':'Independent floating-point dense-matrix diagnostic plus separate written differential proof; not certified interval arithmetic.','real_tangent_dimension':1457,'gradient_max_difference':discrepancy,'directions':tests,'old_quotient':ratio,'gain':gain,'new_min_eigenvalue':min(float(np.linalg.eigvalsh(A).min()) for A in changed),'automatic_promotions':0}
(D/'independent-npt-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS dense NPT gradient diagnostic',discrepancy,gain)
