"""Pin the first of two authorized continuation campaigns and its questions."""
import subprocess
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory306_live_search_current import CURRENT

BASELINE = "0babea95b68e7fe89f9d30822aa42ebd320e68b2"
QUESTIONS = [
    ("rational-Prym", "rational coefficient projector exponent two inertia singular stacky tau Chow character"),
    ("coupling-ports", "minimal observed pencil coupling port hidden spectral mode metric gluing"),
    ("certified-norm", "integral lattice coset norm minimum lower bound radical fiber native isometry"),
    ("boundary-grading", "perverse truncation point support character boundary cohomology relative rank"),
    ("native-cycle-comparison", "actual sixfold cycle mixed intersection primitive lattice membership correspondence"),
    ("semantic-EML-jets", "EML primitive branch guarded macro jet symbolic expression compression"),
]


def build():
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    assert head == BASELINE
    paths = ["AGENTS.md", "SETUP.md", "benchmark-halo-protocol.md", "corpus-observatory.md",
             "atlas-trajectory-synthesis-protocol.md", "mechanism-discovery-protocol.md",
             "search-manual.md", "search-current.json", "global-relation-complex-roadmap.md",
             "theory306.md", "theory306-closure.json", "theory306-successor-seed.md",
             "theory306-rational-Prym-successor-scout.md", "theory306-obligation-transitions.json",
             "theory306-conditioned-halo.json", "theory306-integral.md", "theory306-refinement.md",
             "theory307-plan.md", "apoly/theory307_baseline.py"] + list(CURRENT.values())
    pin = lambda p: {"path": p, "sha256": file_sha(ROOT / p)}
    install("theory307-baseline.json", json_data({
        "schema": "Theory307Baseline-v1", "commit": head, "current_data": CURRENT,
        "first_work": 40093, "inherited_hard_obligations": 15,
        "pins": [pin(p) for p in paths], "fresh_blind_status": "running before current mirror intake",
        "corpus_gate": "closed until blind packet freezes", "automatic_promotions": 0,
        "campaign_position": "first of two; successor scoped after this campaign closes",
    }))
    install("theory307-search-questions.json", json_data({
        "schema": "Theory307FrozenQuestions-v1", "baseline_commit": head,
        "configuration": CURRENT, "backend": "theory306_live_search_current",
        "questions": [{"id": key, "text": value} for key, value in QUESTIONS],
        "arms": ["metadata", "reviewed_roles"], "per_arm_limit": 2, "maximum_source_contacts": 24,
        "new_campaign_results_visible": False, "automatic_promotions": 0,
        "first_origin": "reviewed predecessor frontier and manual proposals, not independently blind questions",
        "chronology_note": "Integral lower bounds and port-complete metric reduction were proposed before this freeze, without completed tests or proofs. No search first-origin credit for those suggestions.",
    }))
    print("Pinned Theory307 baseline and six predecessor questions")


if __name__ == "__main__":
    build()
