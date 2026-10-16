from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;sd=json.load(open('campaign-code/theory426/geometry/as3-precision98-output-v1.json'));td=json.load(open('campaign-code/theory425/geometry/high-precision-FV-output-v1.json'))['rows'];maps=json.load(open('campaign-code/theory426/geometry/crystalline-selection-output-v1.json'))['rows'];Qs=matrix(QQ,sd['cup']);rows=[]
# The first3 forms are holomorphic on the proper lift: end orders4,1,0; the remaining three have poles.
end=json.load(open('campaign-code/theory417/integral/as3-polar-basis-v1.json'));assert all(not end['principal_parts'][i]for i in range(3))and all(end['principal_parts'][i]for i in range(3,6))
assert Qs.matrix_from_rows_and_columns(range(3),range(3))==0
for i,row in enumerate(maps):
 target=row['target'];d=4 if target=='A5'else 6;g=d//2;N=row['extension_degree'];R=PolynomialRing(ZZ,'x');mod=R(row['field_modulus']);K=Qq(ZZ(3)**N,prec=98,names='a',modulus=mod);a=K.gen();Q=Qp(3,prec=98)
 def element(x):return sum((K(ZZ(c))*a**j for j,c in enumerate(x['coefficients'])),K(0)).add_bigoh(x['absolute_precision'])
 def summary(x):
  return dict(valuation=int(x.valuation())if x else None,precision=int(x.precision_absolute()),coefficients=list(map(str,[ZZ(c.lift())for c in x.polynomial()])))
 assert td[i]['cup']=='-2J';targetcup=-2*block_matrix(K,[[zero_matrix(K,g),identity_matrix(K,g)],[-identity_matrix(K,g),zero_matrix(K,g)]]);sourcecup=Qs.change_ring(K)
 checks=[]
 for selected in row['selected']:
  Y=matrix(K,[[element(x)for x in rr]for rr in selected['matrix']]);block=Y[g:,:3];nz=[(j,k,x)for j in range(block.nrows())for k in range(block.ncols())if(x:=block[j,k])]
  assert nz;w=min(nz,key=lambda z:z[2].valuation());assert w[2].valuation()<w[2].precision_absolute()
  pull=Y.T*targetcup*Y
  if d==6:
   ij=next((j,k)for j in range(6)for k in range(6)if sourcecup[j,k]);lam=pull[ij[0],ij[1]]/sourcecup[ij[0],ij[1]];defect=pull-lam*sourcecup;dnz=[(j,k,x)for j in range(6)for k in range(6)if(x:=defect[j,k])];pw=min(dnz,key=lambda z:z[2].valuation());assert pw[2].valuation()<pw[2].precision_absolute();pol=dict(scalar_test_entry=list(ij),candidate_scalar=summary(lam),non_similitude_witness=dict(row=pw[0],column=pw[1],value=summary(pw[2])))
  else:pol=dict(full_source_similitude_impossible_by_rank=True,quotient_polarization_not_decided=True)
  checks.append(dict(c_perturbation=selected['c_perturbation'],Hodge_filtered=False,Hodge_witness=dict(target_nonholomorphic_row=g+w[0],source_holomorphic_column=w[1],value=summary(w[2])),polarization=pol))
 rows.append(dict(target=target,source_Fil1_basis=[0,1,2],target_Fil1_basis=list(range(g)),checks=checks))
# Exact mod3 Hodge check, distinct from characteristic-zero lifted-filtered compatibility.
F=matrix(GF(3),sd['F']);ker=F.right_kernel();Fil=span(GF(3),[vector(GF(3),[int(i==j)for i in range(6)])for j in range(3)])
# On ordinary or nonordinary curves mod-p first Frobenius kernel equals Hodge filtration for crystalline modp.
assert ker==Fil
out=dict(schema='Theory427LiteralFilteredCrystallineComparison-v1',status='PASS-BOUNDED-OBSTRUCTION',rows=rows,source_Hodge_F_equals_kernel_mod3=True,source_Fil1_is_Lagrangian=True,proof='Actual lift forms0,1,2 have no pole at the unique end and span all three holomorphic differentials. The named target hyperelliptic lift has holomorphic firstg forms. Each selected crystalline map has a certified nonzero lower-left block below precision, so it is not filtered for these actual lifts. For J7 the pulled-back cup is not a scalar multiple of the source cup, certified by a nonzero entry. These are exact nonvanishing conclusions from finite precision.',guard='Rejects these four selected maps for these proper lifts and cup conventions; does not obstruct all crystalline maps, other lifts or rational algebraic correspondences. Original95 and singular PD/Nygaard receiver comparison remain absent.',automatic_promotions=0,root_adjudicated=False)
(D/'filtered-crystal-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS filtered obstruction four maps')
