from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open('campaign-code/theory402/root/positive-retained-work2-output-v1.json'));M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);B=M[:,:81];W=diagonal_matrix(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)]);L=B.T*W*B;rows=[]
for r in p['changed_metrics']:
 E=matrix.zero(QQ,81)
 for g in r['partition']:
  for i in g:
   for j in g:E[i,j]=QQ(1)/len(g)
 C=L*E-E*L;assert C!=0;A=matrix(QQ,r['changed_generator']);assert A*E==E*A
 rows.append({'partition':r['partition'],'original_commutator_squared_HS':str(sum(x*x for x in C.list())),'changed_generator_commutes':True,'orthogonal_chain_extension_original_metric':'impossible: ifE1 isWselfadjoint and E1d0=d0E0, thenE0d0star=d0starE1, henceE0L0=L0E0, contradictingexactcommutator','changed_receiver':'ThepreviousnonlocalWnewrealizesA andmayadmitaconditionedchainextension;fullsixcupcoherence isnotprovedbycommutation.'})
out={'schema':'Theory404ActualDPPGradedOrthogonalExtensionGuard-v1','changed_receiver':'CurrentactualWork2 dualcubical3skeleton, withtheoriginalfourconditionalDPPpartitionsretained','rows':rows,'source_guard':'ConditionalDPPsourcefullrowrankandpositiveSchurkernel arefinitecoordinateconditions; neither constructs a selfadjointgradedchainprojector. The newnecessaryconditionusesactuald0 andactualW.','remaining':'Retainedconditionalfinehistoryandnonorthogonal/changedmetricextensions arestillavailable; originalnativefullstatecupclock remainspending.','automatic_promotions':0}
(D/'graded-partition-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS fouractualDPP gradedorthogonal obstructions')
