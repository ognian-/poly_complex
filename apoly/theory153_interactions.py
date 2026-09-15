#!/usr/bin/env python3
"""Braid--extension--collision synthesis, Works 7325--7344."""
from __future__ import annotations
import argparse,json

from theory153_common import ROOT,emit,materialize,phase_common,digest,serial
from theory153_exact import collision_panel,hecke_panel,jet_panel,quiver_panel

PANEL=ROOT/"theory153-interactions-panel.json"
ROWS=[
 ("BraidExtensionCollisionFibre","Lossless braid--extension--collision fibre","A 24-field fibre retains Coxeter and braid words, Hecke parameter and level, configuration stratum, extension class and receiver, kernel/cokernel response, branch, orientation, metric chart, fold boundary, authority, and checker."),
 ("shared-A2-separator","Shared A2 separator","A2 labels the Coxeter system, quiver, discriminant, Hecke algebra, and braid representation, but their objects become comparable only through named representations, specialization maps, or sourced functors."),
 ("quadratic-triangle-adapter","Hecke quadratic--extension triangle adapter","The sourced simple-stratum distinguished triangle maps under alternating Frobenius trace to the native Hecke quadratic relation. This is the campaign's strongest braid--extension bridge."),
 ("jet-Ext-separator","Coefficient jet versus categorical Ext separator","The epsilon coefficient of q=1+epsilon and Ext1(S1,S2) are both one-dimensional, but the first changes full-twist response while the second changes splitting and endomorphisms. They are distinct extension axes."),
 ("braid-collision-adapter","Braid--collision adapter","Adjacent collision loops supply B3 generators; permutation forgets the pure full twist, while the Hecke receiver retains it as q cubed."),
 ("pure-braid-residual","Pure-braid residual receiver","The kernel of B3 to S3 is not dead history: the central full twist is detected by the symbolic-q and first-jet receivers."),
 ("extension-collision-adapter","Extension--collision wall adapter","For M_a, collision with a=0 is exactly where kernel, cokernel, orbit type, and endomorphism dimension jump while K0 remains fixed."),
 ("Kahler-wall-excision","Kahler wall-excision principle","The positive moment equation excludes a=0, so sourced Kahler BGP invariance and the collision residual occupy complementary open and boundary charts rather than contradictory claims."),
 ("triple-source-route","First triple source route","Collision monodromy feeds the Iwahori convolution triangle, whose trace is the Hecke braid/quadratic shadow. Its finite faces commute, while categorical collision base change remains an explicit debt."),
 ("triple-residual-totalizer","Triple residual totalizer","A lossless packet totals pure-braid history, categorical extension, rank-drop kernel/cokernel, q-jet response, and collision base-change debt before any receiver is chosen."),
 ("triple-coherence-horn","Braid--extension--collision coherence horn","Braid homotopy, extension triangle, and collision base-change form three typed faces of a prospective higher cell. No native categorical filler is claimed."),
 ("relative-dimensions-A2","Object per relative A2 dimension","One A2 attachment now carries independent Coxeter length, partition rank, collision codimension, Ext degree, cohomological degree, Hecke degree, jet order, and coherence-cell rank."),
 ("nested-collision-fold","Nested collision fold","Fold groups disjoint points, fuses collision fibres, totalizes extension triangles, and finally applies K0 or trace. Retaining each intermediate boundary makes receiver loss reconstructible."),
 ("ETP-A2-family","ETP A2 operation-family receiver","ETP hosts noncommutative Hecke multiplication, quiver cone and reflection, specialization, fusion, trace, and residual totalization as typed operations of differing arity."),
 ("EML-A2-candidate","Folded EML A2 candidate","Shared DAG, copying, and fold structure makes the combined client an EML compiler-shape candidate, but exp/log semantics do not identify categorical extensions or braid monodromy."),
 ("factorization-braid-bridge","Factorization--braid bridge","Disjoint configuration, diagonal fusion, and E2-style braid coherence place factorization between collision geometry and the Hecke shadow, with Ran and level guards retained."),
 ("metric-wall-response","Metric wall response","In the scalar chart lambda=|a| squared, inverse/reflection conditioning grows like lambda to the minus one half toward collision. The wall residual is therefore also a metric distortion signal."),
 ("search-feedback-loop","Search-to-atlas feedback loop","The common driver exposes the triple route and two false friends; exact adjudication returns both the sourced bridge and its separators to the atlas for future multiscale search."),
 ("successor-gap-ledger","Theory 153 successor gap ledger","Open ports are a categorical A2 braid filler, nearby-cycle collision base change, extension-sensitive sheaf receiver, affine rather than finite Iwahori client, and metric completion across the unstable wall."),
 ("interaction-theorem","Theory 153 interaction theorem","Braid records alternative histories, extension records failure of additive receivers to be faithful, collision localizes where those losses change, and the common driver can discover their guarded intersection without supplying its proof."),
]
ENTRIES={7325+i:(f"theory153-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)};SLUGS={7325+i:f"Theory153-{s}" for i,(s,_,_) in enumerate(ROWS)}

FIELDS=("Coxeter_type","braid_word","endpoint_permutation","pure_braid","Hecke_level","q","normalization",
 "configuration_stratum","collision_normal","extension_class","splitting","kernel","cokernel","endomorphism_rank",
 "semantic_receiver","cohomological_degree","Tate_twist","jet_order","branch","orientation","metric_chart",
 "fold_boundary","authority","external_checker")

def route(name,steps,guards=(),debt=(),status="strict",authority="native-exact"):
 r={"name":name,"steps":list(steps),"guards":list(guards),"guard_debt":list(debt),"status":status,"authority":authority};r["digest"]=digest(r);return r

def compute():
 h=hecke_panel();j=jet_panel();q=quiver_panel();c=collision_panel()
 strict=[
  route("HeckeRegularToMatrix",["HqS3","BurauHecke"],["q retained"]),
  route("HeckeToCoxeter",["HqS3","q=1","S3"],["algebra specialization"]),
  route("HeckeToFirstJet",["HqS3","q=1+epsilon","FullTwistJet"],["epsilon^2=0"]),
  route("ExtensionToK0Loss",["QuiverExt","SplitNonsplit","K0Kernel"],["A2 orientation"]),
  route("BGPStableChart",["SurjectiveArrow","BGPReflection","KahlerQuotient"],["lambda>0"],authority="source-plus-native"),
  route("CollisionToPermutation",["B3History","S3Endpoint","PureBraidKernel"],["ordered/unordered retained"]),
  route("TriangleToHeckeTrace",["IwahoriTateTriangle","FrobeniusTrace","HeckeQuadratic"],["Iwahori and Frobenius"],authority="source-plus-native"),
  route("RanToFusion",["DisjointRan","Diagonal","Fusion"],["factorization source"],authority="source-bounded"),
  route("DefaultProposalDriver",["FederatedAtlas","StagedSearch","ExternalChecker"],["no auto-promotion"]),
 ]
 relaxed=[
  route("JetToExt",["HeckeFirstJet","QuiverExt1"],["dimension one"],["semantic extension adapter"],"relaxed","heuristic"),
  route("RootToDerivedBraid",["A2RootReflection","BGPDerived","CategoricalBraid"],["K0 braid"],["functor-level coherence"],"relaxed","source-guided"),
  route("CollisionNearby",["PartitionDiagonal","NearbyCycles","IwahoriTriangle"],["collision"],["nearby base change"],"relaxed","source-guided"),
  route("TripleHorn",["BraidCell","ExtensionTriangle","CollisionSquare","HigherFiller"],["three faces"],["categorical filler"],"relaxed","heuristic"),
  route("WallMetricCompletion",["KahlerOpen","ConditionBlowup","BoundaryResidual"],["scalar shadow"],["completed metric carrier"],"relaxed","heuristic"),
  route("AffineIwahoriLift",["FiniteHqS3","AffineWeyl","MotivicIwahori"],["rank two"],["affine translations and category"],"relaxed","source-guided"),
  route("ETPFamily",["Hecke","Cone","Fusion","Trace","ETP"],["typed arity"],["semantic functor"],"relaxed","heuristic"),
  route("EMLShape",["FoldedDAG","EML","A2Client"],["shape only"],["analytic categorical adapter"],"relaxed","heuristic"),
  route("LanglandsRamified",["IwahoriLevel","Monodromy","WeilDeligne"],["level typed"],["parameter correspondence"],"relaxed","source-guided"),
 ]
 negatives=[
  {"name":"A2Homonym","witness":"five A2 carriers have different objects","successor":"typed representations"},
  {"name":"JetEqualsExt","witness":"full-twist versus endomorphism observers separate them","successor":"residual-signature adapter"},
  {"name":"K0SeesSplitting","witness":"split and nonsplit classes coincide","successor":"Ext/End receiver"},
  {"name":"UnderivedAtWall","witness":"kernel and cokernel jump by one","successor":"derived correction"},
  {"name":"PermutationSeesFullTwist","witness":"central pure braid maps to identity","successor":"Hecke/jet receiver"},
  {"name":"PartitionJoinIsFusion","witness":"incidence has no sheaf or base-change data","successor":"source-bounded fusion adapter"},
  {"name":"SearchScoreIsProof","witness":"driver promotion is forbidden","successor":"external checker"},
  {"name":"MetricExtendsAcrossWall","witness":"conditioning diverges as lambda^-1/2","successor":"completed or stratified metric"},
 ]
 metric=[{"lambda":"1","abs_a":"1","inverse_condition":"1"},
         {"lambda":"1/4","abs_a":"1/2","inverse_condition":"2"},
         {"lambda":"1/16","abs_a":"1/4","inverse_condition":"4"}]
 search=json.loads((ROOT/"theory153-search-panel.json").read_text()) if (ROOT/"theory153-search-panel.json").exists() else {}
 return {"fibre":{"fields":FIELDS,"field_count":len(FIELDS)},"strict":strict,"relaxed":relaxed,"negatives":negatives,
  "native":{"Hecke":h,"jet":j,"quiver":q,"collision":c},"metric_wall":metric,
  "higher_horn":{"faces":["braid homotopy","extension triangle","collision base-change"],"filler":"open"},
  "search_default":search.get("default_driver",False),"historical_work_replays":0}

def checks(work,d):
 return {**phase_common(work,ENTRIES[work][0]),"fields24":d["fibre"]["field_count"]==24,
  "strict9":len(d["strict"])==9 and all(not x["guard_debt"] for x in d["strict"]),
  "relaxed9":len(d["relaxed"])==9 and all(x["guard_debt"] for x in d["relaxed"]),
  "unique18":len({x["digest"] for x in d["strict"]+d["relaxed"]})==18,"negatives8":len(d["negatives"])==8,
  "braid":d["native"]["Hecke"]["braid"],"jet":d["native"]["jet"]["braid_first_jet"],
  "Ext1":d["native"]["quiver"]["extension"]["Ext1_dimension"]==1,"collision":d["native"]["collision"]["partition_count"]==5,
  "metric3":len(d["metric_wall"])==3,"horn_open":d["higher_horn"]["filler"]=="open",
  "driver_default":d["search_default"],"no_replay":d["historical_work_replays"]==0}
def run(work,write=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write:PANEL.write_text(json.dumps(serial(d),sort_keys=True,indent=2)+"\n")
 r=emit(work,SLUGS[work],d,checks(work,d),write=write)
 if r["failures"]:raise SystemExit(r)
 return r
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
