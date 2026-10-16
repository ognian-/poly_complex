"""Actual373vertex nonlocal clopen kernel to actualP²(Q2) boundary for fourcompactactions.
No added noncompactgenerator; no originalPF identification.
"""
from sage.all import *
from pathlib import Path
from itertools import product
from collections import Counter,defaultdict
import json,gzip
D=Path(__file__).parent;p=json.load(gzip.open('campaign-code/theory403/integral-history/building-coefficient-extension-v1.json.gz','rt'));Bs=[matrix(QQ,b)for b in p['full_lattice_vertices']];N=64
# Unique normalizedprimitiveprojectivevectors overZ/64: firstunitcoordinate1, precedingcoordinates even.
C=[]
for j in range(3):
 for a in product(*[range(0,N,2)if i<j else[1]if i==j else range(N)for i in range(3)]):C.append(a)
C=sorted(C);ci={v:i for i,v in enumerate(C)};assert len(C)==7168
mods=[]
for B in Bs:
 Bi=B.inverse();den=lcm(x.denominator()for x in Bi.list());assert N%den==0;mods.append((int(den),[[int(den*x)for x in r]for r in Bi.rows()]))
rows=[];supports=[[]for B in Bs]
for n,v in enumerate(C):
 r=tuple(j for j,(den,A)in enumerate(mods)if all(sum(a*x for a,x in zip(rr,v))%den==0 for rr in A));assert r
 rows.append(r)
 for j in r:supports[j].append(n)
print('actualclopen incidence',len(C),len(Bs),'distinctrows',len(set(rows)),flush=True)
def canon(v):
 j=next(i for i,x in enumerate(v)if x%2);a=pow(v[j],-1,N);return tuple(a*x%N for x in v)
G=[[[1,1,0],[0,1,0],[0,0,1]],[[1,-1,0],[0,1,0],[0,0,1]],[[1,0,0],[1,1,0],[0,0,1]],[[1,0,0],[-1,1,0],[0,0,1]]];checks=[]
for a,A in enumerate(G):
 perm={r['source']:r['target']for r in p['four_coefficient_actions'][a][0]}
 for n,v in enumerate(C):
  q=ci[canon(tuple(sum(c*x for c,x in zip(r,v))for r in A))];assert tuple(sorted(perm[j]for j in rows[n]))==rows[q]
 checks.append(dict(generator=a,boundary_cylinders=len(C),exact_kernel_equivariance=True))
# PositiveMarkovoperatorP f(x)=sum_{L:x inU_L}f(L)/N(x), actualboundarymeasure uniformonlevel6.
counts=Counter(rows);rho=vector(QQ,[0]*len(Bs))
for r,num in counts.items():
 for j in r:rho[j]+=QQ(num)/(len(C)*len(r))
assert sum(rho)==1 and all(x>0 for x in rho)
for a in range(4):
 perm=[r['target']for r in p['four_coefficient_actions'][a][0]];assert all(rho[perm[j]]==rho[j]for j in range(len(Bs)))
patterns=sorted(counts);M=matrix(QQ,len(patterns),len(Bs),{(i,j):QQ(1)/len(r)for i,r in enumerate(patterns)for j in r});rk=M.rank();print('rank',rk,flush=True)
f=vector(QQ,[j%11-5 for j in range(len(Bs))]);vals=M*f;lhs=sum(QQ(counts[r])*vals[i]**2/len(C)for i,r in enumerate(patterns));rhs=sum(rho[j]*f[j]**2for j in range(len(Bs)));assert lhs<=rhs
# Wrong geometricsupport rule: eachsingleton isnotopen inboundary; usingsevenlevel1cells missesactualdepth6distinctions.
coarse={}
for n,v in enumerate(C):
 c=canon(tuple(x%2 for x in v));coarse.setdefault(c,set()).add(rows[n])
assert any(len(z)>1 for z in coarse.values())
# Unregistereddiag2notincluded; outputexplicitlykeepsitsknowncompressionobstructionseparate.
(D/'building-boundary-kernel-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(cylinders=C,incidence_rows=rows,source_state=list(map(str,rho))),default=int).encode(),mtime=0))
out=dict(schema='Theory423ActualBuildingBoundaryMarkovKernel-v1',status='PASS-ACTUAL-FOUR-ACTION-EQUIVARIANT-CP-KERNEL',automatic_promotions=0,root_adjudicated=False,source_vertex_count=len(Bs),boundary_cylinder_count=len(C),distinct_incidence_patterns=len(patterns),operator_rank=int(rk),source_state=list(map(str,rho)),all_four_exact_checks=checks,formula='U_L={[v]∈P²(Q2):primitivev∈L}; P f([v])=sum_(L:v∈L)f(L)/N(v). N(v)>0 sinceZ2³is included.',complete_positivity='DomaincommutativeC^373; pointwisepositiveunitalkernel iscompletelypositive. rho_L=integral1_UL/N dmu, soPpreservesrho→mu. Jensen givesL2contraction.',changed_vector_L2_squared=[str(lhs),str(rhs)],exact_generator_intertwining='P(sum_a(Pa−I))=(sum_a(Ua−I))P onthefourregisteredcompactSL2(Z2)actions',depth1_cannot_replace_depth6=True,scope='Actualfinite373rank1quotient andactualboundaryclopenfunctions, fourregisteredcompactactions only; thisisnonlocalpositivekernel not aninjectivefullrank3coefficienttransport.',remaining='OriginalPFstate/energy/domain/clock,M6/M81/M162andrank3fullcoefficients remain. Additionalnoncompactdiag2requiresnewsourceaction/carrierandfailsnaivefiniteprojection; noSL3/wholebuildingclaim.')
(D/'building-boundary-kernel-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS boundaryCPkernel rank',rk,'exact4actions state andJensen',flush=True)
