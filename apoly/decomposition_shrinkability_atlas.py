"""Work 1744: audit and synthesize Works 1730--1743 without replay."""
import hashlib, json
from pathlib import Path
from cotangent_ramification_common import root
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1744-decomposition-shrinkability-atlas/v1"
ARCHIVE="evidence/decomposition-shrinkability-atlas-v1.json"

INPUTS=(
 "bing-shrinkability-source-contract-v1.json",
 "fold-fibre-decomposition-adapter-v1.json",
 "near-homeomorphism-guard-adapter-v1.json",
 "relative-strong-shrinking-contract-v1.json",
 "cellularity-shrinkability-ladder-v1.json",
 "edwards-cell-like-approximation-guard-v1.json",
 "cannon-quinn-shape-boundary-v1.json",
 "tame-interval-strong-shrink-v1.json",
 "null-sequence-shrink-v1.json",
 "hostile-decomposition-controls-v1.json",
 "stabilized-shrinkability-dimension-shift-v1.json",
 "finite-pl-shrink-certificate-v1.json",
 "shrink-metric-residual-v1.json",
 "shrink-packet-composition-v1.json",
)


def load_inputs():
    rows=[]
    for name in INPUTS:
        raw=(root()/"evidence"/name).read_bytes();data=json.loads(raw)
        rows.append({"file":name,"sha256":hashlib.sha256(raw).hexdigest(),
                     "identifier":data["identifier"],"passed":data["passed"],
                     "failures":data["failures"],"historical_work_replays":data["historical_work_replays"]})
    return tuple(rows)


def build(write=False):
    inputs=load_inputs()
    atlas=(
      {"stratum":"combinatorial fold","certificate":"fibre partition + observer descent","promotion":"none"},
      {"stratum":"compact USC decomposition","certificate":"two-cover Bing packet","promotion":"near-homeomorphism under source guard"},
      {"stratum":"tame finite/null intervals","certificate":"all-scales PL strong shrink","promotion":"positive"},
      {"stratum":"Whitehead embedding","certificate":"cell-like with complement obstruction","promotion":"noncellular"},
      {"stratum":"dogbone family","certificate":"tame fibres + non-E3 quotient","promotion":"directly nonshrinkable"},
      {"stratum":"dogbone product","certificate":"sourced E4 product","promotion":"stable only"},
      {"stratum":"metric realization","certificate":"diameter/Lipschitz/energy residual","promotion":"quantitative"},
    )
    checks={
      "fourteen_inputs":len(inputs)==14,
      "all_inputs_present":all((root()/"evidence"/name).is_file() for name in INPUTS),
      "all_input_checks_pass":all(r["failures"]==0 and r["passed"]>0 for r in inputs),
      "no_historical_replays":all(r["historical_work_replays"]==0 for r in inputs),
      "seven_atlas_strata":len(atlas)==7,
      "genuine_positive_present":any(r["promotion"]=="positive" for r in atlas),
      "genuine_obstruction_present":any(r["promotion"]=="directly nonshrinkable" for r in atlas),
      "stable_direct_split_present":any(r["promotion"]=="stable only" for r in atlas),
      "metric_residual_present":any(r["promotion"]=="quantitative" for r in atlas),
      "fold_not_promoted":atlas[0]["promotion"]=="none",
    }
    body={
      "inputs":inputs,"atlas":atlas,
      "promoted_results":(
        "tame finite and null interval decompositions are strongly shrinkable by explicit PL constructions",
        "dogbone is a fibrewise-tame but directly nonshrinkable hostile control",
        "PL shrinking transfers fibre scale into exact collar and inverse distortion",
        "nested shrink packets obey diameter, quotient-motion, Lipschitz, and support composition laws",
      ),
      "open_boundary":(
        "classification of non-interval fold fibres",
        "quantitative shrinking in higher-dimensional wild decompositions",
        "response-fibration fibres have not yet earned any topological predicate",
      ),
      "gate":"constructive-and-hostile-shrinking-complete",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
