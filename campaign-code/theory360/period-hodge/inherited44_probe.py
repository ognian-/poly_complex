from sage.all import *
from itertools import permutations,product
import json
import theory359_periods as prev
import theory358_periods as old
import theory348_integral as n
import theory360_period_hodge as new
K=new.field();z=K.gen();eta=-z**2;Tcoef=z-z**2
frozen=json.load(open('campaign-code/theory359/periods/actual-full-period-matrix.json'))
selection=json.load(open('campaign-code/theory360/period-hodge/projective-permutation-probe.json'))['selected_new_independent_producers']
forms=[(tuple(I),h)for I,h in frozen['old_forms']];newforms=[(tuple(P),f)for P,f in frozen['new_forms']]
def normalized(form,kind,perm,sh):
 a=[0]*5
 if kind=='old':
  I,h=form
  if not h:return K(0)
  k,ell=tuple(i for i in range(5)if i not in I);placement=(k,)+I+(ell,)
  a[k]=-h;a[ell]=h+3
  norm=Tcoef**3;target=(3,3)
 else:
  pair,f=form;j,x,y=tuple(i for i in range(5)if i not in pair);r,s=pair
  placement=(j,x,r,s,y)
  a[j]=1 if f==1 else-1;a[x]=a[y]=f
  norm=eta*Tcoef**2 if f==1 else 3/eta*Tcoef**2;target=(4,1)if f==1 else(1,4)
 m=new.residue_period(tuple(a),perm,sh)
 if not m[0]:return K(0)
 assert m[1:]==target,(form,kind,perm,m)
 return 3*prev.permutation_sign(placement)*m[0]/norm
A=matrix(K,[[normalized(f,'old',tuple(q['permutation']),tuple(q['sheet']))for q in selection]for f in forms]+[[normalized(f,'new',tuple(q['permutation']),tuple(q['sheet']))for q in selection]for f in newforms])
# Frozen entries are canonical coefficient arrays in basis(1,zeta).
P0=matrix(K,*frozen['shape'])
for entry in frozen['entries']:P0[entry['row'],entry['column']]=sum(K(str(c))*z**i for i,c in enumerate(entry['coefficients']))
labels=n.top_labels();columns=[old.top_coordinates(I,k)for I in old.TRIPLES for k in range(3)]+[prev.elliptic_tube_coordinates(*t)for t in prev.family()]+[n.top_coordinates(new.native_chain(tuple(q['permutation']),tuple(q['sheet'])))for q in selection]
C=matrix(ZZ,[[col.get(label,0)for col in columns]for label in labels]);P=P0.augment(A)
relations=C.right_kernel_matrix().transpose();failure=P*relations
out={'schema':'Theory360Inherited44Compatibility-v1','shape':list(P.dimensions()),'new_columns':40,'native_rank':int(C.rank()),'period_rank':int(P.rank()),'relations':relations.ncols(),'compatibility_zero':not bool(failure),'failure_rank':int(failure.rank()),'new_entries':[[[str(e[i])for i in range(2)]for e in row]for row in A.rows()],'old_inputs_unchanged':True}
open('campaign-code/theory360/period-hodge/inherited44-compatibility.json','w').write(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='new_entries'},indent=2))
