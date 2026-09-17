#!/usr/bin/env python3
"""Theory 183, Claims 209--216: theorem and benchmark integration."""
from __future__ import annotations

import argparse

from theory183_common import ROOT, digest, finalize_panel, load, write_claims, write_json


PANEL = ROOT / "theory183-integration-panel.json"
THEOREM = ROOT / "theory183-integrated-theorem.json"
BENCHMARKS = ROOT / "theory183-benchmark-status.json"
NEGATIVE = ROOT / "theory183-integration-negative-ledger.json"
CONSEQUENCES = ROOT / "theory183-lineage-consequences.json"

ROWS = (
    (13249, "integration-task", "Theory 183 integration task", "Spatial, curved, coefficient, automata, foundry, and recursive outputs are compared without collapsing their native carriers."),
    (13250, "integrated-theorem", "Theory 183 integrated theorem", "Seven scoped conclusions coexist in one stateful proof-gated typed complex."),
    (13251, "RDIC-benchmark", "RDIC benchmark update", "RDIC gains an actual projection-module carrier, exact Hodge packet, contraction, refinement, and coherent cone comparison."),
    (13252, "factorization-loop-benchmark", "Factorization and loop-formal benchmark", "The cusp gains a nonzero marked socle class and product history while the unit tower and global loop-formal comparison remain open."),
    (13253, "automata-foundry-benchmark", "Automata and foundry benchmark", "All three automata act on current clients and the prospective foundry separates positive and hostile twins by external checks."),
    (13254, "lineage-consequences", "Theory 183 lineage consequences", "Work2, object-per-dimension, ETP, EML, fold, spectral, metric, and solid lineages gain exact clients or guarded new ports."),
    (13255, "external-benchmark-audit", "External benchmark audit", "Classic Hodge, categorical Kahler, and discrete-Lie receive new search infrastructure but no new external theorem."),
    (13256, "integration-synthesis", "Theory 183 integration synthesis", "The campaign closes the marked cusp residual, spatializes one RDIC, classifies positive product repairs, and makes stateful adapter discovery prospective."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def build():
    panels = [load(name) for name in (
        "theory183-governance-panel.json", "theory183-spatial-RDIC-panel.json",
        "theory183-marked-cusp-panel.json", "theory183-solid-repair-panel.json",
        "theory183-stateful-automata-panel.json", "theory183-prospective-foundry-panel.json",
        "theory183-recursive-integration-panel.json",
    )]
    theorem_statements = [
        "The displayed projection RDIC is the actual contractible Hilbert-module cone pA -> A direct_sum pA -> A, with exact adjoints, Laplacians, and normalized amplification.",
        "The contraction compares the identity and zero attachment cones by an explicit triangular chain isomorphism, giving one native homotopy-coherent filler.",
        "For W=x^3+y^2, the closed mark theta_x theta_y has ordered boundary--bulk density -6x, nonzero in Q[x,y]/(x^2,y), and selects the x u-adic tower.",
        "Finite projectivity and uniform root-stage boundedness repair tensor/product comparison, while the completed perfectoid client with unbounded root depth remains non-surjective.",
        "Occurrence, history, and search automata act on spatial, curved, solid, and persistence clients through partial residual-preserving transitions and six higher cells.",
        "Eight frozen masked foundry clients recover four top-ranked adapter families; independent checkers certify four and obstruct four before four derived adapters are admitted.",
        "Twenty-four recursive multi-input rules recover every native target, two exact cross-lineage bridges, and four guarded proposals with zero automatic promotion.",
    ]
    scopes = [
        "one finite projection-module client", "one finite coherent identity/zero comparison",
        "one affine weighted cusp under the source-authorized boundary--bulk formula",
        "finite-projective and bounded-stage sufficient repairs, not a universal iff classification",
        "four current automata client families", "one frozen eight-target prospective suite",
        "the Theory 183 input atlas and its declared checkers",
    ]
    not_claimed = [
        "arbitrary RDICs have spatial realizations", "real suspension objects exist",
        "all coherent incidence diagrams admit this totalization", "the unit cusp tower is selected",
        "a full curved HKR or loop-formal-stack equivalence is constructed",
        "matrix factorizations carry the required standalone Connes operator",
        "finite projectivity is necessary for every product theorem",
        "the image of every completed tensor/product comparison is classified",
        "automata are proof authorities", "foundry scores are proof",
        "the guarded cross-lineage candidates are theorems", "classic Hodge is solved",
        "categorical Kahler conjectures are solved", "discrete-Lie arithmeticity is solved",
        "the Fermat anti-invariant cycle is nonzero in Chow", "one campaign defines a final global ontology",
    ]
    theorem = seal({
        "schema": "Theory183-integrated-theorem-v1", "theory": theorem_statements,
        "scopes": scopes, "not_claimed": not_claimed,
        "governing_rule": "freeze evidence, not ontology",
    })
    benchmark_rows = [
        {"name": "RDIC", "status": "advanced", "gain": "spatial projection carrier and finite coherent totalization", "open": "general coherent attachments and real suspensions"},
        {"name": "factorization", "status": "advanced", "gain": "nonzero marked cusp socle class", "open": "unit tower and global categorical comparison"},
        {"name": "unbounded Koszul-loop-formal", "status": "advanced-locally", "gain": "marked curved receiver and u-product history", "open": "unbounded curved S1-equivariant stack bridge"},
        {"name": "condensed-perfectoid", "status": "advanced", "gain": "finite-projective and bounded-stage repair theorem", "open": "full completed image and solid hypotheses"},
        {"name": "automata", "status": "advanced", "gain": "all three tracks on current clients", "open": "atlas-wide adaptive deployment"},
        {"name": "adapter foundry", "status": "advanced", "gain": "prospective twin adjudication and recursive round two", "open": "automatic obligation synthesis without label leakage"},
        {"name": "Work2", "status": "advanced-client", "gain": "actual native filler with retained contraction provenance", "open": "general registry transport"},
        {"name": "object-per-dimension", "status": "advanced-client", "gain": "actual half-rank projection object separated from incidence degree", "open": "real suspension calculus"},
        {"name": "ETP", "status": "guarded-port", "gain": "projection constraint and coherent filler candidate", "open": "homotopy-coherent operadic law"},
        {"name": "EML-fold", "status": "guarded-port", "gain": "history-aware noncommuting mark/evaluation pattern", "open": "analytic branch adapter"},
        {"name": "spectral", "status": "advanced-client", "gain": "exact spatial Laplacians plus continuation firewall", "open": "adaptive atlas-scale spectral routing"},
        {"name": "classic Hodge", "status": "unchanged-external", "gain": "stateful secondary-detector infrastructure", "open": "anti-invariant regulator and arbitrary cycle pass"},
        {"name": "categorical Kahler", "status": "unchanged-external", "gain": "coherent state/history infrastructure", "open": "global conjectural comparison"},
        {"name": "discrete-Lie", "status": "unchanged-external", "gain": "none in this campaign", "open": "arithmeticity and global representation bridges"},
    ]
    benchmarks = seal({"schema": "Theory183-benchmark-status-v1",
                       "benchmarks": benchmark_rows, "solved_external_conjectures": 0})
    consequences = seal({
        "schema": "Theory183-lineage-consequences-v1",
        "exact_bridges": [
            "spatial projection module -> Work2 native filler",
            "finite projective pA -> product-preserving coefficient comparison",
            "marked cusp class -> noncommuting history cell",
            "RDIC continuation -> search nonfaithfulness feature",
        ],
        "guarded_ports": ["ordered-history cross-category schema", "parity mark",
                          "coherent ETP", "history-aware EML"],
        "next_frontiers": [
            "construct a unit-tower cusp mark or prove its absence for this factorization",
            "globalize the spatial coherent RDIC construction beyond one projection cone",
            "characterize the completed tensor/product image under solid or nuclear hypotheses",
            "deploy stateful automata and foundry recursively across the full atlas",
            "return stateful secondary detection to the Fermat anti-invariant regulator",
        ],
    })
    negative = seal({"schema": "Theory183-integration-negative-ledger-v1",
                     "forbidden": not_claimed, "successors": consequences["next_frontiers"]})
    checks = {
        "seven_prior_panels": len(panels) == 7,
        "all_prior_panels_green": all(not panel["failures"] for panel in panels),
        "seven_theorem_statements": len(theorem_statements) == 7,
        "seven_scopes": len(scopes) == 7,
        "sixteen_nonclaims": len(not_claimed) == 16,
        "fourteen_benchmarks": len(benchmark_rows) == 14,
        "zero_external_solutions": benchmarks["solved_external_conjectures"] == 0,
        "four_exact_bridges": len(consequences["exact_bridges"]) == 4,
        "four_guarded_ports": len(consequences["guarded_ports"]) == 4,
        "five_successor_frontiers": len(consequences["next_frontiers"]) == 5,
    }
    panel = finalize_panel({
        "schema": "Theory183-integration-panel-v1", "theory": 183,
        "claim_range": [209, 216], "work_range": [13249, 13256],
        "theorem_digest": theorem["digest"], "benchmark_digest": benchmarks["digest"],
        "negative_digest": negative["digest"], "consequences_digest": consequences["digest"],
        "headline": "spatial RDIC, marked curvature, product repairs, and stateful discovery coexist with all external conjectures still guarded",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, theorem, benchmarks, negative, consequences


def theory_document(theorem, benchmarks, consequences):
    return r"""# Theory 183 — spatial coherence, marked curvature, and stateful adapter discovery

Theory 183 follows **freeze evidence, not ontology**. It asks whether the
state and provenance retained by the typed complex can turn Theory 182's
open adapters into exact mathematics, and whether automata can recover those
adapters prospectively rather than merely restating them.

## Main theorem packet

Seven scoped conclusions are established.

1. The projection chart is spatial: over $A=M_2(\mathbb C)$ and
   $p=\operatorname{diag}(1,0)$, the complex
   $pA\to A\oplus pA\to A$ is the actual mapping cone of $pA\hookrightarrow A$.
   Its coordinate Laplacians are $\operatorname{diag}(1,2)$,
   $\operatorname{diag}(1,2,2)$, and $2$, and an explicit contraction
   retains the projection provenance.
2. The contraction fills the identity-versus-zero path defect. The two
   mapping-cone totalizations are related by a triangular chain isomorphism
   whose off-diagonal entry is the homotopy. This is a genuine finite
   homotopy-coherent RDIC attachment, not a general real-suspension theorem.
3. For $W=x^3+y^2$, the closed even mark
   $\theta_x\theta_y$ has boundary--bulk density

   $$
   \operatorname{str}(\theta_x\theta_y\,\partial_x\delta\,\partial_y\delta)=-6x.
   $$

   Its class is nonzero in $\mathbb Q[x,y]/(x^2,y)$ and spans the socle,
   closing the marked-trace residual for the $xu^k\,dx\wedge dy$ tower.
4. Tensor/product comparison is repaired by finite projectivity and, in the
   perfectoid root tower, by a uniform finite root-stage bound. Every fixed
   $A_n$ is finite free of rank $2^n$, but the sequence $(\pi_i)_i$
   has unbounded stage and remains outside the completed comparison image.
5. Occurrence, history, and search automata now act on four current frontier
   clients. Three higher squares commute and three deliberately do not;
   missing transitions retain residuals rather than falling into a sink.
6. On eight frozen masked clients, the foundry ranks the intended adapter
   first in every case. Exact checkers—not rankings—certify four positive
   twins and obstruct four hostile twins, then authorize four derived adapters.
7. A twenty-four-rule recursive reflector reaches every native target, two
   exact cross-lineage bridges, and four guarded proposals with zero automatic
   promotion.

## What changed conceptually

The common currency is now **ordered state**, not merely endpoints. A
projection contraction, a continuation map, a marked trace insertion, and a
root-stage bound are different mathematical structures, yet each records why
two endpoint-equivalent descriptions can behave differently under a later
operation. The automata can preserve that information, and the foundry can
use it to request the correct local proof obligation.

This makes the adapter foundry genuinely prospective on the displayed suite.
It still does not prove mathematics: every positive and negative result is
decided by a receiver-local matrix, Jacobi, product, or barcode checker.

## Remaining boundary

The cusp unit tower, a global curved $S^1$-equivariant loop/formal-stack
comparison, general homotopy-coherent RDIC attachments, real suspensions, and
a full characterization of completed tensor/product images remain open.
Classic Hodge, the categorical Kähler conjectures, and discrete-Lie
arithmeticity remain external benchmarks. The next centre is atlas-wide
stateful adapter discovery coupled to those unresolved mathematical arrows.

> **Freeze evidence, not ontology.**
"""


def write_outputs(values):
    panel, theorem, benchmarks, negative, consequences = values
    for path, value in ((PANEL, panel), (THEOREM, theorem), (BENCHMARKS, benchmarks),
                        (NEGATIVE, negative), (CONSEQUENCES, consequences)):
        write_json(path, value)
    (ROOT / "theory183.md").write_text(theory_document(theorem, benchmarks, consequences))
    write_claims(rows=ROWS, start_claim=209, phase="benchmark-integration",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
