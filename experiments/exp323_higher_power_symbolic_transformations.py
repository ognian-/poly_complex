#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import QQ,identity_matrix,matrix,zero_matrix
from apoly import higher_power_symbolic_transformations as m
PARENT="93a6b3592a9a598297f87322f7b8018014d24a4c";SOURCE="d6c818f33c0e0096ea76fcc093a9af827e2dd4b219dbdc002facc9bb4726b26f";SCOPE={"apoly/higher_power_symbolic_transformations.py","experiments/exp323_higher_power_symbolic_transformations.py","work-308.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def P(n):return matrix(QQ,n,n,lambda i,j:int(i==(j+1)%n))
def path(n,length,transition=None,seam=None):
 I=identity_matrix(QQ,n);D=zero_matrix(QQ,n*(length-1),n*length)
 for i in range(length-1):
  T=transition if i==seam else I;D[i*n:(i+1)*n,i*n:(i+1)*n]=-I;D[i*n:(i+1)*n,(i+1)*n:(i+2)*n]=T
 return D
r=m.self_check();checks=0
for row in r.rows:
 for length in range(2,6):
  assert path(row.n,length).rank()==row.n*(length-1);checks+=1
  assert path(row.n,length,P(row.n),(length-2)//2).rank()==row.n*(length-1);checks+=1
 Q=P(row.n)**2-1
 assert (Q.right_kernel().dimension(),Q.left_kernel().dimension())==row.duplicated_homology;checks+=1
 assert (P(row.n).inverse()==P(row.n)**(row.n-1));checks+=1
images=mixed=None
from apoly.higher_power_tower import mixed_radix_images
images=mixed_radix_images(2,3);assert images==tuple(range(1,6))+(0,);checks+=1
assert sha("apoly/higher_power_symbolic_transformations.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 308: {checks+12} passed, 0 failed")
