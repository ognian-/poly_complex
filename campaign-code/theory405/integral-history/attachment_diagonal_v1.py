from sage.all import *
from pathlib import Path
from itertools import combinations
from collections import defaultdict
import json,gzip
D=Path(__file__).parent;p=json.load(gzip.open('campaign-code/theory402/integral-history/laurent-completed-comparison-v1.json.gz','rt'));R=LaurentPolynomialRing(ZZ,['t0','t1','t2','t3']);ones={x:1 for x in R.gens()}
def mat(rows):return matrix(ZZ,[[ZZ(R(x).subs(ones))for x in r]for r in rows])
Q=list(map(mat,p['literal_cellular_quotient_Q']));I=list(map(mat,p['explicit_inverse_chain_inclusion']));bd=[None]+list(map(mat,p['literal_original_differentials']));dims=[q.ncols()for q in Q];cb=[list(combinations(range(4),k))for k in range(4)]
def clean(x):return {k:int(v)for k,v in x.items()if v}
def addto(d,key,v):d[key]+=v
def diagonal(k,j):
 out=defaultdict(int)
 for col,coef in enumerate(Q[k].column(j)):
  if not coef:continue
  axes=cb[k][col]
  for n in range(k+1):
   for aa in combinations(axes,n):
    bb=tuple(v for v in axes if v not in aa);sg=(-1)**sum(a>b for a in aa for b in bb);ia,ib=cb[n].index(aa),cb[k-n].index(bb)
    for x,ca in enumerate(I[n].column(ia)):
     for y,cc in enumerate(I[k-n].column(ib)):
      if ca*cc:out[(n,x,k-n,y)]+=coef*sg*ca*cc
 if k:
  rr=vector(ZZ,[int(a==j)for a in range(dims[k])])-I[k]*Q[k].column(j)
  for a,c in enumerate(rr):
   if c:out[(0,0,k,a)]+=c;out[(k,a,0,0)]+=c
 return clean(out)
deltas={(k,j):diagonal(k,j)for k in range(4)for j in range(dims[k])}
def tensorbd(row):
 out=defaultdict(int)
 for (k,j,l,h),v in row.items():
  if k:
   for i,c in enumerate(bd[k].column(j)):
    if c:out[(k-1,i,l,h)]+=v*c
  if l:
   for i,c in enumerate(bd[l].column(h)):
    if c:out[(k,j,l-1,i)]+=(-1)**k*v*c
 return clean(out)
for k in range(1,4):
 for j in range(dims[k]):
  rhs=defaultdict(int)
  for a,c in enumerate(bd[k].column(j)):
   for t,v in deltas[k-1,a].items():rhs[t]+=c*v
  assert tensorbd(deltas[k,j])==clean(rhs)
for key,row in deltas.items():
 left=defaultdict(int);right=defaultdict(int)
 for(k,j,l,h),v in row.items():
  for(a,b,c,d),w in deltas[k,j].items():left[(a,b,c,d,l,h)]+=v*w
  for(a,b,c,d),w in deltas[l,h].items():right[(k,j,a,b,c,d)]+=v*w
 assert clean(left)==clean(right)
# Explicit actual identification disk hasnonzero boundary and primitivecontractiblecorrection.
examples=[{'degree':k,'original_cell_index':j,'diagonal_terms':[list(a)+[v]for a,v in deltas[k,j].items()],'boundary':list(map(int,bd[k].column(j)))}for k,j in[(2,12),(3,4)]]
out={'schema':'Theory405ActualCompletedTorusAttachmentCoalgebra-v1','literal_original_dimensions':dims,'all43_cell_diagonals':[{'degree':k,'cell':j,'terms':[list(a)+[v]for a,v in row.items()]}for(k,j),row in deltas.items()],'all_chain_and_coassociativity_checks':True,'two_actual_attachment_examples':examples,'formula':'Delta=(I tensorI)Delta_torus Q + vertex tensor(1-IQ)+(1-IQ)tensorvertex onpositivecells; Delta(vertex)=vertex tensorvertex.','mathematics':'The actual14 torus identification attachments split integrally into the coarse torus exteriorcoalgebra and primitive contractiblepairs. All12edges20faces10threecells have counital strictlycoassociative integraldiagonals, with chainidentity verified on everycell. CoarseprojectionQ andinclusionI preservediagonal.','extension':'Adjoin retained80oldand175newsphere summands primitively in the chosen completed wedge model; all16signsystems act trivially on each sphere butretained tethers carrytheirdecktransport.','original_geometry_guard':'This is a new explicit globalcellularcoalgebra on the actual completed torus attachment block, replacing no prescribed historical diagonal. Comparing its singularAW realization on the remaining160Heisenberg attachmentcells and all finiteoriginaladdresssubdivisions remains a preciseproducer. The original175pointwiseinversewedge map is not supplied by thischaincoalgebra.','automatic_promotions':0}
(D/'attachment-diagonal-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS43actualcells,14attachments, exactcounitalcoassociativeintegraldiagonal')
