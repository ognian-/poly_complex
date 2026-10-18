from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;data=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'));cat=data['generators'];G=matrix(QQ,data['primitive_NS_Gram']);M=matrix(QQ,json.load(open('campaign-code/theory429/geometry/support-rotation-output-v1.json'))['NS_action']);vec=lambda r:vector(QQ,list(map(QQ,r['NS_coordinates'])));get=lambda n:next(r for r in cat if r['id']==n);H=vec(get('branch-0-sheet1'))+vec(get('branch-0-sheet-1'));F=vec(cat[0])+vec(cat[3]);seed=F-vec(cat[116]);old=json.load(open('campaign-code/theory433/geometry/conic-explicit-partner-output-v1.json'));orb=json.load(open('campaign-code/theory422/geometry/catalog-orbit-class-producers-v1.json'))['new_class_rows'];lookup={tuple(vector(QQ,r['class_vector'])):i for i,r in enumerate(orb)};oldsolved={r['index']for r in json.load(open('campaign-code/theory429/geometry/support-rotation-output-v1.json'))['rows']};hits={};allrows=[]
for j in range(6):
 for flip in [False,True]:
  v=seed*M**j
  if flip:v=2*H-v
  assert v*G*v==-2 and v*G*H==2
  rr=dict(rotation_exponent=j,sheet_flip=flip,class_vector=list(map(str,v)),missing132_index=lookup.get(tuple(v)),equations_from='conic-explicit-partner-output-v1.json /partner_ideal',image_substitution={'u':f'zeta6^(-{j})*u','V':'-V'if flip else'V'},coefficient_field='Same retained K64: zeta6=z12(k)^2',multiplicity=1)
  allrows.append(rr)
  if tuple(v)in lookup:hits[lookup[tuple(v)]]=rr
new=sorted(set(hits)-oldsolved);assert all(j not in oldsolved for j in new)
out=dict(schema='Theory433ExplicitPartnerAutomorphismOrbit-v1',status='PASS',seed_missing132_index=lookup.get(tuple(seed)),new_missing132_indices=new,new_count=len(new),previous12_retained=True,remaining_missing132=132-len(oldsolved|set(hits)),orbit_size=len({tuple(r['class_vector'])for r in allrows}),rows=allrows,guard='Actual inherited u-rotation and deck involution only, with exact originalNS action; each equation is an explicit substitution in the newlyverified partnerideal. These twelve candidates are one construction family. Full144/originalHodge transport remains.',automatic_promotions=0,root_adjudicated=False)
(D/'partner-orbit-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS new',new,'remaining',out['remaining_missing132'])
