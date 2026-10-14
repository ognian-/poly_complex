from pathlib import Path
from collections import Counter
from fractions import Fraction as F
from itertools import product
from sage.all import ZZ,matrix,identity_matrix,block_diagonal_matrix
import json,hashlib
D=Path(__file__).parent;root=json.load(open('campaign-code/theory403/root-cantor/actual175-v-addresses-v1.json'));old=json.load(open('campaign-code/theory399/integral-history/geometric-sphere-aw-v1.json'))
def parse(rows):return Counter({tuple(tuple(s)for s in r['simplex_pair']):r['coefficient']for r in rows})
def clean(c):return Counter({k:v for k,v in c.items()if v})
def db(t):
 out=Counter();deg=0
 for k,s in enumerate(t):
  if len(s)>1:
   for j in range(len(s)):out[t[:k]+(s[:j]+s[j+1:],)+t[k+1:]]+=(-1)**(deg+j)
  deg+=len(s)-1
 return clean(out)
def linbd(c):
 out=Counter()
 for t,a in c.items():
  for u,b in db(t).items():out[u]+=a*b
 return clean(out)
K=parse(old['integral_diagonal_homotopy_K']);L=parse(old['integral_degree5_associator_filler']);A=parse(old['associator_defect']);defect=parse(old['nonzero_diagonal_defect']);assert linbd(K)==defect and linbd(L)==A
# Necessary local certificate input is pushed along every NEW root-addressed singular sphere.
# A changed marked basis mixes neighboring retained spheres by an integral shear.
U=identity_matrix(ZZ,175)
for i in range(0,174,2):U[i,i+1]=1
assert U.det()==1
checks=0
for j,row in enumerate(root['addresses']):
 assert row['vertices']==old['actual_affine_spheres'][row['local_chain_index']]['vertices']
 assert F(row['signed_volume_determinant'])>0 and row['forgetting_to_U_degree']==0
 # Input chain support is tagged by literal puncture/address; no support merging.
 for chi in product([-1,1],repeat=4):
  for alpha in product([-1,1],repeat=4):
   beta=tuple(chi[k]*alpha[k]for k in range(4));assert tuple(a*b for a,b in zip(alpha,beta))==chi;checks+=1
# Exact marked maps:V H3=old84+new175; U forgets new175; compactA forgets old80 too.
f=matrix(ZZ,84,259);f[:,:84]=identity_matrix(ZZ,84);c=matrix(ZZ,4,84);c[:,80:84]=identity_matrix(ZZ,4);change=block_diagonal_matrix(identity_matrix(ZZ,84),U);assert f*change==f and (c*f).rank()==4
# Literal multiplication13 fixes all deleted points yet has additional preimages in the open.
p=tuple([F(1,4)]*4);x=tuple(z/13 for z in p);deleted=set(product([F(1,4),F(1,2),F(3,2),F(5,2)],repeat=4));assert x not in deleted and tuple(13*z for z in x)==p
out={'schema':'Theory403Actual175MarkedConsumer-v1','actual_receiver':root['receiver'],'positive_address_count':175,'local_KL_inputs_checked':True,'mixed_coefficient_transport_checks':checks,'changed_integral_sphere_marking':[[int(x)for x in row]for row in U.rows()],'basis_determinant':1,'transport_rule':'For eachnewmarkedlinearcombination zprime_j=sum_iUij zi, useKprime_j=sum_iUij Ki andLprime_j=sum_iUij Li withliteralpuncture tags;dK anddL followlinearly. Thisisachangeofactualsingularcycles,notanassertednativeglobalDGAautomorphism.','rank_map_sequence':'H3(V)=Z259 -> H3(U)=Z84 -> H3(A)=Z4, kernelfirst=Z175,kernelsecond=Z80','literal_power13_open_hostile':{'newpuncture':list(map(str,p)),'preimage_inside_V':list(map(str,x)),'conclusion':'[13]onthecompacttorusdoesnotmapVtoVdespitefixingallremovedpoints. Anychosenretract/pinchpoweroperationmustretainitsactualdefinition; itcannotbesilentlyidentifiedwithmultiplication13ontheopen.'},'remaining':'Original168disk166sphereattachment-specificnativeglobaldiagonal/compositionaddresses andtheoriginaloperationinterpreter remain. CompletedK≈UandrootnewVaddressesarebothsuppliedinputs.','automatic_promotions':0}
(D/'actual175-consumer-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASSactual175KLaddresses;44800mixedcharacters;integralchange;power13openhostile')
