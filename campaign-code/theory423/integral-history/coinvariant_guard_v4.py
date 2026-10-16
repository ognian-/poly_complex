"""Actual integralcoinvariants versus rationalaveraging onQ8 andbuildingreceivers."""
from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;m=json.load(open('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'));rho={int(k):matrix(ZZ,matrix(ZZ,v).inverse().T) for k,v in m['right_representation'].items()};Gs=list(rho.values());I=identity_matrix(ZZ,8);Cfull=block_matrix([[A-I for A in Gs]]);SF,UF,VF=Cfull.smith_form();fullsmith=[abs(int(a))for a in SF.diagonal()];C=rho[m['original_central_minus1_label']]-I;S,U,V=C.smith_form();inv=[abs(int(a))for a in S.diagonal()];assert all(a>0for a in inv);N=sum(Gs,zero_matrix(ZZ,8));assert N==0
T=U.inverse();tors=[]
for j,a in enumerate(inv):
 if a>1:
  x=T.column(j);functional=U.row(j);assert functional*x==1 and all(v%a==0for v in functional*C);fill=V.column(j);signed=S[j,j];assert C*fill==signed*x
  tors.append(dict(order=a,original_integral_vector=list(map(int,x)),detecting_covector_mod_order=list(map(int,functional)),multiple_relation_coefficients=list(map(int,fill)),signed_smith=int(signed)))
assert tors
fulltors=[]
for j,a in enumerate(fullsmith):
 if a>1:
  x=UF.inverse().column(j);fun=UF.row(j);fill=VF.column(j);assert fun*x==1 and all(b%a==0 for b in fun*Cfull) and Cfull*fill==SF[j,j]*x
  fulltors.append(dict(order=a,cycle=list(map(int,x)),functional=list(map(int,fun)),filler=list(map(int,fill))))
p=json.load(gzip.open('campaign-code/theory403/integral-history/building-coefficient-extension-v1.json.gz','rt'));n=len(p['full_lattice_vertices']);perms=[[r['target']for r in a[0]]for a in p['four_coefficient_actions']];todo=set(range(n));orbits=[]
while todo:
 seen={min(todo)};front=list(seen)
 while front:
  i=front.pop()
  for P in perms:
   if P[i]not in seen:seen.add(P[i]);front.append(P[i])
 orbits.append(sorted(seen));todo-=seen
nontriv=next(o for o in orbits if len(o)>1);projected={j:str(QQ(1)/len(nontriv))for j in nontriv};assert QQ(1)/len(nontriv)not in ZZ
out=dict(schema='Theory423ActualCoinvariantNormGuard-v1',status='PASS-INTEGRAL-LOSS-SEPARATED',automatic_promotions=0,root_adjudicated=False,Q8={'module':'Originalmarkedrank8contragredientNSmodule restricted toactualcentralC2 subgroup','full_Q8_coinvariant_smith':fullsmith,'full_Q8_torsion_witnesses':fulltors,'full_Q8_coinvariants_zero':all(a==1 for a in fullsmith),'relation_matrix_shape':list(C.dimensions()),'smith_factors':inv,'coinvariant_free_rank':0,'torsion_witnesses':tors,'rational_Reynolds_operator':'zero','integer_norm_operator':'zero forbothfullQ8andcentralC2','meaning':'Everyrationalclassaverageszero butdisplayedintegralclasses surviveincoinvariants; vanishingrationalprojection cannotcertifyan integralrelation/filling.'},building={'module':'Actual373vertexpermutationquotient forfourregisteredactions','orbits':orbits,'coinvariants':'Z^'+str(len(orbits)),'coinvariant_torsion':[],'nonintegral_Reynolds_example_source':nontriv[0],'Reynolds_image':projected,'invariant_to_coinvariant_lattice_index':str(prod(len(o)for o in orbits)),'norm_interpretation':'The map invariants→coinvariants sends each orbit-sum to orbit-size times the class of a vertex. Displayedindex is product orbit-sizes. The unnormalizedglobalgroupnorm has extra stabilizerfactors and isnot computed.'},proof='ForactualcentralC2subgroup, S=UCV, androwU_j mod|Sjj| annihilatesallrelationsbutpairs1withthecycle. Forbuilding, differencesalongfouractionedges span allwithin-orbitdifferences, givingfreecoinvariants; normalizedaveraging hascoeff1/orbitsize andneednotpreserveZlattice.',hostiles=['RejectrationalReynoldszeroasproofintegralclasszero','Rejecttorsionfreecoinvariantsassufficientforintegralaveraging'],remaining='Actualglobalmarking descent/saturationand chain-leveloriginalcomparison still required; these twoindependent obstructions applyonlytotheboundmodules.')
(D/'coinvariant-guard-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS centralC2Smith',inv,'buildingorbits',len(orbits),'nonintegralorbit',len(nontriv),flush=True)
