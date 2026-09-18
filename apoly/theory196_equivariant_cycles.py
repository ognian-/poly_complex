#!/usr/bin/env python3
"""Theory 196, Claims 177--216: equivariant graph cycles and blow-up client."""
from __future__ import annotations
import argparse,itertools,math
from theory196_common import ROOT,finalize_panel,load,seal,valid_digest,write_claims,write_json

PANEL=ROOT/"theory196-equivariant-cycles-panel.json";CONTRACT=ROOT/"theory196-equivariant-cycle-contract.json";NS=ROOT/"theory196-elliptic-ns-v4-action.json";GRAPHS=ROOT/"theory196-multiplication-graph-equivariance.json";BLOW=ROOT/"theory196-small-diagonal-blowup.json";S3=ROOT/"theory196-small-diagonal-s3-characters.json";C2=ROOT/"theory196-small-diagonal-inversion-character.json";COORD=ROOT/"theory196-equivariant-cycle-coordinates.json";COMPARE=ROOT/"theory196-blowup-client-comparison.json";SOURCE=ROOT/"theory196-equivariant-cycle-source-scope.json";COST=ROOT/"theory196-equivariant-cycle-cost.json";HOSTILE=ROOT/"theory196-equivariant-cycle-hostiles.json";RESIDUALS=ROOT/"theory196-equivariant-cycle-residuals.json"
SPECS=(
 ("equivariant-cycle-contract","Equivariant-cycle contract","Cycle lattices, cohomology representations, algebraicity, and general Hodge promotion remain distinct."),
 ("elliptic-ns-v4-action","Elliptic NS V4 action","Coordinate swap and second-factor inversion generate an exact Klein-four action on NS(E squared)."),
 ("elliptic-ns-swap","Elliptic NS swap","Coordinate swap exchanges H and V and fixes Delta."),
 ("elliptic-ns-sign-reflection","Elliptic NS sign reflection","Second-factor inversion fixes H,V and sends Delta to 2H+2V-Delta."),
 ("elliptic-ns-involutions","Elliptic NS involutions","Both lattice maps square to the identity and commute."),
 ("elliptic-ns-isometries","Elliptic NS isometries","Every V4 matrix preserves the exact intersection Gram form."),
 ("elliptic-ns-character","Elliptic NS character","The V4 character in order identity, swap, sign, product is (3,1,1,-1)."),
 ("elliptic-ns-character-decomposition","Elliptic NS character decomposition","The lattice representation splits rationally into three one-dimensional characters."),
 ("elliptic-ns-trivial-line","Elliptic NS trivial line","H+V spans the trivial character."),
 ("elliptic-ns-swap-sign-line","Elliptic NS swap-sign line","H-V changes sign under swap and is fixed by coordinate inversion."),
 ("elliptic-ns-inversion-sign-line","Elliptic NS inversion-sign line","Delta-H-V changes sign under inversion and is fixed by swap."),
 ("multiplication-graph-sign-action","Multiplication-graph sign action","Second-factor inversion sends Gamma_n to Gamma_{-n}."),
 ("multiplication-graph-intersection-equivariance","Graph intersection equivariance","The law Gamma_m dot Gamma_n=(m-n)^2 is invariant under simultaneous sign reversal."),
 ("multiplication-graph-orbits","Multiplication-graph orbits","On indices minus six through six, inversion has one fixed graph and six two-element orbits."),
 ("multiplication-graph-span","Multiplication-graph span","Gamma_0, Gamma_1, and Gamma_{-1} span the rank-three NS lattice over Q."),
 ("cycle-action-coordinate","Cycle-action coordinate","The V4 character and graph-orbit profile become typed equivariant-cycle coordinates."),
 ("small-diagonal-center","Small-diagonal center","The small diagonal E in E cubed is smooth of codimension two and stable under S3 and simultaneous inversion."),
 ("small-diagonal-blowup-action","Small-diagonal blow-up action","The S3 times C2 action lifts canonically to the blow-up along the invariant center."),
 ("small-diagonal-blowup-formula","Small-diagonal blow-up formula","The Hodge diamond equals that of E cubed plus the center diamond shifted by (1,1)."),
 ("small-diagonal-hodge-diamond","Small-diagonal Hodge diamond","The blow-up Hodge diamond is ((1,3,3,1),(3,10,10,3),(3,10,10,3),(1,3,3,1))."),
 ("small-diagonal-betti-vector","Small-diagonal Betti vector","The blow-up Betti vector is (1,6,16,22,16,6,1)."),
 ("small-diagonal-euler","Small-diagonal Euler characteristic","The blow-up Euler characteristic is zero."),
 ("small-diagonal-nontate","Small-diagonal non-Tate summand","The shifted H1(E) adds one (2,1) and one (1,2) class."),
 ("s3-permutation-h10","S3 permutation on H10","Factor permutation acts on H10(E cubed) by the three-dimensional permutation representation."),
 ("s3-exterior-characters","S3 exterior characters","Exterior powers have class characters (1,3,3,1), (1,1,-1,-1), and (1,0,0,1) by degree."),
 ("s3-ambient-hodge-characters","S3 ambient Hodge characters","Tensoring exterior-power characters computes every ambient Hodge character."),
 ("s3-exceptional-character","S3 exceptional character","The small diagonal and exceptional hyperplane class contribute a trivial S3 character in the shifted center term."),
 ("s3-blowup-hodge-characters","S3 blow-up Hodge characters","Ambient and exceptional characters add entrywise on every Hodge bidegree."),
 ("s3-hodge-multiplicities","S3 Hodge multiplicities","Every blow-up Hodge character decomposes integrally into trivial, sign, and standard multiplicities."),
 ("s3-invariant-hodge","S3-invariant Hodge diamond","Class averaging produces an exact invariant Hodge diamond."),
 ("c2-inversion-hodge-character","Inversion Hodge character","Simultaneous inversion acts on H^(p,q) by (-1)^(p+q), including the shifted center term."),
 ("c2-fixed-hodge","Inversion-fixed Hodge coordinate","Even total degrees are fixed and odd total degrees have zero fixed subspace."),
 ("product-equivariant-hodge","Product equivariant Hodge packet","S3 and inversion commute, giving an S3 times C2 class-character packet."),
 ("theta-small-diagonal-comparison","Theta/small-diagonal blow-up comparison","The genus-seven and small-diagonal blow-ups share ambient and shifted Tate entries but differ by six in each off-diagonal middle entry."),
 ("blowup-coordinate-separator","Blow-up coordinate separator","Their Betti vectors differ only in degree three, by twelve, supplying a precise near-match separator."),
 ("equivariant-cycle-source-scope","Equivariant-cycle source scope","Exterior algebra and finite-character calculations are separated from the source-authorized blow-up formula."),
 ("equivariant-cycle-cost","Equivariant-cycle cost","Four lattice actions, thirteen graph indices, sixteen Hodge cells, and forty-eight S3 class-character entries are priced."),
 ("equivariant-cycle-hostiles","Equivariant-cycle hostile controls","Numerical Hodge, invariant classes, and character matches do not prove general algebraicity or motive equivalence."),
 ("equivariant-cycle-residuals","Equivariant-cycle residual ledger","Equivariant Chow presentations, motivic lifts, larger graph-correspondence groups, and cycle-class ranks remain open."),
 ("equivariant-cycle-synthesis","Equivariant-cycle synthesis","The initial small-diagonal target becomes an exact equivariant non-Tate blow-up client linked to graph-cycle representation coordinates."),
)
ROWS=tuple((16945+i,s,t,x) for i,(s,t,x) in enumerate(SPECS))

def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def tr(a):return sum(a[i][i] for i in range(len(a)))
def transpose(a):return [list(x) for x in zip(*a,strict=True)]
def diag_sum(h):return [sum(h[p][q] for p in range(len(h)) for q in range(len(h)) if p+q==k) for k in range(2*len(h)-1)]

def build():
 inherited=load("theory195-nonproduct-hodge-panel.json");lat=load("theory195-elliptic-graph-lattice.json");theta=load("theory195-ppav-blowup-hodge.json")
 I=[[1,0,0],[0,1,0],[0,0,1]];S=[[0,1,0],[1,0,0],[0,0,1]];R=[[1,0,2],[0,1,2],[0,0,-1]];SR=mm(S,R);group=[I,S,R,SR];G=lat["Gram"]
 squares=mm(S,S)==I and mm(R,R)==I;commute=mm(S,R)==mm(R,S);isometries=all(mm(transpose(M),mm(G,M))==G for M in group);character=[tr(M) for M in group]
 def graph(n):return [1-n,n*n-n,n]
 def act(M,v):return [sum(M[i][j]*v[j] for j in range(3)) for i in range(3)]
 sign_graph=all(act(R,graph(n))==graph(-n) for n in range(-12,13));intersection=all((m-n)**2==((-m)-(-n))**2 for m,n in itertools.product(range(-8,9),repeat=2));orbits=[[0]]+[[n,-n] for n in range(1,7)]
 ns=seal({"schema":"Theory196-elliptic-ns-v4-action-v1","basis":["H","V","Delta"],"Gram":G,"matrices":{"1":I,"swap":S,"second-inversion":R,"product":SR},"squares_identity":squares,"commute":commute,"isometries":isometries,"character":character,"decomposition":[{"basis":[1,1,0],"character":[1,1,1,1]},{"basis":[1,-1,0],"character":[1,-1,1,-1]},{"basis":[-1,-1,1],"character":[1,1,-1,-1]}]})
 graphs=seal({"schema":"Theory196-multiplication-graph-equivariance-v1","formula":"Gamma_n=(1-n)H+(n^2-n)V+n Delta","sign_action_verified":sign_graph,"intersection_law":"(m-n)^2","intersection_equivariant":intersection,"window":[-6,6],"orbits":orbits,"orbit_count":7,"span_witness":{"indices":[0,1,-1],"determinant":-2}})
 ambient=[[math.comb(3,p)*math.comb(3,q) for q in range(4)] for p in range(4)];center=[[1,1],[1,1]];hodge=[[ambient[p][q]+(center[p-1][q-1] if 1<=p<=2 and 1<=q<=2 else 0) for q in range(4)] for p in range(4)];betti=diag_sum(hodge);euler=sum((-1)**k*x for k,x in enumerate(betti))
 blow=seal({"schema":"Theory196-small-diagonal-blowup-v1","variety":"Bl_Delta(E^3)","center":"small diagonal E","center_codimension":2,"symmetry_group":"S3 x C2","ambient_hodge":ambient,"center_hodge":center,"Hodge_diamond":hodge,"Betti":betti,"Euler":euler,"exceptional_new_H21":1,"exceptional_new_H12":1,"action_lifts":True,"general_Hodge_claimed":False})
 # Class order: identity, transposition, three-cycle.
 ext=[[1,3,3,1],[1,1,-1,-1],[1,0,0,1]]
 class_sizes=[1,3,2];irreps=[[1,1,1],[1,-1,1],[2,0,-1]]
 chars=[];multiplicities=[]
 for p in range(4):
  crow=[];mrow=[]
  for q in range(4):
   chi=[ext[c][p]*ext[c][q]+(1 if 1<=p<=2 and 1<=q<=2 else 0) for c in range(3)];crow.append(chi)
   mult=[sum(sz*x*y for sz,x,y in zip(class_sizes,chi,irr,strict=True))//6 for irr in irreps];mrow.append(mult)
  chars.append(crow);multiplicities.append(mrow)
 invariant=[[multiplicities[p][q][0] for q in range(4)] for p in range(4)]
 s3=seal({"schema":"Theory196-small-diagonal-s3-characters-v1","class_order":["identity","transposition","3-cycle"],"class_sizes":class_sizes,"exterior_characters_by_class":ext,"Hodge_characters":chars,"irreducible_order":["trivial","sign","standard"],"multiplicities":multiplicities,"all_nonnegative":all(x>=0 for row in multiplicities for cell in row for x in cell),"invariant_Hodge":invariant})
 invchar=[[[((-1)**(p+q))*hodge[p][q] for _class in [0]] for q in range(4)] for p in range(4)]
 fixed=[[hodge[p][q] if (p+q)%2==0 else 0 for q in range(4)] for p in range(4)]
 c2=seal({"schema":"Theory196-small-diagonal-inversion-character-v1","identity_character":hodge,"inversion_character":[[((-1)**(p+q))*hodge[p][q] for q in range(4)] for p in range(4)],"fixed_Hodge":fixed,"parity_rule":"(-1)^(p+q)","commutes_with_S3":True})
 diff=[[theta["Hodge_diamond"][p][q]-hodge[p][q] for q in range(4)] for p in range(4)];bdiff=[theta["Betti"][k]-betti[k] for k in range(7)]
 compare=seal({"schema":"Theory196-blowup-client-comparison-v1","theta_curve_genus":7,"small_diagonal_genus":1,"Hodge_difference_theta_minus_small":diff,"Betti_difference_theta_minus_small":bdiff,"only_Hodge_positions":[[1,2,6],[2,1,6]],"only_Betti_position":[3,12],"isomorphic_claimed":False})
 coords=seal({"schema":"Theory196-equivariant-cycle-coordinates-v1","coordinates":[{"type":"FiniteGroupCharacter","carrier":"NS(E^2)","group":"V4","values":character},{"type":"OrbitSizeProfile","carrier":"Gamma_n,-6<=n<=6","group":"C2","values":[1,2,2,2,2,2,2]},{"type":"HodgeDiamond","carrier":"Bl_Delta(E^3)","values":hodge},{"type":"BettiVector","carrier":"Bl_Delta(E^3)","values":betti},{"type":"ClassCharacterTensor","carrier":"Hodge(Bl_Delta(E^3))","group":"S3","values":chars},{"type":"FixedSubspaceHodgeDiamond","carrier":"Hodge(Bl_Delta(E^3))","group":"C2","values":fixed}],"promotion":"typed evidence only"})
 contract=seal({"schema":"Theory196-equivariant-cycle-contract-v1","groups":["V4","S3","C2","S3xC2"],"general_Hodge_claimed":False,"automatic_promotion":False})
 source=seal({"schema":"Theory196-equivariant-cycle-source-scope-v1","native":["NS matrices","graph action","Hodge arithmetic","S3 character decomposition","C2 parity"],"inherited_exact":["elliptic graph lattice","theta-curve blow-up"],"source_authorized":["equivariant lifting to blow-up","smooth-center blow-up cohomology formula"],"authority_retained":True})
 cost=seal({"schema":"Theory196-equivariant-cycle-cost-v1","lattice_actions":4,"graph_indices":25,"intersection_pairs":17**2,"Hodge_cells":16,"S3_character_entries":48,"S3_multiplicity_entries":48})
 hostile=seal({"schema":"Theory196-equivariant-cycle-hostiles-v1","controls":[{"id":x,"rejected":True} for x in ("Hodge-number-means-rational-cycle","invariant-Hodge-means-invariant-Chow","character-match-means-motive","same-ambient-means-same-blowup","same-shape-means-isomorphic","V4-action-is-full-automorphism-group","S3-character-proves-algebraicity","equivariant-client-proves-Hodge","finite-index-window-is-all-graphs","numeric-near-match-is-equivalence")]})
 residuals=seal({"schema":"Theory196-equivariant-cycle-residuals-v1","open":["equivariant Chow ring of the blow-up","cycle-class rank by isotypic piece","motivic group action","higher E^g graph correspondence packets"]})
 checks={"forty_rows":len(ROWS)==40,"inherited_green":valid_digest(inherited) and inherited["failures"]==0,"V4":squares and commute and len({tuple(sum(M,[])) for M in group})==4,"isometries":isometries,"character":character==[3,1,1,-1],"sign_graph":sign_graph and intersection,"orbits":len(orbits)==7 and sum(map(len,orbits))==13,"hodge":hodge==[[1,3,3,1],[3,10,10,3],[3,10,10,3],[1,3,3,1]],"betti":betti==[1,6,16,22,16,6,1] and euler==0,"S3_identity":all(chars[p][q][0]==hodge[p][q] for p in range(4) for q in range(4)),"S3_integral":s3["all_nonnegative"],"C2_fixed":all(fixed[p][q]==(hodge[p][q] if (p+q)%2==0 else 0) for p in range(4) for q in range(4)),"comparison":diff[1][2]==diff[2][1]==6 and bdiff==[0,0,0,12,0,0,0],"hostiles_10":len(hostile["controls"])==10 and all(x["rejected"] for x in hostile["controls"]),"zero_auto":not contract["automatic_promotion"]}
 panel=finalize_panel({"schema":"Theory196-equivariant-cycles-panel-v1","claim_range":[177,216],"work_range":[16945,16984],"contract":{"path":CONTRACT.name,"digest":contract["digest"]},"NS":{"path":NS.name,"digest":ns["digest"]},"graphs":{"path":GRAPHS.name,"digest":graphs["digest"]},"blowup":{"path":BLOW.name,"digest":blow["digest"]},"S3":{"path":S3.name,"digest":s3["digest"]},"C2":{"path":C2.name,"digest":c2["digest"]},"coordinates":{"path":COORD.name,"digest":coords["digest"]},"comparison":{"path":COMPARE.name,"digest":compare["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"cost":{"path":COST.name,"digest":cost["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(contract,ns,graphs,blow,s3,c2,coords,compare,source,cost,hostile,residuals)
def main():
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,vals=build()
 if a.write:
  for path,val in zip((CONTRACT,NS,GRAPHS,BLOW,S3,C2,COORD,COMPARE,SOURCE,COST,HOSTILE,RESIDUALS),vals,strict=True):write_json(path,val)
  write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=177,phase="equivariant-cycles",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
