"""Bounded corpus-card retrieval with source pins, independent of native search.

This command calls the existing intake verifier and lexical index. It retrieves
source-scoped candidates only: no atlas composition, inference or promotion.
It reads existing local disposable indexes and never builds or changes them.
"""
from __future__ import annotations

import argparse
import json
import sys

import theory357_literature as literature


def query(question, *, limit=4, libraries=literature.LIBRARIES):
    if not isinstance(question, str) or not question.strip() or len(question) > 1000:
        raise ValueError("Supply a nonempty question of at most 1000 characters")
    if type(limit) is not int or not 1 <= limit <= 16:
        raise ValueError("Literal integer limit from1 through16 required")
    if not libraries or any(x not in literature.LIBRARIES for x in libraries):
        raise ValueError("Only the two configured repository corpus libraries are supported")
    rows = []
    for name in libraries:
        root = literature.ROOT / name
        rows.append(dict(library=name,
                         mechanisms=literature.card_query(question, root=root, limit=limit),
                         paper_leads=literature.intake.query_papers(question, root=root, limit=limit)))
    return dict(schema="CorpusCardSearchResult-v1", question=question,
                libraries=rows, automatic_promotions=0, native_checker_calls=0,
                authority="Advisory source-scoped retrieval; inspect original proofs and receiver guards",
                full_native_owner_executed=False, original_slot_search_executed=False,
                reviewed_atlas_search_executed=False, no_path_claimed=False,
                composable=False, source_claims_verified=False,
                bounds=dict(per_library_card_limit=limit, per_library_paper_limit=limit,
                            question_characters=1000),
                reopening="Read the pinned primary source, construct the actual receiver adapter, and obtain manual adjudication")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("--limit", type=int, default=4)
    parser.add_argument("--library", choices=literature.LIBRARIES, action="append")
    args = parser.parse_args()
    try:
        result = query(args.question, limit=args.limit,
                       libraries=tuple(dict.fromkeys(args.library or literature.LIBRARIES)))
        print(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(json.dumps(dict(status="rejected", reason=str(error), automatic_promotions=0)), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
