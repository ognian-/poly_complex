"""Exact maximal discardable trace submodule for the retained fullM81 action.
The category consists of quotients of the actual endpoint completion that
preserve the originalL2 forgetful map and descend every retained matrix unit.
"""
from sage.all import *
from pathlib import Path
from collections import defaultdict
import json,gzip
D=Path(__file__).parent;p=json.load(open('campaign-code/theory414/analytic/cable-labels-output-v1.json'));starts,ends,fib=[p[k]for k in ['edge_starts','edge_ends','outgoing_fibers']];ell=list(map(QQ,p['lengths']));rt=[QQ(x.sqrt())for x in ell];slot={j:(v,k)for v,js in enumerate(fib)for k,j in enumerate(js)}
blocks=defaultdict(lambda:zero_matrix(QQ,16,8));h00=[1,0,-3,2];h01=[0,0,3,-2];h10=[0,1,-2,1];h11=[0,0,-1,1]
flux=[[]for _ in range(81)]
for k in range(324):
 w,b=slot[k];flux[starts[k]].append((w,2*b,-1/rt[k]));flux[ends[k]].append((w,2*b+1,1/rt[k]))
for j in range(324):
 v,a=slot[j]
 for degree in range(4):
  blocks[v,v][4*a+degree,2*a]+=h00[degree];blocks[v,v][4*a+degree,2*a+1]+=h01[degree]
  for vertex,h in [(starts[j],h10),(ends[j],h11)]:
   for w,col,c in flux[vertex]:blocks[v,w][4*a+degree,col]-=rt[j]*ell[j]*h[degree]*c
rows=set();origins=[]
for (v,w),B in sorted(blocks.items()):
 A=B if v!=w else B-blocks[0,0]
 for k,row in enumerate(A.rows()):
  if row!=0:rows.add(tuple(row))
M=matrix(QQ,sorted(rows));W=M.right_kernel_matrix();rank=M.rank();assert rank+W.nrows()==8
# Compact rank certificate: selected original rows, with exact nonzero determinant when fullrank.
chosen=list(M.T.pivots());certificate=M.matrix_from_rows(chosen);assert certificate.rank()==rank
# Candidate discarded submodule C81tensorW satisfies every block condition, including diagonal equality.
for (v,w),B in blocks.items():assert (B if v!=w else B-blocks[0,0])*W.T==0
# Changed endpoint vector: unit vector excluded by one saved obstruction row.
w=vector(QQ,[1,-2,3,-4,5,-6,7,-8]);witness=next((i for i,r in enumerate(M.rows())if r*w),None);assert witness is not None
payload=dict(normalized_lift_blocks=[dict(row_vertex=v,col_vertex=w,entries=[[int(i),int(j),str(a)]for(i,j),a in B.dict().items()])for(v,w),B in sorted(blocks.items())],constraint_rows=[[str(a)for a in r]for r in M.rows()])
(D/'cable-action-quotient-matrices-v1.json.gz').write_bytes(gzip.compress(json.dumps(payload,separators=(',',':')).encode(),mtime=0))
out=dict(schema='Theory422CableActionOnlyQuotient-v1',status='PASS-EXACT-MAXIMAL-DISCARDABLE-SUBMODULE',automatic_promotions=0,root_adjudicated=False,receiver='Actual648endpointcompletion oforiginal324cable, fullretainedM81 actionR(A), originalL2forgetfulmap; onlylinearquotientsbyverticaltraces.',normalization='Coordinate y_(v,k,e)=sqrt(ell_j)t_(j,e), j=fib[v][k]; outputsqrt(ell_j)Q(t)_j(ell_j u). ThenT(A)=A tensorI8 andpi(A)=A tensorI16oncubicpolynomials.',constraint_row_count=M.nrows(),constraint_rank=rank,discardable_multiplicity=W.nrows(),max_discardable_dimension=81*W.nrows(),minimal_retained_vertical_dimension=648-81*W.nrows(),discardable_basis=[[str(a)for a in r]for r in W.rows()],rank_certificate_rows=[[str(a)for a in r]for r in certificate.rows()],rank_certificate_determinant=str(certificate.det())if rank==8 else None,changed_trace_vector=list(map(str,w)),changed_nonzero_constraint=str(M.row(witness)*w),proof='AverticalquotientNmustsatisfyT(A)NsubsetN and(QT(A)−pi(A)Q)N=0forallA, otherwiseR(A)doesnotdescendwhilepreservingforgetfulL2. EveryM81submoduleofC81tensorC8 isC81tensorW. WritingQas81by81blocksofshape16by8, equivarianceonNisequivalenttoQ_vw W=0forv≠w and(Q_vv−Q_00)W=0forallv. Thesavedmatrixstacksalltheseactualconstraints. Itsnullspaceisthemaximaldiscardablemultiplicityanditsrankcertificateisexact. Thisisaction-only: noassumptionthatall648tracecoordinatesmustremainobservable.',scope_guard='Minimality is amonglinearverticalquotients oftheactualcompletion preservingoriginalL2forgetfulmap andfullM81action. Itdoesnotclassifyarbitrarynonlinearcompletions,norchangeclock/state/energy automatically.',remaining='Originalphysicalclock/state/energy/generatoridentification andfullAF/projectivesourceactionremain; broadercompletionsbeyondthisquotientcategoryremainopen.')
(D/'cable-action-quotient-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS action-only quotient rank',rank,'discardable',81*W.nrows(),'retained',648-81*W.nrows())
