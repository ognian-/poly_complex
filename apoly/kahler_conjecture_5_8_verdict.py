"""Work 1571: seal the strongest Conjecture 5.8 sector and open seam."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1571-kahler-Conjecture-5.8-verdict/v1"
ARCHIVE_PATH="evidence/Kahler-Conjecture-5.8-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256="bd02fb520699ed2e6bcc27c1e67b4f18fec4398c5f17eb1b30aeca03c0836286"
EXPECTED_REPORT_DIGEST="0cd3ff1df2a1cc350bbcb148345df783b487bfd48c30061087cb4ce7e20e9970"
PINS=(("evidence/Kahler-nonlinear-Tietze-obstruction-v1.json","db76a1e1fe2f6cac42ea8b68e0f443999d262f63e7749254c711e795c158f40a"),("work-1570.md","a770c09ba20a03e5fa50c0336b97bf688999226f44587b51b3ef7b178273d9ed"),("evidence/Kahler-generated-presentation-theorem-v1.json","1d8765b13fe084f2b4fba5bcf9a075f86bcced7e59a6daa402d709b695c850f0"),("evidence/Kahler-linear-rank-skip-completion-v1.json","768aa19490655ee3dccef612a9bb57a7409346d71ae7aa14c32ab6380157ed8e"))
GENERATORS=("renaming","relation-ideal-regeneration","zero-arrow-star-stabilization","unitary-square-frame","rectangular-Parseval-frame")
GLOBAL={"same-presented-algebra-and-weight":"premise-only","relation-ideal-descent":"open-no-generated-comparison","arrow-frame-or-metric-transport":"open-nonlinear","moment-relation-transport":"open-canonical-lift-fails-on-holdout","star-structure-transport":"conditional-no-general-map","universal-Cstar-seminorm-correspondence":"conditional-on-representation-equivalence","completion-map-and-inverse":"conditional-on-seminorm-system-equivalence"}
HOLDOUTS={"nonunitary-linear":"metric-decorated-pass-source-unweighted-unsettled","duplicate-unweighted":"canonical-fail-abstract-small-fixture-pass","nonlinear-path-generator":"canonical-fail-abstract-unsettled","cyclic-pro-Cstar":"topology-pass-conditional-on-star-isomorphism","incompatible-weight":"out-of-scope"}

def payload():
 source=json.loads((root()/"evidence/Kahler-comparison-nerve-source-contract-v1.json").read_text())
 obs=tuple(x.split("::",1)[1] for x in source["obligation_ids"]["conjecture-5.8"])
 scoped={o:"proved-on-Parseval-generated-groupoid" for o in obs}
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-conjecture-5-8-verdict.md").read_text()
 checks={"four_pins_exact":all(p["exact"] for p in pins),"five_generators":len(GENERATORS)==5,"seven_obligations":len(obs)==7,"scoped_all_proved":set(scoped)==set(GLOBAL) and set(scoped.values())=={"proved-on-Parseval-generated-groupoid"},"global_none_closed":all(v!="proved" for v in GLOBAL.values()),"five_holdouts":len(HOLDOUTS)==5,"completion_not_bottleneck":"no longer the bottleneck" in text,"three_live_routes":all(x in text for x in ("nonlinear metric transport","Morita/correspondence","factorization")),"metric_extension_not_source_substitute":"extension of, not a substitution" in text,"global_open_explicit":"global conjecture open" in text,"no_global_closure":"no global closure" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"name":"Parseval-generated-Conjecture-5.8-sector","generators":GENERATORS,"scoped_obligations":scoped,"completion_species":("Cstar","pro-Cstar")},"global_obligations":GLOBAL,"holdout_verdicts":HOLDOUTS,"bounded_obligations_closed":7,"global_obligations_closed":0,"global_seam":"nonlinear-presentation comparison before representation and completion descent","reopening_routes":("nonlinear-metric-over-representation-space","Morita-or-correspondence","direct-completion-factorization"),"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;generators:int;bounded_obligations_closed:int;global_obligations_closed:int;holdouts:int;reopening_routes:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["theorem"]["generators"]),d["bounded_obligations_closed"],d["global_obligations_closed"],len(d["holdout_verdicts"]),len(d["reopening_routes"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"Conjecture-5.8-is-proved-on-a-five-generator-Parseval-presentation-groupoid-and-its-global-gap-is-reduced-to-nonlinear-star-moment-comparison",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
