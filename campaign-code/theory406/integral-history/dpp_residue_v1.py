from sage.all import *
from pathlib import Path
import json,runpy
D=Path(__file__).parent;p=json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'));ns=runpy.run_path('campaign-code/theory403/root-cantor/integer_filter_v1.py');AA,q,h=ns['transition']();A=matrix(ZZ,AA);rows=[]
for n,r in enumerate(p['changed_metrics']):
 groups=r['partition'];co=matrix(ZZ,[[int(j in g)for j in range(81)]for g in groups]);T=co*A;found=None
 for b,g in enumerate(groups):
  for j in g:
   for k in g:
    if T.column(j)!=T.column(k):found=(b,j,k);break
   if found:break
  if found:break
 if found:
  b,j,k=found;d=T.column(j)-T.column(k);assert co.column(j)==co.column(k)
  rows.append({'partition_index':n,'group_sizes':list(map(len,groups)),'same_initial_coarse_block':b,'fine_vertices':[j,k],'next_coarse_counts_j':list(T.column(j)),'next_coarse_counts_k':list(T.column(k)),'denominator':q,'nonzero_next_law_difference':list(map(str,d/q)),'homotopy_state_loss':'E0delta_j=E0delta_k, butretainednextfinehistorycoarselaws differ. Rationalcochainhomotopy toidentitydoesnot restore conditional state information.'})
 else:rows.append({'partition_index':n,'group_sizes':list(map(len,groups)),'all_sameblock_next_coarse_columns_equal':True,'guard':'One-step lumpability checked only; nofullhistoryequivalence fromthisfact.'})
out={'schema':'Theory406ActualDPPIntegralStateBoundary-v1','rows':rows,'integral_obstruction':'An integernonnegative matrixpreservingbothrowandcolumnsum1 isapermutationmatrix: eachrowcontainsone1 andcolumnsum preventsduplicates. Ifidempotent it isidentity. Hence no nontrivialpositive integraluniform-state-preserving projection canextendtheactualnontrivialE0averages ontheoriginalintegerlattice.','coarse_integral_alternative':'Replicationi:Zblocks->Z81 andsumr:Z81->Zblocks satisfyri=diag(blocksizes). Dividebyblocksize onlyoverQ; retainingthisdiagonal isanintegraltransferpair, not anintegralretract.','remaining':'Changedcoefficientlattice/state ornonpositiveintegralalternatives, originalpointwisecup andphysicalfullconditionalhistoryremain. RationalE1chainhomotopy unchangedasinput.','automatic_promotions':0};(D/'dpp-integral-state-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
p=json.load(open('campaign-code/theory402/integral-history/marked-residue-extension-v1.json'));C=matrix(ZZ,p['compact_H3_action']);B=matrix(ZZ,p['residue_extension_block']);F=block_matrix([[C,matrix.zero(ZZ,4,80)],[B,identity_matrix(ZZ,80)]]);N=F-identity_matrix(ZZ,84);assert N*N==0
S,U,V=N.smith_form();diag=[int(abs(v))for v in S.diagonal()if v];r=len(diag);Wminus=matrix(ZZ,U.inverse()[:,:r]);Wzero=N.right_kernel_matrix().T;assert N*Wminus==0 and N*Wzero==0;assert Wminus.column_module().saturation()==Wminus.column_module();assert Wzero.column_module().saturation()==Wzero.column_module()
out={'schema':'Theory406Original84IntegralMonodromyFiltration-v1','rank_N':r,'nonzero_smith':diag,'saturated_Wminus_columns':list(map(list,Wminus.rows())),'Wzero_kernel_columns':list(map(list,Wzero.rows())),'image_index_in_saturation':prod(diag),'filtration':'0 subset sat(imN) subset kerN subsetZ84, preservedbyF; N givesrationalisomorphism betweenZ84/kerN andsat(imN), withtheexactintegerSmithfactors retained.','dual':'Useannihilators inHom(Z84,Z) fordualfiltration; evaluation isperfect ontheoriginalfull84lattice andNtranspose isthedualmap. Noindex-removingoverlattice isintroduced.','geometry_guard':'This isactualintegralmonodromyweightcandidate forN²0, not a geometricMHS/Hodgefiltration or nearbycyclecomparison. Saturationdoesnot makeimageequal; theSmithindex remains explicit.','remaining':'Actualgeometricfilteredperiodcomparison andoriginalstate/clock/cupmaps; nofiniteiteration splitting inferred.','automatic_promotions':0};(D/'residue-filtration-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS DPP statepairs',sum('fine_vertices'in r for r in rows),'residueSmith',diag)
