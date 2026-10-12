from pathlib import Path
import json,gzip
from sage.all import matrix,QQ,ZZ
D=Path(__file__).resolve().parent
LC=matrix(QQ,[[4,0,0],[0,2,0],[0,0,1]]);LD=matrix(QQ,[[4,0,2],[0,2,0],[0,0,1]]);g=matrix(QQ,[[1,0,2],[0,1,0],[0,0,1]])
forward=LD.inverse()*g*LC;inverse=LC.inverse()*g.inverse()*LD;double=LC.inverse()*g*LD
assert inverse*forward==matrix.identity(QQ,3) and double*forward==LC.inverse()*g*g*LC
assert all(q in ZZ for m in(forward,inverse,double)for q in m.list())
# Actual graph attaching words with identical full sign-specialized incidence.
def inv(w):return [-a for a in reversed(w)]
def comm(u,v):return u+v+inv(u)+inv(v)
word=comm([1],comm([2],[3]));empty=[]
def reduce(w):
 out=[]
 for a in w:
  if out and out[-1]==-a:out.pop()
  else:out.append(a)
 return out
chi={1:-1,2:1,3:1}
def fox(w):
 prefix=1;d=[0,0,0]
 for a in w:
  if a>0:d[a-1]+=prefix;prefix*=chi[a]
  else:prefix*=chi[-a];d[-a-1]-=prefix
 return d,prefix
assert reduce(word) and fox(word)==fox(empty)==([0,0,0],1)
out=dict(schema='Theory387AdditionalGuardChecks-v1',building={'forward':[list(map(str,r))for r in forward],'inverse':[list(map(str,r))for r in inverse],'same_g_return':[list(map(str,r))for r in double],'inverse_loop_identity':True,'same_g_twice_is_g_squared':True,'same_g_twice_is_not_identity':double*forward!=matrix.identity(QQ,3),'clarification':'The earlier reverse_frame is the return under g, not under g^-1; its composite is g² in the C frame. Both transitions are integral unimodular. The inverse transition is supplied separately here.'},signed_attaching_pair={'receiver':'Actual three-loop rose, two alternative attached2cells','character':[-1,1,1],'nontrivial_reduced_word':reduce(word),'trivial_word':empty,'signed_Fox_incidence':fox(word)[0],'same_incidence':True,'same_attaching_word':False,'original_X3_guard':'On originalX3 these coordinate loops already commute; the rose comparison tests the loss of attaching data and is not a claim that the two originalX3 attachments differ in homotopy.'},automatic_promotions=0)
(D/'additional-guard-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('actual frame inverse and same-g return distinguished; signed Fox-equal words retain distinct free attachments')
