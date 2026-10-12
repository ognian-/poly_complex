from pathlib import Path
from itertools import product
import runpy,json
O=runpy.run_path('campaign-code/theory382/integral-history/cubical_fourary_v1.py');plus,bd,boundary,diagonal,power,H,Q,R,dim=[O[k]for k in('plus','bd','boundary','diagonal','power','H','Q','R','dim')]
fs={1:lambda c,m:{(x,):z for x,z in power(c,m).items()},2:H,3:Q,4:R}
def pieces(c,m):
 out={};pp=[]
 for cs,v in R(c,m).items():
  for i in range(4):
   for ab,w in diagonal(cs[i]).items():out=plus((out,1),({cs[:i]+ab+cs[i+1:]:v*w},(-1)**i))
 pp.append(out)
 for i in range(1,5):
  j=5-i;out={}
  for(l,r),v in diagonal(c).items():
   for a,w in fs[i](l,m).items():
    for b,z in fs[j](r,m).items():out=plus((out,1),({a+b:v*w*z},(-1)**((j-1)*dim(l))))
  pp.append(out)
 return pp
c=((0,0,0,0),(0,1));m=3;pp=pieces(c,m);bpp=[{}for _ in range(5)]
for f,v in bd(c).items():
 for j,z in enumerate(pieces(f,m)):bpp[j]=plus((bpp[j],1),(z,v))
valid=[]
for signs in product([-1,1],repeat=4):
 coeff=[1]+list(signs);z=plus(*[(p,s)for p,s in zip(pp,coeff)]);bz=plus(*[(p,s)for p,s in zip(bpp,coeff)]);defect=plus((boundary(z),1),(bz,1))
 if not defect:valid.append(signs)
print('valid signs order F R,H Q,Q H,R F',valid,flush=True)
Path('campaign-code/theory383/integral-history/fiveary-sign-discovery-v1.json').write_text(json.dumps(dict(signs=valid,prospective_question='t383-i-coherence',candidate_space=16,source_axes=[0,1],power=3)))
