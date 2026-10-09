"""Frozen root questions against the actual current backend, before choices."""
import gzip
import json
from hashlib import sha256
from pathlib import Path
from datetime import datetime, timezone
from theory360_live_search_current_v2 import AtlasObjectBoundSearch

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "campaign-code/theory361/root-search"
OUT.mkdir(exist_ok=True)


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), sha256=sha256(raw).hexdigest(), bytes=len(raw))


def write(name, value):
    path = OUT / name
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


queries = [
    dict(id="actual-deck-crossed-carrier", question="Can a free literal C3^4 deck action on the retained three phase-torus branches give an actual normalized crossed-product algebra/state and Gamma map, with geometric-domain seams retained?",
         query="free finite deck crossed product trace conditional expectation torus Dirichlet seams",
         parents=["rdic-normalized-diffuse-gamma", "gamma-native-finite-ancilla", "poly-log-metric-cell-adapter", "object-jacobian-metric-gamma-rdic", "ricci-spectral-rdic-bridge", "compiler-global-retained-choice", "gamma-diffuse-torus-subordination"],
         proposal="Construct actual fundamental-domain matrix units and geometric gluing domains; test continuous-section, determinant-only and Hilbert-unitary substitutes. If nontrivial holonomy blocks smooth finite-matrix embeddings, preserve that exact obstruction.",
         guards=["actual three branches, not one branch with imaginary fourth-deck action", "full normalized metric measure", "measurable versus smooth/form domain", "deck versus geometric generator", "no optimal entropy or global-open-affine claim"]),
    dict(id="original-clock-law-cells", question="Can the actual original continuous clock supply certified cell probabilities without replacing the law?",
         query="Thorin Bernstein subordinator Levy truncation Laplace inversion probability cell mass certified",
         parents=["foxh-positive-heat-producer", "gamma-stein-charts", "gamma-stein-jump"],
         proposal="Compare finite-interval Laplace/Mellin evaluation and positive compound-jump truncations, proving all tail/control errors on actual original law before selecting a native circuit.",
         guards=["original exponent", "positive continuous law", "infinite first moment", "actual evaluation versus formal tail circuit", "no Fox-H from finite observations"]),
    dict(id="nonlinear-eml-invariant", question="Can a genuinely nonlinear EML primitive pair and an operation-stable nongenerator class be proved under the actual admitted operations?",
         query="EML algebraic analytic inverse composition nongenerator invariant exponential logarithm branch",
         parents=["eml-generator-laws", "eml-generator-completeness-invariant", "hsi-polynomial-fibre-fold", "object-variety-law-adapter"],
         proposal="Check earlier invariants, then test positive nonlinear generator charts and algebraic-branch closure under actual composition/inverse/translation operations.",
         guards=["admitted operation set", "constants/roots/inverses explicit", "compatible local branches", "proper versus full source domains", "no universal law classification"]),
]
write("question-freeze.json", dict(schema="Theory361RootQuestionFreeze-v1", automatic_promotions=0,
                                   created_utc=datetime.now(timezone.utc).isoformat(), questions=queries,
                                   baseline=pin(ROOT / "theory361-baseline.json"),
                                   blind=pin(ROOT / "campaign-code/theory361/blind/freeze-manifest.json"),
                                   prospective=pin(ROOT / "campaign-code/theory361/root-prospective.json"),
                                   configuration=pin(ROOT / "search-current.json"), script=pin(Path(__file__))))
config = json.loads((ROOT / "search-current.json").read_text())
api = AtlasObjectBoundSearch(use_catalogue=False, config=config["data"])
rows = []
try:
    for question in queries:
        result = api.source.query(question["query"], limit=5)
        assert result["literature_candidates"]["native_checker_calls"] == 0
        raw = json.dumps(result, sort_keys=True, separators=(",", ":")).encode()
        path = OUT / (question["id"] + ".json.gz")
        assert not path.exists()
        path.write_bytes(gzip.compress(raw, mtime=0))
        rows.append(dict(id=question["id"], query=question["query"], raw=pin(path),
                         native_checker_calls=0, automatic_promotions=0))
        print("Root prospective source query " + question["id"], flush=True)
finally:
    api.close()
write("retrieval.json", dict(schema="Theory361RootProspectiveRetrieval-v1", automatic_promotions=0,
                              backend=config["backend"], questions=rows,
                              freeze=pin(OUT / "question-freeze.json")))
