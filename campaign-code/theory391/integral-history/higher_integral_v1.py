from pathlib import Path
from itertools import product
from collections import Counter
from sage.all import matrix,vector,ZZ,QQ
import json,gzip,runpy
D=Path(__file__).parent
save=lambda n,o:(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),sort_keys=True,indent=2,default=int)+'\n')
s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons(d)'):s.index('As={};Ks={}')],ns);mons,pmul,mul,rels=[ns[k]for k in('mons','pmul','mul','rels')]
As={};Ks={}
for d in[5,6]:
 mm=mons(d);cols=[mul({m:1},r)for r in rels for m in mons(d-2)];As[d]=matrix(ZZ,len(mm),len(cols),[[p.get(m,0)for p in cols]for m in mm]);Ks[d]=As[d].right_kernel_matrix()
b5,b6=mons(3),mons(4);cols=[]
for row in Ks[5].rows():
 for unit in mons(1):
  v=vector(ZZ,5*len(b6))
  for ri in range(5):
   for j,m in enumerate(b5):
    e,sg=pmul(unit,m);v[ri*len(b6)+b6.index(e)]+=sg*row[ri*len(b5)+j]
  assert As[6]*v==0;cols.append(v)
km=Ks[6].row_module();T=matrix(ZZ,[km.coordinate_vector(v)for v in cols]).transpose();diag=[abs(int(a))for a in T.smith_form()[0].diagonal()if a]
save('schreyer-degree6-v1',dict(schema='Theory391IntegralDegree6-v1',tests=[5],A6=[list(r)for r in As[6]],K6=[list(r)for r in Ks[6]],degree5_products_in_K6=[list(r)for r in T],smith=diag,free=Ks[6].nrows()-T.rank(),torsion=[a for a in diag if a>1],comparison='Degree6 exterior target is zero on three generators. The unique zero map on this degree preserves the relation but loses every nonzero source kernel generator; a faithful actual higher-cell comparison is not implied.',hostile='Localizing toQ first cannot certify any displayed integral Smith factors.'))
s=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('t0=time.monotonic()')],ns);sub,faces,add,br,var,f3=[ns[k]for k in('sub','faces','add','br','var','f3')]
F,G=var('Z0'),var('Z1');A,B=sub(F,f3[0]),sub(G,f3[0]);assert A!=B and A and B
fill=br(F,G);cycle=br(A,B);assert sub(fill,f3[0])==cycle and all(not sub(fill,f)for f in f3[1:])and all(not sub(cycle,f)for f in faces)
enc=lambda p:[[list(w),int(c)]for w,c in sorted(p.items())]
obj=dict(schema='Theory391IndependentFillers-v1',tests=[4],filler=enc(fill),cycle=enc(cycle),cycle_terms=len(cycle),independent_inputs=['Z0','Z1'],normalized_faces_zero=True,weight=20,integral_coefficient_content=1,remaining='An actual normalized simplicial-Lie degree3 filler is constructed for two independent prior generators. This is not an embedded geometric4cell or universal overlap confluence. Source20 fullSL2 filtration remains separate from the freeLie construction.',automatic_promotions=0)
(D/'independent-fillers-overlap-v1.json.gz').write_bytes(gzip.compress(json.dumps(obj,sort_keys=True).encode(),mtime=0))
S=runpy.run_path('campaign-code/theory386/integral-history/signed_composition_v1.py');C,bdy=S['C'],S['bdy'];ch=[-1,-1,1,1];N2=S['cells'](2);rs=[]
for offset,m,n in[(0,3,5),(9,7,4)]:
 v=vector(ZZ,N2)
 for i,j in product(range(3*m),range(3*n)):
  ii=i+offset;a=C.cell_address((ii%3,j%3,0,0),(0,1));v[a]+=(-1)**(ii//3+j//3)
 r=bdy(2,ch)*v;assert bdy(1,ch)*r==0;rs.append(v)
V=rs[0]+rs[1];assert bdy(2,ch)*V==bdy(2,ch)*rs[0]+bdy(2,ch)*rs[1]
save('shared-edge-signed-attachments-v1',dict(schema='Theory391SignedAttachedCoherence-v1',tests=[3,16],character=ch,rectangles=[dict(offset=off,exponents=[m,n],v=[[i,int(a)]for i,a in enumerate(v)if a],boundary=[[i,int(a)]for i,a in enumerate(bdy(2,ch)*v)if a])for(off,m,n),v in zip([(0,3,5),(9,7,4)],rs)],gluing='Glue the adjacent actual subdivided rectangular disks along their common vertical segment; common faces have opposite boundary orientations, retaining source transport sign (-1)^3=-1. The signed chain uses actual translated addresses.',higher_extension='Add q1,q2,q12 with boundaries dv1,dv2,d(v1+v2) and normalized3cells t_i with dt_i=q_i-v_i. Add3cell u with du=q12-q1-q2. Then z=t12-t1-t2-u is an actual degree3 cycle. Attach4cell w with dw=z; coefficient1 makes this an elementary3/4cell expansion after replacing u by u-(t12-t1-t2).',fourth_coherence='The lower correction u is essential: without u, d(t12-t1-t2)=q12-q1-q2 nonzero in the free module. With u, d²w=0 integrally.',H2_observer='The ordinary primitive H2 observer does not extend to the same signed cochain: two negative character axes twist its coefficient. A coefficient-forgetting chain map would violate boundary at a wrapped edge (difference2). Keep twisted observer separate.',remaining='The displayed attached CW disks and spheres are actual constructed extensions. No claim of the original G/sevenary universal higher attachment.'))
print('degree6 rank',Ks[6].nrows(),'Smith',diag,'independent overlap',len(cycle),flush=True)
