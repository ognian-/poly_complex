"""Apply inherited narrow source-role arguments to new exact occurrences.

The execution output is advisory applicability evidence. Main-agent review is
the promotion boundary. Unsupported rows remain explicit individual exceptions;
no source bytes, status labels, old proof receipts, or unknown schemas count as
fresh mathematics. No mathematical generator is rerun in this first stage.
"""
from __future__ import annotations

import argparse
from collections import Counter
import gzip
import json
import time

from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_role_kernels import RoleKernels
from theory257_canonical_declarations import CanonicalDeclarations
from theory258_bulk_selection import MANIFEST, RECORDS, selected

OUTPUT = "adjudication/theory258/bulk-role-review-v1.jsonl.gz"
EXCEPTIONS = "adjudication/theory258/bulk-exceptions-v1.json"
SUMMARY = "adjudication/theory258/bulk-review-summary-v1.json"
ARGUMENTS = ["theory257-schema-kernels.md", "theory257-canonical-declarations.md",
             "theory258-bulk-review.md"]
CODE = ["apoly/theory258_bulk_review.py", "apoly/theory257_role_kernels.py",
        "apoly/theory257_canonical_declarations.py", "apoly/theory257_interfaces.py",
        "apoly/theory257_adjudication.py"]


def accepted(verdict):
    """Completion of a role interpretation, never theorem certification."""
    if verdict.get("automatic_promotions") != 0 or verdict.get("mathematical_claim_verified") is not False:
        return False
    if not verdict.get("retained_claim") or not verdict.get("support_sources") or not verdict.get("retained_debt"):
        return False
    return verdict.get("record_role_verified") is True or verdict.get("disposition") == "reviewed-role-rejection"


def review(rows):
    kernels = RoleKernels(rows)
    canonical = CanonicalDeclarations()
    decisions, exceptions = [], []
    for row in rows:
        verdict = kernels.adjudicate(row)
        if not accepted(verdict):
            if row["collection"] in {"nodes", "edges", "grammar"} and row["stratum"] == "canonical-base":
                try:
                    verdict = canonical.adjudicate(row)
                except (ValueError, KeyError, IndexError, TypeError, FileNotFoundError) as error:
                    verdict["canonical_exception"] = str(error)
            elif row["collection"] == "proof_routes":
                alternate = kernels.adjudicate_history(row)
                if accepted(alternate):
                    verdict = alternate
                else:
                    verdict["history_exception"] = alternate.get("reason", alternate.get("disposition"))
        if accepted(verdict):
            decisions.append({**verdict, "stratum": row["stratum"],
                              "review_complete": True, "main_adjudication_status": "pending",
                              "campaign_authority": "advisory exact applicability of inherited shared-role argument",
                              "fresh_mathematical_result": False,
                              "underlying_claim_authority": "unchanged source attribution; not recertified",
                              "automatic_promotions": 0})
        else:
            exceptions.append({"record_id": row["record_id"], "collection": row["collection"],
                               "stratum": row["stratum"], "source_ref": {**row["source_address"], **row["source_locator"]},
                               "payload_sha256": row["payload_sha256"],
                               "source_role": row["payload"].get("role"), "evidence_hint": row["payload"].get("evidence"),
                               "reason": verdict.get("reason", "unsupported source-role schema"),
                               "canonical_exception": verdict.get("canonical_exception"),
                               "history_exception": verdict.get("history_exception"),
                               "review_complete": False, "mathematical_claim_verified": False,
                               "automatic_promotions": 0,
                               "reopening": "inspect the actual native argument and extend a reviewed applicability contract; never infer authority from this exception's status"})
    pins = {}
    for sources in (kernels.sources, canonical.s):
        if not all(sources.verify_unchanged().values()):
            raise ValueError("supporting source changed during role check")
        for path, expected in sources.pins.items():
            if path in pins and pins[path] != expected:
                raise ValueError("cross-reader snapshot disagreement")
            pins[path] = expected
    return decisions, exceptions, pins


def run(write=False):
    started = time.monotonic()
    rows = selected()
    manifest_pin = file_sha(ROOT / MANIFEST)
    decisions, exceptions, pins = review(rows)
    elapsed = time.monotonic() - started
    if file_sha(ROOT / MANIFEST) != manifest_pin:
        raise ValueError("selection changed during applicability review")
    summary = {"schema": "Theory258-bulk-source-role-review-v1", "selected": len(rows),
               "supported_shared_role_records": len(decisions), "individual_exception_count": len(exceptions),
               "supported_by_collection": dict(Counter(r["collection"] for r in decisions)),
               "supported_by_kernel": dict(Counter(r.get("kernel_id", "role-rejection") for r in decisions)),
               "exceptions_by_collection": dict(Counter(r["collection"] for r in exceptions)),
               "mathematical_claims_verified": 0, "fresh_mathematical_results": 0, "automatic_promotions": 0,
               "script_elapsed_seconds": elapsed,
               "effort_interpretation": "script throughput only; inherited argument review, new source reading and manual adjudication are separate",
               "main_adjudication_status": "pending", "complete_tranche": not exceptions,
               "selected_records": RECORDS, "selected_records_sha256": file_sha(ROOT / RECORDS),
               "selection_manifest_sha256": manifest_pin,
               "source_pins": pins,
               "argument_pins": {p: file_sha(ROOT / p) for p in ARGUMENTS},
               "code_pins": {p: file_sha(ROOT / p) for p in CODE}}
    if write:
        raw = "".join(json.dumps(r, sort_keys=True) + "\n" for r in decisions).encode()
        install(OUTPUT, gzip.compress(raw, mtime=0))
        install(EXCEPTIONS, json_data({"schema": "Theory258-individual-role-exceptions-v1", "records": exceptions,
                                       "automatic_promotions": 0, "review_complete": False}))
        summary["decision_records"] = OUTPUT
        summary["decision_records_sha256"] = file_sha(ROOT / OUTPUT)
        summary["exception_records"] = EXCEPTIONS
        summary["exception_records_sha256"] = file_sha(ROOT / EXCEPTIONS)
        install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("pins")}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
