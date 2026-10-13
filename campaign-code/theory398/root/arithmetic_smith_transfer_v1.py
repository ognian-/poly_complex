"""Integral actual22/31 contraction, torsion, and coherent transfer of the120action."""
from pathlib import Path
import json,gzip
from hashlib import sha256
from sage.all import ZZ,matrix
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def enc(A):return [[int(v)for v in row]for row in A.rows()]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def mul(a,b):return tuple(v%5 for v in (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
def main():
 src='campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json';act='campaign-code/theory398/integral-history/sl2-full-augmented-cellular-action-v1.json'
 B=matrix(ZZ,json.loads((R/src).read_bytes())['augmentation_Fox_matrix']);A=json.loads((R/act).read_bytes());assert B==matrix(ZZ,A['relation_matrix'])
 S,U,V=B.smith_form();assert U*B*V==S;diag=list(S.diagonal());assert list(map(abs,diag))==[1]*19+[5,5,15]
 i1=U.inverse()[:,19:];p1=U[19:,:];i2=V[:,19:];p2=V.inverse()[19:,:];d=S[19:,19:]
 hs=matrix(ZZ,31,22,{(i,i):int(S[i,i])for i in range(19)});h=V*hs*U
 assert B*h==matrix.identity(ZZ,22)-i1*p1 and h*B==matrix.identity(ZZ,31)-i2*p2
 assert p1*i1==matrix.identity(ZZ,3) and p2*i2==matrix.identity(ZZ,12)
 assert B*i2==i1*d and p1*B==d*p2 and p2*h==0 and h*i1==0
 acts={tuple(a['g']):(matrix(ZZ,a['C1']),matrix(ZZ,a['C2']))for a in A['all120_actions']};gs=sorted(acts);index={g:i for i,g in enumerate(gs)};F={g:(p1*a*i1,p2*b*i2)for g,(a,b)in acts.items()}
 rows=[];H={};nonzero=0;defects=0
 for g in gs:
  a,b=acts[g];f1,f2=F[g];assert d*f2==f1*d
  for k in gs:
   K=p2*b*h*acts[k][0]*i1;H[g,k]=K;gk=mul(g,k);j1,j2=F[k];z1,z2=F[gk]
   assert f1*j1-z1==-d*K and f2*j2-z2==-K*d
   nonzero+=int(K!=0);defects+=int(f1*j1!=z1 or f2*j2!=z2)
   rows.append([index[g],index[k],enc(K)])
 # Every pair and all120actions ofeach ofthetwo group generators: exact ternary coherence.
 gens=[(1,1,0,1),(1,0,1,1)];coherence=0
 for g in gens:
  for k in gs:
   for l in gs:
    assert F[g][1]*H[k,l]-H[mul(g,k),l]+H[g,mul(k,l)]-H[g,k]*F[l][0]==0;coherence+=1
 ops=dict(schema='Theory398ArithmeticSmithTransferOperators-v1',d=enc(d),inclusion1=enc(i1),inclusion2=enc(i2),retraction1=enc(p1),retraction2=enc(p2),homotopy=enc(h),group_order=gs,transferred_actions=[dict(g=list(g),degree1=enc(F[g][0]),degree2=enc(F[g][1]))for g in gs],composition_homotopies=rows)
 op=D/'arithmetic-smith-transfer-operators-v1.json.gz';op.write_bytes(gzip.compress((json.dumps(ops,sort_keys=True,separators=(',',':'))+'\n').encode(),mtime=0))
 out=dict(schema='Theory398ActualArithmeticSmithTransfer-v1',automatic_promotions=0,inputs=[pin(src),pin(act)],original_shape=[22,31],contracted_unit_pairs=19,retained_differential=enc(d),retained_degrees=dict(C1=3,C2=12),torsion_orders=[5,5,15],free_H2_rank=9,integral_SDR_exact=True,transferred_group_actions=120,all_composition_identities=14400,nonzero_composition_homotopies=nonzero,nonzero_composition_defects=defects,ternary_coherence_checks=coherence,operators=pin(str(op.relative_to(R))),guards=['This uses the actual augmented integral cellular boundary and the supplied strict augmented action. Unaugmented group-ring Fox maps and nonabelian based maps remain separate.','The integral reduced differential is notzero. Reductionmod5 creates three extra H2directions; replacingthetorsioncomplexbyfieldhomology losesintegral information.','Transferred maps carry their explicit composition homotopies; a strict group action is not inferred when measured defects are nonzero.','No positivePF operator lift, recorderG4/G5cells or buildingboundarymap is supplied.'],native_composition=False,whole_parent_closed=False)
 (D/'arithmetic-smith-transfer-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS actual19unit contraction; all14400 action homotopies;28800 ternary identities;',nonzero,'nonzero H;',defects,'nonzero action defects',flush=True)
if __name__=='__main__':main()
