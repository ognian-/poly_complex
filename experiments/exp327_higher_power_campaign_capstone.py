#!/usr/bin/env python3
"""Work 312 clean reconstruction, publication, and read-only capstone gate."""
from pathlib import Path
import hashlib,subprocess,sys
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
from sage.all import GF,QQ,PolynomialRing,matrix
from apoly import higher_power_campaign_review as review
from apoly import higher_power_campaign_capstone as capstone

PARENT="9fbc872d12a51cbd8c18b796581212a3a0c1a600"
REVIEW_SOURCE="bca43784f56a419530d483e7079d87a53de146d1b7bd86a79e3f6044f7c9b1f1"
CAPSTONE_SOURCE="27bc6399f5bfd5c931ed33a91e648211f0d56215ee43cc9edd12fd4b56da9d9c"
PUBLICATIONS={"theory-19.md":"75d9ae34e82a66faeed0790a71e0b21b197b138adbc598fae85ff98ca37155a3",
 "theorem-ledger-19.json":"d9e3dd93f0d0c61b653fd0ecc612413226caabfcfb3fe185da786016211ebe62",
 "higher-degree-power-map-atlas.md":"b0138588c1ee89facaf9dd0a37e8b7d2d21b40177dffbc8073cdcf2d92bbb1d6"}
SCOPE={"apoly/higher_power_campaign_review.py","apoly/higher_power_campaign_capstone.py",
 "experiments/exp327_higher_power_campaign_capstone.py","theory-19.md","theorem-ledger-19.json",
 "higher-degree-power-map-atlas.md","work-312.md"}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

clean,comparison=review.self_check();assert clean.campaign_absent_before_seal and clean.failures==comparison.failures==0
checks=clean.checks+comparison.checks
R=PolynomialRing(QQ,names=("x","y"));x,y=R.gens()
for row in clean.degree_rows:
 assert (y**row.n-x).discriminant(y)==row.discriminant_coefficient*x**(row.n-1);checks+=1
 assert matrix(QQ,row.boundary_matrix).rank()==row.n-1;checks+=1
 if row.n>1:assert matrix(QQ,row.augmentation_matrix).det()==row.augmentation_determinant
 else:assert row.augmentation_determinant==1
 checks+=1
 assert matrix(QQ,row.source_d1)*matrix(QQ,row.source_d2)==0;checks+=1
T=PolynomialRing(QQ,names=("t","u"));t,u=T.gens()
for row in clean.tower_rows:
 J=matrix(T,[[-row.b*t**(row.b-1),1],[0,-row.a*u**(row.a-1)]])
 assert J.det().subs({u:t**row.b})==row.degree*t**(row.degree-1);checks+=1
 assert row.monodromy_order==row.degree;checks+=1
for row in clean.modular_rows:
 k=GF(row.characteristic);P=matrix(k,row.n,row.n,lambda i,j:int(i==(j+1)%row.n))
 assert (P-1).rank()==row.boundary_rank;checks+=1
 assert row.semisimple==(row.n%row.characteristic!=0);checks+=1
c=capstone.self_check();checks+=c.checks
assert sha("apoly/higher_power_campaign_review.py")==REVIEW_SOURCE
assert sha("apoly/higher_power_campaign_capstone.py")==CAPSTONE_SOURCE
for path,digest in PUBLICATIONS.items():assert sha(path)==digest;checks+=1
p=subprocess.run(("git","diff","--name-only",PARENT),cwd=ROOT,text=True,stdout=subprocess.PIPE)
changed=set(p.stdout.split())|set(subprocess.run(("git","ls-files","--others","--exclude-standard"),cwd=ROOT,text=True,stdout=subprocess.PIPE).stdout.split())
assert changed==SCOPE,changed^SCOPE;checks+=1
print(f"Work 312: {checks} passed, 0 failed")
