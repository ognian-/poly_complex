from pathlib import Path
import json,gzip,sys,itertools
from collections import Counter
from sage.all import ZZ,QQ,matrix,vector,PolynomialRing
sys.dont_write_bytecode=True
D=Path(__file__).parent;I=D.parent/'integral-history'
def read(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
source=read(I/'noncommon-edge-clique-resolution-v1.json');labels=[0,1,3,4];out=[]
for r in source['characters']:
 ch=r['character'];d1=matrix(ZZ,1,4,[x-1 for x in ch]);d2=matrix.zero(ZZ,4,3)
 for j,(a,b) in enumerate(source['link_graph']):
  a,b=labels.index(a),labels.index(b);d2[a,j]=1-ch[b];d2[b,j]=ch[a]-1
 assert d1*d2==0;K=d1.right_kernel_matrix();T=matrix(ZZ,[K.row_module().coordinate_vector(v)for v in d2.columns()]).transpose();S=T.smith_form()[0]
 assert r['H1_torsion']==[abs(int(v))for v in S.diagonal()if abs(v)>1]
 assert r['H1_free']==K.nrows()-T.rank() and r['H2_free']==3-d2.rank()
 out.append(dict(r,H0_torsion=[] if all(x==1 for x in ch) else [2],H0_integral='Z' if all(x==1 for x in ch) else 'Z/2'))
(D/'clique-complete-character-homology-v1.json').write_text(json.dumps(dict(schema='Theory393ReviewedCompleteCliqueCharacters-v1',automatic_promotions=0,rows=out,correction='Producer reported H0_free only. This append supplies the omitted H0 torsion without changing the stored H1/H2 data.',all_assertions_passed=True),indent=2)+'\n')
qp=read(I/'work2-pivot-samples-v1.json.gz');iv=read(I/'work2-global-interval-v1.json.gz');old=read(Path('campaign-code/theory392/integral-history/work2-after163-v1.json'));P=PolynomialRing(QQ,'t');uold=[P(x)for x in old['new_u']];grams=[]
for r,o in zip(qp['points'],iv['complete_ordered_Gram_samples']):
 t=r['t'];u=vector(QQ,r['sector_metrics'][r['best_indices'][0]]['scaled_minimizer']);v=vector(QQ,[p(t)for p in uold]);G=matrix(QQ,[[u*u,u*v],[v*u,v*v]])
 assert G==matrix(QQ,o['full_Gram']) and G.det()>0 and -4*G.det()==QQ(o['Cayley_Menger'])
 grams.append(dict(parameter=t,determinant=str(G.det()),Cayley_Menger=str(-4*G.det()),coordinates=324))
sys.path.insert(0,'apoly');import theory348_integral as C
f=read(I/'work2-half-unit-filling-v1.json');d=matrix(QQ,324,486,{(i,j):a for j in range(486)for i,a in C.delta(2,{j:1}).items()});h=vector(QQ,f['rational_filler']);a=vector(QQ,f['half_unit_filler']);z=vector(ZZ,f['integer_rounded_filler']);delta=vector(QQ,f['exact_difference']);corr=vector(QQ,f['actual_integral_correction'])
assert d*h==delta and h+a==z and max(abs(x)for x in a)<=QQ(1)/2 and delta+d*a==d*z==corr and max(abs(x)for x in d*a)<=3
g=read(I/'six-vertex-conditional-native-law-v1.json');edges=[tuple(x)for x in g['edge_order']];colors=g['initial_word'];classes=[[v for v in range(6)if colors[v]==c]for c in[0,1]]
def profile(mask,cs):return tuple(tuple(sum(1 for j,(a,b)in enumerate(edges)if mask>>j&1 and ((a==v and b in members)or(b==v and a in members)))for members in cs)for v in range(6))
wanted=tuple(tuple(x)for x in g['retained_degree_profile']);dist=Counter();masks=[]
for mask in range(32768):
 p=profile(mask,classes)
 if p!=wanted:continue
 nxt=[int(a[1]>a[0]) if a[1]!=a[0]else colors[v]for v,a in enumerate(p)];nc=[[v for v in range(6)if(colors[v],nxt[v])==c]for c in itertools.product(range(2),repeat=2)];dist[profile(mask,nc)]+=1;masks.append(mask)
assert set(masks)=={r['mask']for r in g['rows']} and len(masks)==6
assert {tuple(tuple(x)for x in r['profile']):QQ(r['probability'])for r in g['distribution']}=={k:QQ(v)/6 for k,v in dist.items()}
(D/'supplemental-exact-reconstruction-v1.json').write_text(json.dumps(dict(schema='Theory393SupplementalReviewChecks-v1',automatic_promotions=0,ordered_Gram=grams,half_unit_filler_all486=True,actual_differential_all324=True,graph6=dict(exhausted=32768,conditional_count=6,profile_count=5,probabilities=sorted(str(QQ(x)/6)for x in dist.values())),all_assertions_passed=True),indent=2)+'\n')
print('all16 character homology, two full Gram/CM,486filler,32768graph-law checks passed')
