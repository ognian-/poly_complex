#!/usr/bin/env python3
"""Work 2290: freeze twenty-four questions before reflective search."""
from __future__ import annotations

import argparse,re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work2290-valued-apartment-prospective-questions/v1"
ARCHIVE="evidence/Valued-apartment-prospective-questions-v1.json"
DOCUMENT="valued-apartment-prospective-questions.md"


def build(write=False):
 root=Path(__file__).resolve().parents[1];text=(root/DOCUMENT).read_text()
 rows=tuple(re.findall(r"\| (Q\d\d) \| ([^|]+) \| ([^|]+) \| ([^|]+) \|",text))
 checks={
  "twenty_four_questions":len(rows)==24,
  "stable_unique_ids":tuple(r[0] for r in rows)==tuple(f"Q{i:02d}" for i in range(1,25)),
  "every_question_has_success_witness":all(r[2].strip() for r in rows),
  "every_question_has_falsifier":all(r[3].strip() for r in rows),
  "four_frontier_families_covered":all(word in text for word in ("metric","bicomplex","perfectoid","Work2")),
  "no_expected_verdict_column":"| expected verdict |" not in text.lower(),
  "search_authority_denied":"Search may only propose" in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  "contract":"ValuedApartmentProspectiveQuestions",
  "questions":tuple({"id":i,"question":q.strip(),"success":s.strip(),"falsifier":f.strip()} for i,q,s,f in rows),
  "question_count":len(rows),"frozen_before_search":True,
  "historical_work_replays":0,
  "authority":"prospective question contract; no answers",
 },checks,write=write)


if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)
