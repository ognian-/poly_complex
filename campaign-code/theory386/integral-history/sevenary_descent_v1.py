from pathlib import Path
import runpy,json,gzip
D=Path(__file__).resolve().parent;S=runpy.run_path(str(D/'sevenary_sparse_v1.py'));F,defect,bd,acc=[S[k]for k in('F','defect','bd','acc')]
chi=(-1,1,1,1);chars=[chi]*7;m=3

def project(p,chars):
 out={}
 for cs,v in p.items():
  cc=[]
  for(a,I),ch in zip(cs,chars):
   for i,t in enumerate(a):v*=ch[i]**(t//3)
   cc.append((tuple(t%3 for t in a),I))
  acc(out,tuple(cc),v)
 return out
def localbd(p,chars):
 out={}
 for cs,v in p.items():
  before=0
  for j,((a,I),ch)in enumerate(zip(cs,chars)):
   for pos,i in enumerate(I):
    J=I[:pos]+I[pos+1:];b=list(a);b[i]=(b[i]+1)%3;sg=(-1)**(before+pos)
    acc(out,cs[:j]+((tuple(b),J),)+cs[j+1:],v*sg*(ch[i]if a[i]==2 else 1));acc(out,cs[:j]+((a,J),)+cs[j+1:],-v*sg)
   before+=len(I)
 return out
c=((2,2,2,0),(0,1,2));z=project(F(7,c,m),chars);u=project(defect(7,c,m),chars);lhs=localbd(z,chars)
# Actual local source boundary, each upper seam carries (product chars)^m.
for f,v in bd(c).items():
 for cs,w in project(F(7,f,m),chars).items():acc(lhs,cs,-v*w)
assert lhs==u
src=tuple((__import__('functools').reduce(lambda a,b:a*b,(ch[i]for ch in chars),1))**m for i in range(4));tests=[]
for axis in range(4):
 a=list(c[0]);a[axis]+=3;zz=project(F(7,(tuple(a),c[1]),m),chars);assert zz=={cs:src[axis]*v for cs,v in z.items()};tests.append(axis)
# Hostile: assuming source trivial loses the upper seam at axis0.
bad=localbd(z,chars)
for f,v in bd(c).items():
 aa,I=f;rr=tuple(t%3 for t in aa)
 for cs,w in project(F(7,(rr,I),m),chars).items():acc(bad,cs,-v*w)
# F7 of degree2 may vanish here, so compare source degree0 power map separately.
hostile_d0=(-2 if src[0]==-1 else 0)
out=dict(schema='Theory386SevenaryIntegralDescent-v1',source_cell=[list(c[0]),list(c[1])],target_characters=[list(x)for x in chars],source_character=list(src),power=m,projected_defect_terms=len(u),projected_filler_terms=len(z),defect=S['encode'](u),filler=S['encode'](z),identity_checked=True,simultaneous_deck_checks=tests,ungraded_source_hostile_d0=hostile_d0,coefficient_family_rule='F_n has source(prod chi_i)^m and target tensor chi_i; diagonal insertion merges adjacent target characters before applying F_(n-1).',integral_quotient_contraction_claim=False,automatic_promotions=0)
(D/'sevenary-integral-descent-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('descent',len(u),len(z),src)
