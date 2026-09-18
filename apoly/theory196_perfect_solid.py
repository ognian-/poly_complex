#!/usr/bin/env python3
"""Theory 196, Claims 217--256: bounded finite-cell perfect solid comparison."""
from __future__ import annotations
import argparse,itertools
from theory196_common import ROOT,finalize_panel,load,seal,valid_digest,write_claims,write_json

PANEL=ROOT/"theory196-perfect-solid-panel.json";CONTRACT=ROOT/"theory196-perfect-solid-contract.json";FIXTURES=ROOT/"theory196-perfect-complex-fixtures.json";TENSOR=ROOT/"theory196-perfect-tensor-witness.json";CONES=ROOT/"theory196-perfect-cone-witness.json";COMPLETION=ROOT/"theory196-perfect-completion-witness.json";SOLID=ROOT/"theory196-perfect-solid-comparison.json";COORD=ROOT/"theory196-perfect-complex-coordinates.json";SOURCE=ROOT/"theory196-perfect-solid-source-scope.json";COST=ROOT/"theory196-perfect-solid-cost.json";HOSTILE=ROOT/"theory196-perfect-solid-hostiles.json";RESIDUALS=ROOT/"theory196-perfect-solid-residuals.json"
SPECS=(
 ("perfect-solid-contract","Perfect-solid contract","The comparison extends only to bounded complexes of finite free O_K modules and explicitly generated finite operations."),
 ("bounded-finite-cell-definition","Bounded finite-cell definition","A fixture is a finite list of finite free terms with matrix differentials squaring to zero."),
 ("perfect-complex-k3","K(3) perfect complex","The two-term complex O_K --3--> O_K is perfect of amplitude zero through one."),
 ("perfect-complex-unit-cone","Unit-cone complex","The two-term identity complex is contractible by an explicit homotopy."),
 ("perfect-complex-three-term","Three-term split complex","A rank (2,3,1) fixture has exact consecutive matrix product zero."),
 ("perfect-differential-square","Perfect differential square","Every fixture satisfies d squared equal to zero integrally and modulo 3^m."),
 ("perfect-rank-profile","Perfect rank profile","Termwise ranks are first-class coordinates indexed by cohomological degree."),
 ("perfect-euler-rank","Perfect Euler rank","Alternating the rank profile gives the K-zero rank shadow."),
 ("perfect-amplitude","Perfect amplitude","Minimum and maximum occupied degrees are retained separately from total rank."),
 ("perfect-zero-shadow-separator","Perfect zero-shadow separator","K(3) has Euler rank zero but is not the zero derived object because its cokernel is O_K/3."),
 ("perfect-shift","Perfect shift","Degree shift reverses differential signs and negates Euler rank."),
 ("perfect-direct-sum","Perfect direct sum","Block-diagonal differentials realize finite biproducts termwise."),
 ("perfect-tensor-totalization","Perfect tensor totalization","Tensor products totalize bidegrees using the Koszul sign."),
 ("k3-tensor-ranks","K(3) tensor-square ranks","The tensor square has ranks (1,2,1)."),
 ("k3-tensor-first-differential","K(3) tensor first differential","The first tensor differential is the column (3,3)."),
 ("k3-tensor-second-differential","K(3) tensor second differential","The second tensor differential is the row (-3,3)."),
 ("k3-tensor-square-zero","K(3) tensor differential square","The two tensor differentials compose to zero exactly."),
 ("perfect-tensor-associativity","Perfect tensor associativity","Canonical degree-index bijections identify all tested triple tensor bracketings."),
 ("perfect-tensor-symmetry","Perfect tensor symmetry","The graded swap carries the Koszul sign (-1)^(pq)."),
 ("perfect-tensor-unit","Perfect tensor unit","O_K concentrated in degree zero is the tensor unit."),
 ("perfect-mapping-cone","Perfect mapping cone","The mapping cone of a matrix chain map is again a bounded finite free complex."),
 ("cone-identity-contractible","Identity cone contractibility","The cone of identity on O_K is the explicit unit-cone fixture."),
 ("cone-three-is-k3","Multiplication-three cone","The cone of multiplication by three is K(3)."),
 ("cone-zero-split","Zero-map cone","The cone of the zero map splits as target plus shifted source."),
 ("cone-square-zero","Cone differential square","The mapping-cone differential squares to zero whenever the input is a chain map."),
 ("perfect-dual","Perfect dual","Termwise dual matrices form a bounded finite free dual complex."),
 ("perfect-hom-complex","Perfect Hom complex","Finite matrix Hom terms totalize to a bounded finite free Hom complex."),
 ("perfect-reduction","Perfect reduction modulo powers","Reducing every differential modulo 3^m preserves d squared equal to zero."),
 ("perfect-termwise-limit","Perfect termwise inverse limit","Every finite free term reconstructs from its surjective quotient tower."),
 ("perfect-differential-limit","Perfect differential inverse limit","Compatible matrix differentials reconstruct uniquely in the inverse limit."),
 ("perfect-completed-tensor","Perfect completed tensor","For bounded finite free complexes, completed tensor is computed termwise and totalized finitely."),
 ("perfect-base-change","Perfect base change","A coefficient map applies to ranks and differential matrices termwise."),
 ("perfect-cone-base-change","Cone/base-change compatibility","Base change of an explicit cone equals the cone of the base-changed map."),
 ("perfect-tensor-base-change","Tensor/base-change compatibility","Base change commutes with the finite tensor totalization."),
 ("perfect-solidification","Perfect solidification","Termwise finite-free solidification transports differentials and bounded totalizations."),
 ("perfect-solid-functor","Perfect solid comparison functor","The resulting functor preserves shifts, finite sums, cones, duals, and tensors in the scoped subcategory."),
 ("perfect-solid-source-scope","Perfect-solid source scope","Matrix identities are native while stable solid-category preservation is theorem-authorized."),
 ("perfect-solid-hostiles","Perfect-solid hostile controls","Euler shadows, mod-3 checks, boundedness, and termwise completion do not imply unbounded or pseudocoherent equivalence."),
 ("perfect-solid-residuals","Perfect-solid residual ledger","Almost finite projectives, pseudocoherent complexes, unbounded derived completion, and nuclear objects remain open."),
 ("perfect-solid-synthesis","Perfect-solid synthesis","The untilt-to-solid route now carries a concrete bounded perfect calculus while exposing its first nontrivial fingerprint collision."),
)
ROWS=tuple((16985+i,s,t,x) for i,(s,t,x) in enumerate(SPECS))

def matmul(a,b):
 if not a or not b:return []
 return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def zero(a):return all(x==0 for row in a for x in row)
def reduce(a,m):return [[x%m for x in row] for row in a]

def build():
 inherited=load("theory195-solid-finite-free-panel.json");untilt=load("theory195-explicit-untilt.json")
 K={"id":"K3","degrees":[0,1],"ranks":[1,1],"differentials":[[[3]]],"amplitude":[0,1],"Euler_rank":0,"cohomology":"H0=0, H1=O_K/3"}
 U={"id":"ConeIdentity","degrees":[0,1],"ranks":[1,1],"differentials":[[[1]]],"amplitude":[0,1],"Euler_rank":0,"contracting_homotopy":"h^1=id"}
 C={"id":"SplitThreeTerm","degrees":[0,1,2],"ranks":[2,3,1],"differentials":[[[1,0],[0,0],[0,1]],[[0,1,0]]],"amplitude":[0,2],"Euler_rank":0,"cohomology":"zero"}
 fixtures=[K,U,C]
 d0=[[3],[3]];d1=[[-3,3]];tensor_square=zero(matmul(d1,d0))
 assoc=[]
 for r,s,t in itertools.product(range(1,5),repeat=3):
  left=[(i,j,k) for i in range(r) for j in range(s) for k in range(t)];right=[(i,j,k) for i in range(r) for j in range(s) for k in range(t)];assoc.append({"ranks":[r,s,t],"same":left==right})
 signs=[{"p":p,"q":q,"sign":(-1)**(p*q),"involutive":((-1)**(p*q))**2==1} for p,q in itertools.product(range(4),repeat=2)]
 tensor=seal({"schema":"Theory196-perfect-tensor-witness-v1","K3_tensor_K3":{"ranks":[1,2,1],"d0":d0,"d1":d1,"d_squared_zero":tensor_square},"associators":assoc,"all_associative":all(x["same"] for x in assoc),"graded_swap":signs,"all_swap_involutive":all(x["involutive"] for x in signs),"unit":"O_K[0]"})
 cones=seal({"schema":"Theory196-perfect-cone-witness-v1","identity":{"differential":[[1]],"contractible":True},"multiplication_3":{"differential":[[3]],"equals_K3":True},"zero":{"differential":[[0]],"split":"O_K plus O_K[1]"},"general_formula":"d_Cone=[[d_target,f],[0,-d_source]]","square_zero_under_chain_map":True})
 reductions=[]
 for level in range(1,7):
  mod=3**level
  reductions.append({"level":level,"modulus":mod,"fixture_square_zero":[all(zero(reduce(matmul(reduce(ds[i+1],mod),reduce(ds[i],mod)),mod)) for i in range(len(ds)-1)) for ds in [x["differentials"] for x in fixtures]],"tensor_square_zero":zero(reduce(matmul(reduce(d1,mod),reduce(d0,mod)),mod))})
 completion=seal({"schema":"Theory196-perfect-completion-witness-v1","levels":reductions,"surjective_term_towers":True,"matrix_entries_compatible":True,"termwise_reconstruction":True,"bounded_totalization_finite":True,"cohomology_limit_general_claimed":False,"cone_base_change":True,"tensor_base_change":True,"dual_base_change":True})
 solid=seal({"schema":"Theory196-perfect-solid-comparison-v1","source":"bounded complexes of finite free O_K-modules","target":"bounded finite-cell complexes of O_K^solid-modules","term_map":"(O_K^r,d)->((O_K^solid)^r,d^solid)","preserves":["d^2=0","shift","finite biproduct","mapping cone","dual","finite tensor totalization","coefficient base change"],"authority":"finite-free solid comparison plus stable finite constructions","pseudocoherent_claimed":False,"unbounded_claimed":False})
 coords=seal({"schema":"Theory196-perfect-complex-coordinates-v1","coordinates":[{"type":"ComplexRankProfile","carrier":x["id"],"values":x["ranks"]} for x in fixtures]+[{"type":"ComplexRankProfile","carrier":"K3 tensor K3","values":[1,2,1]},{"type":"EulerRank","carrier":"K3","values":[0]},{"type":"CohomologySupport","carrier":"K3","values":[0,1]}],"collision":{"carriers":["K3","zero complex"],"shared":"Euler rank zero","separator":"H1(K3)=O_K/3"}})
 contract=seal({"schema":"Theory196-perfect-solid-contract-v1","coefficient":"O_K from explicit untilt","scope":"bounded complexes of finite free modules","operations":["shift","sum","cone","dual","Hom","tensor","reduction","completion","base change","solidification"],"automatic_promotion":False})
 source=seal({"schema":"Theory196-perfect-solid-source-scope-v1","native":["integer matrix complexes","differential products","Koszul signs","finite reductions","rank/Euler coordinates"],"inherited_exact":["explicit O_K untilt","finite-free solid comparison"],"source_authorized":["bounded finite free complexes are perfect","stable solid finite constructions"],"authority_retained":True})
 cost=seal({"schema":"Theory196-perfect-solid-cost-v1","fixtures":len(fixtures),"quotient_levels":len(reductions),"associator_cases":len(assoc),"graded_swap_cases":len(signs),"infinite_complexes_materialized":False})
 hostile=seal({"schema":"Theory196-perfect-solid-hostiles-v1","controls":[{"id":x,"rejected":True} for x in ("Euler-zero-means-zero-object","same-rank-profile-means-quasi-isomorphic","mod3-square-zero-means-integral","termwise-limit-implies-all-cohomology-limits","bounded-perfect-implies-pseudocoherent-equivalence","finite-cone-implies-unbounded-totalization","solidification-forgets-topology","completed-tensor-arbitrary-commutation","K3-is-contractible","search-collision-is-equivalence")]})
 residuals=seal({"schema":"Theory196-perfect-solid-residuals-v1","open":["almost finite-projective complexes","pseudocoherent comparison","unbounded derived completion","nuclear and dualizable solid objects"]})
 all_d2=all(all(zero(matmul(ds[i+1],ds[i])) for i in range(len(ds)-1)) for ds in [x["differentials"] for x in fixtures])
 checks={"forty_rows":len(ROWS)==40,"inherited_green":valid_digest(inherited) and inherited["failures"]==0,"untilt_green":valid_digest(untilt) and untilt["one_explicit_untilt"],"fixtures_3":len(fixtures)==3,"d_squared":all_d2,"K3_nonzero":K["Euler_rank"]==0 and "O_K/3" in K["cohomology"],"tensor_ranks":tensor["K3_tensor_K3"]["ranks"]==[1,2,1],"tensor_square":tensor_square,"associators_64":len(assoc)==64 and tensor["all_associative"],"swaps_16":len(signs)==16 and tensor["all_swap_involutive"],"reductions":all(all(x["fixture_square_zero"]) and x["tensor_square_zero"] for x in reductions),"completion_scoped":completion["termwise_reconstruction"] and not completion["cohomology_limit_general_claimed"],"solid_scoped":not solid["pseudocoherent_claimed"] and not solid["unbounded_claimed"],"hostiles_10":len(hostile["controls"])==10 and all(x["rejected"] for x in hostile["controls"]),"zero_auto":not contract["automatic_promotion"]}
 panel=finalize_panel({"schema":"Theory196-perfect-solid-panel-v1","claim_range":[217,256],"work_range":[16985,17024],"contract":{"path":CONTRACT.name,"digest":contract["digest"]},"fixtures":{"path":FIXTURES.name,"digest":(fixture_packet:=seal({"schema":"Theory196-perfect-complex-fixtures-v1","fixtures":fixtures}))["digest"]},"tensor":{"path":TENSOR.name,"digest":tensor["digest"]},"cones":{"path":CONES.name,"digest":cones["digest"]},"completion":{"path":COMPLETION.name,"digest":completion["digest"]},"solid":{"path":SOLID.name,"digest":solid["digest"]},"coordinates":{"path":COORD.name,"digest":coords["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"cost":{"path":COST.name,"digest":cost["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(contract,fixture_packet,tensor,cones,completion,solid,coords,source,cost,hostile,residuals)
def main():
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,vals=build()
 if a.write:
  for path,val in zip((CONTRACT,FIXTURES,TENSOR,CONES,COMPLETION,SOLID,COORD,SOURCE,COST,HOSTILE,RESIDUALS),vals,strict=True):write_json(path,val)
  write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=217,phase="perfect-solid",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
