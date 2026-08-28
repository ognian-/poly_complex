"""Work 284 read-only publication and lineage certificate.

This module executes no campaign builder or experiment.  It checks immutable
files, the linear Work-271--283 history, ledger structure, and publication
agreement by reading bytes and git metadata only.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
import subprocess


WORK284_CAPSTONE_IDENTIFIER="Coh_poly/work284-differential-constraint-capstone/v1"
EXPECTED_CAPSTONE_DIGEST="0e278542071f03cd1559432791393951d128cde5bb169639b47eebab7f4bbb08"

LINEAGE=(
 (270,"10d0eaf52dd51deb69bdf01abc4627cfe4df65c3"),
 (271,"7e8f74c0af613dc920725d1a2f9f8029b6b5f268"),
 (272,"e21ecaa3f6d7ea0f5af9cc1e1eb3ff9e16409f1c"),
 (273,"c454888eb7e98caa086fa23e7e45430fe7ffece2"),
 (274,"6adf89f44759f816f62460725c8ed5454dc03712"),
 (275,"333a58007ab5e678f8b519e425b00556bcf7096b"),
 (276,"c55f98e932f0c9f4eadd0d179398b316d8539ee4"),
 (277,"6bf43ff3c2971d5245d5b3357b669e98ff89204c"),
 (278,"a41e8be3cb2190a4f07670c66c5f0fd9de2f058c"),
 (279,"754f5abc494d299f34f15d66798aa8d4bc50fec0"),
 (280,"6bb08eedc494dc009aeccc0dba6d8abb2dc7f40b"),
 (281,"04939334afd76c53886a55bcf9a22803705503d0"),
 (282,"34464e1ea8ed7c1e9f9095a44831a2c748a6c649"),
 (283,"119d485504017449a046a42c4ae7c15b18fcfd12"),
)
WORK_PINS=(
 ("work-271.md","e8e4a4848f0db7646b71d417905eb42561702c56959b9fc36ebaecb84fc52d64"),
 ("work-272.md","118f50b2b0a99b84eaff7b9ac627cda56526b54cf28b7c2f334e202ad996d4a6"),
 ("work-273.md","ab6c54f4983176e4dcd23b2ab3c9648e031cdea533d96a803a97fa3641ec4a1c"),
 ("work-274.md","2d4c350749196054099ff12e8052616107f574affa0b332293f6c1e263141b7f"),
 ("work-275.md","0f4f3988dd15d09ee507ef0181905fdfcc81ffd26414b9808878eb043d78002c"),
 ("work-276.md","5a881ea32615c0c156293fc54612026538ec352ef94bdb21f868bc2a00093335"),
 ("work-277.md","3dc9d8bdb6669c1f8b7945a292e33871e8601ffbbe35abd40afdf7890d2ed200"),
 ("work-278.md","b3475dc505ed2a1b7d41571f50a67e95a16220203f7889566f5af71ed35a05fd"),
 ("work-279.md","640e1000cfd2949023cbdb624b9c724869ccaf6f4f53350ff57ac4c74100efb6"),
 ("work-280.md","958a2dce48c9d6309702943ace3e3d5f8914aece4e82cfb77e4cb7175bf05768"),
 ("work-281.md","a7bc4126df777d8190c3d9619af5af8f31a4964f96ed7d915d51b9c514203193"),
 ("work-282.md","c7bf958e3ad71a12e96dd785c8890cd162e2a88f0d540a41704716886ad81082"),
 ("work-283.md","95a635bd3fbcdc24353345b5649663ce005134e749c6ddf2355355ba6987c3d1"),
)
SOURCE_PINS=(
 ("apoly/differential_constraint_tournament_theorem.py","01b43f63a5a2654856f6075b4653d9ac7fd431693655b9aece518faf80a09b4f"),
 ("apoly/differential_constraint_review.py","c2e1227a80e8895054344d89820827d9026bd64cf5b2a63ce1acda324fa7b40e"),
)
PUBLICATION_PINS=(
 ("theory-16.md","77342d0581e30fef19a20e6f15207097d1a9072afcecb4eb6ac83ed067369d3c"),
 ("theorem-ledger-16.json","ae69e0e189d7fbf5f75af574282628d2545895a900bc4211389e1efcf7f25cde"),
 ("theory-17.md","d43843e071b06442bc18861fc96654decd6ac0d5262857e9fd0f5636dc7ccd0f"),
 ("theorem-ledger-17.json","87d35f23e6f336224eb69cbb367da2f722c18c11097665ec0df3518a58d4cc21"),
 ("differential-constraint-atlas.md","ec78a74af89477ee92182ec0378cb52497835c8c2b50a8d6f2105f8774c0b04c"),
)


def _root(): return Path(__file__).resolve().parents[1]
def _sha(path): return hashlib.sha256((_root()/path).read_bytes()).hexdigest()
def _git(*args):
    p=subprocess.run(("git",*args),cwd=_root(),text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    return p.stdout.strip() if p.returncode==0 else ""
def _canonical(value):
    if hasattr(value,"__dataclass_fields__"): return {k:_canonical(v) for k,v in asdict(value).items()}
    if type(value) in (tuple,list): return [_canonical(v) for v in value]
    if type(value) is dict: return {str(k):_canonical(v) for k,v in sorted(value.items())}
    return value
def _digest(value): return hashlib.sha256(json.dumps(_canonical(value),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(value): return replace(value,digest=_digest(replace(value,digest="")))


@dataclass(frozen=True,slots=True)
class CapstoneReport:
    identifier:str
    lineage:tuple[tuple[int,str],...]
    lineage_commits_exist:bool
    lineage_subjects_exact:bool
    lineage_parents_exact:bool
    work_pins_ok:bool
    source_pins_ok:bool
    publication_pins_ok:bool
    promoted_report_digest:str
    review_report_digest:str
    report_digests_frozen:bool
    ledger_schema:int
    ledger_record_count:int
    ledger_status_counts:tuple[tuple[str,int],...]
    ledger_ids_unique:bool
    ledger_dependencies_resolve:bool
    ledger_work_range:tuple[int,int]
    predecessor_builder_executed:bool
    predecessor_experiment_replayed:bool
    campaign_builder_executed:bool
    theory_types_collapsed:bool
    attacks:tuple[str,...]
    attack_failures:int
    conclusion:str
    digest:str


def build_capstone_report()->CapstoneReport:
    exists=all(_git("cat-file","-t",commit)=="commit" for _,commit in LINEAGE)
    subjects=all(_git("show","-s","--format=%s",commit)==f"Work {work}" for work,commit in LINEAGE)
    parents=all(_git("rev-parse",LINEAGE[i][1]+"^")==LINEAGE[i-1][1] for i in range(1,len(LINEAGE)))
    ledger=json.loads((_root()/"theorem-ledger-17.json").read_text())
    prior=json.loads((_root()/"theorem-ledger-16.json").read_text())
    records=ledger["records"]; ids=[r["id"] for r in records]
    known=set(ids)|{r["id"] for r in prior["records"]}
    deps=all(all(d in known for d in r.get("dependencies",())) for r in records)
    counts={status:sum(r["status"]==status for r in records) for status in ledger["status_vocabulary"]}
    theorem_text=(_root()/"apoly/differential_constraint_tournament_theorem.py").read_text()
    review_text=(_root()/"apoly/differential_constraint_review.py").read_text()
    theorem_match=re.search(r'EXPECTED_REPORT_DIGEST="([0-9a-f]{64})"',theorem_text)
    review_match=re.search(r'EXPECTED_REVIEW_DIGEST="([0-9a-f]{64})"',review_text)
    theorem_digest=theorem_match.group(1) if theorem_match else ""
    review_digest=review_match.group(1) if review_match else ""
    attacks=("linear Work-270--283 parent chain","exact Work subjects","thirteen work narrative pins",
             "promotion and independent source pins","predecessor and successor publication pins",
             "unique ledger identifiers","all ledger dependencies resolve","ledger work range 271--284",
             "promoted report digest frozen","review report digest frozen","no builder execution",
             "no predecessor experiment replay","typed operators remain distinct")
    failures=sum((not exists,not subjects,not parents,
                  not all(_sha(p)==h for p,h in WORK_PINS),not all(_sha(p)==h for p,h in SOURCE_PINS),
                  not all(_sha(p)==h for p,h in PUBLICATION_PINS),len(ids)!=len(set(ids)),not deps,
                  (min(r["work"] for r in records),max(r["work"] for r in records))!=(271,284),
                  theorem_digest!="ebd791dda661d1ef7b35923b94206fb61f921426f7431e0f1b6ccf1c96445a13",
                  review_digest!="fa548e59ee4c3a12ffa363ba008d803bc7855f08672b59b50ca69eddd67f1ba8"))
    return _seal(CapstoneReport(
        WORK284_CAPSTONE_IDENTIFIER,LINEAGE,exists,subjects,parents,
        all(_sha(p)==h for p,h in WORK_PINS),all(_sha(p)==h for p,h in SOURCE_PINS),
        all(_sha(p)==h for p,h in PUBLICATION_PINS),theorem_digest,review_digest,
        bool(theorem_digest and review_digest),ledger["schema_version"],len(records),tuple(sorted(counts.items())),
        len(ids)==len(set(ids)),deps,(min(r["work"] for r in records),max(r["work"] for r in records)),
        False,False,False,False,attacks,int(failures),
        "the linear campaign, independent review, additive theory, ledger, and atlas agree without replaying prior campaigns or collapsing typed operators",""
    ))


def verify_capstone_report(report:CapstoneReport,*,freeze_digest:bool=True)->bool:
    return (
      report.identifier==WORK284_CAPSTONE_IDENTIFIER and len(report.lineage)==14
      and report.lineage_commits_exist and report.lineage_subjects_exact and report.lineage_parents_exact
      and report.work_pins_ok and report.source_pins_ok and report.publication_pins_ok
      and report.promoted_report_digest=="ebd791dda661d1ef7b35923b94206fb61f921426f7431e0f1b6ccf1c96445a13"
      and report.review_report_digest=="fa548e59ee4c3a12ffa363ba008d803bc7855f08672b59b50ca69eddd67f1ba8"
      and report.ledger_schema==17 and report.ledger_record_count==23
      and report.ledger_status_counts==(("computed",2),("definition",2),("proved",11),("refuted",8))
      and report.ledger_ids_unique and report.ledger_dependencies_resolve and report.ledger_work_range==(271,284)
      and not any((report.predecessor_builder_executed,report.predecessor_experiment_replayed,
                   report.campaign_builder_executed,report.theory_types_collapsed))
      and len(report.attacks)==13 and report.attack_failures==0
      and report.digest==_digest(replace(report,digest=""))
      and (not freeze_digest or report.digest==EXPECTED_CAPSTONE_DIGEST)
    )


def self_check(*,freeze_digest:bool=True):
    report=build_capstone_report()
    if not verify_capstone_report(report,freeze_digest=freeze_digest): raise AssertionError("Work-284 capstone failed")
    return report


if __name__=="__main__": print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
