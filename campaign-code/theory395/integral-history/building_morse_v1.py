from pathlib import Path
from itertools import product,combinations
from sage.all import matrix,vector,ZZ,GF
import json
D=Path(__file__).parent
s=Path('campaign-code/theory394/integral-history/new_building_v1.py').read_text();s=s[:s.index('d1,d2=ds;')];s=s.replace("centers=oldcenters+[canonical(gnew*B) for B in oldcenters]","oldcenters=oldcenters+[matrix.diagonal(ZZ,[4,2,1])];centers=oldcenters+[canonical(gnew*B) for B in oldcenters]")
ns={'__file__':str(D/'building_morse_v1.py')};exec(s,ns);d1,d2=ns['ds'];assert d1*d2==0
print('boundaries',d1.dimensions(),d2.dimensions(),flush=True)
def cancel(A,B=None):
 n=0;maxentry=0
 while True:
  pivot=next(((i,j)for(i,j),x in A.dict().items()if abs(x)==1),None)
  if pivot is None:break
  i,j=pivot;p=A[i,j];rr=[r for r in range(A.nrows())if r!=i];cc=[c for c in range(A.ncols())if c!=j]
  if B is not None:
   assert sum((A[i,k]/p*B.row(k)for k in range(A.ncols())),vector(ZZ,B.ncols()))==0
   B=B.matrix_from_rows(cc)
  A=matrix(ZZ,len(rr),len(cc),lambda r,c:A[rr[r],cc[c]]-A[rr[r],j]*A[i,cc[c]]/p);n+=1
 return A,B,n
A,B,n=cancel(d1,d2);print('afterd1',A.dimensions(),B.dimensions(),n,flush=True);assert A.is_zero();C,_,m=cancel(B);print('afterd2',C.dimensions(),m,flush=True);assert C.is_zero()
enc=lambda M:dict(shape=list(M.dimensions()),entries=[[int(i),int(j),int(a)]for(i,j),a in sorted(M.dict().items())])
out=dict(schema='Theory395BuildingMorseAttachment-v1',test=25,counts=list(map(len,ns['cells'])),new_centers=[list(map(list,M.rows()))for M in ns['centers']],lattice_vertices=[list(map(list,ns['vertices'][k].rows()))for k in ns['keys']],edges=ns['cells'][1],chambers=ns['cells'][2],d1=enc(d1),d2=enc(d2),unit_cancellations=[n,m],H0_free=A.nrows(),H1_free=C.nrows(),H2_free=C.ncols(),torsion=[],proof='Actual latticeintersection boundaries areinteger andd1d2=0. Every recordedunitpivot cancellationis anintegral elementarybasis transformation and removal ofan acyclicrank1pair. The finalcomplex haszero differentials; no rationalkernel orrounding used.',guard='The base wasalreadyconnected; coefficientH0rank3 isnotthreecomponents. Thisnextadjacentstar hasactualnormalizedQ2lattices. Existinggnew maynotpreserve thisfiniteenlargement; generator-domain comparison remains separatelyrequired.',next='Compute actualfinite-star generator restrictions or enlarge to a stableunion, and compare the originalcomplex toricframing oneligiblefields.',automatic_promotions=0)
# Actual elementarygenerators preserve the changedcenterorbit; rebuildtheir literalchainmaps.
ns['ds']=[d1,d2]
oldsource=Path('campaign-code/theory394/integral-history/new_building_v1.py').read_text()
exec(oldsource[oldsource.index('def action(g):'):oldsource.index('out.update(new_lattice_vertex_count')],ns)
out['generator_chain_actions']=[[enc(M)for M in a[0]]for a in ns['acts']]
out['generator_relations']='[I+E12,I+4E23]=I+4E13, with centralcommutator; allthreechainlevelsverified onthe enlargedunion.'
out['guard']='The base wasalreadyconnected; coefficientH0rank3 isnotthreecomponents. Thisnextadjacentstar hasactualnormalizedQ2lattices andthethreeactualelementarygeneratoractions, notanidentifiedcomplexreductivetoricbundle.'
(D/'adjacent-valued-stars-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=int)+'\n')
