#!/usr/bin/env python3
"""Freeze ten receiver-guarded operand phrases after observed query feedback."""
from copy import deepcopy
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import shlex

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
FOLLOWUPS = [
    ("parent.hodge-cubic329-producer-growth", "cubic fourfold surface correspondence", "Characteristic zero receiver remains in full guards; zero/two metadata overlap is not receiver identification."),
    ("facet.t361-actual-deck-crossed-carrier-seams", "smooth covariance heat domain", "Smooth heat domain remains distinct from the existing Borel matrix-unit selector."),
    ("facet.t361-elliptic-cone-cylinder-pairing", "elliptic cylinder integral pairing", "Actual integral compact marking and joint saturation remain missing; elliptic incidence is not identified by a source title."),
    ("candidate.t361-actual-nodal-conic-cover", "nodal discriminant conic bundle", "Nodal reducible discriminant remains distinct from the historical smooth Prym receiver."),
    ("candidate.t361-conic-incidence-compact-three-local", "Prym incidence middle cohomology", "Only an audited actual operator could establish the conditional three-local result; rational Chow is not integral Betti."),
    ("facet.t361-heis-original-hseries-pbw", "Heisenberg augmentation filtration", "Central integral augmentation and all-degree native comparison are distinct from abelianization or PBW rank coincidence."),
    ("facet.t361-nonkoszul-integral-exterior", "quadratic exterior syzygy", "Coefficient two, right sign, grading and receiver chain objects remain explicit outside lexical terms."),
    ("parent.foxh-positive-heat-producer", "subordinator Mellin heat kernel", "Actual original clock and Mellin domination remain guards; a source Gamma law or generalized clock is not a receiver substitution."),
    ("parent.gamma-relative-optimal-entropy", "conditional expectation entropy production", "Relative fixed algebra, faithful smooth covariance-compatible density and complete domain remain guards; primitive constants cannot be imported."),
    ("parent.376-object-retained-transition", "recorder transition checkpoint history", "Avoid the syntactic declaration output tracks; preserve the full literal output-track/history question without weakening it."),
]


def pin(path):
    path = path if isinstance(path, Path) else ROOT / path
    data = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), sha256=sha256(data).hexdigest(), bytes=len(data))


def write(name, value):
    path = OWN / name
    assert not path.exists(), "Append-only follow-up artifact exists"
    path.write_text(json.dumps(value, sort_keys=True, indent=2) + "\n")
    return pin(path)


def main():
    original_path = OWN / "prospective-portfolio-v1.json"
    original = json.loads(original_path.read_text())
    byid = {r["request_id"]: r for r in original["requests"]}
    assert json.loads((OWN / "runs/prospective-continuation-v1/receipt.json").read_text())["status"] == "PASS"
    negative_path = OWN / "intent-guard-negative-v1.json"
    initial_failure = json.loads((OWN / "runs/prospective-v1/failure.json").read_text())
    assert len(initial_failure["completed_request_ids"]) == 20
    rows = []
    for identity, query, separator in FOLLOWUPS:
        assert re.fullmatch(r"[A-Za-z ]+", query)
        terms = {t.casefold() for t in shlex.split(query)}
        assert 0 < len(terms) <= 32 and len(query) <= 4096
        row = deepcopy(byid[identity])
        if identity == "parent.376-object-retained-transition":
            origin = pin(negative_path)
            origin_kind = "actual-public-Source-guard-negative"
        else:
            suffix = row["anticipated_trace_suffix"]
            found = [OWN / "runs" / run / suffix for run in ("prospective-v1", "prospective-continuation-v1")]
            found = [p for p in found if p.exists()]
            assert len(found) == 1
            origin = pin(found[0])
            origin_kind = "actual-public-Source-positive-branches"
        row.update(request_id="operand-followup." + row["identity"], kind="operand-followup",
                   query=query, lexical_bounds=dict(characters=len(query), unique_casefolded_shlex_terms=len(terms)),
                   anticipated_trace_suffix="queries/operand-followup/" + row["identity"] + ".json.gz",
                   original_request_id=identity, original_request_query=byid[identity]["query"],
                   actual_feedback_origin=origin, actual_feedback_kind=origin_kind,
                   receiver_near_match_separator=separator,
                   original_complete_context_and_guards_unchanged=True,
                   sentence_request_rewritten_retrospectively=False,
                   operand_phrase_is_a_full_receiver_claim=False,
                   representative_followup_only=True)
        rows.append(row)
    assert len(rows) == len({r["query"] for r in rows}) == 10
    portfolio = deepcopy(original)
    portfolio.update(prepared_utc=datetime.now(timezone.utc).isoformat(),
                     preparation_script=pin(Path(__file__)), requests=rows, request_count=10,
                     original_complete_portfolio=pin(original_path),
                     original_104_continuation_receipt=pin(OWN / "runs/prospective-continuation-v1/receipt.json"),
                     actual_initial_failure=pin(OWN / "runs/prospective-v1/failure.json"),
                     baseline_configuration=pin("search-current.json"), baseline_manual=pin("search-manual.md"),
                     source_first_chronology="Ten representative operand proposals follow actual frozen sentence requests and observed lexical/intent feedback. All literal source branches remain; no first-origin mathematical discovery, receiver map or constructor choice is inferred.",
                     execution_status="prepared follow-up; actual queries not yet executed",
                     full_scope_coverage_claimed_for_this_ten_request_followup=False)
    portfolio_ref = write("operand-followups-v1.json", portfolio)
    blind = "campaign-code/theory362/blind/freeze-manifest.json"
    paths = [portfolio_ref["path"], "search-current.json", "search-manual.md",
             "campaign-code/theory362/execution-scope-v1.json", blind,
             "campaign-code/theory362/discovery-prep/run_portfolio.py",
             portfolio["complete_retained_contexts"]["path"], str(Path(__file__).relative_to(ROOT)),
             str(original_path.relative_to(ROOT)), str(negative_path.relative_to(ROOT)),
             "campaign-code/theory362/discovery-prep/runs/prospective-continuation-v1/receipt.json"]
    paths += [r["actual_feedback_origin"]["path"] for r in rows]
    ready_ref = write("ready-operand-followups-v1.json", dict(
        schema="Theory362ProspectiveSearchReady-v1", root_ready=True, blind_ready=True,
        automatic_promotions=0, config="search-current.json",
        scope="campaign-code/theory362/execution-scope-v1.json", blind_packet=blind,
        portfolio=portfolio_ref["path"], pins=[pin(p) for p in sorted(set(paths))],
        authorized_by="/root", materialized_by="/root/t362_prospective_preparer",
        authorization="Root explicitly authorized append-only at most ten representative short punctuation-free operand follow-ups after original fixed requests, with full receiver guards and no backend/default change.",
        boundary="Independent append-only lexical probes only; original 124 positives and one rejected request remain unchanged. Counts and source proximity do not promote."))
    print(json.dumps(dict(portfolio=portfolio_ref, ready=ready_ref, requests=10), indent=2))


if __name__ == "__main__":
    main()
