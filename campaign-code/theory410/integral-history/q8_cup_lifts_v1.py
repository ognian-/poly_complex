from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent;p=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'));G=sorted({r['left']for r in p['actual_Q8_pair_words']});mul=p['quotient_multiplication'];e=next(i for i in G if all(mul[i][j]==j and mul[j][i]==j for j in G));chars=[]
for row in product(range(2),repeat=8):
 ch=dict(zip(G,row))
 if ch[e]==0 and all(ch[mul[g][h]]==(ch[g]+ch[h])%2 for g in G for h in G):chars.append(ch)
assert len(chars)==4;non=[c for c in chars if any(c.values())];a,b=non[:2];rows=[]
for c in [a,b]:
 beta={(g,h):(c[g]+c[h]-c[mul[g][h]])//2 for g in G for h in G}
 for g,h,k in product(G,repeat=3):assert beta[h,k]-beta[mul[g][h],k]+beta[g,mul[h][k]]-beta[g,h]==0
 assert all(2*beta[g,h]==c[g]+c[h]-c[mul[g][h]]for g,h in product(G,repeat=2));rows.append({'character':[c[g]for g in G],'Bockstein_degree2':[[g,h,beta[g,h]]for g,h in product(G,repeat=2)if beta[g,h]],'twice_boundary_degree1':[c[g]for g in G]})
# Exact cup cocycles andtheactualdegree3doublefillersonall8^5barcells.
cups=[]
for i,j in product(range(2),repeat=2):
 c=[a,b][i];d=[a,b][j];bb=lambda g,h:(d[g]+d[h]-d[mul[g][h]])//2;aa=lambda g,h:(c[g]+c[h]-c[mul[g][h]])//2
 cup=lambda g,h,k,l:aa(g,h)*bb(k,l);filler=lambda g,h,k:c[g]*bb(h,k)
 for g,h,k,l in product(G,repeat=4):assert filler(h,k,l)-filler(mul[g][h],k,l)+filler(g,mul[h][k],l)-filler(g,h,mul[k][l])+filler(g,h,k)==2*cup(g,h,k,l)
 cups.append({'characters':[i,j],'nonzero_cup_values':[[g,h,k,l,cup(g,h,k,l)]for g,h,k,l in product(G,repeat=4)if cup(g,h,k,l)],'double_filler':'chi_i(g)*beta_j(h,k)'})
out={'schema':'Theory410ActualQ8BocksteinCupLifts-v1','actual_Q8_elements':G,'degree2_rows':rows,'degree4_cups':cups,'actual_group_inflation':'Pull all displayednormalizedbarcochains back alongtheactualG_Q8→Q8 quotient, retainedbyoriginalarithmeticextension. This is anactualcochainformula, not asectionchoice.','degree6_kernel_double':'For any normalizedcocycleu representing the alreadyfixedinflateddegree4quaternionperiodicityclass, beta_i cupu represents thetwoinflationkernelH6classes and2(beta_i cupu)=d(chi_i cupu). This provesa literalchainformula fortheir doublegiven u; itdoesnotprovideamissingnormalizedu table.','filtration_boundary':'In theactualH6filtration theinflated(C2)^2 is theKERNEL, notthequotient(C2)^2. TheseBocksteins thereforecannotselectbetweenthe twooldadditiveH6models. Aquotientrow2lift anditskernel-valueddouble arestillrequired.','new_hostile':'ConfusingtheactualinflationkernelwiththequotientC2generatorswouldfalselysplitH6. Explicitrowplacementrejectsthatshortcut.','remaining':'ActualfilteredquotientC2lift+double, normalizeddegree4u table, productsandoriginalsectioncellhomotopies; full120andweight11 separatelyguarded.','automatic_promotions':0};(D/'q8-cup-lifts-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualQ8twoBocksteins fourcupdoublefillers; filtrationkernel identified')
