"""Work 298 read-only certificate for Derived Relative Solution Complexes.

The capstone imports no campaign module and executes no predecessor
experiment.  It verifies frozen files, linear commits, additive publications,
ledger structure, and explicit publication anchors by reading them only.
"""
from __future__ import annotations
from collections import Counter
from dataclasses import asdict,dataclass,replace
from pathlib import Path
import hashlib,json,subprocess

WORK298_IDENTIFIER="Coh_poly/work298-derived-relative-solution-capstone/v1"
EXPECTED_CAPSTONE_DIGEST="b4c71de1e03f03ca93db493a362b40fcd1f3704b23e24086bacc3dccbb16556d"
ROOT_COMMIT="422920aba0513ef5a8540e894e33190949e3dfa7"

def _root():return Path(__file__).resolve().parents[1]
def _sha(p):return hashlib.sha256((_root()/p).read_bytes()).hexdigest()
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if type(v) in (tuple,list):return [_canonical(x) for x in v]
 if type(v) is dict:return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def _git(*args):
 p=subprocess.run(("git",*args),cwd=_root(),text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""

@dataclass(frozen=True,slots=True)
class FrozenWork:
 work:int
 commit:str
 parent:str
 source_path:str
 source_sha256:str
 experiment_path:str
 experiment_sha256:str
 narrative_sha256:str
 report_identifier:str
 report_digest:str

FROZEN_WORKS=(
 FrozenWork(285,"c8d7907fdefde0a4051d7cbc488644bf17159048","422920aba0513ef5a8540e894e33190949e3dfa7","apoly/derived_relative_solution_charter.py","0c1d41e70b22f0fec5dccd7a7f7c2c170b1cbfd121c8f96f11955f3523da51de","experiments/exp300_derived_relative_solution_charter.py","8a3361790145c7a76abe3f87802065a733165521c0d9c7a14dd2b41e98fd1cb8","723dae96ab55f17226e31ce5e9cdbd4c3078cb01179de67189a848607f4e65ad","Coh_poly/work285-derived-relative-solution-charter/v1","ebdf176a79bf24e67e35a66e74ef1382680ade41d42b907b3e2ce112e0df7a9b"),
 FrozenWork(286,"12237df7e10110f50f011b241f16544662f8fcd3","c8d7907fdefde0a4051d7cbc488644bf17159048","apoly/relative_cotangent_ramification.py","faf66a56a7b22394960989416ebefcafe3325f4c86aab5c5660dd69347c558cc","experiments/exp301_relative_cotangent_ramification.py","f23d1f831a021c98f0b7f1dd173b395bef23cbc598b68a54e4c04f52ab262a90","779f9acc63d8d9ec56f6e7bd04324d26538e0d48a78b0322dcd6cd1643bf84c6","Coh_poly/work286-relative-cotangent-ramification/v1","8efae342ddda898eb0cc7a15b2706e026e5c95d0d51cbd0cdbdc377efdec1328"),
 FrozenWork(287,"13621dc87e6e5a9cd65c0dc7970c556a5374499b","12237df7e10110f50f011b241f16544662f8fcd3","apoly/nonregular_conormal_resolution_gap.py","08d9a367c9c35b87d50548cdd44a02aef9d015c9311bb51e6954921ac92bb9c4","experiments/exp302_nonregular_conormal_resolution_gap.py","404519977a290e17404bba29867d58621f93c05184d472b71468107889bf258b","90eb863fd3f4b0c90a34d79801eb8890795ef3af74d0993bc6e6580c58999d0d","Coh_poly/work287-nonregular-conormal-resolution-gap/v1","419b2c11297a5c2f80f759e8af4ec9b248bda3e4a233e730b0373122fd81ce78"),
 FrozenWork(288,"fb650a05058ae0ec656eecf47f9f47a77c958d7a","13621dc87e6e5a9cd65c0dc7970c556a5374499b","apoly/stratified_root_disk_carrier.py","f68cfda1b849c2197df8d78916feaf205cc7f5b7213536f910e813995e0959a6","experiments/exp303_stratified_root_disk_carrier.py","4127c14c02e3828545e929a50fd28fd71a9c692cb9c794e6897a645c52e7d36a","7900385430658973700ad1b6d81f16e7cff9db0083524f854575016b07020e14","Coh_poly/work288-stratified-root-disk-carrier/v1","af65720c5b89004aa6aaf4750ff90d586a4b4192694fd812bd8b6db926501242"),
 FrozenWork(289,"af7baf63ee7add8382fc79e2280a91cda845354b","fb650a05058ae0ec656eecf47f9f47a77c958d7a","apoly/constructible_root_local_system.py","c7d3db3ef16014487482884bc962a62cc73dc78ee13ba8d870af28cb49711645","experiments/exp304_constructible_root_local_system.py","bc9fbf9aa73da95f65eb88ea7b4a84e672abc3693213b5bb043573755063c72b","2b9eb5d5ea5130fddc04fd7085c03c105befe88d954726932507525052336391","Coh_poly/work289-constructible-root-local-system/v1","8e25aedea770cebfd891a52c4fc571eccc8e79a60b97547a4519458059958abd"),
 FrozenWork(290,"8be7ef676167ef89ddb888b048205c8692b83b62","af7baf63ee7add8382fc79e2280a91cda845354b","apoly/algebraic_de_rham_degree.py","371db400a1c80812f9323f0522af8c0ddae4b7be8c7d262bae66f78d9803497d","experiments/exp305_algebraic_de_rham_degree.py","5a6ffd2611d8f31d3879b418ac44cd994ddf1f2be82f528437a259fe78399304","11ba47539c30c359b190f8178b94d6a43d108897fb5baa92fc45583326924291","Coh_poly/work290-algebraic-de-rham-degree/v1","2bd894ace81b09244d9889b089b8445c19769a4184be84a342114da5fa6ea3cb"),
 FrozenWork(291,"eda39290ae8a45de09ddca59f76bfcdf97275959","8be7ef676167ef89ddb888b048205c8692b83b62","apoly/dlog_eml_factor_monodromy.py","1c39a71a6519f2cb49aa399a9e9d0a6bc3af54a193eb53fa2db208c4cb311a31","experiments/exp306_dlog_eml_factor_monodromy.py","5add070c0788a7dce7fec1500bc3557b9cf6fb738c4637e5c1d0c5af1d642fa6","0625aca48fd6a277a80616f72e065bc3df397e16a5d7941cef5f999d76a2a0f4","Coh_poly/work291-dlog-eml-factor-monodromy/v1","f45e76ca3b185bb7e96f68a9baf21b7be19d1f50219cca9bb97cd94a6cffde80"),
 FrozenWork(292,"2b8c98271da65eb08fec381caa7d73179566c0eb","eda39290ae8a45de09ddca59f76bfcdf97275959","apoly/branch_ad_fold_sensitivity.py","c25268749dcef481337362bc3e111c7a1974d5246670c3a0c803c6fadd7bbcc7","experiments/exp307_branch_ad_fold_sensitivity.py","06897106d48d0da66c1c3b381497d8d4b84c4ef9cf7cef3a2fce0fa9c8e01038","28640019978c439bb2d8a8ea79fced9db483dc7f1f5faef261b166b387322c8a","Coh_poly/work292-branch-ad-fold-sensitivity/v1","f4d7f47f0f49a18b8e7d78c53ccd224907f5bb054ca75dcbfeb056e35c54a961"),
 FrozenWork(293,"515684a2fb5cd2b4dfc47a721268eed33ae5658c","2b8c98271da65eb08fec381caa7d73179566c0eb","apoly/nonregular_factor_etp_admission.py","d359a99002e756e91c6f95efd35e0d97480a731fdda505ad13cbeda32c9a3e88","experiments/exp308_nonregular_factor_etp_admission.py","3591845ae5bd14632a25976e81e790238637ef78fac4aa38cc1495d5212889ca","436b237ebf6ecebedf381c9ecd90d7f8abe57077f9577cc0d7769e93f9c493c6","Coh_poly/work293-nonregular-factor-etp-admission/v1","a5d9aa16261de98516c0ccbdaf1efbb0a9e03f40d680a901f5361f28090870e1"),
 FrozenWork(294,"f1284448c40d444c564135557c362823fe54312b","515684a2fb5cd2b4dfc47a721268eed33ae5658c","apoly/coupled_symbolic_local_system.py","d6fee8063e4757caaf2e31fb95879603c4081c5cd3336c29ca8b137e2f727631","experiments/exp309_coupled_symbolic_local_system.py","ec3cd632db7f31165d39301661799663051931134d32c0ba6d3f37a61d9651fc","c39e83e15b21ff7070afd9b0d95c3946dc6b0f608633e51cedb624259eeaaee6","Coh_poly/work294-coupled-symbolic-local-system/v1","1a3fb006b3a410e5ea5bcc644d2b42e0b439c315abc954c1c1884f5a37b3acc4"),
 FrozenWork(295,"1b41529d08cbe69460fa3339b69334f996d02cf0","f1284448c40d444c564135557c362823fe54312b","apoly/coupled_local_system_transformations.py","7df5c9406f9a1d3da1f9e1e5d9a1a63f6a861c695d6f24c09ccba6537c1770f1","experiments/exp310_coupled_local_system_transformations.py","9c6cf134d6debb58fd5a4b61b33c9bae0fddeb9cbf2a7b4cae083f1e54aa847b","37ad9a20befa130c114e668e09807f4ab1f15c1520c4a26173b4af733ff7ca0f","Coh_poly/work295-coupled-local-system-transformations/v1","9582471f31e2dc19768ebdf0aa02fc7262f3ade5e9b2124bec1a4eb6a1ff3d01"),
 FrozenWork(296,"416d603811f31cba9b96b1b754caa456717ed7cb","1b41529d08cbe69460fa3339b69334f996d02cf0","apoly/derived_relative_solution_tournament.py","adfe754f5caf26795faf462e60aab892898f1343bb66260cfbb298f0624ccbf3","experiments/exp311_derived_relative_solution_tournament.py","1b28e201b522fe319c8b0d03c472860a731f61ee3c075ff3f2b4f87f82450bd3","0dcb5176571f0af9a3f50f4fc8924dad05ac340b48065e236a07f99080750021","Coh_poly/work296-derived-relative-solution-tournament/v1","04fe3994892550c0b8b52a3b528970d48ab2309cc66009e8061de667abae65fc"),
 FrozenWork(297,"34afea263fce2f13eb7b6c3f9e0535e82f11825a","416d603811f31cba9b96b1b754caa456717ed7cb","apoly/derived_relative_square_theorem.py","b5f5e29342b7d0e97cfb8ef55643d546a4432e375853272bcdff84f0e95b1673","experiments/exp312_derived_relative_square_theorem.py","fe4e7308b311a90aabcdea96764a21c7c4a2eaaec73365d635f995419cae4fcc","ce8affc111200020bc78646f8a0aa502e74b9f8ba9cf7b2f26a22c9e9efac934","Coh_poly/work297-relative-square-degree-monodromy-theorem/v1","7cb3258228fa4b52c04ac9264c340274350f10579333d173b0e396f20dd1b923"),
)

PUBLICATION_PINS=(
 ("theory-18.md","52bf1b32ab8e927213d78658d3d79f1469a8557525f19c78bdb3b5b35ef86536"),
 ("theorem-ledger-18.json","0ced5b1d5c66609ffe5dbadf7d4ae80ac0781eb38a88a4dca9aae46968ace98e"),
 ("derived-relative-solution-atlas.md","6bdba6f2384b252e56a32ddf4dfbbfccdf5433a2a483e84f3b3039f4de5db182"),
)
IMMUTABLE_PINS=(
 ("theory-17.md","d43843e071b06442bc18861fc96654decd6ac0d5262857e9fd0f5636dc7ccd0f"),
 ("theorem-ledger-17.json","87d35f23e6f336224eb69cbb367da2f722c18c11097665ec0df3518a58d4cc21"),
 ("differential-constraint-atlas.md","ec78a74af89477ee92182ec0378cb52497835c8c2b50a8d6f2105f8774c0b04c"),
)
REVIEW_PIN=("apoly/derived_relative_solution_review.py","1df91d516ce9492ee63d5b546c6dbea006abf8179865ff810454a5237580de3f","70b230a7bdfc16351a770bd7dcff98f4c10f22933273b9069acfda48d28d0367")
THEOREM_PIN=("apoly/derived_relative_square_theorem.py","b5f5e29342b7d0e97cfb8ef55643d546a4432e375853272bcdff84f0e95b1673","7cb3258228fa4b52c04ac9264c340274350f10579333d173b0e396f20dd1b923")

@dataclass(frozen=True,slots=True)
class CapstoneReport:
 identifier:str
 frozen_work_count:int
 frozen_work_numbers:tuple[int,...]
 source_pins_ok:bool
 experiment_pins_ok:bool
 narrative_pins_ok:bool
 commit_objects_exist:bool
 commit_subjects_exact:bool
 commit_parents_exact:bool
 linear_lineage_exact:bool
 review_source_pin_ok:bool
 review_digest_literal_ok:bool
 theorem_source_pin_ok:bool
 theorem_digest_literal_ok:bool
 immutable_pins_ok:bool
 publication_pins_ok:bool
 theory_anchor_checks:int
 theory_anchor_failures:int
 atlas_anchor_checks:int
 atlas_anchor_failures:int
 ledger_schema:int
 ledger_record_count:int
 ledger_unique_ids:bool
 ledger_dependencies_resolve:bool
 ledger_artifacts_exist:bool
 ledger_status_profile:tuple[tuple[str,int],...]
 governing_rule_ok:bool
 campaign_module_import_count:int
 predecessor_experiment_replay_count:int
 attack_count:int
 attack_failures:int
 conclusion:str
 digest:str

def build_capstone_report()->CapstoneReport:
 source_ok=all(_sha(w.source_path)==w.source_sha256 for w in FROZEN_WORKS)
 experiment_ok=all(_sha(w.experiment_path)==w.experiment_sha256 for w in FROZEN_WORKS)
 narrative_ok=all(_sha(f"work-{w.work}.md")==w.narrative_sha256 for w in FROZEN_WORKS)
 exists=all(_git("cat-file","-t",w.commit)=="commit" for w in FROZEN_WORKS)
 subjects=all(_git("show","-s","--format=%s",w.commit)==f"Work {w.work}" for w in FROZEN_WORKS)
 parents=all(_git("show","-s","--format=%P",w.commit)==w.parent for w in FROZEN_WORKS)
 linear=all(FROZEN_WORKS[i].parent==(ROOT_COMMIT if i==0 else FROZEN_WORKS[i-1].commit) for i in range(len(FROZEN_WORKS)))
 review_text=(_root()/REVIEW_PIN[0]).read_text();theorem_text=(_root()/THEOREM_PIN[0]).read_text()
 theory=(_root()/"theory-18.md").read_text();atlas=(_root()/"derived-relative-solution-atlas.md").read_text()
 theory_anchors=("# Theory 18 — Derived Relative Solution Complexes","Square-Map Cotangent–Degree–Monodromy Theorem",
  "[B\\xrightarrow{2t}B\\,dt]","q^*(dx/x)=2dt/t","S-I","I_{2(N-1)}","ETP boundary","Coupled symbolic scale",
  "Characteristic two","Freeze evidence, not ontology")
 atlas_anchors=("# Derived Relative Solution Atlas","Literal bridge matrix","Degree/period bridge","Nearby/branch exact data",
  "Nonregular reopening trace","Coupled symbolic laws","Typed transformation legality","Information-channel separation",
  "Characteristic-two panel","Promotion boundary")
 ledger=json.loads((_root()/"theorem-ledger-18.json").read_text());previous=json.loads((_root()/"theorem-ledger-17.json").read_text())
 records=ledger.get("records",[]);ids=[x.get("id") for x in records];all_ids=set(ids)|{x["id"] for x in previous["records"]}
 deps=all(dep in all_ids for row in records for dep in row.get("dependencies",[]))
 artifacts=all((_root()/p).exists() for row in records for p in row.get("artifacts",[]))
 profile=tuple(sorted(Counter(row.get("status") for row in records).items()))
 attacks=(source_ok,experiment_ok,narrative_ok,exists,subjects,parents,linear,
  _sha(REVIEW_PIN[0])==REVIEW_PIN[1],REVIEW_PIN[2] in review_text,
  _sha(THEOREM_PIN[0])==THEOREM_PIN[1],THEOREM_PIN[2] in theorem_text,
  all(_sha(p)==h for p,h in IMMUTABLE_PINS),all(_sha(p)==h for p,h in PUBLICATION_PINS),
  deps,artifacts,len(ids)==len(set(ids)),profile==(("computed",2),("definition",3),("proved",11),("refuted",8)))
 return _seal(CapstoneReport(
  WORK298_IDENTIFIER,len(FROZEN_WORKS),tuple(w.work for w in FROZEN_WORKS),source_ok,experiment_ok,narrative_ok,
  exists,subjects,parents,linear,_sha(REVIEW_PIN[0])==REVIEW_PIN[1],REVIEW_PIN[2] in review_text,
  _sha(THEOREM_PIN[0])==THEOREM_PIN[1],THEOREM_PIN[2] in theorem_text,
  all(_sha(p)==h for p,h in IMMUTABLE_PINS),all(_sha(p)==h for p,h in PUBLICATION_PINS),
  len(theory_anchors),sum(a not in theory for a in theory_anchors),len(atlas_anchors),sum(a not in atlas for a in atlas_anchors),
  ledger.get("schema_version",-1),len(records),len(ids)==len(set(ids)),deps,artifacts,profile,
  ledger.get("governing_rule")=="freeze evidence, not ontology",0,0,len(attacks),sum(not a for a in attacks),
  "the exact Work-285--297 lineage, sources, experiments, narratives, independent review, theorem, additive publications, and ledger all agree read-only", ""))

def verify_capstone_report(r:CapstoneReport,*,freeze_digest:bool=True)->bool:
 return (r.identifier==WORK298_IDENTIFIER and r.frozen_work_count==13
  and r.frozen_work_numbers==tuple(range(285,298)) and r.source_pins_ok and r.experiment_pins_ok and r.narrative_pins_ok
  and r.commit_objects_exist and r.commit_subjects_exact and r.commit_parents_exact and r.linear_lineage_exact
  and r.review_source_pin_ok and r.review_digest_literal_ok and r.theorem_source_pin_ok and r.theorem_digest_literal_ok
  and r.immutable_pins_ok and r.publication_pins_ok and r.theory_anchor_checks==10 and r.theory_anchor_failures==0
  and r.atlas_anchor_checks==10 and r.atlas_anchor_failures==0 and r.ledger_schema==18 and r.ledger_record_count==24
  and r.ledger_unique_ids and r.ledger_dependencies_resolve and r.ledger_artifacts_exist
  and r.ledger_status_profile==(("computed",2),("definition",3),("proved",11),("refuted",8))
  and r.governing_rule_ok and r.campaign_module_import_count==0 and r.predecessor_experiment_replay_count==0
  and r.attack_count==17 and r.attack_failures==0 and r.digest==_digest(replace(r,digest=""))
  and (not freeze_digest or r.digest==EXPECTED_CAPSTONE_DIGEST))
def self_check(*,freeze_digest:bool=True)->CapstoneReport:
 r=build_capstone_report()
 if not verify_capstone_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-298 capstone failed")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
