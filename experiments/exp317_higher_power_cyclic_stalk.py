#!/usr/bin/env python3
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import GF,QQ,matrix,vector
from apoly import higher_power_cyclic_stalk as m
PARENT="ee0d54050d456a9ae95349e5b533eef3d7590ed1";SOURCE="4e2e058f0fcc84d9b09da4f5a1cab0f9ae68f524e76ee10402bb34fbd453b9a9";SCOPE={"apoly/higher_power_cyclic_stalk.py","experiments/exp317_higher_power_cyclic_stalk.py","work-302.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
r=m.self_check();checks=0
for row in r.cyclic_rows:
 d=matrix(QQ,row.differential);eta=vector(QQ,row.eta);eps=vector(QQ,row.epsilon)
 assert d.rank()==row.n-1 and d*eta==0 and eps*d==0;checks+=3
 assert d.column_space()==matrix(QQ,[list(eps)]).right_kernel();checks+=1
for row in r.modular_rows:
 base=GF(row.characteristic);d=matrix(base,m.boundary(row.n));one=vector(base,[1]*row.n)
 assert (d.right_kernel().dimension(),d.left_kernel().dimension())==(1,1);checks+=1
 assert (sum(one)==0)==row.wild;checks+=1
for row in r.controls:
 d=matrix(QQ,m.permutation_matrix(row.permutation_images))-1
 assert (d.rank(),d.right_kernel().dimension(),d.left_kernel().dimension())==(row.rank,row.kernel_dimension,row.cokernel_dimension);checks+=1
assert sha("apoly/higher_power_cyclic_stalk.py")==SOURCE
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE);changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split());assert changed==SCOPE,changed^SCOPE
print(f"Work 302: {checks+8} passed, 0 failed")
