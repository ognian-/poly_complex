from pathlib import Path
from itertools import combinations,product
from sage.all import *
import json
D=Path(__file__).parent;axes=list(range(4));triples=list(combinations(axes,3));pairs=list(combinations(axes,2));maps={};sections={}
for degree,basis in[(1,[(i,)for i in axes]),(2,pairs)]:
 cols=[]
 for v in range(80):
  cols += [[0]*len(basis)]*2
 for tri in triples:
  for b in combinations(tri,degree):cols.append([int(a==b)for a in basis])
 M=matrix(ZZ,cols).transpose();S=matrix.zero(ZZ,M.ncols(),M.nrows())
 for i in range(M.nrows()):j=next(j for j in range(M.ncols())if M.column(j)==vector(ZZ,[int(k==i)for k in range(M.nrows())]));S[j,i]=1
 assert M*S==identity_matrix(ZZ,M.nrows());maps[degree]=M;sections[degree]=S
# All target exterior products commute with the actual torus-component pullback. N factors receive zero H1/H2.
def wedge(a,b):
 if set(a)&set(b):return 0,()
 sg=(-1)**sum(x>y for x in a for y in b);return sg,tuple(sorted(a+b))
checks=0
for a in [(i,)for i in axes]:
 for b in pairs:
  sg,c=wedge(a,b)
  for tri in triples:
   lhs=sg if sg and set(c)<=set(tri)else 0;rhs=sg if set(a)<=set(tri)and set(b)<=set(tri)else 0;assert lhs==rhs;checks+=1
enc=lambda M:[list(map(int,r))for r in M.rows()]
out=dict(schema='Theory397ConnectedFullGradedHeisenbergCorrespondence-v1',tests=[2,3,37,38,39],actual_domain='Join the84components (80orientedHeisenbergN and4coordinateT3) by83intervals along a tree. Send the connecting tree to a point ofX, and use the existing actual degreeone N->S3->punctureboundary maps plus coordinateT3inclusions.',domain_graded_ranks=[1,172,172,84],target_graded_ranks=[1,4,6,84],H1_map=enc(maps[1]),H2_map=enc(maps[2]),H3_map='I84 in the original80residue+4torus basis',integral_sections={k:enc(v)for k,v in sections.items()},kernel_ranks=[0,168,166,0],cup_checks=checks,proof='Joining components along a tree changesH0toZ and leavespositivehomology unchanged. Collapsecomponents havezero positive lower-degree maps; everytargetaxisandaxis-pair occurs inat leastonecoordinateT3. The displayedintegralsections thereforeprove split surjectivity onH1,H2. AllH3marks are theinput identity. Naturality gives the fullcuphomomorphism, whose generator testsareexplicit.',variance='Actual continuous mapY->X->U. The newdomainisconnectedandthefullgradedmapsarenowconstructed; itisnotagradedisomorphism, since the172-dimensionalH1/H2kernel remains.',Heisenberg_secondary='EachN Massey class remainsanactualdomainclass. ItisnotpulledbackfromoriginalH1 because thedomainNcomponentsreceivezeroH1pullback. Joiningthecomponentsdoesnotchange this obstruction.',next='Seek a controlled relativecell/surgery realization ofthe168and166kernels if a graded equivalence is required; it must preserve84topclasses and originalpi1attachingdata, not merely cancelabeliangroups.',automatic_promotions=0)
(D/'connected-graded-correspondence-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('fullconnectedgradedmap kernels',[0,168,166,0],flush=True)
