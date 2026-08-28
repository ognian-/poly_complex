#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import GF,QQ,identity_matrix,matrix,zero_matrix
from apoly import higher_power_symbolic_local_system as m
PARENT="0f8a9ea2000fa75d786cf3851fdd11a6def06647";SOURCE="d87183659795050212d31647ff5d605044f63374b79a857d843018fea04b882a";SCOPE={"apoly/higher_power_symbolic_local_system.py","experiments/exp322_higher_power_symbolic_local_system.py","work-307.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def finite_delta(base,n,size,images):
 I=identity_matrix(base,n);P=matrix(base,n,n,lambda i,j:int(i==images[j]));D=zero_matrix(base,n*size,n*size)
 if size==1:return P-I
 for s in range(size-1):D[s*n:(s+1)*n,s*n:(s+1)*n]=-I;D[s*n:(s+1)*n,(s+1)*n:(s+2)*n]=I
 D[(size-1)*n:size*n,0:n]=P;D[(size-1)*n:size*n,(size-1)*n:size*n]=-I
 return D
r=m.self_check();checks=0
for row in r.regular_rows+r.control_rows:
 for size in range(1,6):
  D=finite_delta(QQ,row.fiber_rank,size,row.permutation_images)
  assert D.rank()==row.fiber_rank*size-row.cycle_count;checks+=1
  assert (D.right_kernel().dimension(),D.left_kernel().dimension())==(row.h0_dimension,row.h1_dimension);checks+=1
for row in r.modular_rows:
 D=finite_delta(GF(row.characteristic),row.n,5,tuple((j+1)%row.n for j in range(row.n)))
 assert D.rank()==5*row.n-1;checks+=1
assert sha("apoly/higher_power_symbolic_local_system.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 307: {checks+10} passed, 0 failed")
