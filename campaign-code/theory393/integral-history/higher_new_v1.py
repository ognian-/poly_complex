from pathlib import Path
import json,gzip,sys
from sage.all import matrix,vector,ZZ
D=Path(__file__).parent
save=lambda n,o:(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),indent=2,sort_keys=True,default=int)+'\n')
s=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('t0=time.monotonic()')],ns);sub,add,br,var,f3,sg,G3=[ns[k]for k in('sub','add','br','var','f3','sg','G3')]
s4=[{g:var(f's{i}_{g}')for g in G3}for i in range(4)];f4=[]
for k in range(5):
 m={}
 for i in range(4):
  for g in G3:m[f's{i}_{g}']=sub(f3[k][g],sg[i-1])if k<i else(var(g)if k in[i,i+1]else sub(f3[k-1][g],sg[i]))
 f4.append(m)
def norm(i,j):
 w=br(var(f's{i}_Z0'),var(f's{j}_Z1'))
 for k in[3,2,1,0]:w=add(w,sub(sub(w,f4[k+1]),s4[k]),-1)
 assert all(not sub(w,f4[k])for k in[1,2,3,4]);return w
old=json.load(gzip.open('campaign-code/theory392/integral-history/two-independent-fillings-v1.json.gz','rt'));dec=lambda a:{tuple(w):int(c)for w,c in a};F1,F2=dec(old['first']),dec(old['second']);H12=norm(1,2);H13=norm(0,2);F3=add(F1,sub(H13,f4[0]),-1);H23=add(H13,H12,-1)
assert sub(H12,f4[0])==add(F1,F2,-1)
for H,F,G in[(H12,F1,F2),(H13,F1,F3),(H23,F2,F3)]:
 assert sub(H,f4[0])==add(F,G,-1) and all(not sub(H,f4[k])for k in range(1,5))
assert not add(add(H12,H23),H13,-1)
boundary=dec(old['same_boundary']);assert all(sub(F,f3[0])==boundary and all(not sub(F,f)for f in f3[1:])for F in[F1,F2,F3])
a,b=sub(H12,f4[0]),sub(H13,f4[0]);ws=sorted(set(a)|set(b));A=matrix(ZZ,[[a.get(w,0),b.get(w,0)]for w in ws]);assert A.rank()==2
enc=lambda p:[[list(w),int(c)]for w,c in sorted(p.items())]
o=dict(schema='Theory393ThirdNormalizedFiller-v1',tests=[4],third=enc(F3),H12=enc(H12),H13=enc(H13),H23=enc(H23),third_formula='F3=F1-d0 P4([s0 Z0,s2 Z1])',independent_difference_rank=2,term_counts=[len(F1),len(F2),len(F3)],all_three_boundaries_equal=True,all_comparison_faces_checked=15,triangle_coherence='H12+H23-H13=0 as complete integral words, hence zero normalized degree5 comparison has all six faces zero.',authority='Actual third independent affine filler in retained simplicial Lie receiver; no spherical original-cell realization or universal confluence inferred.',hostile='Reverse H23: the triangle residual becomes2H23, a nonzero integral word.',hostile_residual_terms=len(add(H23,H23)))
(D/'third-normalized-filler-v1.json.gz').write_bytes(gzip.compress(json.dumps(o,sort_keys=True).encode(),mtime=0));print('third',o['term_counts'],len(H23),flush=True)
# The degree4 new-syzygy quotient itself is the eligible source, not the split K->F complex.
r=json.load(open('campaign-code/theory389/integral-history/schreyer-degree4-overlap-v1.json'));T=matrix(ZZ,r['linear_old_syzygies_coordinates_in_K4']);K=matrix(ZZ,r['K4']);A4=matrix(ZZ,r['A4']);N=T.right_kernel_matrix();S,U,V=T.smith_form();assert U*T*V==S
rank=T.rank();assert K.nrows()-rank==1;lam=U.row(rank);cycle=U.inverse().column(rank);assert lam*T==0 and lam*cycle==1 and A4*K.transpose()*cycle==0;assert T*N.transpose()==0
sys.path.insert(0,'apoly');import theory348_integral as C
lab=C.top_labels()[0];z=C.top_basis()[lab];obs=C.top_dual()[lab];assert not C.boundary(3,z)and C.evaluate(obs,z)==1
save('nonnull-schreyer-source-v1',dict(schema='Theory393NonnullSchreyerSource-v1',tests=[5],C3_rank=T.nrows(),C4_rank=T.ncols(),C5_rank=N.nrows(),d4=list(map(list,T.rows())),d5=list(map(list,N.transpose().rows())),H3_free=1,H3_torsion=[abs(int(v))for v in S.diagonal()if abs(v)>1],integral_source_cycle=list(cycle),primitive_functional=list(lam),original_target_mark=lab,target_cycle=sorted(z.items()),target_observer=sorted(obs.items()),chain_map='f3(v)=lambda(v) z; f4=f5=0. lambda*T=0 and d3 z=0; all chain squares through d5 commute.',non_nullhomotopy_proof='The source cycle c satisfies lambda(c)=1. The target closed dual observer evaluates f3(c)=z to1. A chain nullhomotopy would send every source cycle to a target boundary, contradicted by this integral observer.',geometric_realization_guard='This is the augmented degree4 new-syzygy quotient presentation, shifted to degree3. It is not the old split inclusion and not claimed as the entire exterior-module resolution or an original globular map.',all_integral_checks=True))
print('nonnull',T.dimensions(),N.nrows(),flush=True)
