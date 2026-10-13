from pathlib import Path
from itertools import product
from sage.all import *
import json
D=Path(__file__).parent
s=Path('campaign-code/theory397/integral-history/sinteger_relators_v1.py').read_text().replace("s=Path(D/'sinteger_module_v1.py').read_text()","s=Path('campaign-code/theory397/integral-history/sinteger_module_v1.py').read_text()")
exec(s[:s.index('rows=[];exponents=')],globals())
K=K.row_module().basis_matrix();OK=OK.row_module().basis_matrix()
CW=matrix(ZZ,[K.row_module().coordinate_vector(cycle(w,perms,base,180))for w in HW]).transpose();VW=matrix(ZZ,[OK.row_module().coordinate_vector(cycle(w,op,obase,60))for w in GW]).transpose()
assert abs(CW.det())==abs(VW.det())==1
old=json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'));M=matrix(ZZ,old['augmentation_Fox_matrix']);assert block_diagonal_matrix(VW,VW)*M==J*CW
KH=M.right_kernel_matrix().transpose();F5=GF(5);K5=M.change_ring(F5).right_kernel_matrix().transpose();F3=GF(3);K3=M.change_ring(F3).right_kernel_matrix().transpose()
rows=[];index={g:i for i,g in enumerate(G5)};C0=diagonal_matrix(ZZ,[2,1]);ci=matrix(QQ,C0).inverse()
def acts(g):
 pe=[lookup[canon(mul(g,h,5),z)]for h,z in states];ge=matrix(ZZ,180,180,{(j,i):1 for i,j in enumerate(pe)});AE=matrix(ZZ,[K.row_module().coordinate_vector(ge*v)for v in K.rows()]).transpose();assert ge*K.row_module().basis_matrix().transpose()==K.row_module().basis_matrix().transpose()*AE
 def vact(g):
  pv=[oid[min(mul(mul(g,h,5),c,5)for c in cent)]for h in ostates];gv=matrix(ZZ,60,60,{(j,i):1 for i,j in enumerate(pv)});AV=matrix(ZZ,[OK.row_module().coordinate_vector(gv*v)for v in OK.rows()]).transpose();return AV
 gm=matrix(GF(5),2,2,g);dd=diagonal_matrix(GF(5),[2,1]);gg=tuple(map(int,(dd*gm*dd.inverse()).list()));AV=block_diagonal_matrix(vact(g),vact(gg));assert AV*J==J*AE
 C1=block_diagonal_matrix(VW,VW).inverse()*AV*block_diagonal_matrix(VW,VW);C2=CW.inverse()*AE*CW;assert C1*M==M*C2
 H2=KH.solve_right(C2*KH);assert all(x in ZZ for x in H2.list());assert KH*H2==C2*KH
 H25=K5.solve_right(C2.change_ring(F5)*K5);H23=K3.solve_right(C2.change_ring(F3)*K3)
 return C1,C2,H2,H25,H23
out=[acts(g)for g in G5];gen=[(1,2,0,1),(1,0,2,1)];checks=0
for g in G5:
 for h in gen:
  k=mul(g,h,5)
  for j in range(5):assert out[index[g]][j]*out[index[h]][j]==out[index[k]][j];checks+=1
enc=lambda m:[[int(v)for v in r]for r in m.rows()]
for g,mats in zip(G5,out):rows.append({'g':g,'C1':enc(mats[0]),'C2':enc(mats[1]),'H2_integral':enc(mats[2]),'H2_mod5':enc(mats[3]),'H2_mod3':enc(mats[4]),'H2_trace':int(mats[2].trace())})
# Decompose rational H2 by exact traces on every group element, retaining an integral marking.
fixed=matrix(QQ,0,9)
for g in gen:fixed=fixed.stack(out[index[g]][2]-identity_matrix(QQ,9))
# Character inner product measures rational/complex endomorphism dimension, not an irreducibility assertion by dimensions.
char_inner=sum(QQ(r['H2_trace'])**2 for r in rows)/120
(D/'sl2-full-augmented-cellular-action-v1.json').write_text(json.dumps(dict(schema='Theory398SL2LiteralAugmentedCellularAction-v1',actual_cells=[1,22,31],all120_actions=rows,group_law_generator_checks=checks,relation_matrix=enc(M),H2_integral_basis=enc(KH),H2_mod5_dimension=K5.ncols(),H2_mod3_dimension=K3.ncols(),rational_H2_fixed_dimension=9-fixed.rank(),H2_character_inner_product=str(char_inner),guard='This is a strict action on the actual augmented integral22/31 cellular chain complex in its literal free-generator/relator bases. It is not an unaugmented group-ring Fox action or a strict action by based nonabelian cellular selfmaps; those higher conjugation coherences remain separate.',automatic_promotions=0),indent=2)+'\n')
print('all120 integral actions',checks,'H2fixed',9-fixed.rank(),'characterinner',char_inner,'mod5',K5.ncols(),'mod3',K3.ncols(),flush=True)
