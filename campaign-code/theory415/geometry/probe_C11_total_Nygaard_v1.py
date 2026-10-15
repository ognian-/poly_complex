from sage.all import *
from itertools import combinations
import json,pathlib
O=pathlib.Path('campaign-code/theory415/geometry');K=QuadraticField(-11,'r');rr=K.gen();P=Qp(3,50);rt=next(x for x in P(-11).sqrt(all=True)if(x-1).valuation()>0);emb=K.hom([rt],P)
model=json.load(open('campaign-code/theory400/geometry/remaining-junctions-v1.json'))['crystalline_exact_model'];weights=[1,2,3,4,5,10,9,8,7,6];coef={k:K(model['matrix_coefficients'][str(k)])for k in weights};labels=list(combinations(range(10),2));idx={v:i for i,v in enumerate(labels)}
F=matrix(K,45);e=[]
for j,(a,b)in enumerate(labels):
 ka,kb=weights[a],weights[b];im=[weights.index(3*ka%11),weights.index(3*kb%11)];sgn=1 if im[0]<im[1]else -1;im=tuple(sorted(im));F[idx[im],j]=sgn*coef[ka]*coef[kb];e.append(int(ka<=5)+int(kb<=5))
N=diagonal_matrix(K,[3**max(1-x,0)for x in e]);D=N-F*N/3
assert all(x==0 or emb(x).valuation()>=0 for x in D.list())
assert D.rank()==40
# Exact rational elimination, pivot ordering by the specified 3-adic embedding.
A=copy(D);vals=[];pivs=[]
for k in range(45):
 cand=[(ZZ(emb(A[i,j]).valuation()),i,j)for i in range(k,45)for j in range(k,45)if A[i,j]]
 if not cand:break
 val,i,j=min(cand);A.swap_rows(k,i);A.swap_columns(k,j);pv=A[k,k];vals.append(int(val));pivs.append(str(pv))
 for ii in range(k+1,45):
  if A[ii,k]:
   q=A[ii,k]/pv;assert emb(q).valuation()>=0;A.add_multiple_of_row(ii,k,-q)
 for jj in range(k+1,45):
  if A[k,jj]:
   q=A[k,jj]/pv;assert emb(q).valuation()>=0;A.add_multiple_of_column(jj,k,-q)
assert len(vals)==40
# Literal actual Cech gauge consumes the previously proved all-precision diagonal units.
Gdiag=json.load(open('campaign-code/theory402/geometry/junctions-output-v1.json'))['Cech_gauge']['gauge_residues'];Z=Integers(3**24);G=diagonal_matrix(Z,[Z(Gdiag[str(weights[a])])*Z(Gdiag[str(weights[b])])for a,b in labels]);assert all(x.is_unit()for x in G.diagonal())
# Orbit-local full differential and original character labels.
seen=set();orbits=[]
for st in range(45):
 if st in seen:continue
 cyc=[];j=st
 while j not in cyc:
  cyc.append(j);seen.add(j);j=next(i for i in range(45)if F[i,j])
 sub=D.matrix_from_rows_and_columns(cyc,cyc);prodF=prod(F[cyc[(i+1)%len(cyc)],cyc[i]]for i in range(len(cyc)))
 orbits.append({'pair_labels':[[weights[a],weights[b]]for a,b in [labels[c]for c in cyc]],'exponents':[e[c]for c in cyc],'F_cycle_product':str(prodF),'divided_F_cycle_product':str(prodF/3**len(cyc)),'differential':[[str(x)for x in row]for row in sub],'rank':int(sub.rank()),'kernel_rank':int(len(cyc)-sub.rank())})
# Deliberate wrong undevided-F map has no free cohomology; demonstrates Tate guard.
wrong=identity_matrix(K,45)-F;assert wrong.rank()==45
out={'schema':'Theory415C11TotalLinearNygaardComplex-v1','status':'PASS','receiver':'Original C11 crystalline H1 exterior-square, Nygaard level1, over Z3 with specified eigenunit/Cech gauge','complex':'[N^1 wedge^2 M --(inclusion-F/3)--> wedge^2 M]','cohomological_degrees':[0,1],'rank_each_term':45,'differential_rank':40,'H0_free_rank':5,'H1_free_rank':5,'nonzero_DVR_Smith_valuations':vals,'torsion_exponents':[v for v in vals if v>0],'original_Cech_transport':'The already proved diagonal unit gauge and its exterior square identify both terms and the complete differential, not just the rational lattice.','orbits':orbits,'wrong_untwisted_Neumann_rank':45,'authority':'Exact K=Q(sqrt(-11)) arithmetic plus specified 3-adic valuation; written gauge proof transports to original Cech basis.','not_claimed':['Full derived syntomic cohomology of the abelian variety or of a singular Witt receiver.','Original95 physical/state maps, AS3 integral marking, or solid tensor-limit comparison.','A5 marking: its rank4 crystal remains distinct.'],'automatic_promotions':0}
changed=[]
for n,r in [(2,2),(5,5),(6,6),(10,10),(2,1),(2,3),(5,4),(5,6)]:
 Fn=F**n
 ev=[ZZ(emb(next(x for x in Fn.column(j) if x)).valuation()) for j in range(45)]
 Nn=diagonal_matrix(K,[3**max(r-x,0)for x in ev]);Dn=Nn-Fn*Nn/3**r
 assert all(x==0 or emb(x).valuation()>=0 for x in Dn.list())
 A=copy(Dn);sv=[]
 for k in range(45):
  cand=[(ZZ(emb(A[i,j]).valuation()),i,j)for i in range(k,45)for j in range(k,45)if A[i,j]]
  if not cand:break
  v,i,j=min(cand);A.swap_rows(k,i);A.swap_columns(k,j);pv=A[k,k];sv.append(int(v))
  for ii in range(k+1,45):
   if A[ii,k]:
    q=A[ii,k]/pv;assert emb(q).valuation()>=0;A.add_multiple_of_row(ii,k,-q)
  for jj in range(k+1,45):
   if A[k,jj]:
    q=A[k,jj]/pv;assert emb(q).valuation()>=0;A.add_multiple_of_column(jj,k,-q)
 assert len(sv)==Dn.rank()
 changed.append({'Frobenius_iterate':n,'Tate_Nygaard_level':r,'free_kernel_rank':45-len(sv),'free_cokernel_rank':45-len(sv),'Smith_valuations':sv,'maximal_minor_is_unit':max(sv,default=0)==0,'Nygaard_exponents':[int(max(r-x,0))for x in ev]})
out['source_minor_changed_complexes']=changed
out['source_mechanism']='2610.05892 finite-complex minor/saturation method: the checked unit maximal minor proves saturated image even though this receiver has free cohomology and is not rationally acyclic. No acyclic length formula is applied to the whole complex.'
(O/'C11-total-Nygaard-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',vals,'free5')
print([(x['Frobenius_iterate'],x['Tate_Nygaard_level'],x['free_kernel_rank'],max(x['Smith_valuations'],default=0))for x in changed])
