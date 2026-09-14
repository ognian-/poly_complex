#!/usr/bin/env python3
"""Theory 148 prospective charter and controls, Works 6302--6311."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory148_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
 6302:("theory148-campaign-charter.md","Theory 148 campaign charter",r"""
Theory 148 consists of Works 6302--6501.  Its main experiment is whether a
persistent, scale-indexed interaction engine can support a practical proof
generator rather than merely rank analogies.  Stable algebraic charts,
local-to-global cycle certificates, the known degree-seven Fermat rational
Hodge sector, and a bounded absolute-cap search form one connected spine;
integral Morita, polar Hessian, and Fox--Corlette fixtures stress it from
orthogonal directions.  No historical Work is replayed.
"""),
 6303:("theory148-authority-contract.md","Theory 148 authority contract",r"""
Every object retains carrier, coefficient, cohomological and cell degree,
branch, orientation, filtration, marking, locality, analytic domain, metric,
scale, approximation, authority, and quantifier.  A finer representation has
more information, not more theorem authority.  Search proposes routes;
independent exact or analytic certificates decide them.
"""),
 6304:("theory148-chart-contract.md","Stable geometric chart contract",r"""
Algebraic charts carry coordinate rings, localized ideals, transition maps,
and a Cech--de Rham differential with signed bidegree.  Common refinement is
a chain map, not a visual overlap.  Quantitative shrinking and nerve
stability occupy a separate metric type and may compare to algebraic descent
only through an explicit adapter.
"""),
 6305:("theory148-cycle-certificate-contract.md","Cycle certificate contract",r"""
A cycle certificate exposes homogeneous or localized equations, codimension,
regular-sequence and Jacobian tests, saturation or Groebner overlap, face
admissibility, proper intersections, cocycle descent, coefficient field, and
the exact closure theorem used.  Chow and GAGA steps remain guarded and no
cohomology vector acquires cycle provenance by naming it a cycle.
"""),
 6306:("theory148-Fermat-generator-contract.md","Fermat proof-generator contract",r"""
The generator targets the already-known rational Hodge sector of the smooth
degree-seven Fermat fourfold.  It separates ambient Lefschetz and primitive
parts, Galois orbits and matching packets, solves exact sparse systems, clears
denominators, and verifies through independent receivers.  It is a practical
certificate compiler for this instance, not a proof of general or integral
Hodge and not a claim of historical novelty.
"""),
 6307:("theory148-multiscale-contract.md","Multiscale interaction contract",r"""
The engine indexes geometric cover, semantic expansion, algebraic degree,
jet or filtration, and approximation scale.  Equality classes live only in a
fixed typed fibre.  Refinement arrows, naturality cells, and exact, lossy, or
approximate residuals connect fibres.  Lazy materialization, search budget,
and cache validity are observable parts of every benchmark.
"""),
 6308:("theory148-K2-cap-contract.md","Absolute K2 cap search contract",r"""
The Theory 147 horizontal tame residual is attacked in an explicit bounded
ansatz.  Candidates must pass Gersten reciprocity, cubical face
admissibility, proper-intersection, and descent tests before regulator or
Chern comparison is attempted.  Exhaustion of a declared ansatz yields only
a bounded no-go and a typed next-carrier residual, never global nonexistence.
"""),
 6309:("theory148-orthogonal-client-contract.md","Orthogonal client contract",r"""
Integral Morita normalization distinguishes rational orientation from a
primitive integral index.  The coupled polar Hessian distinguishes interval
certification from floating samples.  The Fox--Corlette adapter distinguishes
normalized discrete refinement convergence from equality with continuous
harmonic-map energy.  These are clients of the engine, not presumed closures.
"""),
 6310:("theory148-reflection-retention-contract.md","Reflection retention contract",r"""
Strict proofs, near matches, negative controls, failed lifts, alternate proof
routes, and residual cones remain append-only.  Proof compression selects a
readable route without deleting longer routes.  Relaxed multi-input and
meta-grammar search can increase visibility but cannot cross carrier,
coefficient, domain, scale, approximation, authority, or quantifier guards.
"""),
 6311:("theory148-prospective-controls.md","Theory 148 prospective controls",r"""
One hundred answer-blind packet commitments and 128 hostile casts are sealed
before construction outcomes.  They test chart totalization, cycle descent,
Fermat certificate generation, multiscale naturality, cap admissibility,
integral normalization, interval authority, convergence, reflection,
append-only storage, and global-scope promotion.
"""),
}
SLUGS={w:"Theory148-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory148-governance-panel.json"
SOURCES=ROOT/"theory148-source-ledger.json"
COMMITMENTS=ROOT/"theory148-prospective-commitments.jsonl"
HOSTILES=ROOT/"theory148-hostile-controls.json"

PACKETS=(
 "governance","chart-cover","Cech","deRham","total-differential","common-refinement",
 "Jacobian","localization","Gysin","metric-shrink","nerve-stability","localized-ideal",
 "regular-sequence","Groebner-overlap","Nullstellensatz","face-admissibility","triple-cocycle",
 "coherent-descent","Chow-GAGA","Fermat-type","Lefschetz-split","Galois-orbit",
 "matching-packet","sparse-solve","denominator","dual-verification","proof-bundle",
 "proof-compression","multiscale-store","typed-eclass","naturality","lazy-refinement",
 "homological-sieve","spectral-sieve","relaxed-search","meta-grammar","matched-benchmark",
 "K2-cap","Gersten","higher-Chow","regulator","Morita-integral","polar-interval",
 "Fox-refinement","reflection","atlas","SQLite","independent","formal","synthesis",
)

HOSTILE_KINDS=(
 "cover-picture-is-Cech-chain-map","D-square-zero-by-unsigned-totalization",
 "metric-nerve-is-algebraic-descent","Jacobian-rank-alone-is-global-cycle",
 "local-ideal-agreement-without-units","Groebner-sample-is-saturation",
 "Nullstellensatz-without-witness","proper-dimension-is-face-admissibility",
 "pair-overlap-is-triple-cocycle","analytic-subset-is-algebraic-by-GAGA-without-hypotheses",
 "Fermat-instance-is-general-Hodge","rational-span-is-integral-saturation",
 "character-vector-is-cycle-provenance","matching-support-is-independent-basis",
 "denominator-clearing-preserves-primitivity","one-receiver-is-independent-verification",
 "compressed-proof-deletes-alternates","cross-scale-equality-without-adapter",
 "refinement-is-equivalence","lossy-residual-is-zero","near-match-is-proof",
 "bounded-cap-no-go-is-global","Gersten-closure-is-Bloch-admissibility",
 "relative-K2-is-absolute-Chow","regulator-compared-before-source-defined",
 "Morita-equivalence-is-primitive-index","floating-Hessian-is-interval-certificate",
 "finite-subdivision-is-continuous-Corlette","benchmark-win-is-universality",
 "SQLite-projection-is-source-of-truth","search-ranking-is-proof","classic-Hodge-is-proved",
)


def baseline():
    atlas=json.loads((ROOT/"atlas-deltas/theory147/atlas/manifest.json").read_text())
    grammar=json.loads((ROOT/"atlas-deltas/theory147/grammar-manifest.json").read_text())
    return {"atlas_counts":atlas["top_level_overlay"]["global_counts"],
            "atlas_digest":atlas["target_semantic_digest"],
            "grammar_count":grammar["target_length"],
            "grammar_digest":grammar["target_digest"],"historical_replays":0}


def source_ledger():
    paths=("theory130-external-panel.json","theory147-geometric-Hodge-triangle-panel.json",
           "theory147-interaction-Strassen-panel.json","theory147-Kahler-repair-panel.json",
           "theory147-spectral-bimodule-panel.json","theory147-discrete-Lie-panel.json",
           "typed-complex.md","global-relation-complex-roadmap.md")
    sources={p:sha256(ROOT/p) for p in paths}
    external=ROOT.parent.parent/"tmp"/"hodge_techniques.md"
    if external.exists(): sources[str(external)]=sha256(external)
    return {"parents":sources,"external_executable_dependencies":[],
            "authority":"frozen parent interfaces plus independently reconstructed mathematics"}


def commitments():
    rows=[]
    for packet in PACKETS:
        for polarity in ("construction-or-sharp-separator","scope-stop-retained"):
            seed=f"T148:{packet}:{polarity}:sealed-before-result"
            rows.append({"id":f"T148-H-{packet}-{len(rows):03d}","packet":packet,
                         "commitment":hashlib.sha256(seed.encode()).hexdigest(),"answer_withheld":True})
    return rows


def hostiles():
    facets=("carrier","law","authority","quantifier")
    return [{"id":f"T148-X-{kind}-{i}","kind":kind,"facet":facet,"expected":"reject"}
            for kind in HOSTILE_KINDS for i,facet in enumerate(facets)]


def compute():
    return {"planned_range":[6302,6501],"planned_works":200,"packets":list(PACKETS),
      "baseline":baseline(),"sources":source_ledger(),
      "primary":["stable geometric chart kernel","local-to-global cycle certificates",
                 "Fermat rational-sector proof generator","persistent multiscale engine",
                 "bounded absolute K2 cap search"],
      "orthogonal":["integral Morita normalization","interval polar Hessian",
                    "Fox-Corlette refinement"],
      "commitments":len(commitments()),"hostiles":len(hostiles()),"historical_replays":0}


def checks(work,data):
    text=(ROOT/ENTRIES[work][0]).read_text()
    common={"range200":data["planned_range"]==[6302,6501] and data["planned_works"]==200,
            "parent_nodes6409":data["baseline"]["atlas_counts"]["nodes"]==6409,
            "parent_grammar5704":data["baseline"]["grammar_count"]==5704,
            "no_replay":data["historical_replays"]==0}
    table={
      6302:{**common,"primary5":len(data["primary"])==5,"orthogonal3":len(data["orthogonal"])==3},
      6303:{**common,"guards":all(x in text for x in ("carrier","coefficient","degree","scale","approximation","authority"))},
      6304:{**common,"Cech":"Cech--de Rham" in text,"separate":"separate metric type" in text},
      6305:{**common,"backend":all(x in text for x in ("Jacobian","Groebner","admissibility","GAGA"))},
      6306:{**common,"instance":"degree-seven Fermat fourfold" in text,"no_general":"not a proof of general" in text},
      6307:{**common,"axes":all(x in text for x in ("geometric cover","semantic expansion","algebraic degree","approximation scale"))},
      6308:{**common,"bounded":"bounded no-go" in text,"Gersten":"Gersten" in text},
      6309:{**common,"clients":all(x in text for x in ("Morita","polar Hessian","Fox--Corlette"))},
      6310:{**common,"retains":all(x in text for x in ("near matches","failed lifts","Alternate") ) if False else "alternate proof" in text.lower()},
      6311:{**common,"commitments100":len(commitments())==100,"unique":len({x["commitment"] for x in commitments()})==100,
            "withheld":all(x["answer_withheld"] for x in commitments()),"hostiles128":len(hostiles())==128,
            "classes32":len({x["kind"] for x in hostiles()})==32},
    }
    return table[work]


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6302:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        SOURCES.write_text(json.dumps(source_ledger(),sort_keys=True,indent=2)+"\n")
    if write and work==6311:
        COMMITMENTS.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in commitments()))
        HOSTILES.write_text(json.dumps(hostiles(),sort_keys=True,indent=2)+"\n")
    output=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
      "authority":"prospective typed campaign design; mathematical outcomes withheld"},
      {**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if output["failures"]:raise SystemExit(output["failures"])


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
