# Independent direct-component controls use the same exact divisor engine,
# but do not infer conjugate components from Frobenius covariance.
from pathlib import Path
exec(compile(Path('campaign-code/theory416/geometry/probe_CM11_seven_evaluation_v1.py').read_text(),'probe_CM11_seven_evaluation_v1.py','exec'))
controls=[]
for i,power in [(1,3),(2,9)]:
 UA=LL*M.apply_map(lambda z:z**power) if i==1 else M.apply_map(lambda z:z**9)
 UB=M.apply_map(lambda z:z**81) if i==1 else LL*M.apply_map(lambda z:z**243)
 for name,U in [(f'A{i}',UA),(f'B{i}',UB)]:
  Ui=U.inverse();baseline[name]=sum((7*addp(Ui,[r,0,1])for r in reversed(base_roots)),zero)
 for lab,pt,j in [('plus',P,0),('minus',Q,1)]:
  actual=4*(pullback(pt,f'A{i}',UA)+pullback(pt,f'B{i}',UB));expected=cols[2*i+j]
  assert actual==expected;controls.append({'component':i,'target_eigenpoint':lab,'direct_equals_Frobenius_transport':True})
(D/'CM11-seven-direct-controls-output-v1.json').write_text(json.dumps({'schema':'Theory416CM11SevenDirectControls-v1','status':'PASS','automatic_promotions':0,'controls':controls,'mechanism':'All three original actual Galois components evaluated through their own M,L coefficient matrices; no inference from candidate eigenvalues.','independent_reviewer_still_required':True},indent=2)+'\n')
print('PASS four actual direct Galois-component controls',flush=True)
