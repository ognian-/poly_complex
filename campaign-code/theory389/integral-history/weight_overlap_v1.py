from pathlib import Path
from sage.all import matrix,vector,ZZ
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('t0=time.monotonic()')],ns);basis,sub,faces,add,br,var,f3=[ns[k]for k in('basis','sub','faces','add','br','var','f3')]
# Actualalreadyadjoinedweight10sourcefillerZ1 hasboundarybidegree(7,3).
F=br(var('x'),var('Z1'));Z=sub(F,f3[0]);A=br(var('y'),Z);B=br(var('x'),Z);FA=br(var('y'),F);FB=br(var('x'),F)
assert sub(FA,f3[0])==A and sub(FB,f3[0])==B
assert all(not sub(Fa,f)for Fa in[FA,FB]for f in f3[1:]);assert all(not sub(P,f)for P in[A,B]for f in faces)
left=add(br(var('x'),A),br(var('y'),B),-1);right=br(br(var('x'),var('y')),Z);assert left==right
FL=add(br(var('x'),FA),br(var('y'),FB),-1);FR=br(br(var('x'),var('y')),F);assert FL==FR and sub(FL,f3[0])==left
old=json.load(gzip.open('campaign-code/theory387/integral-history/weight12-block-and-cylinder-v1.json.gz','rt'));new=json.load(gzip.open('campaign-code/theory388/integral-history/weight12-new-block-v1.json.gz','rt'));review=json.load(open('campaign-code/theory387/review-integral/weight12-polynomials-v1.json'));coords=[]
for P,data,K in[(A,old,matrix(ZZ,review['correct_image_coordinate_basis'])),(B,new,matrix(ZZ,new['kernel_basis']))]:
 ws=list(map(tuple,data['basis_words']));idx={w:i for i,w in enumerate(ws)};q=dict(P);v=vector(ZZ,len(ws))
 while q:
  w=min(q);a=q[w];assert w in idx;v[idx[w]]=a;q=add(q,basis(w),-a)
 c=K.row_module().coordinate_vector(v);assert c*K==v;coords.append([int(x)for x in c])
enc=lambda p:[[list(w),int(c)]for w,c in sorted(p.items())]
out={'schema':'Theory389Weight12CrossBlockJacobiOverlap-v1','source_filler':enc(F),'weight11_cycle':enc(Z),'kernel84_coordinates_correct_reviewed_basis':coords[0],'kernel93_coordinates_literal388_basis':coords[1],'block84_cycle':enc(A),'block93_cycle':enc(B),'fillers84and93':[enc(FA),enc(FB)],'first_overlap_bidegree':[9,4],'first_overlap':'[x,[y,Z]]−[y,[x,Z]]=[[x,y],Z] withZ=d0[x,Z1], integralcoefficient1; sameidentityholdsforactualdegree3fillers.','both_overlap_expansions_equal':True,'overlap_polynomial':enc(left),'overlap_filler':enc(FL),'all_normalized_faces_checked':True,'missing_original_attachment':'Thisisaspecificintegralcross-blockrewrite/overlap, notuniversalconfluence. Anoriginalmarkedhigher-cellmapfromtheseLiepolynomials isstillnot supplied; anabstractcylinderdoesnotproduceit.','automatic_promotions':0}
(D/'weight12-cross-block-overlap-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('terms',len(A),len(B),len(left),'coordinates',len(coords[0]),len(coords[1]))
