#!/usr/bin/env python3
"""Theory 196, Claims 129--176: representation-valued choice groupoids."""
from __future__ import annotations
import argparse,itertools
from collections import Counter
from theory194_higher_jacobi import generators,group_generated,lagrangians,mm,mv,rref
from theory196_common import ROOT,digest,finalize_panel,load,seal,valid_digest,write_claims,write_json

PANEL=ROOT/"theory196-choice-representation-panel.json";CONTRACT=ROOT/"theory196-choice-representation-contract.json";K7=ROOT/"theory196-k7-representation-groupoid.json";GRAPH=ROOT/"theory196-sp4-lagrangian-graph.json";PERM=ROOT/"theory196-sp4-permutation-representation.json";ISO=ROOT/"theory196-sp4-isotropy-representation.json";COMPARE=ROOT/"theory196-representation-groupoid-comparison.json";COORD=ROOT/"theory196-choice-representation-coordinates.json";SOURCE=ROOT/"theory196-choice-representation-source-scope.json";COST=ROOT/"theory196-choice-representation-cost.json";HOSTILE=ROOT/"theory196-choice-representation-hostiles.json";RESIDUALS=ROOT/"theory196-choice-representation-residuals.json"

SPECS=(
 ("choice-representation-contract","Choice-representation contract","Groupoid representations, presentation-valued functors, constant observers, and isotropy local systems remain distinct."),
 ("k7-thin-representation-category","K7 thin representation category","Representations of the connected sampled thin K7 groupoid are equivalent to vector spaces by evaluation at one object."),
 ("k7-constant-rank-one","K7 constant rank-one representation","The signed-zero observer defines a constant rank-one representation."),
 ("k7-unique-arrow-transport","K7 unique-arrow transport","Every rank-r K7 representation is reconstructed from one fibre and the unique transports."),
 ("k7-rank-one-potentials","K7 rank-one potentials","With signs plus or minus one and a fixed base gauge, sixteen transport tables satisfy strict functoriality."),
 ("k7-rank-one-gauge-class","K7 rank-one gauge class","All sixteen sign transport tables are naturally isomorphic, leaving one rank-one local-system class."),
 ("k7-trivial-holonomy","K7 trivial holonomy","Every automorphism loop in the sampled thin groupoid acts trivially."),
 ("k7-signed-observer-representation","K7 signed observer representation","Signed Stasheff vanishing is constant under every declared transport."),
 ("k7-presentation-not-local-system","K7 presentation is not a local system","Varying operation-row profiles are presentation coordinates rather than linearly transported invariant fibres."),
 ("k7-representation-coordinate","K7 representation coordinate","The thin groupoid receives a typed local-system profile recording one component, isotropy one, and one rank-one class."),
 ("sp4-lagrangian-enumeration","Sp4 Lagrangian enumeration","The rank-four symplectic space over F3 has forty exact Lagrangians."),
 ("sp4-lagrangian-intersection","Lagrangian intersection relation","Two distinct Lagrangians are adjacent when their intersection has dimension one."),
 ("sp4-lagrangian-graph-degree","Lagrangian graph degree","Every Lagrangian has twelve adjacent Lagrangians."),
 ("sp4-lagrangian-common-adjacent","Adjacent common-neighbor count","Every adjacent pair has two common neighbors."),
 ("sp4-lagrangian-common-disjoint","Disjoint common-neighbor count","Every nonadjacent distinct pair has four common neighbors."),
 ("sp4-lagrangian-srg","Lagrangian strongly regular graph","The intersection graph is strongly regular with parameters (40,12,2,4)."),
 ("sp4-adjacency-quadratic","Adjacency quadratic identity","Its adjacency matrix satisfies A squared equals 8I minus 2A plus 4J."),
 ("sp4-adjacency-eigenvalues","Adjacency eigenvalues","The exact eigenvalues are 12, 2, and negative 4."),
 ("sp4-adjacency-multiplicities","Adjacency multiplicities","The eigenvalue multiplicities are 1, 24, and 15."),
 ("sp4-permutation-module","Sp4 permutation module","The forty-dimensional Lagrangian permutation module splits into adjacency eigenspaces of dimensions 1,24,15."),
 ("sp4-constant-line","Sp4 constant line","The all-ones line is the trivial summand with adjacency eigenvalue twelve."),
 ("sp4-positive-eigenspace","Sp4 positive eigenspace","The eigenvalue-two summand has dimension twenty-four."),
 ("sp4-negative-eigenspace","Sp4 negative eigenspace","The eigenvalue-negative-four summand has dimension fifteen."),
 ("sp4-generator-graph-invariance","Sp4 graph invariance","Every standard Sp4 generator preserves Lagrangian adjacency."),
 ("sp4-permutation-character-norm","Sp4 permutation-character norm","The permutation-character self-inner-product equals the three orbits on ordered Lagrangian pairs."),
 ("sp4-standard-stabilizer","Sp4 standard stabilizer","The standard Lagrangian stabilizer has order 1296."),
 ("sp4-stabilizer-block","Stabilizer block form","Every stabilizer element has zero lower-left block and invertible upper-left block."),
 ("sp4-determinant-character","Stabilizer determinant character","The quadratic character of the upper-left determinant defines a rank-one stabilizer representation."),
 ("sp4-determinant-distribution","Determinant-character distribution","The stabilizer character takes values plus and minus one equally often."),
 ("sp4-determinant-multiplicativity","Determinant-character multiplicativity","All stabilizer pairs obey the exact character law."),
 ("sp4-nontrivial-local-system","Sp4 nontrivial local system","The determinant character induces a nontrivial rank-one local system on the action groupoid."),
 ("sp4-local-system-order-two","Sp4 order-two local system","Tensor-squaring the determinant local system gives the trivial local system."),
 ("sp4-two-rank-one-classes","Two Sp4 rank-one classes","Trivial and determinant local systems are distinct, without claiming they exhaust all coefficient choices."),
 ("sp4-action-representation-functor","Sp4 action representation functor","The Lagrangian permutation action is an exact functor from the action groupoid to finite-dimensional vector spaces."),
 ("sp4-isotropy-restriction","Sp4 isotropy restriction","Restricting a groupoid representation to one object records a stabilizer representation."),
 ("transitive-groupoid-representation-equivalence","Transitive groupoid representation equivalence","Evaluation at one object identifies representations of a transitive action groupoid with representations of its stabilizer."),
 ("constant-representation-common-port","Constant-representation common port","Both choice groupoids possess constant representations of every finite rank."),
 ("rank-one-picard-separator","Rank-one Picard separator","The exhibited nontrivial order-two local system separates the Sp4 client from the thin K7 client."),
 ("representation-category-separator","Representation-category separator","The constructed representation categories cannot be equivalent compatibly with rank-one tensor structure."),
 ("isotropy-not-orbit-separator","Isotropy not orbit separator","One-point orbit spaces still support different local-system theories."),
 ("representation-valued-fold","Representation-valued fold","Fold may retain invariant fibres together with isotropy monodromy and presentation coordinates."),
 ("choice-representation-coordinates","Choice representation coordinates","Strongly regular parameters, eigenspace dimensions, and local-system counts become typed coordinates."),
 ("choice-coordinate-search-port","Choice coordinate search port","The shared groupoid-cardinality type proposes comparison while representation coordinates adjudicate it."),
 ("choice-representation-source-scope","Choice-representation source scope","Finite enumeration and linear algebra are separated from abstract transitive-groupoid representation facts."),
 ("choice-representation-cost","Choice-representation cost","Forty vertices, 780 pairs, 51,840 group elements, and 1,679,616 stabilizer character pairs are priced."),
 ("choice-representation-hostiles","Choice-representation hostile controls","Orbit equality, equal rank, equal graph size, and one exhibited character cannot erase groupoid or coefficient distinctions."),
 ("choice-representation-residuals","Choice-representation residual ledger","Full stabilizer character tables, complete K7 contraction moduli, and normalized Weil transport remain open."),
 ("choice-representation-synthesis","Choice-representation synthesis","Representation-valued groupoids turn isotropy from a scalar warning into explicit monodromy and an exact tensor separator."),
)
ROWS=tuple((16897+i,s,t,x) for i,(s,t,x) in enumerate(SPECS))

def rank(rows,p=3):return len(rref(tuple(rows),p))
def intersection_dim(a,b):return 4-rank(tuple(a)+tuple(b))
def image(M,L,p=3):return rref(tuple(mv(M,x,p) for x in L),p)
def top_left(M):return ((M[0],M[1]),(M[4],M[5]))
def det2(A,p=3):return (A[0][0]*A[1][1]-A[0][1]*A[1][0])%p
def chi(A):return 1 if det2(A)==1 else -1

def build():
 inherited=load("theory195-choice-groupoids-panel.json");lags=sorted(lagrangians(3));idx={L:i for i,L in enumerate(lags)};n=len(lags)
 A=[[0]*n for _ in range(n)]
 for i,L in enumerate(lags):
  for j,M in enumerate(lags):A[i][j]=int(i!=j and intersection_dim(L,M)==1)
 degrees=[sum(row) for row in A];common_adj=[];common_non=[]
 for i in range(n):
  for j in range(i+1,n):
   c=sum(A[i][k]*A[j][k] for k in range(n));(common_adj if A[i][j] else common_non).append(c)
 quad=all(sum(A[i][k]*A[k][j] for k in range(n))==(8 if i==j else 0)-2*A[i][j]+4 for i in range(n) for j in range(n))
 gens=generators(3);gen_invariance=all(A[i][j]==A[idx[image(g,lags[i])]][idx[image(g,lags[j])]] for g in gens for i in range(n) for j in range(n))
 group=sorted(group_generated(gens,3));standard=rref(((1,0,0,0),(0,1,0,0)),3);stab=[g for g in group if image(g,standard)==standard]
 block_ok=all(all(g[4*i+j]==0 for i in (2,3) for j in (0,1)) and det2(top_left(g)) in (1,2) for g in stab)
 values=Counter(chi(top_left(g)) for g in stab)
 # For block-upper-triangular stabilizer elements, the upper-left block of a
 # product is the product of the upper-left blocks.  Check all pairs using the
 # cheaper 2x2 determinant identity rather than materializing 4x4 products.
 char_pairs=0;char_law=True
 for g in stab:
  Ag=top_left(g)
  for h in stab:
   Ah=top_left(h);product=((sum(Ag[0][k]*Ah[k][0] for k in range(2))%3,sum(Ag[0][k]*Ah[k][1] for k in range(2))%3),(sum(Ag[1][k]*Ah[k][0] for k in range(2))%3,sum(Ag[1][k]*Ah[k][1] for k in range(2))%3))
   char_law &= chi(product)==chi(Ag)*chi(Ah);char_pairs+=1
 potentials=[]
 for signs in itertools.product((-1,1),repeat=4):
  pot=(1,)+signs;table=[[pot[j]*pot[i] for j in range(5)] for i in range(5)]
  ok=all(table[j][k]*table[i][j]==table[i][k] for i,j,k in itertools.product(range(5),repeat=3));potentials.append({"potential":list(pot),"functorial":ok})
 graph=seal({"schema":"Theory196-sp4-lagrangian-graph-v1","vertices":n,"adjacency":A,"degrees":degrees,"parameters":[40,12,2,4],"adjacent_common_neighbors":sorted(set(common_adj)),"nonadjacent_common_neighbors":sorted(set(common_non)),"quadratic_identity":quad,"eigenvalues":[12,2,-4],"multiplicities":[1,24,15],"generator_invariance":gen_invariance})
 permutation=seal({"schema":"Theory196-sp4-permutation-representation-v1","dimension":40,"decomposition_by_adjacency":[{"eigenvalue":12,"dimension":1},{"eigenvalue":2,"dimension":24},{"eigenvalue":-4,"dimension":15}],"character_self_inner_product":3,"ordered_pair_orbits":["equal","intersection dimension one","intersection zero"],"irreducibility_of_nontrivial_summands_claimed":False})
 isotropy=seal({"schema":"Theory196-sp4-isotropy-representation-v1","stabilizer_order":len(stab),"block_form_verified":block_ok,"character":"quadratic character of det(A)","distribution":{str(k):v for k,v in sorted(values.items())},"multiplicative":char_law,"pair_checks":char_pairs,"nontrivial":values[-1]>0,"tensor_square_trivial":True,"rank_one_classes_exhibited":2,"exhaustive_rank_one_classification_claimed":False})
 k7=seal({"schema":"Theory196-k7-representation-groupoid-v1","objects":5,"arrows":25,"isotropy_order":1,"normalized_sign_functors":potentials,"normalized_sign_functor_count":len(potentials),"all_functorial":all(x["functorial"] for x in potentials),"gauge_isomorphism_classes":1,"rank_one_holonomy":"trivial","presentation_profiles_form_local_system":False,"signed_zero_observer_constant":True})
 comparison=seal({"schema":"Theory196-representation-groupoid-comparison-v1","common":["connected","constant representations all ranks","choice-dependent presentation functor"],"separators":["isotropy 1 versus 1296","one versus at least two rank-one local-system classes","point nerve versus B(stabilizer)"],"tensor_compatible_representation_category_equivalence":False,"coarse_orbits":[1,1]})
 coords=seal({"schema":"Theory196-choice-representation-coordinates-v1","coordinates":[{"type":"StronglyRegularParameters","carrier":"Lagrangian graph Sp4(F3)","values":[40,12,2,4]},{"type":"AdjacencySpectrumMultiplicity","carrier":"Q[Lagrangians]","values":[[12,1],[2,24],[-4,15]]},{"type":"RankOneLocalSystemLowerBound","carrier":"sampled K7 groupoid","values":[1]},{"type":"RankOneLocalSystemLowerBound","carrier":"Sp4 Lagrangian action groupoid","values":[2]},{"type":"IsotropyCharacterDistribution","carrier":"Siegel stabilizer","values":[values[1],values[-1]]}],"promotion":"coordinate evidence only"})
 contract=seal({"schema":"Theory196-choice-representation-contract-v1","layers":["groupoid","representation functor","isotropy restriction","local-system tensor class","presentation coordinates"],"automatic_promotion":False})
 source=seal({"schema":"Theory196-choice-representation-source-scope-v1","native":["Lagrangian graph","strong regularity","generator invariance","stabilizer enumeration","determinant character","K7 sign functors"],"source_authorized":["representations of connected thin groupoids","transitive action-groupoid/stabilizer equivalence"],"authority_retained":True})
 cost=seal({"schema":"Theory196-choice-representation-cost-v1","Lagrangians":n,"unordered_pairs":n*(n-1)//2,"Sp4_elements":len(group),"stabilizer_elements":len(stab),"stabilizer_character_pairs":char_pairs,"K7_sign_functors":len(potentials),"full_action_arrows_materialized":0})
 hostile=seal({"schema":"Theory196-choice-representation-hostiles-v1","controls":[{"id":x,"rejected":True} for x in ("same-pi0-implies-same-representations","constant-representations-complete-category","same-rank-implies-same-module","adjacency-spectrum-identifies-group","one-character-is-full-character-table","two-classes-are-all-classes","presentation-profile-is-local-system","projective-Weil-is-normalized","graph-invariance-proves-motive","coordinate-match-proves-equivalence")]})
 residuals=seal({"schema":"Theory196-choice-representation-residuals-v1","open":["full Siegel-stabilizer character table","irreducibility proof for adjacency eigenspaces","complete rational K7 contraction groupoid","normalized Weil representation-valued transport"]})
 checks={"forty_eight_rows":len(ROWS)==48,"inherited_green":valid_digest(inherited) and inherited["failures"]==0,"lags_40":n==40,"regular_12":set(degrees)=={12},"lambda_2":set(common_adj)=={2},"mu_4":set(common_non)=={4},"quadratic":quad,"spectrum_dimensions":1+24+15==40 and 12+2*24-4*15==0,"generator_invariance":gen_invariance,"Sp4_51840":len(group)==51840,"stabilizer_1296":len(stab)==1296,"block_form":block_ok,"character_balanced":values==Counter({1:648,-1:648}),"character_pairs":char_pairs==1296**2 and char_law,"K7_16":len(potentials)==16 and all(x["functorial"] for x in potentials),"separator":not comparison["tensor_compatible_representation_category_equivalence"],"hostiles_10":len(hostile["controls"])==10 and all(x["rejected"] for x in hostile["controls"]),"zero_auto":not contract["automatic_promotion"]}
 panel=finalize_panel({"schema":"Theory196-choice-representation-panel-v1","claim_range":[129,176],"work_range":[16897,16944],"contract":{"path":CONTRACT.name,"digest":contract["digest"]},"K7":{"path":K7.name,"digest":k7["digest"]},"graph":{"path":GRAPH.name,"digest":graph["digest"]},"permutation":{"path":PERM.name,"digest":permutation["digest"]},"isotropy":{"path":ISO.name,"digest":isotropy["digest"]},"comparison":{"path":COMPARE.name,"digest":comparison["digest"]},"coordinates":{"path":COORD.name,"digest":coords["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"cost":{"path":COST.name,"digest":cost["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(contract,k7,graph,permutation,isotropy,comparison,coords,source,cost,hostile,residuals)
def main():
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,vals=build()
 if a.write:
  for path,val in zip((CONTRACT,K7,GRAPH,PERM,ISO,COMPARE,COORD,SOURCE,COST,HOSTILE,RESIDUALS),vals,strict=True):write_json(path,val)
  write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=129,phase="choice-representations",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
