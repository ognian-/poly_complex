#!/usr/bin/env python3
"""Shared deterministic utilities for Theory 196."""
from __future__ import annotations
import hashlib,json,numbers,re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1];THEORY=196;FIRST_WORK=16769;LAST_WORK=17088
def json_default(value):
 if isinstance(value,numbers.Integral):return int(value)
 if isinstance(value,numbers.Rational):
  n=value.numerator() if callable(value.numerator) else value.numerator;d=value.denominator() if callable(value.denominator) else value.denominator
  return int(n) if int(d)==1 else f"{int(n)}/{int(d)}"
 if isinstance(value,(set,frozenset,tuple)):return list(value)
 raise TypeError(type(value).__name__)
def canonical(value):return json.dumps(value,sort_keys=True,separators=(",",":"),ensure_ascii=True,default=json_default)
def digest(value):return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()
def file_digest(path):
 path=Path(path);path=path if path.is_absolute() else ROOT/path;h=hashlib.sha256()
 with path.open("rb") as f:
  for block in iter(lambda:f.read(1<<20),b""):h.update(block)
 return h.hexdigest()
def write_json(path,value):Path(path).write_text(json.dumps(value,sort_keys=True,indent=2,ensure_ascii=True,default=json_default)+"\n")
def seal(value):value["digest"]=digest(value);return value
def finalize_panel(panel,checks):panel["checks"]=checks;panel["check_count"]=len(checks);panel["passed"]=sum(bool(x) for x in checks.values());panel["failures"]=sum(not bool(x) for x in checks.values());panel["digest"]=digest(panel);return panel
def load(name):return json.loads((ROOT/name).read_text())
def valid_digest(value):
 x=dict(value);claimed=x.pop("digest",None);return claimed is not None and claimed==digest(x)
def safe(value):return re.sub(r"[^a-z0-9]+","-",value.lower()).strip("-")
def evidence_name(slug):return f"Theory196-{slug}-v1.json"
def write_claims(*,rows,start_claim,phase,panel_path,panel):
 for offset,row in enumerate(rows):
  work,slug,title,statement=row[:4];detail=row[4] if len(row)>4 else "";claim=start_claim+offset;document=f"theory196-{slug}.md";receipt=evidence_name(slug)
  (ROOT/document).write_text(f"# {title}\n\n**Claim 196.{claim}.** {statement}\n\n"+(f"{detail}\n\n" if detail else "")+f"The scoped machine-checkable phase record is `{panel_path.name}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
  write_json(ROOT/"evidence"/receipt,{"schema":"Theory196-claim-evidence-v1","theory":196,"phase":phase,"work":work,"claim":f"196.{claim}","document":document,"panel":panel_path.name,"panel_digest":panel["digest"],"phase_checks":panel.get("checks",{}),"phase_failures":panel.get("failures",0),"historical_work_replays":0,"automatic_promotions":0})
  (ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 196.{claim} is established in [{document}]({document}).\nMachine-checkable scoped evidence: [{receipt}](evidence/{receipt}).\n\n> **Freeze evidence, not ontology.**\n")
__all__=["ROOT","THEORY","FIRST_WORK","LAST_WORK","canonical","digest","evidence_name","file_digest","finalize_panel","load","safe","seal","valid_digest","write_claims","write_json"]
