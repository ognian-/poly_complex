"""Changed integral retained splitting and all175 explicitly ordered extra linking classes."""
from pathlib import Path
from itertools import combinations,product
import json,gzip,importlib.util
from sage.all import ZZ,QQ,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('prior',R/'campaign-code/theory397/root/quotient_retract_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def main():
 old=json.loads((R/'campaign-code/theory397/root/quotient-retract-v1.json').read_bytes());qold=json.loads((R/'campaign-code/theory396/root/subdivision-quotient-v1.json').read_bytes())
 b=matrix(ZZ,qold['quotient_boundary'],sparse=True);I=[matrix(ZZ,x,sparse=True)for x in old['quotient_embedding_1d']];f=vector(ZZ,[1,0,0,0]);e=b*f
 T=[I[0].augment(e.column()),I[1].augment(f.column())];assert [t.det()for t in T]==[-1,1]
 p=[matrix(ZZ,t.inverse()[:3,:],sparse=True)for t in T];h=matrix(ZZ,f.column()*T[0].inverse().row(3).row(),sparse=True)
 B=matrix(ZZ,3,3,lambda i,j:int(i==(j+1)%3)-int(i==j),sparse=True);Q=[I[k]*p[k]for k in range(2)];one=matrix.identity(ZZ,4,sparse=True)
 assert b*h==one-Q[0] and h*b==one-Q[1];assert p[0]*b==B*p[1]
 subsets=[list(combinations(range(4),k))for k in range(5)]
 def diff(k,n,bb):
  z=matrix(QQ,len(subsets[k-1])*n**4,len(subsets[k])*n**4,sparse=True);u=matrix.identity(QQ,n,sparse=True)
  for ai,A in enumerate(subsets[k]):
   for j,axis in enumerate(A):
    bi=subsets[k-1].index(tuple(a for a in A if a!=axis));t=(-1)**j*m.kron([bb if r==axis else u for r in range(4)])
    for(r,c),v in t.dict().items():z[bi*n**4+r,ai*n**4+c]=v
  return z
 ds=[None]+[diff(k,4,b)for k in range(1,5)];dc=[None]+[diff(k,3,B)for k in range(1,5)]
 Is=[m.blockdiag([m.kron([I[int(j in A)]for j in range(4)])for A in subsets[k]])for k in range(5)]
 Ps=[m.blockdiag([m.kron([p[int(j in A)]for j in range(4)])for A in subsets[k]])for k in range(5)]
 H=[]
 for k in range(4):
  z=matrix(QQ,len(subsets[k+1])*256,len(subsets[k])*256,sparse=True)
  for ai,A in enumerate(subsets[k]):
   for axis in range(4):
    if axis in A:continue
    bi=subsets[k+1].index(tuple(sorted(A+(axis,))));t=(-1)**sum(j<axis for j in A)*m.kron([Q[int(j in A)]if j<axis else h if j==axis else one for j in range(4)])
    for(r,c),v in t.dict().items():z[bi*256+r,ai*256+c]+=v
  H.append(z)
 for k in range(5):
  assert Ps[k]*Is[k]==matrix.identity(QQ,Is[k].ncols())
  lhs=matrix(QQ,Is[k].nrows(),Is[k].nrows(),sparse=True)
  if k<4:lhs+=ds[k+1]*H[k]
  if k:lhs+=H[k-1]*ds[k];assert Ps[k-1]*ds[k]==dc[k]*Ps[k]
  assert lhs==matrix.identity(QQ,Is[k].nrows())-Is[k]*Ps[k]
  if k<4:assert Ps[k+1]*H[k]==0 and H[k]*Is[k]==0
  if k<3:assert H[k+1]*H[k]==0
  print('PASS integral SDR degree',k,flush=True)
 E=ds[4]*H[3];assert E*E==E and E.trace()==175 and Ps[3]*E==0
 words=list(product(range(4),repeat=4));ids=[i for i,w in enumerate(words)if 3 in w];T4=m.kron([T[1]]*4);tops=T4.matrix_from_columns(ids);Z=ds[4]*tops
 coord=T4.inverse().matrix_from_rows(ids)*H[3]
 assert coord*Z==matrix.identity(QQ,175) and Z*coord==E and ds[3]*Z==0
 assert coord*Is[3]==0
 # This upgrades to a truncated contraction onto X plus175 free degree3 generators.
 incl3=Is[3].augment(Z);ret3=Ps[3].stack(coord)
 assert ret3*incl3==matrix.identity(QQ,499)
 assert matrix.identity(QQ,1024)-incl3*ret3==H[2]*ds[3]
 assert all(A.denominator()==1 for A in [*Ps,*H,E,Z,coord])
 marks0=matrix(QQ,json.loads((R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json').read_bytes())['full_marked_comparison']['columns']);marks=matrix(QQ,324,85,lambda r,c:marks0[4*(r%81)+r//81,c])
 assert Ps[3]*Is[3]*marks==marks and coord*Is[3]*marks==0
 # Old projector is preserved as a different rational complement; serialize its exact bridge.
 op=json.loads(gzip.decompress((R/'campaign-code/theory397/root/quotient-sdr-operators-v1.json.gz').read_bytes()));eo=op['extra_top_projector'];Eold=matrix(QQ,*eo['shape'],{(i,j):QQ(v)for i,j,v in eo['entries']},sparse=True)
 assert Eold!=E and Eold*Is[3]==0
 oldBridge=ret3*Eold*Z;assert oldBridge[324:,:]==matrix.identity(QQ,175)
 assert incl3*oldBridge==Eold*Z
 labels=[]
 for w in [words[i]for i in ids]:
  puncture=[str(QQ(1)/4 if a==3 else QQ(2*a+1)/2)for a in w];cube=[0 if a==3 else a for a in w]
  labels.append(dict(word=list(w),new_puncture=puncture,parent_cube=cube,old_puncture=[str(QQ(2*a+1)/2)for a in cube],orientation='dx0 wedge dx1 wedge dx2 wedge dx3; sphere is outward boundary of a small ball'))
 ops=dict(schema='Theory398IntegralLinkingSDROperators-v1',retractions=[m.sparse(x)for x in Ps],homotopies=[m.sparse(x)for x in H],extra_columns=m.sparse(Z),extra_coordinates=m.sparse(coord),extra_projector=m.sparse(E),old_projector_bridge=m.sparse(oldBridge))
 raw=(json.dumps(ops,sort_keys=True,separators=(',',':'))+'\n').encode();pout=D/'integral-linking-operators-v1.json.gz';pout.write_bytes(gzip.compress(raw,mtime=0))
 out=dict(schema='Theory398IntegralLinkingRetract-v1',automatic_promotions=0,inputs=[m.pin('campaign-code/theory397/root/quotient-retract-v1.json'),m.pin('campaign-code/theory397/root/quotient-sdr-operators-v1.json.gz')],retained_extra_edge=list(map(int,f)),split_determinants=[-1,1],retractions_1d=[m.enc(x)for x in p],homotopy_1d=m.enc(h),all_operator_denominators=1,extra_classes=175,all85_original_marks_retained=True,old_projector_unchanged_but_distinct=True,old_projector_bridge_denominator=int(oldBridge.denominator()),geometric_labels=labels,operators=m.pin(str(pout.relative_to(R))),guards=['The integral retract uses a NEW retained splitting. The old rational projector remains recorded with its exact bridge.','The integer extra generators identify ordered cellular sphere generators via chosen tethers and CW model; a strict singular-cochain/fine Serre cup descent is not supplied.','The changed augmentation square-zero DGA is integral; the old fine-cup obstruction remains.','No canonical choice of tethers, new Hodge metric, crystalline comparison or native recorder is inferred.'],native_composition=False,whole_parent_closed=False)
 (D/'integral-linking-retract-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS integral175 sphere coordinates; all85marks; old bridge denominator',oldBridge.denominator(),flush=True)
if __name__=='__main__':main()
