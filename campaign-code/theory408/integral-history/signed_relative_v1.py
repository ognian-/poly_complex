from sage.all import *
from pathlib import Path
import json,gzip
D=Path(__file__).parent;x=json.load(gzip.open('campaign-code/theory407/integral-history/signed-degree-six-v1.json.gz','rt'));r=next(v for v in x['rows']if v['internal_degree']==6)
def dec(z):
 M=matrix.zero(ZZ,*z['shape'])
 for i,j,v in z['entries']:M[i,j]=v
 return M
d1,d2,d3=map(dec,r['maps']);w=r['homology'][1]['torsion_witnesses'][0];z=vector(ZZ,w['cycle']);u=vector(ZZ,w['multiple_boundary_filler']);sg=1 if d2*u==2*z else-1;u*=sg;assert d2*u==2*z and d1*z==0
D2=d2.augment(z.column());D3=block_matrix([[d3,u.column()],[matrix.zero(ZZ,1,d3.ncols()),matrix(ZZ,[[-2]])]]);assert d1*D2==0 and D2*D3==0
hs=[]
for prev,nxt in[(d1,D2),(D2,D3),(D3,matrix.zero(ZZ,D3.ncols(),0))]:
 Z=prev.right_kernel_matrix().T;C=matrix(ZZ,Z.solve_right(nxt));S=C.smith_form()[0];tor=[int(abs(a))for a in S.diagonal()if abs(a)>1];free=Z.ncols()-C.rank();hs.append([int(free),tor]);assert not tor and not free
enc=lambda M:{'shape':list(M.dimensions()),'entries':[[int(i),int(j),int(v)]for(i,j),v in sorted(M.dict().items())]}
out={'schema':'Theory408SignedIntegralMoorePair-v1','internal_degree':6,'old_cycle':list(map(int,z)),'old_twice_boundary':list(map(int,u)),'new_d2':enc(D2),'new_d3':enc(D3),'new_H1_H2_H3':hs,'construction':'Addonefree2generator e withboundaryz, thenonefree3generator f withboundaryu-2e. Exactoldidentitydu=2z givesd²=0. Theprimitivecycle/separatorcertificate provesznotoldboundary.','relative_minimality':'A single2generatorwithboundaryz killsoldC2H1butcreatesfreeH2generatedbyu-2e; addingthe3generatorisnecessarytoavoidchangingH2. Twoaddedfreegeneratorsareminimalforthisrelativeacyclicrepair. Thisisnotaminimalglobalskewmodule resolution.','universal_geometry':'ThemapfromtheMoorechainpair(Z --2--> Z) sendsdegree1generator toz anddegree2generator tou. Itscone is thedisplayedrepair. AnactualmapofthispairintooriginalV/Kchainsstillrequiresgeometricattachingmaps; chainrealizabilitydoesnotproducecupcompatibility.','hostile':'Inverting2woulderaseexactorder2andmakehalf-uavailable; thisisforbiddenoverZ. Addingonlye falselyclaimsacyclicity becauseH2becomesZ.','remaining':'Module-wideleftmultiplicationcompatibilityofthenewgenerators, minimalglobalresolution andactualgeometriccell/cupmap fororiginalsignedsystems.','automatic_promotions':0}
(D/'signed-relative-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS integralrelativeMoorepair exact H1,H2,H3=0')
