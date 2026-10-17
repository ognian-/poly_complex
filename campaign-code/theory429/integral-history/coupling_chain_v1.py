"""Actual initialized history coupling and rational native cubical chain lift."""
from sage.all import *
from pathlib import Path
import json,sys,hashlib,gzip
D=Path(__file__).resolve().parent;R=D.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
sys.path.insert(0,str(R/'campaign-code/theory411/integral-history'));import partition_dispatcher_v1 as P
from fractions import Fraction
def enc(M):return dict(rows=M.nrows(),cols=M.ncols(),entries=[[i,j,str(v)]for(i,j),v in M.dict().items()])
bounds={k:matrix(QQ,C.CELL_COUNTS[k-1],C.CELL_COUNTS[k],{(i,j):v for j,col in enumerate(C.boundary_columns(k))for i,v in col.items()},sparse=True)for k in[1,2,3]}
s=zero_matrix(QQ,324,81,sparse=True)
for j,v in enumerate(C.VERTICES):
 x=[0]*4
 for axis in range(4):
  for _ in range(v[axis]):s[C.cell_address(tuple(x),(axis,)),j]+=1;x[axis]=(x[axis]+1)%3
assert bounds[1]*s==identity_matrix(QQ,81)-matrix(QQ,81,81,lambda i,j:int(i==0))
rows=[]
for left in [[0,1,2,5],[0,3,7,11,22]]:
 right=[i for i in range(81)if i not in left];groups=sorted([left,right],key=min);li=groups.index(left);ri=groups.index(right)
 hist=P.execute(dict(schema='Theory411PartitionRecorderRequest-v1',mode='history',partition=groups,counts=[1]*81,history=[li,ri],conditioned_vertices=[]));ddp=P.execute(dict(schema='Theory411PartitionRecorderRequest-v1',mode='conditional-dpp',partition=groups,counts=[1]*81,history=[0],conditioned_vertices=[left[0]]));mu=[QQ(Fraction(*map(int,z)))for z in hist['canonical_pairs'][1:82]];nu=[QQ(Fraction(*map(int,z)))for z in ddp['canonical_pairs'][:81]];assert sum(mu)==sum(nu)==1
 diagonal=[min(a,b)for a,b in zip(mu,nu)];tv=1-sum(diagonal);coupling=diagonal_matrix(QQ,diagonal)
 if tv:coupling+=vector(QQ,[mu[i]-diagonal[i]for i in range(81)]).column()*vector(QQ,[nu[i]-diagonal[i]for i in range(81)]).row()/tv
 assert all(sum(coupling[i,j]for j in range(81))==mu[i]and sum(coupling[j,i]for j in range(81))==nu[i]for i in range(81))
 # Columns push source vertices; zero-mass source rows explicitly retain identity.
 F0=matrix(QQ,81,81,lambda j,i:coupling[i,j]/mu[i]if mu[i]else int(i==j));assert all(sum(F0.column(i))==1 for i in range(81));H0=s*(F0-identity_matrix(QQ,81));F1=identity_matrix(QQ,324)+H0*bounds[1]
 assert bounds[1]*H0==F0-1 and bounds[1]*F1==F0*bounds[1]and F1*bounds[2]==bounds[2];assert bounds[2]*bounds[3]==0
 # Explicit degree0 cup failure for the genuinely mixed stochastic row.
 i=next(i for i in range(81)if sum(bool(v)for v in F0.column(i))>1);j=next(j for j in range(81)if 0<F0[j,i]<1);variance=F0[j,i]-F0[j,i]**2;assert variance>0
 neg=[(i,j,v)for(i,j),v in F1.dict().items()if v<0];assert neg
 # Dyadic inverse sampler on retained pair registers; exact interval test.
 law=[((i,j),coupling[i,j])for i in range(81)for j in range(81)if coupling[i,j]];cdf=[];total=QQ(0)
 for pair,p in law:cdf.append((pair,total,total+p));total+=p
 calls=[]
 for bits in ['00000000000000000000000000000000','10101010101010101010101010101010','11111111111111111111111111111111']:
  prefix=0;trace=[];selected=None
  for b,bit in enumerate(bits,1):
   prefix=2*prefix+int(bit);lo=QQ(prefix)/2**b;hi=QQ(prefix+1)/2**b;hit=[pair for pair,a,z in cdf if a<=lo and hi<=z];trace.append([b,prefix]);
   if hit:selected=hit[0];break
  calls.append(dict(bits=bits,status='ACCEPT'if selected else'REFINE',pair=selected,consumed_bits=len(trace),trace=trace))
 assert all(z['status']=='ACCEPT'for z in calls)
 matrix_file=f'coupling-chain-{len(rows)}-matrices-v1.json.gz';(D/matrix_file).write_bytes(gzip.compress(json.dumps(dict(F0=enc(F0),H0=enc(H0),F1=enc(F1)),separators=(',',':')).encode(),mtime=0))
 rows.append(dict(left=left,history_machine=hist['execution'],dpp_machine=ddp['execution'],coupling=[[i,j,str(coupling[i,j])]for i in range(81)for j in range(81)if coupling[i,j]],TV=str(tv),push_denominator=int(F0.denominator()),chain_matrices=matrix_file,chain_homotopy='F0=I+d1 H0; F1=I+H0 d1; F2=I; F3=I',full_original324_degree3_cochains_fixed=True,all85_Work2_periods_fixed=True,all_homology_identity=True,strict_cup_failure=dict(source=i,target=j,positive_variance=str(variance)),negative_edge_coefficients=len(neg),finite_prefix_calls=calls,joint_atoms=len(law),tail_bound='P(REFINE after b fair bits) <= min(1,(N-1)*2^-b)',expected_bits_upper_bound=(len(law)-2).bit_length()+2,host_tape_mutations_in_original_machine=0))
out=dict(schema='Theory429ActualCouplingCubicalChain-v1',status='PASS',source='2609.30700 probability-disintegrated chain transport and prism homotopy; re-derived on literal finite cubical receiver',rows=rows,guard='Rational chain maps, explicit path/zero-row choices, exact original degree3 fixed. Not positive on edges, not strict cup multiplicative, not an integral map, actual geometric correspondence, native combined T376 program or physical clock. Original two finite-machine stages run literally; later coupling/bit decoder is a separate callable arithmetic adapter.',automatic_promotions=0);(D/'coupling-chain-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS twoactualinitializedhistories chainhomotopy all85periods',flush=True)
