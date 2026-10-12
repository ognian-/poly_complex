from pathlib import Path
import runpy,json,gzip
D=Path(__file__).resolve().parent
S=runpy.run_path('campaign-code/theory386/integral-history/sevenary_sparse_v1.py');F,defect,bd,acc=[S[k]for k in('F','defect','bd','acc')]
s=Path('campaign-code/theory386/integral-history/sevenary_descent_v1.py').read_text();ns={'__file__':__file__};exec(s[s.index('def project'):s.index('c=((2,2,2,0)')],dict(ns,S=S,acc=acc)) if False else None
exec(s[s.index('def project'):s.index('c=((2,2,2,0)')],globals())
chars=[(-1,1,1,1),(1,-1,1,1),(1,1,1,-1),(-1,-1,1,1),(1,-1,-1,1),(-1,1,-1,-1),(1,1,-1,-1)];m=3;c=((2,1,0,2),(0,1,3));src=tuple(__import__('math').prod(ch[i]for ch in chars)**m for i in range(4))
face_outputs=[]
for cell in [c]+list(bd(c)):
 z=project(F(7,cell,m),chars);u=project(defect(7,cell,m),chars);lhs=localbd(z,chars)
 for face,v in bd(cell).items():
  for cs,w in project(F(7,face,m),chars).items():acc(lhs,cs,-v*w)
 assert lhs==u
 face_outputs.append({'cell':cell,'filler_terms':len(z),'defect_terms':len(u),'filler':S['encode'](z),'defect':S['encode'](u),'identity':True})
 print('cell',cell[1],len(z),len(u),flush=True)
z=project(F(7,c,m),chars)
for axis in range(4):
 a=list(c[0]);a[axis]+=3;zz=project(F(7,(tuple(a),c[1]),m),chars);assert zz=={k:v*src[axis]for k,v in z.items()}
# First missing categorical operand, constructed in actual coordinate-loop free groupoid.
from collections import Counter
def reduce(w):
 out=[]
 for a in w:
  if out and out[-1]==-a:out.pop()
  else:out.append(a)
 return out
u=[1,2,-1,-2];assert reduce(u)==u
obs=Counter()
for a in u:obs[abs(a)]+=1 if a>0 else -1
assert not any(obs.values())
# Lift of identity decomposition of zero under path abelianization: the nonidentity u maps to identity.
assert reduce(u+[-a for a in reversed(u)])==[]
(D/'higher-signed-sevenary-v1.json.gz').write_bytes(gzip.compress(json.dumps({'schema':'Theory387NonuniformSignedSevenary-v1','power':m,'source_character':src,'target_characters':chars,'faces':face_outputs,'all_four_deck_axes_checked':True,'source_family':'actual 3-subdivided X3 signed cubical chains, ordered tensor character family','categorical_first_attaching_datum':{'actual_loops':'axis0 and axis1 coordinate loops based at vertex(0,0,0,0); original coordinate torus square supplies a 2cell between the two orders','free_path_word':u,'abelian_chain_observer':dict(obs),'identity_lift_fails':'The free path groupoid-to-H1 abelianization functor sends nonidentity commutator u to identity. Discrete Conduche identity lift condition fails for this explicit proposed functor. The target of the F7 chain comparison is not thereby supplied with a categorical comparison.','inverse_reversal_checked':True,'full_sevenary_categorical_realization':False},'automatic_promotions':0}).encode(),mtime=0))
