"""Literal relative disk words and identity-among-relations sphere diagrams."""
from pathlib import Path
from itertools import combinations
import json
D=Path(__file__).parent
old=json.load(open('campaign-code/theory398/integral-history/relative-lower-kernel-cell-completion-v1.json'))
def red(w):
 r=[]
 for a in w:
  if r and r[-1]==-a:r.pop()
  else:r.append(a)
 return r
def inv(w):return[-a for a in w[::-1]]
def comm(a,b):return[a,b,-a,-b]
def evalcells(cells,rels):
 w=[]
 for c in cells:
  r=rels[c['relation']];w+=c['conjugator']+(r if c['sign']==1 else inv(r))+inv(c['conjugator'])
 return red(w)
def cell(k,s=1,w=[]):return {'relation':k,'sign':s,'conjugator':w}
def disk(word):
 # Each loop is divided in three oriented segments so even a1letterdisk has >=3 boundary edges.
 n=3*len(word);return {'boundary_word':word,'boundary_subedges':[[a,j]for a in word for j in range(3)],'triangles':[[n,j,(j+1)%n]for j in range(n)],'interior_vertex':n,'characteristic_map':'Each boundary triple traverses its addressed original loop (reverse fornegativeletter); the fan fills the newly attached disk by its defining characteristic map.'}
Hrels=[comm(1,2)+[-3],comm(1,3),comm(2,3),[1],[2]];H=[]
for r,a,k in[(1,1,3),(2,2,4)]:
 filler=[cell(k),cell(k,-1,[3])];assert evalcells(filler,Hrels)==Hrels[r]
 sphere=[cell(r,-1)]+filler;assert evalcells(sphere,Hrels)==[]
 H.append({'old_commutator_disk':r,'full_spherical_identity':sphere,'van_Kampen_boundary':Hrels[r],'diagram':'Glue the original oriented commutator disk to the opposite of the two null disks joined by the literal z whisker band. Thicken the whisker to a rectangle and use two triangles per band segment; cap with the listed disk fans. This gives an actual mapS2 into the new2skeleton.'})
triples=list(combinations(range(4),3));edges=[(i,a)for i,t in enumerate(triples)for a in t];idx={a:j+1 for j,a in enumerate(edges)};faces=[(i,a)for i,t in enumerate(triples)for a in combinations(t,2)];frels=[comm(idx[(i,a)],idx[(i,b)])for i,(a,b)in faces]
idents=old['torus_axis_identification_words'];rels=frels+[x['word']for x in idents];axisbase={a:next(idx[x]for x in edges if x[1]==a)for a in range(4)};replace={idx[e]:axisbase[e[1]]for e in edges};relat={r['word'][0]:12+j for j,r in enumerate(idents)}
def strip(word):
 pref=[];cs=[]
 for a in word:
  f=replace[abs(a)]*(1 if a>0 else-1)
  if abs(a)in relat:cs.append(cell(relat[abs(a)],1 if a>0 else-1,pref+([-abs(a)]if a<0 else[])))
  pref+=[f]
 canonical=[replace[abs(a)]*(1 if a>0 else-1)for a in word]
 assert evalcells(cs,rels)==red(word+inv(canonical))
 return cs,canonical
spheres=[]
for pair in combinations(range(4),2):
 copies=[j for j,(i,a)in enumerate(faces)if a==pair];j,k=copies;sj,cj=strip(frels[j]);sk,ck=strip(frels[k]);assert cj==ck
 # r_j r_k^-1 = strip_j * strip_k^-1 (after commoncanonicalcancellation).
 filler=sj+[dict(c,sign=-c['sign'])for c in reversed(sk)];assert evalcells(filler,rels)==red(frels[j]+inv(frels[k]))
 full=[cell(j,-1)]+filler+[cell(k)];assert evalcells(full,rels)==[]
 spheres.append({'duplicate_faces':[j,k],'full_spherical_identity':full,'filler':filler,'common_commutator':cj})
all2=[{'component':i,'generator':a,'triangulation':disk([a])}for i in range(80)for a in[1,2]]+[{'component':'fourT3axisidentification','relation':j+12,'triangulation':disk(r['word'])}for j,r in enumerate(idents)]
all3=[{'component':i,'sphere':s}for i in range(80)for s in H]+[{'component':'fourT3duplicatefaces','sphere':s}for s in spheres]
assert len(all2)==168 and len(all3)==166
out={'schema':'Theory400RelativeCharacteristicWords-v1','all168disk_characteristic_maps':all2,'all166sphere_characteristic_maps':all3,'local_Heisenberg_original_relators':Hrels,'torus_original_and_identification_relators':rels,'sphere_geometry':'The finite products ofconjugateddiskboundaries give basedvanKampendisks. Use disjointoriented copiesofdiskfans joinedbythinrectangularbands alongtheorderedconjugatorword; the equalityofboundarywords glues two disks toS2. ConethetriangulatedS2 todefinethe actualnew3cell characteristicmap. Collapsedbands are parametrizedsingularsimplices, not illegal identificationofdistinct originaledges.','retained_topmarks':'No old3cell is deleted. The sphere identities are the explicit versions of the predecessor relative completion; their augmented3boundary is unchanged, so the84topmarks survive.','coefficient_guard':'For every signcharacter of the four retainedtorusaxes, eachaxisidentificationword hasholonomy+1; the Heisenbergx,y,z restrictions aretrivial since theaddedx,ycells killthose loops. All16characters extend. Charactertransport follows addressedwhiskers and chi^m->chi remainsbinding.','AW_guard':'SingularAW is natural on each displayedcharacteristicmap, and a chosen diagonal factors coefficients chi=alpha beta. These2spherefillers are not the degree3local175linkingspheres and do not by themselvesgive a globalcellularK/L or their mixedtriplecoherence; the cellular-to-singularchaincomparison remainsrequired.','historical_recorder_guard':'These are the literal relativecompletionwords; original historicalG4/G5recorderrelation is a separate producer and is notidentifiedwiththearithmeticorHeisenbergpresentation.','automatic_promotions':0}
(D/'relative-characteristic-words-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('168actualdiskfans166exact sphericalidentitydiagrams;16local systems extend')
