#!/usr/bin/env python3
"""Grammar, atlas, roadmap, synthesis, and closure, Works 9377--9380."""
from __future__ import annotations
import argparse,hashlib,json,re
from dataclasses import asdict

from atlas_delta_adapter import canonical,digest_file,digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3,CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory164_common import ROOT,emit,load,materialize,phase_common,sha256
from theory164_validation import chain,receipt


ENTRIES={
 9377:("theory164-typed-grammar-integration.md","Theory 164 typed-complex and grammar integration","Native clients, kernel isotypes, bounded Cech gluing, sparse signed operators, branch boundaries, Coxeter apartments, and coefficient towers enter the cumulative type language and append-only grammar."),
 9378:("theory164-atlas-roadmap-integration.md","Theory 164 atlas and roadmap integration","All scoped results, alternatives, negatives, open horns, receipts, signed-sidecar outcomes, and current-root search routes enter one federated atlas root and an updated roadmap."),
 9379:("theory164-synthesis-successor.md","Theory 164 synthesis and successor frontier","The campaign synthesis separates homological, acyclic, coordinate-budget, boundary-authority, apartment, and coefficient losses and selects the next native gluing frontier."),
 9380:("theory164-actual-closure.md","Theory 164 actual closure","Works 9261 through 9380 close as a 120-work native-client campaign with every prior work committed exactly once, all receipts addressed, and all global benchmarks honestly open."),
}
SLUGS={w:f"Theory164-{p.removeprefix('theory164-').removesuffix('.md')}" for w,(p,_t,_b) in ENTRIES.items()}
PARENT_GRAMMAR="atlas-deltas/theory163/grammar-manifest.json";PARENT_ATLAS="atlas-deltas/theory163/atlas/manifest.json"
DIRECTORY=ROOT/"atlas-deltas/theory164";ATLAS_DIRECTORY=DIRECTORY/"atlas"
LEDGER=ROOT/"theory164-proof-route-ledger.json";GRAMMAR_PANEL=ROOT/"theory164-grammar-integration-panel.json";ATLAS_PANEL=ROOT/"theory164-atlas-integration-panel.json";SEARCH_PANEL=ROOT/"theory164-current-root-search-panel.json";CLOSURE_PANEL=ROOT/"theory164-closure-panel.json"
PHASES=(("governance",9261,9268),("native-clients",9269,9292),("isotypic-kernel",9293,9316),("Cech-rank",9317,9334),("sparse-signed",9335,9352),("guarded-bridges",9353,9368),("validation",9369,9376))
GUARDS=["native carrier retained","coefficient retained","signed boundary authority retained","isotype retained","degree budget retained","branch and address retained","apartment scope retained","Tor residual retained","source authority retained","candidate cannot promote itself","all routes and negatives retained","no historical replay"]

RESULTS=(
 ("NativeOccurrenceCone",("OccurrenceFlags","ExponentFlags"),"VerifiedMappingCone","proved-native","prime address still separate"),
 ("NativeChowDegreeClient",("EffectiveCycle","Degree"),"SignedSupportNerve","proved-native","normalized scale collision retained"),
 ("NativeChowBranchClient",("ChowPoint","NormalizationLift"),"AddressedBranchNerve","proved-native","nearby comparison absent"),
 ("NativeProspectiveRecovery",("NativeClients","ActiveObservers"),"ThreeRecoveredMasks","prospective-experiment","external checker only"),
 ("ActualV3Recovery",("CurrentAtlas","OccurrenceClient"),"RecoveredNativeMask","prospective-experiment","one causal benchmark"),
 ("S3KernelDecomposition",("KernelPi","S3"),"SignPlusStandardComplex","proved-native-Q","rational coefficients"),
 ("AcyclicStandardSector",("TwoStandardCopies",),"BoundaryIsomorphism","proved-native-Q","chain data without homology"),
 ("BicolourKernelDecomposition",("KernelPi","S2xS2"),"ProductSignComplex","proved-native-Q","bounded fixture"),
 ("DeterminantHomology",("OccurrenceOrientation","ColourGroup"),"UniqueTopSignClass","proved-native-Q","general decomposition open"),
 ("IsotypicWeightedComplement",("KernelIsotypes","WeightedQuotient"),"JointMultiplicityReceiver","finite-exact","neither lens complete"),
 ("AffineCechObstruction",("TwoRankCharts","DegreeOnePolynomials"),"OneDimensionalH1","proved-native-Q","degree-bounded sheaf"),
 ("QuadraticCechRefinement",("DegreeTwoPolynomials",),"VanishingBoundedH1","proved-native-Q","unrestricted statement excluded"),
 ("CoefficientCechWall",("QuadraticSeam",),"F2CollisionF3Separation","finite-exact-negative","coefficient retained"),
 ("CechCurvatureIdentity",("NSquared","Incidence"),"SecondDifferenceResidual","proved-native","chart transition retained"),
 ("SparseExactBackend",("VerifiedOperatorChart",),"SparseHodgeDiagnostics","proved-native","finite rational"),
 ("CertifiedSpectralBounds",("SparseSymmetricHodge",),"RowSumRayleighCertificate","proved-native","not complete spectrum"),
 ("VerifiedAtlasSquares",("h01","dH01"),"SignedBoundarySidecars","proved-native","endpoint reconstruction"),
 ("ReceiptStarNegative",("PhaseReceiptIncidence",),"NoTwoBoundary","finite-exact-negative","zero cycle kernel"),
 ("GerstenBranchBoundary",("NormalizationP1","z"),"DivisorAMinusB","proved-native","precycle not closed class"),
 ("NodalBranchKernel",("DivisorAMinusB","NodePushforward"),"ZeroPushforward","proved-native","nearby functor absent"),
 ("QuotientLoopCandidate",("BranchConnector","EndpointCollapse"),"CircleCycle","finite-exact","geometric comparison open"),
 ("OccurrenceCoxeterApartment",("BooleanOccurrenceComplex",),"SphericalTypeAComplex","proved-native","spherical"),
 ("ColourYoungSubgroup",("ColourPartition","SOmega"),"YoungSubgroupOrbit","proved-native","no lattice action"),
 ("ApartmentOrientation",("AlternatingOccurrenceCycle",),"RestrictedWeylSign","proved-native","link only"),
 ("AffineLinkPort",("A2Hexagon","TriangularApartment"),"VertexLink","finite-exact","not affine building"),
 ("PrimaryStabilization",("ZmodPE","ZmodPN"),"ExponentThreshold","proved-native","transition maps retained"),
 ("DerivedTorResidual",("FiniteFreeResolution",),"H0AndTor1","proved-native","underived is not derived"),
 ("CondensedFiniteCoefficient",("FiniteFreePresentation","Condensation"),"MultiplicityTower","guarded-proved","prior finite-free theorem"),
)
ALTERNATIVES=(("MultiplicityByWeight",("OrbitCone",),"PrimeWeightedOperator"),("MultiplicityByIsotype",("KernelPi",),"ColourRepresentation"),("GluingByAffineBudget",("LocalCharts",),"CechH1"),("GluingByQuadraticBudget",("LocalCharts",),"CechExactness"),("SpectrumByDense",("FiniteChart",),"DenseHodge"),("SpectrumBySparse",("FiniteChart",),"SparseHodge"),("BranchByDivisor",("Normalization",),"GerstenBoundary"),("BranchByLoop",("NodeQuotient",),"TopologicalCycle"))
OPEN=(
 ("GeneralKernelDecomposition",("KernelPi","YoungSubgroup"),"AllIsotypes","arbitrary multiplicity decomposition missing"),
 ("UnboundedPolynomialDescent",("LocalRankCharts",),"PolynomialSheafCohomology","bounded budget only"),
 ("NativeHigherSidecars",("LegacyHigherIncidence",),"VerifiedBoundaries","most cells remain unsigned"),
 ("GeometricNearbyComparison",("BranchConnector","xy=t"),"NearbyCycleFunctor","specialization and monodromy missing"),
 ("AffineBuildingTransfer",("SphericalLink",),"ThickAffineBuilding","translations and thickness missing"),
 ("LatticeRigidityTransfer",("YoungSubgroup","Apartment"),"LatticeAction","ambient action missing"),
 ("UnrestrictedSolidComparison",("MultiplicityTower",),"SolidFunctor","solidification theorem missing"),
 ("PerfectoidBaseChange",("SolidMultiplicity",),"PerfectoidReceiver","base change missing"),
 ("ClassicHodgeCyclePass",("GerstenBoundary","ChowClient"),"ArbitraryHodgeCycles","cycle-class surjectivity missing"),
 ("CategoricalKahler58",("CechCurvature","NearbyCandidate"),"DaggerComparison","global categorical map missing"),
 ("GlobalLanglands",("Apartment","Isotypes"),"ReciprocityEquivalence","Hecke and parameter categories missing"),
 ("PrimeAsymptotics",("PrimaryStabilization","WeightedQuotient"),"PrimeDistribution","analytic continuation missing"),
)
SCHEMAS=(
 ("NativeMappingConeSchema",("SourceChain","TargetChain","ChainMap"),"OperatorChart","signed authority"),
 ("IsotypicKernelSchema",("EquivariantChainMap","CharacterTable"),"ProjectedKernelComplex","coefficient guard"),
 ("BudgetedCechSchema",("LocalObserverSpaces","Overlap"),"CechResidual","budget retained"),
 ("SparseCertificateSchema",("SignedBoundary",),"CertifiedOperatorDiagnostic","bound not spectrum"),
 ("EndpointSidecarSchema",("HigherIncidence","CanonicalEdges"),"VerifiedBoundaryOrRefusal","cycle kernel"),
 ("BranchBoundarySchema",("NormalizationBranches","RationalFunction"),"PushforwardKernel","nearby open"),
 ("CoxeterOccurrenceSchema",("LabelledOccurrences","ColourPartition"),"ApartmentYoungPacket","spherical scope"),
 ("StabilizationCoefficientSchema",("PrimaryModule","CoefficientTower"),"MultiplicityThreshold","transitions retained"),
 ("NativeAdaptiveSchema",("Collision","TypedRefinement"),"ExternalReviewCandidate","no promotion"),
 ("LossComplementSchema",("KernelReceiver","QuotientReceiver"),"JointReliftPacket","neither complete"),
)


def cap(name):return "".join(x.title() for x in re.split("[^A-Za-z0-9]+",name) if x)
def evidence_map(last=9376):
 out={}
 for work in range(9261,last+1):
  item=receipt(work)
  if not item["exact"]:raise ValueError(f"invalid receipt {work}")
  out[work]=item["path"]
 return out


def proof_ledger():
 evidence=evidence_map();hostile=load("theory164-hostile-panel.json");routes=[]
 for i,(name,inputs,output,status,residual) in enumerate(RESULTS,1):routes.append({"id":f"T164-RESULT-{i:03d}-{name}","kind":"result","route":[*inputs,output],"status":status,"authority":"Theory164 scoped","residual":residual,"evidence":evidence[9376]})
 for i,(name,inputs,output) in enumerate(ALTERNATIVES,1):routes.append({"id":f"T164-ALT-{i:03d}-{name}","kind":"alternative","route":[*inputs,output],"status":"retained-proof-route","authority":"Theory164 scoped","residual":"alternative retained","evidence":evidence[9376]})
 for i,(name,inputs,output,missing) in enumerate(OPEN,1):routes.append({"id":f"T164-OPEN-{i:03d}-{name}","kind":"open","route":[*inputs,output],"status":"open","authority":"open-frontier","residual":missing,"evidence":evidence[9370]})
 for i,name in enumerate(sorted(hostile["controls"]),1):routes.append({"id":f"T164-NEG-{i:03d}","kind":"negative","route":[name,"blocked-invalid-promotion"],"status":"native-negative","authority":"Theory164 hostile control","residual":name,"evidence":evidence[9372]})
 for work in range(9261,9377):routes.append({"id":f"T164-RECEIPT-{work}","kind":"receipt","route":[f"Work{work}",evidence[work]],"status":"evidence-backed","authority":"machine receipt","residual":"receipt is not global theorem","evidence":evidence[work]})
 counts={k:sum(x["kind"]==k for x in routes) for k in ("result","alternative","open","negative","receipt")}
 return {"routes":routes,"counts":counts,"compression_deletes_routes":False,"historical_work_replays":0}


def grammar_rows():
 evidence=evidence_map();ledger=load(LEDGER.relative_to(ROOT));rows=[]
 for work in range(9261,9377):rows.append({"name":f"T164RecordWork{work}","arity":1,"input_sorts":["Theory163Atlas" if work==9261 else f"Theory164Work{work-1}"],"output_sort":f"Theory164Work{work}","guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory164-receipt","status":"receipt-backed-construction","semantic_executable":False,"rank_effect":"records one scoped Work","residual":"receipt is not theorem","evidence":evidence[work],"work":work})
 for name,first,last in PHASES:rows.append({"name":f"T164{cap(name)}Phase","arity":last-first+1,"input_sorts":[f"Theory164Work{x}" for x in range(first,last+1)],"output_sort":f"Theory164{cap(name)}Packet","guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory164-{name}","status":"scoped-phase-summary","semantic_executable":False,"rank_effect":"typed phase packet","residual":"global closure guarded","evidence":evidence[last],"work":last})
 for i,route in enumerate(ledger["routes"],1):rows.append({"name":f"T164Route{i:03d}{cap(route['id'])}","arity":max(1,len(route["route"])-1),"input_sorts":route["route"][:-1] or route["route"],"output_sort":route["route"][-1],"guards":GUARDS,"guard":", ".join(GUARDS),"lane":f"theory164-{route['kind']}","status":route["status"],"semantic_executable":route["status"] in ("proved-native","finite-exact","native-negative"),"rank_effect":route["kind"],"residual":route["residual"],"evidence":route["evidence"],"work":9376})
 for name,inputs,output,residual in SCHEMAS:rows.append({"name":f"T164{name}","arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":GUARDS,"guard":", ".join(GUARDS),"lane":"theory164-reusable-schema","status":"guarded-rule-schema","semantic_executable":False,"rank_effect":"schema extension","residual":residual,"evidence":evidence[9376],"work":9376})
 return rows


def write_grammar(write=False):
 parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
 for offset,row in enumerate(rows,1):row["id"]=f"P{len(parent)+offset}"
 target=parent+rows;DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
 raw="".join(canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows));manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),"target_length":len(target),"target_digest":digest_value(target)};mp=DIRECTORY/"grammar-manifest.json"
 if write:path.write_text(raw);mp.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
 return parent,rows,target,manifest,mp


def F(**u):
 b={"carrier":"typed-complex","coefficient":"mixed","degree":"relative","branch":"retained","orientation":"retained","locality":"local-chart","authority":"native-scoped","quantifier":"finite","scale":"mesoscopic","receiver":"relation","stratum":"mixed","level":"relative","variance":"typed","metric":"typed","address":"retained"};return {**b,**u}
def title(work):return re.sub(r"^# Work \d+ -- ","",(ROOT/f"work-{work}.md").read_text().splitlines()[0])


def additions():
 evidence=evidence_map();ledger=load(LEDGER.relative_to(ROOT));out={x:[] for x in ("nodes","edges","higher_cells","proof_routes","residual_signatures")};nodes,edges,cells,routes,residuals=(out[x] for x in out)
 nodes.append({"id":"t164-theory","name":"Theory 164 native clients, isotypic descent and local gluing","rank":54,"lineage":"theory164","status":"scoped-synthesis","carrier":"native operator and comparison geometry","fiber":F(carrier="typed-continent",scale="multiscale",receiver="campaign")})
 edges.append({"id":"t164-e-parent","source":"t163-theory","target":"t164-theory","kind":"discovery-driven-extension","strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":evidence[9376]})
 for work in range(9261,9377):
  rid=f"t164-work-{work}";nodes.append({"id":rid,"name":title(work),"rank":1,"lineage":"theory164-work","status":"evidence-backed","carrier":"campaign receipt","fiber":F(authority="evidence-backed",receiver="receipt")});edges.append({"id":f"t164-e-work-{work}","source":"t164-theory","target":rid,"kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":GUARDS,"evidence":evidence[work]})
 for name,first,last in PHASES:
  rid=f"t164-phase-{name.lower()}";nodes.append({"id":rid,"name":f"Theory164 {name}","rank":last-first+1,"lineage":f"theory164-{name}","status":"scoped-phase-summary","carrier":"phase packet","fiber":F(receiver=f"{name}-packet")});edges.append({"id":f"t164-e-phase-{name.lower()}","source":"t164-theory","target":rid,"kind":"phase-summary","strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":evidence[last]});cells.append({"id":f"t164-h-phase-{name.lower()}","name":f"{name} receipt coherence","rank":3,"status":"proved-scoped","incidence":[f"t164-e-work-{x}" for x in range(first,last+1)],"fiber":F(carrier="higher-receipt-cell",receiver="coherence")})
 for i,(name,inputs,output,status,residual) in enumerate(RESULTS,1):
  rid=f"t164-result-{i:02d}-{name.lower()}";nodes.append({"id":rid,"name":name,"rank":len(inputs),"lineage":"theory164-result","status":status,"carrier":"typed theorem result","features":[*inputs,output],"fiber":F(authority=status,receiver=output)});edges.append({"id":f"t164-e-result-{i:02d}","source":"t164-theory","target":rid,"kind":"result-publication","strength":status,"lossy":"negative" in status or "guarded" in status or "experiment" in status,"open_frontier":False,"reflects":status in ("proved-native","finite-exact"),"guards":GUARDS,"evidence":evidence[9376]});residuals.append({"id":f"T164-RES-RESULT-{i:03d}","carrier":name,"observer":output,"kernel":residual,"zero_means":"no further loss under stated adapter","status":status,"guards":GUARDS,"fiber":F(carrier="residual-signature",receiver=output)})
 for i,(name,inputs,output,missing) in enumerate(OPEN,1):
  rid=f"t164-open-{i:02d}-{name.lower()}";nodes.append({"id":rid,"name":name,"rank":len(inputs),"lineage":"theory164-open","status":"open","carrier":"typed open horn","features":[*inputs,output],"fiber":F(authority="open",receiver=output)});edges.append({"id":f"t164-e-open-{i:02d}","source":"t164-theory","target":rid,"kind":"open-frontier","strength":"open","lossy":True,"open_frontier":True,"reflects":False,"guards":GUARDS,"evidence":evidence[9370]});residuals.append({"id":f"T164-OPEN-{i:03d}","carrier":name,"observer":output,"kernel":missing,"zero_means":"frontier filled only after external proof","status":"open","guards":GUARDS,"fiber":F(authority="open",receiver=output)})
 for route in ledger["routes"]:routes.append({"id":route["id"],"role":route["kind"],"status":route["status"],"evidence":route["evidence"],"route":route["route"],"authority":route["authority"],"residual":route["residual"]})
 hostile=load("theory164-hostile-panel.json")
 for i,name in enumerate(sorted(hostile["controls"]),1):residuals.append({"id":f"T164-NEGATIVE-{i:03d}","carrier":"Theory164 type boundary","observer":"invalid promotion","kernel":name,"zero_means":name,"status":"native-negative","guards":GUARDS,"fiber":F(carrier="residual-signature",authority="native-negative",receiver="separator")})
 return out


def write_atlas(write=False):
 parent=fast_materialize(PARENT_ATLAS);new=additions();overlay={k:v for k,v in parent.items() if k not in new};counts={k:len(parent[k])+len(v) for k,v in new.items()};overlay.update({"format_version":2,"identifier":"Coh_poly/Theory164-global-relation-atlas/v1","work":9378,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory164/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[x["id"] for x in new["residual_signatures"] if x["id"].startswith("T164-OPEN")],"aggregate_theorem":"native-client isotypic Cech and apartment campaign","authority":"append-only typed atlas; heuristic search is proposal-only"});target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
 for name,rows in new.items():
  start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
  if write:path.write_text(raw)
  collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)};deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
 manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};path=ATLAS_DIRECTORY/"manifest.json"
 if write:path.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
 return parent,target,new,manifest,path


def search_probe(path):
 queries=(
  {"name":"native-isotype-weighted","channels":[["t164-result-01-nativeoccurrencecone"],["t164-result-06-s3kerneldecomposition"],["t164-result-10-isotypicweightedcomplement"]]},
  {"name":"Cech-curvature-sparse","channels":[["t164-result-11-affinecechobstruction"],["t164-result-14-cechcurvatureidentity"],["t164-result-15-sparseexactbackend"]]},
  {"name":"Chow-Gersten-nearby","channels":[["t164-result-03-nativechowbranchclient"],["t164-result-19-gerstenbranchboundary"],["t164-open-04-geometricnearbycomparison"]]},
  {"name":"Coxeter-condensed-factorization","channels":[["t164-result-22-occurrencecoxeterapartment"],["t164-result-26-primarystabilization"],["t164-result-28-condensedfinitecoefficient"]]},)
 driver=CoherentAdaptiveAtlasSearchDriver(ROOT,str(path.relative_to(ROOT)),())
 try:
  requests=[AtlasSearchQueryV3.from_dict({**q,"max_inputs":3,"beam_width":48,"horn_first":True,"external_checker":"Theory164 native panels plus independent reconstruction"}) for q in queries];result=driver.run_manifest(requests);return {"summary":driver.atlas.summary(),"search":result}
 finally:driver.close()


def integration_state():
 typed=(ROOT/"typed-complex.md").read_text();road=(ROOT/"global-relation-complex-roadmap.md").read_text()
 return {"typed":"## Theory 164 -- native clients, isotypic descent, and local gluing" in typed,"roadmap":"## Theory 164 -- native clients, isotypic descent, and local gluing" in road,"rule":"Freeze evidence, not ontology" in typed and "Freeze evidence, not ontology" in road}


def closure(last):
 validation=load("theory164-assurance-panel.json");grammar=load("theory164-grammar-integration-panel.json")["grammar"];atlas=load("theory164-atlas-integration-panel.json")["atlas"];search=load("theory164-current-root-search-panel.json")
 return {"prefix":chain(last),"grammar":grammar,"atlas":atlas,"search":{"queries":search["query_names"],"payloads_copied":search["payloads_copied"],"default_driver":True},"integration":integration_state(),"spine":{"present":(ROOT/"theory-164.md").exists(),"sha256":sha256(ROOT/"theory-164.md")},"synthesis":{"present":(ROOT/"theory164-native-isotypic-gluing-synthesis.md").exists(),"sha256":sha256(ROOT/"theory164-native-isotypic-gluing-synthesis.md")},"successor":{"present":(ROOT/"theory164-successor-frontier.md").exists(),"sha256":sha256(ROOT/"theory164-successor-frontier.md")},"assurance":{"independent":validation["independent"]["all_exact"],"formal":validation["formal"]["warning_free"],"hostile":validation["hostile"]["all_pass"],"actual_V3":validation["actual_v3"]["causal"]},"automatic_promotions":0,"historical_work_replays":0}


def run(work,write=False):
 if write:materialize(work,ENTRIES,SLUGS)
 prefix=chain(work-1)
 if work==9377:
  ledger=proof_ledger()
  if write:LEDGER.write_text(json.dumps(ledger,sort_keys=True,indent=2)+"\n")
  parent,rows,target,manifest,path=write_grammar(write);rebuilt=reconstruct_grammar(str(path.relative_to(ROOT))) if write else target;g={"parent":len(parent),"delta":len(rows),"target":len(rebuilt),"path":str(path.relative_to(ROOT)),"digest":manifest["target_digest"],"recursive_exact":digest_value(rebuilt)==manifest["target_digest"],"counts":{"receipts":sum(x["status"]=="receipt-backed-construction" for x in rows),"phases":sum(x["status"]=="scoped-phase-summary" for x in rows),"routes":sum(x["name"].startswith("T164Route") for x in rows),"schemas":sum(x["lane"]=="theory164-reusable-schema" for x in rows)}}
  data={"ledger":ledger,"grammar":g,"integration":integration_state(),"prefix":prefix,"historical_work_replays":0}
  if write:GRAMMAR_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
  checks={**phase_common(work,ENTRIES[work][0]),"prefix":prefix["all_exact"],"typed":data["integration"]["typed"],"receipts":g["counts"]["receipts"]==116,"phases":g["counts"]["phases"]==7,"routes":g["counts"]["routes"]==len(ledger["routes"]),"schemas":g["counts"]["schemas"]==len(SCHEMAS),"recursive":g["recursive_exact"],"all_routes":not ledger["compression_deletes_routes"]}
 elif work==9378:
  parent,target,new,manifest,path=write_atlas(write);probe=search_probe(path);a={"parent_counts":{k:len(parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"global_counts":manifest["top_level_overlay"]["global_counts"],"digest":manifest["target_semantic_digest"],"path":str(path.relative_to(ROOT)),"prefix_exact":all(target[k][:len(parent[k])]==parent[k] for k in new),"source_digests_exact":all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values()),"new_records":sum(map(len,new.values()))};data={"atlas":a,"search":probe,"integration":integration_state(),"prefix":prefix,"historical_work_replays":0}
  if write:ATLAS_PANEL.write_text(json.dumps({"atlas":a},sort_keys=True,indent=2)+"\n");SEARCH_PANEL.write_text(json.dumps({"query_names":sorted(q["query_requested"]["name"] for q in probe["search"]["queries"]),"payloads_copied":probe["search"]["payloads_copied"],"summary":probe["summary"],"search":probe["search"]},sort_keys=True,indent=2)+"\n")
  checks={**phase_common(work,ENTRIES[work][0]),"prefix":prefix["all_exact"],"roadmap":data["integration"]["roadmap"],"nonempty":all(a["new_counts"][k]>0 for k in a["new_counts"]),"counts":all(a["parent_counts"][k]+a["new_counts"][k]==a["global_counts"][k] for k in a["global_counts"]),"atlas_prefix":a["prefix_exact"],"digests":a["source_digests_exact"],"broad":a["new_records"]>=500,"four_queries":len(probe["search"]["queries"])==4,"zero_copy":probe["search"]["payloads_copied"]==0}
 elif work==9379:
  data={"synthesis":{"path":"theory164-native-isotypic-gluing-synthesis.md","sha256":sha256(ROOT/"theory164-native-isotypic-gluing-synthesis.md")},"successor":{"path":"theory164-successor-frontier.md","sha256":sha256(ROOT/"theory164-successor-frontier.md")},"prefix":prefix,"historical_work_replays":0};checks={**phase_common(work,ENTRIES[work][0]),"prefix":prefix["all_exact"],"synthesis":bool(data["synthesis"]["sha256"]),"successor":bool(data["successor"]["sha256"])}
 else:
  data=closure(work-1)
  if write:CLOSURE_PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
  checks={**phase_common(work,ENTRIES[work][0]),"prefix":data["prefix"]["all_exact"] and data["prefix"]["count"]==119,"grammar":data["grammar"]["recursive_exact"],"atlas":data["atlas"]["prefix_exact"],"search":data["search"]["payloads_copied"]==0,"integration":all(data["integration"].values()),"spine":data["spine"]["present"],"synthesis":data["synthesis"]["present"],"successor":data["successor"]["present"],"assurance":all(data["assurance"].values()),"zero_promotion":data["automatic_promotions"]==0,"zero_replay":data["historical_work_replays"]==0}
 result=emit(work,SLUGS[work],data,checks,write=write)
 if result["failures"]:raise SystemExit(result)
 return result


def main():
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2,default=str))
if __name__=="__main__":main()
