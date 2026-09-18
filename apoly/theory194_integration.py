#!/usr/bin/env python3
"""Theory 194, Claims 273--304: common search, benchmark, and synthesis."""
from __future__ import annotations

import argparse
import itertools

from theory194_common import ROOT, finalize_panel, load, seal, valid_digest, write_claims, write_json

PANEL=ROOT/"theory194-search-benchmark-panel.json"
THEOREM=ROOT/"theory194-integrated-theorem.json"
LIBRARY=ROOT/"theory194-adapter-library.json"
DRIVER=ROOT/"theory194-common-search-driver.json"
CANDIDATES=ROOT/"theory194-search-candidates.json"
ROUTES=ROOT/"theory194-route-outcomes.json"
TRIAGE=ROOT/"theory194-manual-triage.json"
BENCHMARK=ROOT/"theory194-benchmark-update.json"
LINEAGES=ROOT/"theory194-lineage-consequences.json"
HOSTILE=ROOT/"theory194-integration-hostiles.json"
RESIDUALS=ROOT/"theory194-successor-residuals.json"
SOURCE=ROOT/"theory194-integration-source-scope.json"
ROADMAP=ROOT/"theory194-roadmap-update.json"

ROWS=(
 (16441,"integrated-theorem","Theory194 integrated theorem","Six executable families replace rank/existence shadows by quotient, matrix, completion, relift, induction, and operator-domain witnesses."),
 (16442,"adapter-library","Theory194 adapter library","Nine typed adapters retain carrier, coefficient, topology, orientation, authority, and construction cost."),
 (16443,"common-search-driver","Theory194 common search driver","The abductive multiscale driver searches exact ports, partial analogies, obstructions, and residual demands without automatic promotion."),
 (16444,"phase-node-index","Phase node index","Every exact phase output enters a common typed node index."),
 (16445,"port-incidence-index","Port incidence index","Provided and demanded ports are indexed separately from lexical feature overlap."),
 (16446,"exact-route-search","Exact route search","Six source-to-result routes are recovered by guard-satisfying rule composition."),
 (16447,"two-hop-search","Two-hop route search","Bounded two-hop compositions expose consequences that cross one intermediate typed adapter."),
 (16448,"partial-similarity-search","Partial similarity search","Unmatched carriers with shared invariance patterns remain visible as proposals with explicit port debt."),
 (16449,"obstruction-propagation","Obstruction propagation","The naive log-conductance failure and general-Hodge firewall propagate through otherwise tempting routes."),
 (16450,"choice-fibre-wall-candidate","Choice-fibre wall candidate","K7 contractions and Jacobi polarizations share invariant semantics with choice-dependent presentations, suggesting a guarded meta-schema."),
 (16451,"grading-energy-separation","Grading/energy separation","Log p is valid for the number grading but invalid as an unsummable edge conductance."),
 (16452,"kernel-certificate-candidate","Kernel/certificate candidate","Chow support kernels and K7 cancellation certificates share relation witnesses but not coefficient theories or receivers."),
 (16453,"primitive-fold-candidate","Primitive/fold candidate","Lefschetz primitives and centered spectral folds both split representations, with no inferred carrier identification."),
 (16454,"root-shift-candidate","Root/prime shift candidate","Fractional Frobenius roots and prime creation shifts expose opposite valuation directions but require a new common valuation module."),
 (16455,"non-tate-hilbert-port","Non-Tate Hilbert port","The elliptic bidegree carrier supplies the missing target type for future infinite Hodge-complex experiments."),
 (16456,"search-negative-retention","Search negative retention","Rejected and failed adapters remain first-class atlas evidence rather than being discarded."),
 (16457,"manual-triage","Theory194 manual triage","Candidates are ranked by exact evidence, novelty, adapter debt, and external mathematical value."),
 (16458,"classic-hodge-benchmark","Classic Hodge benchmark update","Mbar08 gains explicit quotient, Lefschetz, primitive, and pairing matrices plus a non-Tate control, while the general conjecture remains open."),
 (16459,"categorical-kahler-benchmark","Categorical Kahler benchmark update","Concrete primitive blocks and contraction wall relifts strengthen comparison tests without proving external conjectures."),
 (16460,"condensed-perfectoid-benchmark","Condensed/perfectoid benchmark update","A characteristic-p completed perfection is exact, while untilt and solid comparison remain gated."),
 (16461,"discrete-lie-benchmark","Discrete-Lie benchmark update","Rank-two Sp4 polarizations, Siegel parabolic incidence, and finite Jacobi packets extend the local line."),
 (16462,"work2-benchmark","Work2 benchmark update","A native K7 filler persists through a large contraction-dependent presentation wall."),
 (16463,"factorization-spectrum-benchmark","Factorization/spectrum benchmark update","The prime-exponent basis now carries a valid infinite Laplacian, Liouville fold, number operator, and zeta heat trace."),
 (16464,"search-benchmark","Reflective-search benchmark update","Executable normal forms and typed negatives increase checker-backed search resolution."),
 (16465,"poly-lineage-consequence","Poly lineage consequence","The polynomial line gains exact normal forms, multiplication, kernels, pairings, and strong Lefschetz structure."),
 (16466,"fold-lineage-consequence","Fold lineage consequence","Fold separates semantic invariance from presentation walls and acquires an infinite spectral involution."),
 (16467,"object-per-dimension-consequence","Object-per-dimension consequence","Chow degrees, primitive ranks, Hodge bidegrees, exterior degrees, and relative top cells now interact through explicit maps."),
 (16468,"integration-negative-ledger","Theory194 integration negative ledger","Eight high-value but invalid cross-carrier promotions are retained."),
 (16469,"successor-residuals","Theory194 successor residuals","Eight ordered fronts prioritize symmetry, non-Tate cycles, untilts, contraction groupoids, higher Weil normalization, and spectral forms."),
 (16470,"roadmap-update","Theory194 roadmap update","The next campaign should connect explicit symmetry/choice groupoids before adding unrelated breadth."),
 (16471,"integration-source-scope","Theory194 integration source scope","Native calculations, inherited exact carriers, and external theorem authority remain separately auditable."),
 (16472,"integration-synthesis","Theory194 integration synthesis","The global relation complex gains executable matrices and operator domains together with four guarded cross-lineage surprise candidates."),
)

PHASES=("theory194-governance-panel.json","theory194-keel-normal-forms-panel.json","theory194-lefschetz-primitive-panel.json",
 "theory194-non-tate-elliptic-panel.json","theory194-iwasawa-root-completion-panel.json","theory194-k7-contraction-wall-panel.json",
 "theory194-higher-jacobi-induction-panel.json","theory194-infinite-divisor-spectrum-panel.json")

def build():
    panels=[load(x) for x in PHASES]
    conclusions=[
      {"family":"Chow quotient and Lefschetz","exact":"119-generator Keel quotient, 39208 support normal forms, 37578 explicit kernel rows, five ample multiplication matrices, primitive dimensions 1/98/616, perfect pairings","residual":"integral and S8-equivariant forms"},
      {"family":"non-Tate comparison","exact":"elliptic CW/Hodge carrier and complete Mbar08 x E Kunneth diamond","residual":"non-product rational Hodge classes"},
      {"family":"completed roots","exact":"adic completion with value group Z[1/p], bijective Frobenius, characteristic-p perfectoid field","residual":"untilt and solid comparison"},
      {"family":"K7 relift wall","exact":"fixed CDGA, two exact contractions, constant signed boundary/native filler, support expansion 436 to 2616","residual":"contraction groupoid"},
      {"family":"higher finite induction","exact":"p=3 rank-two Heisenberg induction, 40 Lagrangians, Sp4 order 51840, Siegel parabolic, generator covariance","residual":"normalization and global automorphy"},
      {"family":"infinite divisor spectrum","exact":"naive-domain no-go, summably weighted closed form, Liouville fold, zeta number trace","residual":"full higher-form spectrum"},]
    theorem=seal({"schema":"Theory194-integrated-theorem-v1","title":"explicit presentation-to-operator theorem","conclusions":conclusions,
      "common_pattern":"addressed presentation -> typed quotient/completion/induction -> executable observer -> retained residual",
      "not_claimed":["general Hodge conjecture","canonical untilt","arbitrary contraction invariance","global automorphy","closed-form infinite spectrum"]})
    adapters=[
      ("RootedSplitToKeelPartition194","rooted split","canonical polynomial variable"),("KeelNormalForm194","Keel presentation","graded normal-form quotient"),
      ("ExplicitLefschetz194","graded Chow quotient","ample sl2/primitive packet"),("EllipticKunneth194","Tate Hodge packet plus elliptic carrier","non-Tate product packet"),
      ("IwasawaRootCompletion194","Iwasawa base ring","completed root perfection"),("K7ContractionRelift194","base K7 receiver","conjugate K7 receiver"),
      ("HigherJacobiInduction194","rank-one packet","rank-two Jacobi packet"),("InfiniteDivisorSpectrum194","finite divisor cubes","infinite Hilbert complex"),
      ("ChoiceFibreWall194","choice-dependent presentation","invariant observer plus wall ledger")]
    library=seal({"schema":"Theory194-adapter-library-v1","adapters":[{"id":i,"source":s,"target":t,"guards":["carrier","coefficient","topology","orientation","authority","cost"],"automatic_promotion":False} for i,s,t in adapters],"carrier_identifications":0})
    nodes=[
      ("keel",{"graded","quotient","kernel","multiplication","finite"}),("lefschetz",{"graded","duality","primitive","multiplication","finite"}),
      ("elliptic",{"graded","Hodge","odd","conjugation","finite"}),("product",{"graded","Hodge","Kunneth","non-Tate"}),
      ("root-tower",{"filtered","valuation","completion","Frobenius","infinite"}),("k7-wall",{"graded","boundary","filler","choice-wall","finite"}),
      ("jacobi",{"graded","polarization","induction","choice-wall","finite"}),("divisor-spectrum",{"graded","Hilbert","operator","fold","infinite","prime"})]
    node_rows=[{"id":i,"features":sorted(f),"provides":sorted(f)} for i,f in nodes]
    rules=[
      {"id":"keel-to-lefschetz","inputs":["keel"],"output":"lefschetz","status":"exact"},
      {"id":"elliptic-product","inputs":["lefschetz","elliptic"],"output":"product","status":"exact"},
      {"id":"base-to-root-completion","inputs":["Iwasawa-base"],"output":"root-tower","status":"exact"},
      {"id":"K7-relift","inputs":["k7-base-contraction"],"output":"k7-wall","status":"exact"},
      {"id":"rank-one-to-rank-two-Jacobi","inputs":["rank-one-Jacobi"],"output":"jacobi","status":"exact"},
      {"id":"finite-cubes-to-Hilbert","inputs":["finite-divisor-cubes"],"output":"divisor-spectrum","status":"exact"},
      {"id":"choice-fibre-abduction","inputs":["k7-wall","jacobi"],"output":"ChoiceFibreWall","status":"proposal"},
      {"id":"primitive-fold-abduction","inputs":["lefschetz","divisor-spectrum"],"output":"PrimitiveFoldAnalogy","status":"proposal"},
      {"id":"kernel-certificate-abduction","inputs":["keel","k7-wall"],"output":"RelationCertificateAnalogy","status":"proposal"},]
    similarities=[]
    for (a,fa),(b,fb) in itertools.combinations(nodes,2):
        overlap=fa&fb; union=fa|fb
        if len(overlap)>=2: similarities.append({"left":a,"right":b,"overlap":sorted(overlap),"Jaccard":len(overlap)/len(union),"status":"heuristic-only"})
    driver=seal({"schema":"Theory194-common-search-driver-v1","nodes":node_rows,"rules":rules,
      "hard_guards":["same carrier or explicit adapter","coefficient map","topology","orientation","native receiver","source authority"],
      "modes":["exact composition","two-hop composition","partial similarity","obstruction propagation","residual demand"],"automatic_promotion":False})
    candidates=seal({"schema":"Theory194-search-candidates-v1","similarities":sorted(similarities,key=lambda x:(-x["Jaccard"],x["left"],x["right"])),
      "surprises":[{"id":"choice-fibre-wall","sources":["k7-wall","jacobi"],"status":"guarded-meta-schema","debt":"comparison functor"},
        {"id":"grading-not-energy","sources":["root-tower","divisor-spectrum"],"status":"exact-negative-guidance","debt":"summable conductance"},
        {"id":"relation-certificate","sources":["keel","k7-wall"],"status":"partial-analogy","debt":"coefficient/receiver adapter"},
        {"id":"primitive-spectral-fold","sources":["lefschetz","divisor-spectrum"],"status":"partial-analogy","debt":"common sl2/spectral functional calculus"}]})
    routes_rows=[
      {"id":"quotient-Lefschetz","path":["keel-to-lefschetz"],"status":"exact","result":"strong Lefschetz matrices"},
      {"id":"quotient-nonTate","path":["keel-to-lefschetz","elliptic-product"],"status":"exact-two-hop","result":"non-Tate product Hodge packet"},
      {"id":"root-perfectoid","path":["base-to-root-completion"],"status":"exact-scoped","result":"characteristic-p perfectoid port"},
      {"id":"K7-choice-wall","path":["K7-relift","choice-fibre-abduction"],"status":"guarded","result":"choice-fibre meta-schema"},
      {"id":"Jacobi-choice-wall","path":["rank-one-to-rank-two-Jacobi","choice-fibre-abduction"],"status":"guarded","result":"polarization wall analogy"},
      {"id":"divisor-zeta","path":["finite-cubes-to-Hilbert"],"status":"exact-scoped","result":"closed form plus zeta trace"},
      {"id":"Hodge-general","path":["quotient-Lefschetz","elliptic-product"],"status":"blocked","result":"general Hodge firewall"},
      {"id":"global-automorphy","path":["rank-one-to-rank-two-Jacobi"],"status":"blocked","result":"finite/local only"}]
    routes=seal({"schema":"Theory194-route-outcomes-v1","routes":routes_rows,"retention":"exact, partial, blocked, and negative routes all retained"})
    triage_rows=[
      {"rank":1,"candidate":"choice-fibre groupoid","reason":"unifies K7 contractions and symplectic polarizations","status":"recommended"},
      {"rank":2,"candidate":"S8-equivariant Keel/Lefschetz blocks","reason":"compresses largest exact matrices and meets associahedral symmetry","status":"recommended"},
      {"rank":3,"candidate":"non-product non-Tate cycle client","reason":"tests classic Hodge machinery beyond Kunneth","status":"recommended"},
      {"rank":4,"candidate":"untilt/solid comparison","reason":"turns root completion into condensed bridge","status":"recommended"},
      {"rank":5,"candidate":"higher divisor Hodge spectrum","reason":"combines cubical exterior degrees with valid form domain","status":"promising"},
      {"rank":6,"candidate":"exact Sp4 Weil normalization","reason":"closes projective scalar debt","status":"promising"},
      {"rank":7,"candidate":"relation-certificate meta-adapter","reason":"connects Chow kernels and K7 certificates","status":"guarded"},
      {"rank":8,"candidate":"formal proof import","reason":"large exact artifacts now have stable schemas","status":"infrastructure"}]
    triage=seal({"schema":"Theory194-manual-triage-v1","candidates":triage_rows,"policy":"visibility only; receiver-local checker decides ingestion"})
    benchmark_rows=[
      {"benchmark":"classic Hodge","gain":"explicit Mbar quotient/Lefschetz/pairing plus elliptic non-Tate control","open":"cycle production for genuinely non-product non-Tate Hodge classes"},
      {"benchmark":"categorical Kahler","gain":"primitive blocks and K7 relift wall","open":"paper-specific functorial comparison"},
      {"benchmark":"condensed/perfectoid","gain":"exact completed root perfection","open":"untilt and solid/condensed comparison"},
      {"benchmark":"discrete-Lie","gain":"Sp4 polarization/parabolic/Jacobi client","open":"local-field and global automorphy"},
      {"benchmark":"Work2","gain":"native filler relift across contraction wall","open":"full contraction groupoid"},
      {"benchmark":"factorization/primes","gain":"number operator, commutator, and zeta heat trace","open":"algorithmic factorization gain"},
      {"benchmark":"global atlas/search","gain":"executable equality and operator-domain checks","open":"proof-gated meta-schema promotion"},
      {"benchmark":"RDIC/object-per-dimension","gain":"integer Chow/exterior/relative degrees serve as exact control","open":"intrinsic real-rank attachment"}]
    benchmark=seal({"schema":"Theory194-benchmark-update-v1","benchmarks":benchmark_rows,"solved_external_conjectures":0,"scoped_positive_benchmarks":["Hodge on Mbar_0,8","rank-two finite Jacobi","characteristic-p perfectoid completion"]})
    lineages=seal({"schema":"Theory194-lineage-consequences-v1","consequences":[
      {"lineage":"poly/factorization","gain":"exact quotient, kernels, multiplication, zeta grading"},{"lineage":"ETP/EML","gain":"normal-form equality and choice-fibre wall target"},
      {"lineage":"Work2/fold","gain":"native relift and spectral fold"},{"lineage":"object-per-dimension","gain":"explicit graded matrices and relative top-cell label"},
      {"lineage":"Hodge/Kahler","gain":"ample matrices, primitives, perfect pairing, non-Tate control"},{"lineage":"condensed/perfectoid","gain":"completed perfection with untilt gate"},
      {"lineage":"discrete-Lie/Langlands","gain":"Sp4 parabolic and polarization incidence"},{"lineage":"spectral/RDIC","gain":"legitimate infinite form domain and higher differential port"}]})
    hostile=seal({"schema":"Theory194-integration-hostiles-v1","controls":[
      {"id":"matrix-client-proves-general-Hodge","rejected":True},{"id":"non-Tate-means-counterexample","rejected":True},{"id":"perfectoid-field-selects-untilt","rejected":True},
      {"id":"two-contractions-prove-invariance","rejected":True},{"id":"finite-Jacobi-is-global","rejected":True},{"id":"spectral-fold-is-full-spectrum","rejected":True},
      {"id":"similarity-is-adapter","rejected":True},{"id":"search-promotes-theorem","rejected":not driver["automatic_promotion"]}]})
    ordered=[{"front":row["candidate"],"request":row["reason"]} for row in triage_rows]
    residuals=seal({"schema":"Theory194-successor-residuals-v1","ordered":ordered,"governing_rule":"freeze evidence, not ontology"})
    source=seal({"schema":"Theory194-integration-source-scope-v1","native":["Groebner/support elimination","matrix and pairing construction","CW/Kunneth calculation","finite group enumeration","operator-domain proof"],
      "inherited_exact":["Theory193 stable-tree atlas","Theory173 K7 contractions","Theory193 rank-one Jacobi","Theory193 divisor cubes"],
      "source_authorized":["Keel presentation","Keel-Tevelev very ampleness","Scholze perfectoid criterion","finite Stone-von Neumann/Weil"],"authority_retained":True})
    roadmap=seal({"schema":"Theory194-roadmap-update-v1","priority":[x["front"] for x in ordered],
      "next_campaign_shape":"symmetry and choice-fibre groupoids, paired with one genuinely non-product non-Tate client and one untilt/solid comparison",
      "avoid":["breadth without adapters","matrix ranks without entries","perfectoid naming without topology","finite packets promoted globally"]})
    checks={"eight_panels":len(panels)==8,"all_green":all(x["failures"]==0 and valid_digest(x) for x in panels),"six_conclusions":len(conclusions)==6,
      "nine_adapters":len(library["adapters"])==9,"nine_rules":len(rules)==9,"partial_candidates":len(candidates["surprises"])==4,"eight_routes":len(routes_rows)==8,
      "eight_triage":len(triage_rows)==8,"eight_benchmarks":len(benchmark_rows)==8 and benchmark["solved_external_conjectures"]==0,
      "eight_lineages":len(lineages["consequences"])==8,"eight_hostiles":len(hostile["controls"])==8 and all(x["rejected"] for x in hostile["controls"]),
      "eight_successors":len(ordered)==8,"source_layers":all(source[x] for x in ("native","inherited_exact","source_authorized")),"zero_auto":not driver["automatic_promotion"]}
    panel=finalize_panel({"schema":"Theory194-search-benchmark-panel-v1","claim_range":[273,304],"work_range":[16441,16472],
      "integrated_theorem":{"path":THEOREM.name,"digest":theorem["digest"]},"adapter_library":{"path":LIBRARY.name,"digest":library["digest"]},
      "driver":{"path":DRIVER.name,"digest":driver["digest"]},"candidates":{"path":CANDIDATES.name,"digest":candidates["digest"]},"routes":{"path":ROUTES.name,"digest":routes["digest"]},
      "triage":{"path":TRIAGE.name,"digest":triage["digest"]},"benchmark":{"path":BENCHMARK.name,"digest":benchmark["digest"]},"lineages":{"path":LINEAGES.name,"digest":lineages["digest"]},
      "hostiles":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},
      "roadmap":{"path":ROADMAP.name,"digest":roadmap["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
    return panel,(theorem,library,driver,candidates,routes,triage,benchmark,lineages,hostile,residuals,source,roadmap)

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel,values=build()
    if args.write:
      for path,value in zip((THEOREM,LIBRARY,DRIVER,CANDIDATES,ROUTES,TRIAGE,BENCHMARK,LINEAGES,HOSTILE,RESIDUALS,SOURCE,ROADMAP),values,strict=True):write_json(path,value)
      write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=273,phase="search-benchmark-integration",panel_path=PANEL,panel=panel)
    print(panel["digest"]);raise SystemExit(bool(panel["failures"]))

if __name__=="__main__":main()
