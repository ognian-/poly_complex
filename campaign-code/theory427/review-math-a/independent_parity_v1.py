"""Direct tensor-action parity controls, including changed order and duality."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2];rows=[];pins={}
for p in ['augmentation-parity-proposal-v1.json','augmentation_parity_v1.py','augmentation-parity-output-v1.json','augmentation-parity-derivation-v1.md']:
    p='campaign-code/theory427/root/'+p;pins[p]=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
for order,arities,dual in [(8,[1,2,3],False),(6,[1,2,3],False),(4,[1,2,3],True)]:
    base=matrix(ZZ,order-1)
    for j in range(order-1):
        base[0,j]=-1
        if j+1<order-1:base[j+1,j]+=1
    if dual:base=base.inverse().transpose().change_ring(ZZ)
    G=matrix(ZZ,1,1,[1])
    for arity in range(1,max(arities)+1):
        G=G.tensor_product(base);one=identity_matrix(ZZ,G.nrows());assert G**order==one
        K=(G+one).right_kernel().basis_matrix();norm=sum(((-1)**j*G**j for j in range(order)),zero_matrix(ZZ,G.nrows()))
        assert (G+one)*norm==0
        piv=K.pivots();coord=norm.transpose().matrix_from_columns(piv)*K.matrix_from_columns(piv).inverse()
        assert coord*K==norm.transpose() and all(x in ZZ for x in coord.list())
        sn=[abs(int(x)) for x in matrix(ZZ,coord).smith_form(transformation=False).diagonal() if x]
        assert sn==[1]*(K.nrows()-(arity%2))+([2] if arity%2 else [])
        rows.append({'order':order,'arity':arity,'dual':dual,'rank':K.nrows(),'smith':sn})
out={'status':'PASS','direct_tensor_action_controls':rows,'pins':pins,'general_proof_review':'TateH0(I^r tensor sign)=TateH(-r)(sign), dual uses+r. Norm(sign)=0 and g-1=-2, so even groups0, oddZ2 for any finite positive even order. All modules underlying free; no original receiver identification.','automatic_promotions':0}
(D/'independent-parity-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS direct signed norm parity, changed C6 and dual C4')
