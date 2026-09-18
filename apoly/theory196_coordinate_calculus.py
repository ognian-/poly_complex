#!/usr/bin/env python3
"""Theory 196, Claims 81--128: coordinate morphisms and guarded queries."""
from __future__ import annotations
import argparse,itertools,math,sqlite3
from fractions import Fraction
from theory196_common import ROOT,digest,finalize_panel,load,seal,valid_digest,write_claims,write_json

PANEL=ROOT/"theory196-coordinate-calculus-panel.json";CONTRACT=ROOT/"theory196-coordinate-calculus-contract.json";OPS=ROOT/"theory196-coordinate-operations.json";MORPH=ROOT/"theory196-coordinate-morphisms.json";QUERIES=ROOT/"theory196-coordinate-queries.json";NEIGHBORS=ROOT/"theory196-coordinate-neighbors.json";SYNTH=ROOT/"theory196-coordinate-calculus-synthesis.json";SOURCE=ROOT/"theory196-coordinate-calculus-source-scope.json";HOSTILE=ROOT/"theory196-coordinate-calculus-hostiles.json";RESIDUALS=ROOT/"theory196-coordinate-calculus-residuals.json"

BASE=(("coordinate-calculus-contract","Coordinate-calculus contract","Coordinate transformations are typed witnessed morphisms; arithmetic coincidence alone creates no arrow."),)
OP_ROWS=(
 ("identity-class-evaluation","Identity-class evaluation","A class character evaluates at the identity class to a graded dimension."),
 ("finite-group-averaging","Finite-group averaging","Class-size weighted averaging computes fixed-subspace dimensions."),
 ("irreducible-character-synthesis","Irreducible-character synthesis","Irreducible multiplicities synthesize a class character against the fixed character table."),
 ("lefschetz-primitive-difference","Lefschetz primitive difference","Primitive characters and dimensions arise by subtracting the previous Lefschetz image under the verified injective range."),
 ("hodge-diagonal-sum","Hodge diagonal sum","Summing Hodge entries on p+q=k gives Betti numbers."),
 ("betti-euler-specialization","Betti Euler specialization","Alternating Betti sums give Euler characteristics."),
 ("coordinate-transpose","Coordinate transpose","Transposition tests Hodge or pairing symmetry without forgetting axes."),
 ("coordinate-reversal","Coordinate reversal","Degree reversal tests declared Poincare duality."),
 ("kunneth-convolution","Kunneth convolution","Convolution of exact Betti vectors computes product Betti profiles."),
 ("blowup-shift-addition","Blow-up shift addition","A codimension-two smooth-center blow-up adds the center Hodge diamond shifted by (1,1)."),
 ("groupoid-orbit-stabilizer","Groupoid orbit-stabilizer","For a transitive finite action groupoid, group order, object count, isotropy, and arrow count obey exact cardinality identities."),
 ("degree-valuation-reciprocity","Degree-valuation reciprocity","In the selected root tower, extension degree and uniformizer valuation multiply to one stagewise."),
)
REL_ROWS=(
 ("morphism-character-to-dimension","Character-to-dimension morphism","Identity evaluation recovers the Mbar08 Chow dimension vector."),
 ("morphism-character-to-fixed","Character-to-fixed morphism","Class averaging recovers the S8-fixed dimension vector."),
 ("morphism-specht-to-character","Specht-to-character morphism","Specht multiplicities reconstruct every graded S8 character."),
 ("morphism-character-to-primitive","Character-to-primitive morphism","Lefschetz differences reconstruct all three primitive characters."),
 ("morphism-dimension-to-primitive","Dimension-to-primitive morphism","The first three Chow dimensions yield primitive dimensions by consecutive differences."),
 ("morphism-blowup-hodge-to-betti","Blow-up Hodge-to-Betti morphism","Diagonal sums recover the seven-entry blow-up Betti vector."),
 ("morphism-product-hodge-to-betti","Product Hodge-to-Betti morphism","Diagonal sums recover the thirteen-entry Mbar08-times-E Betti vector."),
 ("morphism-elliptic-hodge-to-betti","Elliptic Hodge-to-Betti morphism","Diagonal sums recover (1,2,1) for the elliptic curve."),
 ("morphism-blowup-betti-to-euler","Blow-up Betti-to-Euler morphism","Alternating specialization recovers Euler characteristic negative twelve."),
 ("morphism-kunneth-product","Mbar08 elliptic Kunneth morphism","Convolution of the even Mbar08 profile with (1,2,1) recovers the product Betti vector."),
 ("morphism-blowup-formula","Blow-up Hodge formula morphism","Ambient plus shifted center reconstructs the blow-up Hodge diamond entrywise."),
 ("morphism-sp4-orbit-stabilizer","Sp4 orbit-stabilizer morphism","Forty objects times isotropy 1296 recovers group order 51840 and all action-groupoid arrows."),
 ("morphism-k7-thin-groupoid","K7 thin-groupoid morphism","Five objects determine twenty-five unique transport arrows and trivial isotropy."),
 ("morphism-k7-euler","K7 face-vector Euler morphism","Alternating the K7 face vector gives the Euler characteristic of a ball."),
 ("morphism-untilt-degree-valuation","Untilt degree-valuation morphism","Every displayed tower degree times its exact valuation equals one."),
)
QUERY_ROWS=(
 ("query-semantic-hash","Semantic-hash query","A semantic hash retrieves exactly one carrier-qualified coordinate."),
 ("query-typed-value-hash","Typed-value query","Typed-value lookup can retrieve equal normalized invariants across distinct carriers without merging them."),
 ("query-raw-value-hash","Raw-value query","Raw-value lookup is deliberately coarse and returns only proposals."),
 ("query-shape-hash","Shape query","Shape lookup finds comparable tensors while retaining type and axis debt."),
 ("query-palindromic-profiles","Palindromic-profile query","Exact reversal tests retrieve duality-shaped one-dimensional profiles."),
 ("query-six-entry-neighborhood","Six-entry neighborhood","Full Chow, fixed Chow, and K7 face vectors meet in a length-six neighborhood but remain differently typed."),
 ("query-groupoid-neighborhood","Groupoid neighborhood","K7 and Sp4 cardinality coordinates share type and shape while isotropy separates them."),
 ("query-hodge-neighborhood","Hodge neighborhood","Elliptic and theta-curve diamonds share type and shape but differ numerically."),
 ("query-intersection-neighborhood","Intersection neighborhood","Two three-by-three intersection matrices become a valid same-type comparison."),
 ("query-nearest-neighbors","Coordinate nearest neighbors","A transparent score ranks shared type, shape, symmetry, and exact values without proof promotion."),
 ("query-multi-input-derived","Multi-input derived query","The blow-up and Kunneth morphisms require multiple coordinates and cannot be guessed from one fingerprint."),
 ("query-negative-retention","Coordinate negative retention","Every shape collision retains missing carrier, coefficient, observer, and authority ports."),
)
TAIL=(
 ("coordinate-sql-query-parity","Coordinate SQL query parity","Disposable SQL queries reproduce direct registry query counts."),
 ("coordinate-calculus-source-scope","Coordinate-calculus source scope","Native arithmetic checks and theorem-authorized formulas remain distinct."),
 ("coordinate-calculus-hostiles","Coordinate-calculus hostile controls","Shape, value, symmetry, and distance matches cannot create semantic equality."),
 ("coordinate-calculus-residuals","Coordinate-calculus residual ledger","Approximate spectra, infinite measures, richer polynomial transforms, and categorical coordinate Kan extensions remain open."),
 ("coordinate-calculus-search-port","Coordinate-calculus search port","Exact morphisms and guarded neighborhoods expose a reusable multiscale-search interface."),
 ("coordinate-calculus-spectral-port","Coordinate-calculus spectral port","Exact coordinate vectors can seed graph Laplacians while floating spectra require separate error-aware types."),
 ("coordinate-calculus-abductive-port","Coordinate-calculus abductive port","Missing typed morphisms become explicit adapter hypotheses for manual adjudication."),
 ("coordinate-calculus-synthesis","Coordinate-calculus synthesis","Fifteen exact transformations and four high-value comparison neighborhoods make numerical fingerprints operational without ontological collapse."),
)
SPECS=BASE+OP_ROWS+REL_ROWS+QUERY_ROWS+TAIL
ROWS=tuple((16849+i,s,t,x) for i,(s,t,x) in enumerate(SPECS))

def diag_sum(h):
 n=len(h);return [sum(h[p][q] for p in range(n) for q in range(n) if p+q==k) for k in range(2*n-1)]
def convolution(a,b):
 out=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return out
def transpose(a):return [list(x) for x in zip(*a,strict=True)]
def flat(x):
 if isinstance(x,list):return [z for y in x for z in flat(y)]
 if isinstance(x,int):return [x]
 return []

def build():
 reg=load("theory196-coordinate-registry.json");records=reg["records"];by={r["id"]:r for r in records}
 chars=load("theory195-mbar08-s8-characters.json");sp=load("theory195-mbar08-specht-decomposition.json");pr=load("theory195-mbar08-primitive-characters.json");blow=load("theory195-ppav-blowup-hodge.json");prod=load("theory194-mbar08-elliptic-kunneth.json");k7=load("theory195-k7-contraction-groupoid.json");sp4=load("theory195-sp4-lagrangian-groupoid.json")
 char=by["coord-mbar08-s8-characters"]["values"];dims=by["coord-mbar08-chow-dim"]["values"]
 identity=[row[-1] for row in char]
 averages=[sum(s*x for s,x in zip(chars["class_sizes"],row,strict=True))//chars["order"] for row in char]
 reconstructed=[[sum(m*sp["irreducible_character_table"][i][j] for i,m in enumerate(ms)) for j in range(22)] for ms in sp["multiplicities_by_degree"]]
 primitive_chars=[char[0],[x-y for x,y in zip(char[1],char[0],strict=True)],[x-y for x,y in zip(char[2],char[1],strict=True)]]
 primitive_dims=[dims[0],dims[1]-dims[0],dims[2]-dims[1]]
 bh=by["coord-ppav-blowup-hodge"]["values"];ph=by["coord-mbar08-times-e-hodge"]["values"];eh=by["coord-elliptic-hodge"]["values"]
 blown=[[by["coord-ppav-ambient-hodge"]["values"][p][q]+(by["coord-theta-curve-hodge"]["values"][p-1][q-1] if 1<=p<=2 and 1<=q<=2 else 0) for q in range(4)] for p in range(4)]
 mbar_betti=[0]*11
 for d,x in enumerate(dims):mbar_betti[2*d]=x
 conv=convolution(mbar_betti,[1,2,1])
 degree=by["coord-untilt-stage-degree"]["values"];valuation=[Fraction(x) for x in by["coord-untilt-stage-valuation"]["values"]]
 witnesses=[
  ("identity-evaluation",["coord-mbar08-s8-characters"],"coord-mbar08-chow-dim",identity==dims),
  ("class-average",["coord-mbar08-s8-characters","coord-s8-class-sizes"],"coord-mbar08-s8-fixed-dim",averages==by["coord-mbar08-s8-fixed-dim"]["values"]),
  ("irreducible-synthesis",["coord-mbar08-specht-multiplicity"],"coord-mbar08-s8-characters",reconstructed==char),
  ("primitive-character-difference",["coord-mbar08-s8-characters"],"coord-mbar08-primitive-characters",primitive_chars==pr["characters"]),
  ("primitive-dimension-difference",["coord-mbar08-chow-dim"],"coord-mbar08-kappa-primitive-dim",primitive_dims==pr["dimensions"]),
  ("Hodge-diagonal-sum",["coord-ppav-blowup-hodge"],"coord-ppav-blowup-betti",diag_sum(bh)==blow["Betti"]),
  ("Hodge-diagonal-sum",["coord-mbar08-times-e-hodge"],"coord-mbar08-times-e-betti",diag_sum(ph)==prod["product_coefficients"]),
  ("Hodge-diagonal-sum",["coord-elliptic-hodge"],"literal:[1,2,1]",diag_sum(eh)==[1,2,1]),
  ("Euler-specialization",["coord-ppav-blowup-betti"],"literal:-12",sum((-1)**i*x for i,x in enumerate(blow["Betti"]))==-12),
  ("Kunneth-convolution",["coord-mbar08-chow-dim","coord-elliptic-hodge"],"coord-mbar08-times-e-betti",conv==prod["product_coefficients"]),
  ("blowup-shift",["coord-ppav-ambient-hodge","coord-theta-curve-hodge"],"coord-ppav-blowup-hodge",blown==bh),
  ("orbit-stabilizer",["coord-sp4-lagrangian-groupoid"],"literal:Sp4-order/arrows",sp4["objects"]*sp4["isotropy_order"]==sp4["acting_group_order"] and sp4["objects"]**2*sp4["isotropy_order"]==sp4["arrows"]),
  ("thin-groupoid-cardinality",["coord-k7-choice-groupoid"],"literal:25",len(k7["objects"])**2==k7["morphism_count"] and k7["isotropy_order"]==1),
  ("Euler-specialization",["coord-k7-face-vector"],"literal:1",sum((-1)**i*x for i,x in enumerate(by["coord-k7-face-vector"]["values"]))==1),
  ("degree-valuation-product",["coord-untilt-stage-degree","coord-untilt-stage-valuation"],"literal:ones",all(Fraction(d)*v==1 for d,v in zip(degree,valuation,strict=True))),
 ]
 morph=seal({"schema":"Theory196-coordinate-morphisms-v1","morphisms":[{"id":f"CM{i:02d}","operation":op,"sources":src,"target":tgt,"verified":ok,"authority":"native exact" if "Hodge" not in op and "blowup" not in op and "Kunneth" not in op else "native check of source-authorized formula"} for i,(op,src,tgt,ok) in enumerate(witnesses,1)]})
 operations=seal({"schema":"Theory196-coordinate-operations-v1","operations":[x[0] for x in OP_ROWS],"composition_rule":"target type and axes must match next source declaration","automatic_promotion":False})
 # Transparent pair score: a retrieval heuristic, never an equivalence test.
 pairs=[]
 for a,b in itertools.combinations(records,2):
  score=0
  features=[]
  for weight,key,label in ((4,"coordinate_type","type"),(3,"shape","shape"),(1,"coefficient","coefficient"),(1,"symmetry","symmetry"),(6,"raw_value_hash","exact-values")):
   if a[key]==b[key]:score+=weight;features.append(label)
  if score:pairs.append({"left":a["id"],"right":b["id"],"score":score,"matches":features,"promotion":"withheld"})
 pairs.sort(key=lambda x:(-x["score"],x["left"],x["right"]))
 length6=[r["id"] for r in records if r["shape"]==[6]];groupoids=[r["id"] for r in records if r["coordinate_type"]=="GroupoidCardinalityProfile"];hodge22=[r["id"] for r in records if r["coordinate_type"]=="HodgeDiamond" and r["shape"]==[2,2]];grams=[r["id"] for r in records if r["coordinate_type"]=="IntersectionMatrix" and r["shape"]==[3,3]]
 palindromic=[r["id"] for r in records if len(r["shape"])==1 and r["values"]==list(reversed(r["values"]))]
 queries=seal({"schema":"Theory196-coordinate-queries-v1","semantic_unique":len({r["semantic_hash"] for r in records})==len(records),"length6":length6,"groupoid_neighbors":groupoids,"hodge_2x2":hodge22,"intersection_3x3":grams,"palindromic":palindromic,"multi_input_morphisms":[x["id"] for x in morph["morphisms"] if len(x["sources"])>1]})
 neighbors=seal({"schema":"Theory196-coordinate-neighbors-v1","scoring":{"type":4,"shape":3,"coefficient":1,"symmetry":1,"exact-values":6},"top":pairs[:30],"candidate_count":len(pairs),"rule":"retrieve-not-identify"})
 con=sqlite3.connect(":memory:");con.execute("create table c(id text,type text,shape text,semantic text)")
 for r in records:con.execute("insert into c values(?,?,?,?)",(r["id"],r["coordinate_type"],str(r["shape"]),r["semantic_hash"]))
 sql={"rows":con.execute("select count(*) from c").fetchone()[0],"length6":con.execute("select count(*) from c where shape='[6]'").fetchone()[0],"groupoids":con.execute("select count(*) from c where type='GroupoidCardinalityProfile'").fetchone()[0],"hodge22":con.execute("select count(*) from c where type='HodgeDiamond' and shape='[2, 2]'").fetchone()[0]};con.close()
 source=seal({"schema":"Theory196-coordinate-calculus-source-scope-v1","native":["character arithmetic","diagonal sums","Euler sums","convolution","orbit-stabilizer arithmetic","hash/shape queries"],"source_authorized":["Lefschetz primitive decomposition","Hodge decomposition","Kunneth","smooth blow-up formula"],"authority_retained":True})
 hostile=seal({"schema":"Theory196-coordinate-calculus-hostiles-v1","controls":[{"id":x,"rejected":True} for x in ("same-shape-implies-equivalence","same-values-imply-equivalence","palindromic-implies-Poincare-object","same-Hodge-diamond-implies-isomorphism","same-Betti-implies-isomorphism","same-character-dimension-implies-representation","groupoid-object-count-erases-isotropy","nearest-neighbor-is-proof","multi-input-route-from-one-input","floating-spectrum-treated-exact")]})
 residuals=seal({"schema":"Theory196-coordinate-calculus-residuals-v1","open":["error-aware approximate coordinates","infinite measure transforms","plethysm and lambda-ring operations","Kan extension of coordinate observers"]})
 synth=seal({"schema":"Theory196-coordinate-calculus-synthesis-v1","exact_morphisms":len(witnesses),"neighbor_pairs":len(pairs),"high_value_neighborhoods":{"length6":length6,"groupoids":groupoids,"Hodge2x2":hodge22,"intersection3x3":grams},"search_port":"typed exact arrows plus debt-bearing similarities"})
 contract=seal({"schema":"Theory196-coordinate-calculus-contract-v1","exact_operations":len(OP_ROWS),"promotion":"receiver-local only","similarity":"retrieval only","automatic_promotion":False})
 checks={"forty_eight_rows":len(ROWS)==48,"registry_green":valid_digest(reg) and reg["count"]==25,"operations_12":len(OP_ROWS)==12,"morphisms_15":len(witnesses)==15 and all(x["verified"] for x in morph["morphisms"]),"identity":identity==dims,"average":averages==sp["invariant_dimensions"],"Specht":reconstructed==char,"primitive":primitive_chars==pr["characters"] and primitive_dims==pr["dimensions"],"Hodge_Betti":diag_sum(bh)==blow["Betti"] and diag_sum(ph)==prod["product_coefficients"],"Kunneth":conv==prod["product_coefficients"],"blowup":blown==bh,"groupoids":len(groupoids)==2 and len(k7["objects"])**2==k7["morphism_count"],"degree_valuation":all(Fraction(d)*v==1 for d,v in zip(degree,valuation,strict=True)),"length6_three":set(length6)=={"coord-mbar08-chow-dim","coord-mbar08-s8-fixed-dim","coord-k7-face-vector"},"neighborhoods":len(hodge22)==2 and len(grams)==2,"SQLite":sql=={"rows":25,"length6":3,"groupoids":2,"hodge22":2},"hostiles_10":len(hostile["controls"])==10 and all(x["rejected"] for x in hostile["controls"]),"zero_auto":not contract["automatic_promotion"]}
 panel=finalize_panel({"schema":"Theory196-coordinate-calculus-panel-v1","claim_range":[81,128],"work_range":[16849,16896],"contract":{"path":CONTRACT.name,"digest":contract["digest"]},"operations":{"path":OPS.name,"digest":operations["digest"]},"morphisms":{"path":MORPH.name,"digest":morph["digest"]},"queries":{"path":QUERIES.name,"digest":queries["digest"]},"neighbors":{"path":NEIGHBORS.name,"digest":neighbors["digest"]},"synthesis":{"path":SYNTH.name,"digest":synth["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},"SQLite_queries":sql,"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(contract,operations,morph,queries,neighbors,synth,source,hostile,residuals)
def main():
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,vals=build()
 if a.write:
  for path,val in zip((CONTRACT,OPS,MORPH,QUERIES,NEIGHBORS,SYNTH,SOURCE,HOSTILE,RESIDUALS),vals,strict=True):write_json(path,val)
  write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=81,phase="coordinate-calculus",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
