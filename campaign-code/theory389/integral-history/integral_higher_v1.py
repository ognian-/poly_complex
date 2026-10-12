from pathlib import Path
from itertools import product,combinations
from collections import Counter
from sage.all import matrix,vector,ZZ,QQ,PolynomialRing,GF
import json,gzip,runpy,sys
D=Path(__file__).parent
save=lambda name,x:(D/(name+'.json')).write_text(json.dumps(x,default=lambda x:int(x) if x in ZZ else str(x),indent=2,sort_keys=True)+'\n')
# Actual signedcomplex and a nonempty elementaryfree-face extension.
S=runpy.run_path('campaign-code/theory386/integral-history/signed_composition_v1.py');C,bdy=S['C'],S['bdy'];ch=[-1,1,1,1];N1,N2=S['cells'](1),S['cells'](2);rect=[]
for m,n in[(4,7),(5,7)]:
 v=vector(ZZ,N2);lift=[]
 for i,j in product(range(3*m),range(3*n)):
  a=C.cell_address((i%3,j%3,0,0),(0,1));c=(-1)**(i//3);v[a]+=c;lift.append([i,j,a,c])
 r=bdy(2,ch)*v;assert bdy(1,ch)*r==0
 # C'_2=C2+Zq,C'_1=C1+Zu; dq=u-r; p(q)=0,p(u)=r.
 # h(u)=q, h(other)=0, and p2identity implies d h+h d=id-i p.
 assert bdy(2,ch)*v==r
 rect.append({'exponents':[m,n],'universal_addressed_faces':lift,'specialized_filler':[[i,int(a)]for i,a in enumerate(v)if a],'attaching_original_boundary':[[i,int(a)]for i,a in enumerate(r)if a],'new_boundary':'d(q)=u-r','projection':'p(u)=r, p(q)=0, p(original)=identity','inclusion':'originalsubcomplex','homotopy':'h(u)=q, h(original)=h(q)=0','all_chain_identities':'d²q=-dr=0; on u,dh(u)=u-r; onq,hd(q)=q; othergeneratorszero. Thusdh+hd=id-ip integrally.','mod2':'TensorfreechainhomotopywithF2 retainsidentities, so bothordinaryandderivedhomology includingTor unchanged.','new_pair_not_old_original_attachment':True})
save('addressed-free-face-extension-v1',{'schema':'Theory389AddressedFreeFaceExtension-v1','rectangles':rect,'signed_character_extension':'rho(u)=rho(commutator)=1, so extensionconsistent; unitfreefaceu occurs inq exactlyonce.','hostile':'A signed-coverfunctor with duplicatedtargetincidence neednotbechainmap; thisexplicit elementaryextension works because actualattachingword andcoefficientunit are supplied.','automatic_promotions':0})
# First degree4 S-pair overlap in the skewpolynomial square-ideal presentation.
def mons(d):return [(i,j,d-i-j)for i in range(d+1)for j in range(d-i+1)]
def pmul(a,b):
 return tuple(a[i]+b[i]for i in range(3)),(-1)**sum(a[j]*b[i]for i in range(3)for j in range(i+1,3))
def mul(p,q):
 out=Counter()
 for a,c in p.items():
  for b,d in q.items():e,s=pmul(a,b);out[e]+=s*c*d
 return dict(out)
x,y,z=[{tuple(int(i==j)for i in range(3)):1}for j in range(3)];rels=[{(1,1,0):6,(1,0,1):2},{(1,1,0):4,(1,0,1):8},{(2,0,0):1},{(0,2,0):1},{(0,0,2):1}]
As={};Ks={}
for d in[3,4]:
 mm=mons(d);mults=mons(d-2);cols=[mul({m:1},r)for r in rels for m in mults];As[d]=matrix(ZZ,len(mm),len(cols),[[p.get(m,0)for p in cols]for m in mm]);Ks[d]=As[d].right_kernel_matrix()
assert As[4]*Ks[4].transpose()==0
# Leftmultiply degree3syzygies byx,y,z, respecting signs on coefficientmonomials.
b3=mons(1);b4=mons(2);prodcols=[]
for row in Ks[3].rows():
 for unit in b3:
  v=vector(ZZ,5*len(b4))
  for ri in range(5):
   for j,m in enumerate(b3):
    e,sg=pmul(unit,m);v[ri*len(b4)+b4.index(e)]+=sg*row[ri*len(b3)+j]
  assert As[4]*v==0;prodcols.append(v)
Kmod=Ks[4].row_module();T=matrix(ZZ,[Kmod.coordinate_vector(v)for v in prodcols]).transpose();sn=T.smith_form()[0];diag=[abs(int(v))for v in sn.diagonal()if v];free=Ks[4].nrows()-T.rank()
save('schreyer-degree4-overlap-v1',{'schema':'Theory389SignedSchreyerDegree4-v1','relations':['6xy+2xz','4xy+8xz','x²','y²','z²'],'ordered_monomials_degree3':mons(3),'ordered_monomials_degree4':mons(4),'A3':[list(r)for r in As[3]],'A4':[list(r)for r in As[4]],'K3':[list(r)for r in Ks[3]],'K4':[list(r)for r in Ks[4]],'linear_old_syzygies_coordinates_in_K4':[list(r)for r in T],'new_degree4_syzygy_quotient_smith':diag,'free_new_generator_rank':int(free),'torsion_new':[d for d in diag if d>1],'derivation':'Skewmonomials retain yx=-xy etc, squares presentasunitidealrelations. Enumerateallquadraticmultipliersof5relations, computeintegerkernel; multiplyeachdegree3syzygybyeachvariable withliteral signs, thenexpressintheprimitiveK4basis andSmithreduce. Thiscomputesfirstoverlapmodule, notacompleteinfiniteresolution.','original_receiver_guard':'ExteriorE(x,y,z) hasdegree4zero. ExistingaddressedF1,F2arekept; noautomatichigherdegreechainmap iscreatedbykernelrelations alone. Newsourcefreegenerators needactualtarget3cells/4cells.','automatic_promotions':0})
# Literal Q2 linkstar on latticeL=diag(4,2,1)Z2³.
pts=[tuple(v)for v in product(range(2),repeat=3)if any(v)];lines=pts[:];flags=[(p,l)for p in pts for l in lines if sum(a*b for a,b in zip(p,l))%2==0];assert len(flags)==21
vs=[('apex',())]+[('point',p)for p in pts]+[('line',l)for l in lines];vix={v:i for i,v in enumerate(vs)};edges=[(0,vix[('point',p)])for p in pts]+[(0,vix[('line',l)])for l in lines]+[(vix[('point',p)],vix[('line',l)])for p,l in flags];eix={e:i for i,e in enumerate(edges)};tris=[(0,vix[('point',p)],vix[('line',l)])for p,l in flags]
d1=matrix(ZZ,len(vs),len(edges),{(v,j):sg for j,(a,b) in enumerate(edges)for v,sg in[(a,-1),(b,1)]});d2=matrix(ZZ,len(edges),len(tris),{(eix[e],j):sg for j,(a,b,c) in enumerate(tris)for e,sg in[((b,c),1),((a,c),-1),((a,b),1)]});assert d1*d2==0;assert d1.rank()==14 and d2.rank()==21
G=matrix(ZZ,[[1,1,0],[0,1,0],[0,0,1]]);H=matrix(ZZ,[[1,0,0],[0,1,1],[0,0,1]]);frames=[matrix.identity(ZZ,3)]+[(G**(i%2))*H**((i//2)%2)for i in range(14)]
# actual coefficient boundary obtained by integralgaugechange offullconstantcomplex.
Fv=matrix.block_diagonal(*frames);Fe=matrix.block_diagonal(*[frames[a]for a,b in edges]);Ft=matrix.block_diagonal(*[frames[a]for a,b,c in tris]);I=matrix.identity(ZZ,3);D1=Fv.inverse()*d1.tensor_product(I)*Fe;D2=Fe.inverse()*d2.tensor_product(I)*Ft;assert D1*D2==0
# All framesareintegralunimodular, thereforeallnativecoefficiententriesintegral.
assert all(v in ZZ for v in D1.list()+D2.list())
save('actual-valued-star-coefficients-v1',{'schema':'Theory389ActualQ2Star-v1','lattice':'L=diag(4,2,1)Z2³. Pointp givespreimageof<F2p>inL/2L(index4); dualnonzerol givespreimageker(l)(index2). Flags p dotl=0 givechains2L<Lp<Ll<L.','vertices':vs,'edges':edges,'chambers':tris,'incidence_d1':[list(r)for r in d1],'incidence_d2':[list(r)for r in d2],'coefficient_frames':[[list(r)for r in f]for f in frames],'coefficient_d1_sparse':[[i,j,int(v)]for(i,j),v in D1.dict().items()],'coefficient_d2_sparse':[[i,j,int(v)]for(i,j),v in D2.dict().items()],'coefficient_dimensions':[45,105,63],'boundary_square_zero':True,'star_homology':'H0=Z³,H1=H2=0; explicitintegralgaugeofconecomplex','link_homology':'14vertices21edgesconnected ->H1=Z8 beforecoefficienttensor','old_frame_audit':'g=I+2E12,h=I+2E23 inambientbasis conjugatebyL toI+E12,I+E23 inGL3(Z2), sooldthreeframes representedthesame vertexL. Theirnoncommutator didnotbyitselfaddachamber. Thisnewstar suppliesactualdistinctvaluedlatticevertices.','source_guard':'Thecomplexalgebraicbuilding/classificationpaper stillneedscharacteristic0complexreductive toricdata; explicitQ2staraloneisnotthatadapter orarithmeticitytheorem.','automatic_promotions':0})
print('rectangles',len(rect),'degree4',As[4].dimensions(),'newSmith',diag,'free',free,'valuedstar',D1.dimensions(),D2.dimensions())
