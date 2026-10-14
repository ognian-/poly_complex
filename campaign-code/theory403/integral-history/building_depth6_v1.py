from sage.all import *
from pathlib import Path
from collections import deque
from itertools import combinations,product
import json,gzip
D=Path(__file__).parent;old=json.load(gzip.open('campaign-code/theory402/integral-history/building-coefficient-extension-v1.json.gz','rt'))
def can(M):
 B=M.column_module().basis_matrix().transpose();g=gcd(B.list());return matrix(ZZ,B/g)
# Integral primitive normalization is preserved bytheGL3(Z)shears.
def key(M):return tuple(map(int,can(M).list()))
g=matrix(ZZ,[[1,1,0],[0,1,0],[0,0,1]]);h=matrix(ZZ,[[1,0,0],[1,1,0],[0,0,1]]);gens=[g,g.inverse().change_ring(ZZ),h,h.inverse().change_ring(ZZ)];V={key(matrix(ZZ,x)):matrix(ZZ,x)for x in old['full_lattice_vertices']};oldkeys=list(V)
seed=[diagonal_matrix(ZZ,[64,1,1]),diagonal_matrix(ZZ,[64,2,1]),diagonal_matrix(ZZ,[32,1,1])]
for B in seed:V[key(B)]=B
q=deque(key(B)for B in seed);newch={tuple(sorted(key(B)for B in seed))};cq=deque(newch)
while q:
 k=q.popleft()
 for a in gens:
  B=can(a*V[k]);kk=key(B)
  if kk not in V:V[kk]=B;q.append(kk)
while cq:
 c=cq.popleft()
 for a in gens:
  cc=tuple(sorted(key(a*V[k])for k in c))
  if cc not in newch:newch.add(cc);cq.append(cc)
oldch={tuple(sorted(oldkeys[i]for i in c))for c in old['chambers']};ch=oldch|newch;keys=sorted(V);ix={k:i for i,k in enumerate(keys)};ts=sorted(tuple(ix[k]for k in c)for c in ch);es=sorted(set(e for c in ts for e in combinations(c,2)));cells=[[(i,)for i in range(len(keys))],es,ts];bases=[]
for cc in cells:
 bs=[]
 for c in cc:
  L=V[keys[c[0]]].column_module()
  for i in c[1:]:L=L.intersection(V[keys[i]].column_module())
  bs.append(L.basis_matrix().transpose())
 bases.append(bs)
checks=0;action=[]
for a in gens:
 perm={i:ix[key(a*V[k])]for i,k in enumerate(keys)};ar=[]
 for deg,cc in enumerate(cells):
  ids={c:i for i,c in enumerate(cc)};ds=[]
  for j,c in enumerate(cc):
   mc=[perm[i]for i in c];target=ids[tuple(sorted(mc))];C=bases[deg][target].inverse()*a*bases[deg][j];assert C in MatrixSpace(ZZ,3)and abs(C.det())==1
   if deg:
    for v in c:
     f=tuple(i for i in c if i!=v);fi=cells[deg-1].index(f);tf=cells[deg-1].index(tuple(sorted(perm[i]for i in f)));assert bases[deg-1][tf].inverse()*bases[deg][target]*C==bases[deg-1][tf].inverse()*a*bases[deg-1][fi]*(bases[deg-1][fi].inverse()*bases[deg][j]);checks+=1
   ds.append({'source':j,'target':target,'coefficient':[list(map(int,r))for r in C.rows()]})
  ar.append(ds)
 action.append(ar)
# Exact original coefficient1cocycle checks onthechanged fullcellcarrier, includingnoncommutingg,h.
compositions=0
for a,b in product(gens,repeat=2):
 for k,B in V.items():
  mid=V[key(b*B)];end=V[key(a*b*B)];assert end.inverse()*a*b*B==(end.inverse()*a*mid)*(mid.inverse()*b*B);compositions+=1
con=identity_matrix(ZZ,3);con[0,1]=64;fix=all(key(con*B)==key(B)for B in V.values());assert fix
witness=V[key(seed[0])].inverse()*con*V[key(seed[0])];assert witness!=identity_matrix(ZZ,3)
out={'schema':'Theory403ChangedBuildingCoefficientCocycle-v1','old_counts':old['new_counts'],'new_counts':list(map(len,cells)),'new_chamber_orbit':len(newch),'coefficient_face_squares':checks,'noncommuting_composition_checks':compositions,'object_modulus':64,'congruence64_fixes_all_objects':fix,'coefficient_kernel_witness':[list(map(int,r))for r in witness.rows()],'no_full_equivariant_frame':'At a fixed object the congruence64elementacts bynonidentityunipotent. An equivariant orderedfullbasis would befixedpointwise andforceit tobeidentity. Conjugatingbyanyintegralbasis retains rank(C-I)=1, so noobjectwisebasisgaugeremoves thiscoefficientmonodromy.','full_lattice_vertices':[[list(map(int,r))for r in V[k].rows()]for k in keys],'edges':es,'chambers':ts,'four_coefficient_actions':action,'guards':['Complete changed finiteinvariantcarrier andintegralcoefficientcocycle, not thewholebuilding orsuperrigidity.','Scalarconstant e3sectionexists forthechosen2by2shears; theobstruction concernsanorderedrank3frame.','OriginalsourcegraphCstar/Hreturn andcomplexgeometricframing remain independent.'],'automatic_promotions':0};(D/'building-coefficient-extension-v1.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('DONE',out['new_counts'],'squares',checks,'cocyclechecks',compositions,flush=True)
