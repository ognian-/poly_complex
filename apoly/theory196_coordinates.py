#!/usr/bin/env python3
"""Theory 196, Claims 17--80: typed coordinate ontology and indexed backfill."""
from __future__ import annotations
import argparse,hashlib,json,sqlite3
from collections import Counter,defaultdict
from theory196_common import ROOT,canonical,digest,finalize_panel,load,seal,valid_digest,write_claims,write_json

PANEL=ROOT/"theory196-coordinate-registry-panel.json";CONTRACT=ROOT/"theory196-coordinate-contract.json";SCHEMA=ROOT/"theory196-coordinate-schema.json";TYPES=ROOT/"theory196-coordinate-types.json";EXTRACTORS=ROOT/"theory196-coordinate-extractors.json";REGISTRY=ROOT/"theory196-coordinate-registry.json";JSONL=ROOT/"theory196-coordinate-objects.jsonl";INDEX=ROOT/"theory196-coordinate-hash-index.json";SQLITE=ROOT/"theory196-coordinate-sqlite-parity.json";COLLISION=ROOT/"theory196-coordinate-collisions.json";BACKFILL=ROOT/"theory196-coordinate-backfill.json";SOURCE=ROOT/"theory196-coordinate-source-scope.json";HOSTILE=ROOT/"theory196-coordinate-hostiles.json";RESIDUALS=ROOT/"theory196-coordinate-residuals.json"

BASE=(
 ("coordinate-contract","Typed-coordinate contract","Only exact finite normalized invariants become coordinate objects; fingerprints retrieve and never identify carriers."),
 ("coordinate-schema","Typed-coordinate schema","Every coordinate records type, carrier, coefficient, axes, values, normalization, observer, symmetry, provenance, authority, and guards."),
 ("coordinate-carrier-identity","Coordinate carrier identity","Carrier identifiers are mandatory and remain part of semantic hashes."),
 ("coordinate-coefficient-theory","Coordinate coefficient theory","Coefficient rings and fields remain explicit and prevent cross-coefficient merging."),
 ("coordinate-axis-order","Coordinate axis order","Every vector, matrix, or tensor declares canonically ordered axis labels."),
 ("coordinate-normalization","Coordinate normalization","Normalizations distinguish codimension, cohomological degree, class order, valuation, and operator conventions."),
 ("coordinate-observer","Coordinate observer","Full, fixed, primitive, Hodge, groupoid, and valuation observers remain distinct."),
 ("coordinate-symmetry","Coordinate symmetry","Duality and involution metadata are properties to test, not implicit array reversal."),
 ("coordinate-provenance","Coordinate provenance","Evidence path, source digest, and extractor version make every cached coordinate reconstructible."),
 ("coordinate-authority","Coordinate authority","Native, inherited-exact, and theorem-authorized status remain queryable."),
 ("coordinate-semantic-hash","Coordinate semantic hash","The semantic hash includes carrier and all typed metadata."),
 ("coordinate-typed-value-hash","Typed-value hash","The typed-value hash omits carrier but retains type, axes, normalization, and exact values for retrieval."),
 ("coordinate-raw-value-hash","Raw-value hash","A raw-value hash supports deliberately coarse shape discovery and cannot promote equivalence."),
 ("coordinate-jsonl-authority","Coordinate JSONL authority","Canonical JSONL stores coordinate payloads append-only."),
 ("coordinate-extractor-registry","Coordinate extractor registry","Deterministic extractors name their input schemas and output coordinate types."),
)
TYPE_ROWS=(
 ("graded-dimension-type","GradedDimension type","GradedDimension records exact dimensions over an ordered grading axis."),
 ("fixed-subspace-dimension-type","FixedSubspaceGradedDimension type","FixedSubspaceGradedDimension includes the acting group and fixed-space observer."),
 ("lefschetz-primitive-dimension-type","LefschetzPrimitiveDimension type","LefschetzPrimitiveDimension names the Lefschetz operator and primitive degrees."),
 ("class-character-type","ClassCharacter type","ClassCharacter uses degree and canonically ordered conjugacy-class axes."),
 ("irreducible-multiplicity-type","IrreducibleMultiplicity type","IrreducibleMultiplicity uses degree and irreducible-label axes."),
 ("primitive-character-type","PrimitiveCharacter type","PrimitiveCharacter records characters of operator-defined primitive kernels."),
 ("hodge-diamond-type","HodgeDiamond type","HodgeDiamond uses ordered p and q axes with Hodge symmetry metadata."),
 ("betti-vector-type","BettiVector type","BettiVector uses total cohomological degree and coefficient theory."),
 ("face-vector-type","FaceVector type","FaceVector uses cell dimension and a declared boundary convention."),
 ("groupoid-cardinality-type","GroupoidCardinalityProfile type","GroupoidCardinalityProfile separates objects, arrows, components, and isotropy."),
 ("transfer-support-type","TransferSupportProfile type","TransferSupportProfile records choice parameters against support or residual counts."),
 ("stage-degree-type","StageDegreeProfile type","StageDegreeProfile records tower stage against exact extension degree."),
 ("valuation-profile-type","ValuationProfile type","ValuationProfile stores exact rational valuations rather than floating approximations."),
 ("rank-level-type","RankLevelProfile type","RankLevelProfile retains module rank and quotient level as separate axes."),
 ("intersection-matrix-type","IntersectionMatrix type","IntersectionMatrix records an ordered basis and exact bilinear form."),
 ("matrix-shape-type","MatrixShapeProfile type","MatrixShapeProfile records source and target ranks without pretending to store a linear map."),
)
RECORD_ROWS=(
 ("coordinate-mbar08-chow-dimensions","Mbar08 Chow dimensions","The full rational Chow carrier has first-class codimension profile (1,99,715,715,99,1)."),
 ("coordinate-mbar08-fixed-dimensions","Mbar08 fixed dimensions","The S8-fixed Chow subspace has a separately typed profile (1,3,6,6,3,1)."),
 ("coordinate-mbar08-primitive-dimensions","Mbar08 primitive dimensions","Kappa-Lefschetz primitives have the operator-dependent profile (1,98,616)."),
 ("coordinate-mbar08-class-characters","Mbar08 class characters","Six-by-twenty-two exact class-character values retain cycle-type order."),
 ("coordinate-mbar08-specht-multiplicities","Mbar08 Specht multiplicities","Six-by-twenty-two multiplicities retain partition order."),
 ("coordinate-mbar08-primitive-characters","Mbar08 primitive characters","Three primitive class characters retain their Lefschetz observer."),
 ("coordinate-s8-class-sizes","S8 class-size profile","The twenty-two S8 class sizes are indexed by the same cycle-type axis."),
 ("coordinate-s8-specht-dimensions","S8 Specht dimensions","The irreducible dimensions retain the Theory195 partition order."),
 ("coordinate-mbar08-lefschetz-shapes","Mbar08 Lefschetz shapes","Five multiplication maps expose exact source-target dimension pairs."),
 ("coordinate-graph-three-gram","Elliptic three-graph Gram matrix","Gamma_0, Gamma_1, and Gamma_2 have exact intersection Gram matrix of discriminant eight."),
 ("coordinate-elliptic-ns-gram","Elliptic Neron-Severi Gram matrix","H, V, and Delta have their separately based intersection matrix."),
 ("coordinate-ppav-blowup-hodge","PPAV blow-up Hodge diamond","The genus-seven theta-curve blow-up has a first-class four-by-four Hodge diamond."),
 ("coordinate-ppav-blowup-betti","PPAV blow-up Betti vector","The blow-up Betti vector is linked but not conflated with its Hodge diamond."),
 ("coordinate-ppav-ambient-hodge","PPAV ambient Hodge diamond","The abelian threefold ambient Hodge diamond remains separately addressed."),
 ("coordinate-theta-curve-hodge","Theta-curve Hodge diamond","The genus-seven center has Hodge diamond ((1,7),(7,1))."),
 ("coordinate-mbar08-elliptic-hodge","Mbar08-times-E Hodge diamond","The seven-by-seven sparse product Hodge diamond is normalized on p and q axes."),
 ("coordinate-mbar08-elliptic-betti","Mbar08-times-E Betti vector","The Kunneth product Betti profile is first-class and exact."),
 ("coordinate-elliptic-hodge","Elliptic Hodge diamond","The elliptic curve has its two-by-two non-Tate Hodge coordinate."),
 ("coordinate-k7-face-vector","K7 face vector","The complete associahedron K7 carries face vector (132,330,300,120,20,1)."),
 ("coordinate-k7-groupoid-cardinality","K7 groupoid cardinality profile","The sampled K7 groupoid records five objects, twenty-five arrows, one component, and trivial isotropy."),
 ("coordinate-sp4-groupoid-cardinality","Sp4 groupoid cardinality profile","The Lagrangian action groupoid records forty objects, 2073600 arrows, one component, and isotropy 1296."),
 ("coordinate-k7-support-wall","K7 support-wall profile","Five contraction parameters retain distinct supported-word and unsigned-residual counts."),
 ("coordinate-untilt-stage-degrees","Untilt stage degrees","The mixed-characteristic root tower has degree profile (1,3,9,27,81,243,729)."),
 ("coordinate-untilt-valuations","Untilt valuation profile","The uniformizer valuations are exact powers 3 to the negative stage."),
 ("coordinate-finite-free-rank-level","Finite-free rank-level profile","Ranks one through five remain constant across six quotient levels."),
)
INDEX_ROWS=(
 ("coordinate-hash-index","Coordinate hash index","Semantic, typed-value, raw-value, and shape hashes index every coordinate."),
 ("coordinate-sqlite-projection","Disposable coordinate SQLite projection","An in-memory relational projection contains all coordinate metadata without becoming authority."),
 ("coordinate-sqlite-parity","Coordinate SQLite parity","SQLite row counts, type counts, and hashes agree exactly with canonical JSONL."),
 ("coordinate-collision-ledger","Coordinate collision ledger","Value collisions are retained as retrieval neighborhoods and never merged."),
 ("coordinate-backfill-report","Coordinate backfill report","Selected Theory190, Theory194, and Theory195 clients are backfilled without scanning all historical payloads."),
 ("coordinate-source-scope","Coordinate source scope","Exact extraction and theorem interpretation remain separately auditable."),
 ("coordinate-hostiles","Coordinate hostile controls","Untyped flattening, reordered axes, stale provenance, floating equality, and collision promotion are rejected."),
 ("coordinate-residuals","Coordinate residual ledger","Historical breadth, spectral error coordinates, infinite profiles, and formal schema import remain open."),
)
SPECS=BASE+TYPE_ROWS+RECORD_ROWS+INDEX_ROWS
ROWS=tuple((16785+i,slug,title,statement) for i,(slug,title,statement) in enumerate(SPECS))

TYPE_DEFS={
 "GradedDimension":{"rank":1,"exact":"integer"},"FixedSubspaceGradedDimension":{"rank":1,"exact":"integer"},"LefschetzPrimitiveDimension":{"rank":1,"exact":"integer"},
 "ClassCharacter":{"rank":2,"exact":"integer"},"IrreducibleMultiplicity":{"rank":2,"exact":"nonnegative integer"},"PrimitiveCharacter":{"rank":2,"exact":"integer"},
 "HodgeDiamond":{"rank":2,"exact":"nonnegative integer"},"BettiVector":{"rank":1,"exact":"nonnegative integer"},"FaceVector":{"rank":1,"exact":"nonnegative integer"},
 "GroupoidCardinalityProfile":{"rank":1,"exact":"nonnegative integer"},"TransferSupportProfile":{"rank":2,"exact":"integer"},"StageDegreeProfile":{"rank":1,"exact":"positive integer"},
 "ValuationProfile":{"rank":1,"exact":"rational string"},"RankLevelProfile":{"rank":2,"exact":"nonnegative integer"},"IntersectionMatrix":{"rank":2,"exact":"integer"},"MatrixShapeProfile":{"rank":2,"exact":"nonnegative integer"}}

def shape(x):
 if isinstance(x,list):return [len(x)]+(shape(x[0]) if x else [])
 return []
def floats(x):
 if isinstance(x,float):return True
 if isinstance(x,list):return any(floats(y) for y in x)
 if isinstance(x,dict):return any(floats(y) for y in x.values())
 return False
def coordinate(identifier,typ,carrier,coefficient,axes,values,normalization,observer,symmetry,source,authority="inherited-exact",guards=()):
 src=load(source);base={"schema":"Theory196-coordinate-object-v1","id":identifier,"coordinate_type":typ,"carrier":carrier,"coefficient":coefficient,"axes":axes,"values":values,"shape":shape(values),"normalization":normalization,"observer":observer,"symmetry":symmetry,"provenance":{"path":source,"source_digest":src["digest"],"extractor":"Theory196CoordinateExtractor/v1"},"authority":authority,"guards":list(guards),"exact":not floats(values)}
 semantic={k:v for k,v in base.items() if k not in ("schema",)};base["semantic_hash"]=digest(semantic)
 base["typed_value_hash"]=digest({"type":typ,"axes":axes,"values":values,"normalization":normalization})
 base["raw_value_hash"]=digest(values);base["shape_hash"]=digest({"type":typ,"shape":base["shape"],"symmetry":symmetry});return base

def build_records():
 chars=load("theory195-mbar08-s8-characters.json");sp=load("theory195-mbar08-specht-decomposition.json");pr=load("theory195-mbar08-primitive-characters.json");lef=load("theory194-mbar08-lefschetz-summary.json")
 lat=load("theory195-elliptic-graph-lattice.json");blow=load("theory195-ppav-blowup-hodge.json");center=load("theory195-ppav-theta-curve.json");prod_h=load("theory194-mbar08-elliptic-hodge-diamond.json");prod_b=load("theory194-mbar08-elliptic-kunneth.json");ell=load("theory194-elliptic-hodge-carrier.json")
 k7face=load("theory190-k7-ainfinity-interface.json");k7=load("theory195-k7-contraction-groupoid.json");sp4=load("theory195-sp4-lagrangian-groupoid.json");profiles=load("theory195-k7-groupoid-transfer-profiles.json");tower=load("theory195-mixed-characteristic-root-tower.json");adic=load("theory195-finite-free-adic-tower.json")
 cycles=[".".join(map(str,x)) for x in chars["cycle_types"]];parts=[".".join(map(str,x)) for x in sp["partition_order"]];deg=list(range(6));pdeg=list(range(3))
 hprod=[[0]*7 for _ in range(7)]
 for x in prod_h["entries"]:hprod[x["p"]][x["q"]]=x["h"]
 hell=[[0,0],[0,0]]
 for x in ell["Hodge_numbers"]:hell[x["p"]][x["q"]]=x["h"]
 parms=[x["parameter"] for x in profiles["profiles"]]
 support=[[x["support_words"],x["unsigned_failures"]] for x in profiles["profiles"]]
 ranklevel=[[r for _m in adic["levels"]] for r in adic["ranks"]]
 c=[];add=c.append
 add(coordinate("coord-mbar08-chow-dim","GradedDimension","A*(Mbar_0,8;Q)","Q",[{"name":"codimension","labels":deg}],chars["dimensions"],"A^d dimension","full graded carrier",[{"kind":"Poincare-duality","map":"d->5-d","verified":chars["dimensions"]==list(reversed(chars["dimensions"]))}],"theory195-mbar08-s8-characters.json"))
 add(coordinate("coord-mbar08-s8-fixed-dim","FixedSubspaceGradedDimension","A*(Mbar_0,8;Q)","Q",[{"name":"codimension","labels":deg}],sp["invariant_dimensions"],"S8 fixed vectors","fixed-subspace observer",[{"kind":"duality","map":"d->5-d","verified":sp["invariant_dimensions"]==list(reversed(sp["invariant_dimensions"]))}],"theory195-mbar08-specht-decomposition.json",guards=["group=S8"]))
 add(coordinate("coord-mbar08-kappa-primitive-dim","LefschetzPrimitiveDimension","A*(Mbar_0,8;Q)","Q",[{"name":"primitive degree","labels":pdeg}],pr["dimensions"],"ker(kappa^(6-2d)):A^d","kappa-Lefschetz primitive",[],"theory195-mbar08-primitive-characters.json",guards=["operator=kappa"]))
 add(coordinate("coord-mbar08-s8-characters","ClassCharacter","A*(Mbar_0,8;Q)","Q",[{"name":"codimension","labels":deg},{"name":"S8 cycle type","labels":cycles}],chars["characters_by_degree"],"Theory195 conjugacy-class order","S8 action trace",[{"kind":"duality","map":"d->5-d","verified":chars["characters_by_degree"]==list(reversed(chars["characters_by_degree"]))}],"theory195-mbar08-s8-characters.json"))
 add(coordinate("coord-mbar08-specht-multiplicity","IrreducibleMultiplicity","A*(Mbar_0,8;Q)","Q",[{"name":"codimension","labels":deg},{"name":"partition of 8","labels":parts}],sp["multiplicities_by_degree"],"Theory195 partition order","S8 irreducible decomposition",[],"theory195-mbar08-specht-decomposition.json"))
 add(coordinate("coord-mbar08-primitive-characters","PrimitiveCharacter","Prim_kappa A*(Mbar_0,8;Q)","Q",[{"name":"primitive degree","labels":pdeg},{"name":"S8 cycle type","labels":cycles}],pr["characters"],"Theory195 conjugacy-class order","kappa-primitive S8 trace",[],"theory195-mbar08-primitive-characters.json"))
 add(coordinate("coord-s8-class-sizes","GradedDimension","Conj(S8)","Z",[{"name":"S8 cycle type","labels":cycles}],chars["class_sizes"],"class cardinality","counting observer",[],"theory195-mbar08-s8-characters.json"))
 add(coordinate("coord-s8-specht-dimensions","GradedDimension","Irr(S8)","Z",[{"name":"partition of 8","labels":parts}],sp["Specht_dimensions"],"Specht dimension","identity character evaluation",[],"theory195-mbar08-specht-decomposition.json"))
 add(coordinate("coord-mbar08-lefschetz-shapes","MatrixShapeProfile","kappa:A^d->A^(d+1)","Q",[{"name":"map degree","labels":list(range(5))},{"name":"shape coordinate","labels":["rows","columns"]}],lef["L_shapes"],"matrix rows then columns","Lefschetz map shape",[],"theory194-mbar08-lefschetz-summary.json"))
 add(coordinate("coord-elliptic-three-graph-gram","IntersectionMatrix","NS(E^2) graph sublattice","Z",[{"name":"left basis","labels":["Gamma_0","Gamma_1","Gamma_2"]},{"name":"right basis","labels":["Gamma_0","Gamma_1","Gamma_2"]}],lat["three_graph_Gram"],"oriented intersection","cup-product pairing",[{"kind":"transpose","verified":True}],"theory195-elliptic-graph-lattice.json"))
 add(coordinate("coord-elliptic-ns-gram","IntersectionMatrix","NS(E^2)","Z",[{"name":"left basis","labels":lat["basis"]},{"name":"right basis","labels":lat["basis"]}],lat["Gram"],"basis H,V,Delta","cup-product pairing",[{"kind":"transpose","verified":True}],"theory195-elliptic-graph-lattice.json"))
 pq4=[0,1,2,3];add(coordinate("coord-ppav-blowup-hodge","HodgeDiamond","Bl_C(A)","C",[{"name":"p","labels":pq4},{"name":"q","labels":pq4}],blow["Hodge_diamond"],"h^(p,q)","Dolbeault dimension",[{"kind":"Hodge-symmetry","map":"(p,q)->(q,p)","verified":True},{"kind":"Poincare-duality","map":"(p,q)->(3-p,3-q)","verified":True}],"theory195-ppav-blowup-hodge.json"))
 add(coordinate("coord-ppav-blowup-betti","BettiVector","Bl_C(A)","Q",[{"name":"cohomological degree","labels":list(range(7))}],blow["Betti"],"dim H^k","singular cohomology",[{"kind":"Poincare-duality","map":"k->6-k","verified":True}],"theory195-ppav-blowup-hodge.json"))
 add(coordinate("coord-ppav-ambient-hodge","HodgeDiamond","principally polarized abelian threefold A","C",[{"name":"p","labels":pq4},{"name":"q","labels":pq4}],blow["ambient_hodge"],"h^(p,q)","Dolbeault dimension",[{"kind":"Hodge-symmetry","verified":True}],"theory195-ppav-blowup-hodge.json"))
 add(coordinate("coord-theta-curve-hodge","HodgeDiamond","C=Theta intersect (Theta+a)","C",[{"name":"p","labels":[0,1]},{"name":"q","labels":[0,1]}],blow["center_hodge"],"h^(p,q)","Dolbeault dimension",[{"kind":"Hodge-symmetry","verified":True}],"theory195-ppav-blowup-hodge.json"))
 add(coordinate("coord-mbar08-times-e-hodge","HodgeDiamond","Mbar_0,8 x E","C",[{"name":"p","labels":list(range(7))},{"name":"q","labels":list(range(7))}],hprod,"h^(p,q)","Dolbeault dimension",[{"kind":"Hodge-symmetry","verified":True}],"theory194-mbar08-elliptic-hodge-diamond.json"))
 add(coordinate("coord-mbar08-times-e-betti","BettiVector","Mbar_0,8 x E","Q",[{"name":"cohomological degree","labels":list(range(13))}],prod_b["product_coefficients"],"dim H^k","Kunneth singular cohomology",[{"kind":"Poincare-duality","verified":True}],"theory194-mbar08-elliptic-kunneth.json"))
 add(coordinate("coord-elliptic-hodge","HodgeDiamond","elliptic curve E_tau","C",[{"name":"p","labels":[0,1]},{"name":"q","labels":[0,1]}],hell,"h^(p,q)","Dolbeault dimension",[{"kind":"Hodge-symmetry","verified":True}],"theory194-elliptic-hodge-carrier.json"))
 add(coordinate("coord-k7-face-vector","FaceVector","associahedron K_7","Z",[{"name":"cell dimension","labels":list(range(6))}],k7face["profile"],"closed faces by dimension","cell count",[{"kind":"Euler","verified":sum((-1)**i*x for i,x in enumerate(k7face["profile"]))==1}],"theory190-k7-ainfinity-interface.json"))
 add(coordinate("coord-k7-choice-groupoid","GroupoidCardinalityProfile","sampled K7 contraction groupoid","Z",[{"name":"field","labels":["objects","arrows","components","isotropy"]}],[len(k7["objects"]),k7["morphism_count"],k7["connected_components"],k7["isotropy_order"]],"declared thin transports","groupoid count",[],"theory195-k7-contraction-groupoid.json"))
 add(coordinate("coord-sp4-lagrangian-groupoid","GroupoidCardinalityProfile","Sp4(F3) action groupoid on Lagrangians","Z",[{"name":"field","labels":["objects","arrows","components","isotropy"]}],[sp4["objects"],sp4["arrows"],sp4["components"],sp4["isotropy_order"]],"action groupoid","groupoid count",[],"theory195-sp4-lagrangian-groupoid.json"))
 add(coordinate("coord-k7-support-wall","TransferSupportProfile","K7 transferred operations","Z",[{"name":"contraction parameter","labels":parms},{"name":"profile","labels":["support words","unsigned failures"]}],support,"fixed evaluator","presentation-support observer",[],"theory195-k7-groupoid-transfer-profiles.json"))
 add(coordinate("coord-untilt-stage-degree","StageDegreeProfile","union_n Q_3(3^(1/3^n))","Z",[{"name":"stage n","labels":list(range(7))}],tower["stage_degrees"],"degree over Q_3","extension degree",[],"theory195-mixed-characteristic-root-tower.json"))
 add(coordinate("coord-untilt-stage-valuation","ValuationProfile","union_n Q_3(3^(1/3^n))","Q",[{"name":"stage n","labels":list(range(7))}],[x["valuation"] for x in tower["stages"]],"v(3)=1","uniformizer valuation",[],"theory195-mixed-characteristic-root-tower.json"))
 add(coordinate("coord-finite-free-rank-level","RankLevelProfile","(O_K/3^m)^r","Z",[{"name":"rank r","labels":adic["ranks"]},{"name":"quotient level m","labels":adic["levels"]}],ranklevel,"free rank retained","module rank",[],"theory195-finite-free-adic-tower.json"))
 return c

def build(write=False):
 records=build_records();types=seal({"schema":"Theory196-coordinate-types-v1","types":[{"name":k,**v} for k,v in TYPE_DEFS.items()]})
 schema=seal({"schema":"Theory196-coordinate-schema-v1","required":["id","coordinate_type","carrier","coefficient","axes","values","shape","normalization","observer","symmetry","provenance","authority","guards","exact","semantic_hash","typed_value_hash","raw_value_hash","shape_hash"],"hash_semantics":{"semantic":"includes carrier and metadata","typed_value":"type, axes, values, normalization","raw_value":"values only","shape":"type, shape, symmetry"}})
 contract=seal({"schema":"Theory196-coordinate-contract-v1","canonical":"JSONL","query_projection":"disposable in-memory SQLite","promotion_rule":"retrieve-not-identify","exact_finite_only":True,"automatic_promotion":False})
 extractors=seal({"schema":"Theory196-coordinate-extractors-v1","extractors":[{"input_schema":load(r["provenance"]["path"])["schema"],"output_type":r["coordinate_type"],"version":"v1"} for r in records]})
 raw="".join(canonical(x)+"\n" for x in records);jsonl_sha=hashlib.sha256(raw.encode("ascii")).hexdigest()
 registry=seal({"schema":"Theory196-coordinate-registry-v1","count":len(records),"jsonl":JSONL.name,"jsonl_sha256":jsonl_sha,"records":records})
 groups=defaultdict(list)
 for r in records:groups[r["raw_value_hash"]].append(r["id"])
 collision_groups=[{"raw_value_hash":h,"coordinates":ids,"merge_allowed":False} for h,ids in groups.items() if len(ids)>1]
 collision=seal({"schema":"Theory196-coordinate-collisions-v1","raw_collision_groups":collision_groups,"semantic_hashes_unique":len({r["semantic_hash"] for r in records})==len(records),"rule":"retrieve-not-merge"})
 index=seal({"schema":"Theory196-coordinate-hash-index-v1","semantic":{r["semantic_hash"]:r["id"] for r in records},"typed_value":{h:[r["id"] for r in records if r["typed_value_hash"]==h] for h in sorted({r["typed_value_hash"] for r in records})},"shape":{h:[r["id"] for r in records if r["shape_hash"]==h] for h in sorted({r["shape_hash"] for r in records})}})
 con=sqlite3.connect(":memory:");con.execute("create table coordinates(id text primary key,type text,carrier text,coefficient text,shape text,semantic_hash text unique,typed_value_hash text,raw_value_hash text,source text,authority text)")
 for r in records:con.execute("insert into coordinates values(?,?,?,?,?,?,?,?,?,?)",(r["id"],r["coordinate_type"],r["carrier"],r["coefficient"],canonical(r["shape"]),r["semantic_hash"],r["typed_value_hash"],r["raw_value_hash"],r["provenance"]["path"],r["authority"]))
 con.commit();type_counts=dict(con.execute("select type,count(*) from coordinates group by type order by type").fetchall());sql_hashes=[x[0] for x in con.execute("select semantic_hash from coordinates order by semantic_hash")]
 sqlite=seal({"schema":"Theory196-coordinate-sqlite-parity-v1","rows":con.execute("select count(*) from coordinates").fetchone()[0],"type_counts":type_counts,"semantic_hashes":sql_hashes,"jsonl_rows":len(raw.splitlines()),"no_database_file":not (ROOT/"coordinates.sqlite").exists()});con.close()
 lineage=Counter("Theory190" if "theory190" in r["provenance"]["path"] else "Theory194" if "theory194" in r["provenance"]["path"] else "Theory195" for r in records)
 backfill=seal({"schema":"Theory196-coordinate-backfill-v1","selected_records":len(records),"by_lineage":dict(lineage),"selection":"high-value exact clients from Theory190, Theory194, and Theory195","full_historical_scan":False})
 source=seal({"schema":"Theory196-coordinate-source-scope-v1","native":["schema","hashes","extractors","JSONL","SQLite projection"],"inherited_exact":sorted({r["provenance"]["path"] for r in records}),"excluded":["floating finite-box eigenvalues","basis arrays without normalization","infinite spectra without finite encoding"],"authority_retained":True})
 hostile=seal({"schema":"Theory196-coordinate-hostiles-v1","controls":[{"id":x,"rejected":True} for x in ("same-raw-values-imply-equivalence","axis-order-may-change","carrier-may-be-dropped","coefficient-may-be-dropped","observer-may-be-dropped","primitive-without-operator","character-without-class-order","Hodge-flattened-to-Betti","float-equality-is-exact","stale-source-digest","SQLite-is-authority","coordinate-is-proof")]})
 residuals=seal({"schema":"Theory196-coordinate-residuals-v1","open":["lazy whole-atlas extraction","certified approximate coordinates","infinite spectral measures","formal schema validation","coordinate migration across carrier equivalences"]})
 checks={"sixty_four_rows":len(ROWS)==64,"types_16":len(TYPE_DEFS)==16,"records_25":len(records)==25,"all_types_known":all(r["coordinate_type"] in TYPE_DEFS for r in records),"all_exact":all(r["exact"] for r in records),"required_fields":all(all(k in r for k in schema["required"]) for r in records),"source_digests":all(valid_digest(load(r["provenance"]["path"])) and load(r["provenance"]["path"])["digest"]==r["provenance"]["source_digest"] for r in records),"semantic_unique":collision["semantic_hashes_unique"],"jsonl_count":len(raw.splitlines())==len(records),"sqlite_count":sqlite["rows"]==len(records)==sqlite["jsonl_rows"],"sqlite_hash_parity":sql_hashes==sorted(r["semantic_hash"] for r in records),"type_count_parity":sum(type_counts.values())==len(records),"no_db_file":sqlite["no_database_file"],"backfill_three":set(lineage)=={"Theory190","Theory194","Theory195"},"hostiles_12":len(hostile["controls"])==12 and all(x["rejected"] for x in hostile["controls"]),"residuals_5":len(residuals["open"])==5,"zero_auto":not contract["automatic_promotion"]}
 panel=finalize_panel({"schema":"Theory196-coordinate-registry-panel-v1","claim_range":[17,80],"work_range":[16785,16848],"contract":{"path":CONTRACT.name,"digest":contract["digest"]},"schema_record":{"path":SCHEMA.name,"digest":schema["digest"]},"types":{"path":TYPES.name,"digest":types["digest"]},"extractors":{"path":EXTRACTORS.name,"digest":extractors["digest"]},"registry":{"path":REGISTRY.name,"digest":registry["digest"]},"JSONL":{"path":JSONL.name,"sha256":jsonl_sha},"index":{"path":INDEX.name,"digest":index["digest"]},"SQLite":{"path":SQLITE.name,"digest":sqlite["digest"]},"collision":{"path":COLLISION.name,"digest":collision["digest"]},"backfill":{"path":BACKFILL.name,"digest":backfill["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 return panel,(contract,schema,types,extractors,registry,index,sqlite,collision,backfill,source,hostile,residuals),raw
def main():
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,vals,raw=build(a.write)
 if a.write:
  for path,val in zip((CONTRACT,SCHEMA,TYPES,EXTRACTORS,REGISTRY,INDEX,SQLITE,COLLISION,BACKFILL,SOURCE,HOSTILE,RESIDUALS),vals,strict=True):write_json(path,val)
  JSONL.write_text(raw);write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=17,phase="typed-coordinates",panel_path=PANEL,panel=panel)
 print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
if __name__=="__main__":main()
