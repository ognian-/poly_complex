from sage.all import *
from pathlib import Path
from itertools import product
import json
P=Path(__file__).parent

def hom_support(m,phi,n,psi):
 U=lambda q:[a for a in range(1,q)if gcd(a,q)==1]
 assert set(phi)|{(-a)%m for a in phi}==set(U(m)) and not set(phi)&{(-a)%m for a in phi}
 assert set(psi)|{(-a)%n for a in psi}==set(U(n)) and not set(psi)&{(-a)%n for a in psi}
 L=lcm(m,n);todo=set(product(U(m),U(n)));rows=[]
 while todo:
  q=min(todo);orb={(a*q[0]%m,a*q[1]%n)for a in U(L)};todo-=orb
  bad=sorted(z for z in orb if (z[0]in phi)!=(z[1]in psi))
  rows.append({'orbit':sorted(orb),'mismatching_Hodge_pairs':bad,'admissible':not bad})
 return {'source_conductor':m,'source_type':phi,'target_conductor':n,'target_type':psi,'compositum_conductor':int(L),'rational_Hodge_Hom_dimension':sum(len(r['orbit'])for r in rows if r['admissible']),'orbits':rows}
rows=[hom_support(4,[1],n,phi)for n,phi in[(3,[1]),(5,[1,2]),(15,[1,2,4,7])]]
assert all(r['rational_Hodge_Hom_dimension']==0 for r in rows)
positive=hom_support(4,[1],4,[1]);assert positive['rational_Hodge_Hom_dimension']==2
# Actual original primitiveCM15 type and all Galois translates, not just dimension.
target=[1,2,4,7];units=[a for a in range(1,15)if gcd(a,15)==1]
stab=[a for a in units if sorted(a*b%15 for b in target)==target];assert stab==[1]
allconj=[hom_support(4,[1],15,sorted(a*b%15 for b in target))for a in units];assert all(x['rational_Hodge_Hom_dimension']==0 for x in allconj)
out={'schema':'Theory397ActualOriginalHodgeHom-v1','automatic_promotions':0,'actual_source':'U=E_i² minus(a+A[3]); purity gives H1(U,Q)=H1(E_i,Q)^2 with Q(i)-type{1}.','actual_target':'Original C15:y²=x15−1 and its J3,J5,X15 isogeny factors; literal primitive type{1,2,4,7}, Q(zeta15), inherited integral marking unchanged.','factor_comparisons':rows,'primitive_CM15_type_stabilizer':stab,'all_eight_target_Galois_relabelings':allconj,'positive_same_Ei_control':positive,'Hom_HS_H1_U_to_H1_original_J15_dimension':0,'Hom_HS_reverse_dimension':0,'proof':'After splitting over Q(zeta60), Hom has matrix-coordinate lines indexed by source and target embeddings. A rational map has Galois-stable nonzero support. Every orbit computed here meets a Hodge-type mismatch, where a Hodge map must have zero coefficient; transitivity then kills its whole orbit. This does not impose CM-linearity. Two identical source copies multiply zero by two.','geometric_consequence':'Every rational map from the original U to the original J15 or its abelian factors is constant: extension to A and the Albanese homomorphism have zero H1. Every same-weight rational algebraic H1 correspondence between these original receivers is zero.','guards':['characteristic zero and exact original Ei complex structure','rational Hodge maps, including all nonequivariant maps','changing metric or Work2 periods without changing complex Hodge structure cannot change this zero','no assertion that all higher tensor cycles or all different donors vanish','positive same-Ei control has dimension2 per source/target copy, so no dimension-only test is used'],'remaining':'Construct a changed geometric donor with an actual CM15 H1 summand and original cup maps; the existing Work2/object U producer supplies the original marked periods but cannot supply these nonzero CM15 H1 maps.'}
P.joinpath('actual-hodge-hom-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual U to all original CM15 H1 factors: Hom=0; positive control=2')
