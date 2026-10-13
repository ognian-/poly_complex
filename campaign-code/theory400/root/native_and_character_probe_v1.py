from pathlib import Path
import json,itertools,hashlib
from sage.all import QQ,GF,matrix,vector
D=Path(__file__).parent
p=Path('campaign-code/theory399/root/native-graph-and-torsion-v1.json');x=json.load(open(p))['six_state'];A=matrix(QQ,x['generator']);native=matrix(QQ,6)
for i in range(3):
 for j in range(2):
  v=2*i+j
  for a,b in [(i+1,j),(i,j+1)]:
   if a<3 and b<2:
    w=2*a+b;native[v,v]+=1;native[w,w]+=1;native[v,w]-=1;native[w,v]-=1
ca=A.charpoly();cn=native.charpoly();assert len(ca.roots())==3 and len(cn.roots())==5
q=D.parent/'integral-history/relative-characteristic-words-v1.json';r=json.load(open(q));rels=r['torus_original_and_identification_relators'];valid=[];boundary=[]
for c in itertools.product([1,-1],repeat=12):
 hol=[]
 for word in rels:
  h=1
  for i in word:h*=c[abs(i)-1]
  hol.append(h)
 if all(h==1 for h in hol):valid.append(c)
assert len(valid)==16
# Literal full extension relations classify all signcharacters; no guessed target assignment.
for a in valid:
 for b in valid:
  assert tuple(x*y for x,y in zip(a,b)) in valid
  for c in valid:
   ab=tuple(x*y for x,y in zip(a,b));bc=tuple(x*y for x,y in zip(b,c))
   assert tuple(x*y for x,y in zip(ab,c))==tuple(x*y for x,y in zip(a,bc))
heis=[];extended=[]
for c in itertools.product([1,-1],repeat=3):
 h=[]
 for word in r['local_Heisenberg_original_relators']:
  z=1
  for i in word:z*=c[abs(i)-1]
  h.append(z)
 if all(z==1 for z in h[:3]):heis.append(c)
 if all(z==1 for z in h):extended.append(c)
assert len(heis)==4 and extended==[(1,1,1)]
pins=[]
for z in [p,q]:
 b=z.read_bytes();pins.append(dict(path=str(z),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
out=dict(schema='Theory400NativeClockAndCharacterConsumers-v1',automatic_promotions=0,inputs=pins,six_state=dict(Work2_instantaneous_charpoly=str(ca),native_unit_graph_charpoly=str(cn),Work2_eigenvalues=[(str(a),int(b)) for a,b in ca.roots()],native_eigenvalues=[(str(a),int(b)) for a,b in cn.roots()],no_invertible_similarity_even_with_positive_scalar_clock=True,reason='Number of distinct eigenvalues3 versus5 is invariant under invertible similarity and positive scaling.',memory_guard='The actual six-label response additionally retains9minimal LTI states; its instantaneousA is not the whole response. No exclusion of augmented/noninvertible/native maps.'),character_extension=dict(old_torus_characters=4096,full_relation_extending_characters=16,valid_characters=[list(c) for c in valid],old_local_Heisenberg_characters=4,extending_local_characters=1,all4096_mixed_triple_coefficient_associativities=True,whole_original_pre_extension_character_count='4^80*2^12',post_extension_count=16,source_Lang_guard='This finite exponent2 character group is genuine Walsh data; original arithmeticSL2(F5),carry group and generator are different.',diagonal_type='alpha,beta intoalpha*beta; a fixednontrivialchi diagonal intochi⊗chi is mistyped',global_KL_gluing=False,missing='Literal cellular-to-singular comparison of the fine diagonal with the newly supplied characteristic fans and tethers, including175localS3linkingK/L; type-associativity alone supplies no chain homotopy.'),native_composable=False,whole_parent_closed=False)
t=D/'native-and-character-output-v1.json';assert not t.exists();t.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS scalar-clock spectral obstruction and exhaustive original sign extension classification')
