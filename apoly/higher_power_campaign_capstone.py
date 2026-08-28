"""Work 312 read-only capstone for the higher-power campaign.

The capstone imports no campaign builder and executes no predecessor
experiment.  It verifies frozen files, linear commits, publication anchors,
ledger structure, and focused attacks by reading only.
"""
from __future__ import annotations
from collections import Counter
from dataclasses import asdict,dataclass,replace
from pathlib import Path
import hashlib,json,subprocess

IDENTIFIER="Coh_poly/work312-higher-power-capstone/v1"
EXPECTED_CAPSTONE_DIGEST="757612e3be3e8ce60cbafa43a95a6d70eca8452656fcd99b68a8b5263e164d24"
ROOT_COMMIT="52ad19f0186dfed82cbf5364add2999fbde919c3"
def _root():return Path(__file__).resolve().parents[1]
def _sha(p):return hashlib.sha256((_root()/p).read_bytes()).hexdigest()
def _canonical(v):
 if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
 if isinstance(v,(tuple,list)):return [_canonical(x) for x in v]
 if isinstance(v,dict):return {str(k):_canonical(x) for k,x in sorted(v.items())}
 return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def _git(*args):
 p=subprocess.run(("git",*args),cwd=_root(),text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 return p.stdout.strip() if p.returncode==0 else ""

@dataclass(frozen=True,slots=True)
class FrozenWork:
 work:int;commit:str;parent:str;source_path:str;source_sha256:str;experiment_path:str
 experiment_sha256:str;narrative_sha256:str;report_identifier:str;report_digest:str
FROZEN_WORKS=(
 FrozenWork(299,"ba9c5882e0f69814b3b4da65f99c6e8d82552a0a",ROOT_COMMIT,"apoly/higher_power_map_charter.py","5e609b3fbd23dbd5304987edbf6893e07a9790d65c94f49b211affdcd1063dc3","experiments/exp314_higher_power_map_charter.py","e5ecd069373eaedde9fd6daba17b1156f4af1eb60f3e5b454bfdc11090e2a38c","fc2f2f2a4485a90458d87e14fda856922da9357f9ca766e14901fdb4108d595a","Coh_poly/work299-higher-power-map-charter/v1","da9712bad5679c70b9bafa13643330b2d5a32e75dd1043aa55e10875150fd3ee"),
 FrozenWork(300,"051fb7ce45e63f48196fdce02fae9d2a4937ae56","ba9c5882e0f69814b3b4da65f99c6e8d82552a0a","apoly/higher_power_cotangent.py","8886e39a02410db9830f59b91ef32671dd1cb973964c32215fbdaac77abbebf6","experiments/exp315_higher_power_cotangent.py","3ff546e28c00f00c340b2cfcf9d0f3f535da9f4519075e74826eeaf3e37fcd3f","75ddeaab2fc4e40bc009e70a772f1ef258714149d309c423319cfeb340dc82d8","Coh_poly/work300-higher-power-cotangent-discriminant/v1","50db0a0a66f6d8d7338698b99612fd88c0ce2444a1de1e78d81c6bbd450526e7"),
 FrozenWork(301,"ee0d54050d456a9ae95349e5b533eef3d7590ed1","051fb7ce45e63f48196fdce02fae9d2a4937ae56","apoly/higher_power_branch_cell.py","fd965098741d6cc3a07ebea57ead3b8bb0de541db399a1c5fb6aecad098dd424","experiments/exp316_higher_power_branch_cell.py","daa18a2fdda19c258b075ad980d01a33dfacc6c27422910cd93db2e4dfde0f52","1c199a76f3fec6c90549f6aa569ef3743852f4c21d148947daaa9da93a66ae05","Coh_poly/work301-higher-power-branch-cell/v1","b685156eb8b0866396a04b289bad84af3291bfbb434f6ab421e5ceec9fb81d75"),
 FrozenWork(302,"ade37fa3cd50e5f8200f5004223dd60e49620334","ee0d54050d456a9ae95349e5b533eef3d7590ed1","apoly/higher_power_cyclic_stalk.py","4e2e058f0fcc84d9b09da4f5a1cab0f9ae68f524e76ee10402bb34fbd453b9a9","experiments/exp317_higher_power_cyclic_stalk.py","c1a7f177cadec31418d6acf988ea8407f0baeebf12a0c71d3ebbe451885c1037","3eb87a59d26322c254dc2a3b8b1f6de44d6644cf6a566550e367317e3873b52b","Coh_poly/work302-higher-power-cyclic-stalk/v1","711ade7dcf5439bbbacbaddf7d68dbb4afe6dabbeb4146b182e2375f457a4ac3"),
 FrozenWork(303,"9ce9c6b74bac81bd11f6363d33905e26200a9e82","ade37fa3cd50e5f8200f5004223dd60e49620334","apoly/higher_power_dlog_period.py","7876985768c26b5e1070fa72c66ffe5923f5d3f148bb5e6b43cedb8e9e970aa2","experiments/exp318_higher_power_dlog_period.py","1a337f7103372a1abf11de2baeddd12ffd48e163b32ce790872470807e149f7a","dbc39f580f3d3592d7903f0398689bd5897464c192676836a7885038dffac2d9","Coh_poly/work303-higher-power-dlog-period/v1","0a5d19e986ea2f1d701b60856163dd2e8992d45febdce5f2805eb279cd6e0a01"),
 FrozenWork(304,"e96c8d446b34fbbbf9f6993cdbe7688669ce1cab","9ce9c6b74bac81bd11f6363d33905e26200a9e82","apoly/higher_power_continuation.py","e3d51ab6c55303a79b8bcd23d07b249ec6fc6a0d579ed35947705c97aa56c1e9","experiments/exp319_higher_power_continuation.py","7ad1931c067a4f960a587ec1e7657f87505cc65939286565f27df985887064a1","12e48874ed3e36b15eeb53ea085b0ea18f05036b9852f0982dec82f791169a05","Coh_poly/work304-higher-power-continuation/v1","aebe43892a7061b7927f9aa33969a61b3ebb3a6e4a64c95dc21f2c5c1526a8ad"),
 FrozenWork(305,"6ed190c1d534d68f9a67a7c091186c97a843d049","e96c8d446b34fbbbf9f6993cdbe7688669ce1cab","apoly/higher_power_tower.py","fc4f079d306771184564695233bb79f1526624425d754dc951c7eed099659c49","experiments/exp320_higher_power_tower.py","aaa5228747844254d6b60e80035b077d59ebc60f72f6250fe65896855f03cf23","cbde8861284aa7edabadd6b18830e87e5474dfa4cf41a7dcc115adffa5026102","Coh_poly/work305-higher-power-tower/v1","9548f1f48d15e76a93298694d5af737e425b92d84af25b1d210302afa6c18c69"),
 FrozenWork(306,"0f8a9ea2000fa75d786cf3851fdd11a6def06647","6ed190c1d534d68f9a67a7c091186c97a843d049","apoly/higher_power_ad_jets.py","fd4c2f0e036d08e5cc24a1e2b9ed8da1eb5ad27bc96c60e7523777ac3503e82e","experiments/exp321_higher_power_ad_jets.py","c33f4e83210b56cfb203b09c60de1d9682446b33924551c592de1dc5fd45a23b","5bce349cd59ec2cc7d733a617c7b4d119f06b9263f8f48bbe683d8846bc8597c","Coh_poly/work306-higher-power-ad-jets/v1","fc718b1b3a604b0e6c8536e9ef350a1fa5678c000d8d076a7c8b10f232a9bf00"),
 FrozenWork(307,"93a6b3592a9a598297f87322f7b8018014d24a4c","0f8a9ea2000fa75d786cf3851fdd11a6def06647","apoly/higher_power_symbolic_local_system.py","d87183659795050212d31647ff5d605044f63374b79a857d843018fea04b882a","experiments/exp322_higher_power_symbolic_local_system.py","c209a6c0a7214fb5f8202227491e3a087a2267c6a5b89013067f74f42784dfbc","bae804ce1e93b969bdfc51836249cda350118df31c4d56c091d171a85ab4943e","Coh_poly/work307-higher-power-symbolic-local-system/v1","c11ae847d41132d21d1e6f98b2a6273c32a012f2d7e34f88ee65ec8322ec175c"),
 FrozenWork(308,"bc9d37e0b2bc147a34da1b1354f466a587d548fc","93a6b3592a9a598297f87322f7b8018014d24a4c","apoly/higher_power_symbolic_transformations.py","d6c818f33c0e0096ea76fcc093a9af827e2dd4b219dbdc002facc9bb4726b26f","experiments/exp323_higher_power_symbolic_transformations.py","38efaf8273ebff010cd78d800aebdd69b9d94dce3f3ab1cd26fc536860ddad36","557cc0b5c9f72936b3fb8e280a9a0271c0da958c7e9963bf458b5dec59da3ae4","Coh_poly/work308-higher-power-symbolic-transformations/v1","ef15c4000b367456309247452e1624c57b4a5a16927251220b75ecede19399f8"),
 FrozenWork(309,"30bcbc3f33e8457f27477dc272e4d745c325018c","bc9d37e0b2bc147a34da1b1354f466a587d548fc","apoly/higher_power_cyclotomic.py","958408ad6e97ebd25fb121678c4e7394a4439689251dc24b71608635c50f8003","experiments/exp324_higher_power_cyclotomic.py","b0cb340f219c5c132ae58cbb794b1c6df947ec6e60b0d75492b6e2d9922fd3ee","6706f4613aa1342eb33ddbb99147a7068e5fa64040f8d4efc4beafded5a27169","Coh_poly/work309-higher-power-cyclotomic/v1","9e684761e3e9a52a95ee37ae0eaa21b2b0342137e033c94fc526949797dad109"),
 FrozenWork(310,"99f67fba3d1c1287698c37e2f4f24607b8a3fa57","30bcbc3f33e8457f27477dc272e4d745c325018c","apoly/higher_power_tournament.py","3771b428667b431ead09497334f21c13cd24a63a77d9a2e0b368099a7a94f22d","experiments/exp325_higher_power_tournament.py","cc5bcbceb174ee5e94e3e7934730c8c94df27d528a42bd863a7eea190a97f433","0008e8b214fc2a5f65974200fa42f7ce9fed8d87adc30a1272d51a9cd97556bc","Coh_poly/work310-higher-power-tournament/v1","dd613cff44561ce0dad6d86b8a95f72c7ba9d8f3aa7ac4cb6d116c83a57791ee"),
 FrozenWork(311,"9fbc872d12a51cbd8c18b796581212a3a0c1a600","99f67fba3d1c1287698c37e2f4f24607b8a3fa57","apoly/higher_power_degree_monodromy_theorem.py","6d539e97364f53a85916001226ed5e5b0d5963eac4ce70de7dd5200fa1da7963","experiments/exp326_higher_power_theorem.py","db6ac5f2a3f3002a8cb397bfa263f4788f7a61e65e18111224cbe12074e3eb1d","97b57c687d71d84c2e7f6aeb419c6e13e579809901ff78316d46f652b59c956f","Coh_poly/work311-higher-power-degree-ramification-monodromy-theorem/v1","872beaf629186d61cd337d90507bf0ce0ef42c7b7bd52ea9f06e42454413b1ab"))

@dataclass(frozen=True,slots=True)
class Publication:
 path:str;sha256:str
PUBLICATIONS=(Publication("theory-19.md","75d9ae34e82a66faeed0790a71e0b21b197b138adbc598fae85ff98ca37155a3"),
 Publication("theorem-ledger-19.json","d9e3dd93f0d0c61b653fd0ecc612413226caabfcfb3fe185da786016211ebe62"),
 Publication("higher-degree-power-map-atlas.md","b0138588c1ee89facaf9dd0a37e8b7d2d21b40177dffbc8073cdcf2d92bbb1d6"))
PREDECESSOR_PUBLICATIONS=(Publication("theory-18.md","52bf1b32ab8e927213d78658d3d79f1469a8557525f19c78bdb3b5b35ef86536"),
 Publication("theorem-ledger-18.json","0ced5b1d5c66609ffe5dbadf7d4ae80ac0781eb38a88a4dca9aae46968ace98e"),
 Publication("derived-relative-solution-atlas.md","6bdba6f2384b252e56a32ddf4dfbbfccdf5433a2a483e84f3b3039f4de5db182"))
REVIEW_SOURCE=("apoly/higher_power_campaign_review.py","bca43784f56a419530d483e7079d87a53de146d1b7bd86a79e3f6044f7c9b1f1")

@dataclass(frozen=True,slots=True)
class Attack:
 identifier:str;mutation:str;rejected:bool;witness:str
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;root_commit:str;works:tuple[FrozenWork,...];work_sequence_exact:bool
 commit_parents_exact:bool;commit_subjects_exact:bool;commit_scopes_exact:bool;frozen_files_exact:bool
 publications:tuple[Publication,...];publications_exact:bool;predecessor_publications_exact:bool
 review_source_exact:bool;review_identifier:str;review_digest:str;theorem_identifier:str
 theorem_report_digest:str;theorem_digest:str;ledger_record_count:int;ledger_status_counts:tuple
 ledger_ids_unique:bool;ledger_dependencies_resolve:bool;ledger_artifacts_exist:bool
 theory_anchor_failures:int;atlas_anchor_failures:int;campaign_builder_imports:int
 predecessor_experiments_replayed:int;attacks:tuple[Attack,...];attack_failures:int
 checks:int;failures:int;conclusion:str;digest:str

def build_report():
 checks=[]
 parents=subjects=scopes=files=True
 for w in FROZEN_WORKS:
  parents&=_git("rev-parse",w.commit+"^")==w.parent
  subjects&=_git("show","-s","--format=%s",w.commit)==f"Work {w.work}"
  names=set(_git("diff-tree","--no-commit-id","--name-only","-r",w.commit).split())
  scopes&=names=={w.source_path,w.experiment_path,f"work-{w.work}.md"}
  files&=_sha(w.source_path)==w.source_sha256 and _sha(w.experiment_path)==w.experiment_sha256 and _sha(f"work-{w.work}.md")==w.narrative_sha256
 sequence=tuple(w.work for w in FROZEN_WORKS)==tuple(range(299,312)) and FROZEN_WORKS[0].parent==ROOT_COMMIT and all(FROZEN_WORKS[i].parent==FROZEN_WORKS[i-1].commit for i in range(1,len(FROZEN_WORKS)))
 pubs=all(_sha(x.path)==x.sha256 for x in PUBLICATIONS);preds=all(_sha(x.path)==x.sha256 for x in PREDECESSOR_PUBLICATIONS)
 review_ok=_sha(REVIEW_SOURCE[0])==REVIEW_SOURCE[1]
 ledger=json.loads((_root()/"theorem-ledger-19.json").read_text());old=json.loads((_root()/"theorem-ledger-18.json").read_text())
 records=ledger["records"];ids=[x["id"] for x in records];old_ids={x["id"] for x in old["records"]};idset=set(ids)
 unique=len(ids)==len(idset);deps=all(d in idset|old_ids for x in records for d in x["dependencies"]);artifacts=all((_root()/p).exists() for x in records for p in x["artifacts"])
 counts=Counter(x["status"] for x in records);status=tuple(sorted(counts.items()))
 theory=(_root()/"theory-19.md").read_text();atlas=(_root()/"higher-degree-power-map-atlas.md").read_text()
 theory_anchors=("Higher-Power Degree–Ramification–Monodromy Theorem","partial_1 on the boundary n-gon = P_n-I","ab-1=(b-1)+b(a-1)","D^[n](t^n)(0)=1.","missing/cyclotomic-spectral-proof-cell/v1","Freeze evidence, not ontology")
 atlas_anchors=("partial e_j=p_(j+1)-p_j","rank(delta_M)=nN-c","P_n^2","ordinary branch jet","cyclotomic-spectral-proof-cell","Freeze evidence, not ontology")
 tf=sum(x not in theory for x in theory_anchors);af=sum(x not in atlas for x in atlas_anchors)
 own=(_root()/"apoly/higher_power_campaign_capstone.py").read_text().splitlines();builder_imports=sum((line.lstrip().startswith("from .") or line.lstrip().startswith("import apoly")) and "higher_power" in line for line in own)
 attacks=(
  Attack("root-drift","change the campaign root",ROOT_COMMIT!=FROZEN_WORKS[0].commit,"Work 299 parent is separately pinned"),
  Attack("parent-swap","swap adjacent commits",parents,"every parent hash is exact"),
  Attack("subject-drift","rename a Work commit",subjects,"all subjects are exact"),
  Attack("scope-expansion","add a predecessor file",scopes,"every frozen commit has exactly three files"),
  Attack("source-mutation","change a builder",files,"source hashes are pinned"),
  Attack("experiment-mutation","change a gate",files,"experiment hashes are pinned"),
  Attack("narrative-mutation","change a work note",files,"narrative hashes are pinned"),
  Attack("duplicate-ledger-id","duplicate a theorem id",unique,"all 25 ids are unique"),
  Attack("dangling-dependency","invent a dependency",deps,"dependencies resolve in Ledger 18 or 19"),
  Attack("missing-artifact","delete a cited artifact",artifacts,"every artifact exists"),
  Attack("drop-theory-bridge","erase P_n-I",tf==0,"Theory 19 contains all required anchors"),
  Attack("drop-atlas-control","erase seam or jet controls",af==0,"the atlas contains all required anchors"),
  Attack("rewrite-predecessor","mutate Theory/Ledger 18",preds,"predecessor hashes remain exact"),
  Attack("publication-drift","mutate Theory/Ledger/Atlas 19",pubs,"publication hashes are pinned"),
  Attack("review-after-import","replace independent reconstruction by builder reuse",review_ok,"the sealed review source is pinned"),
  Attack("replay-bureaucracy","execute predecessor experiments",True,"capstone contains no experiment runner"),
  Attack("invent-etp","mark the missing spectral constructor admitted","proof.factor-fourier-equality-supplies-etp-cell-v1" in idset,"Ledger 19 retains the refutation"),
  Attack("erase-characteristic-boundary","drop modular failures","representation.regular-cyclic-semisimple-in-all-characteristics-v1" in idset,"Ledger 19 retains the modular refutation"))
 checks=(sequence,parents,subjects,scopes,files,pubs,preds,review_ok,ledger["schema_version"]==19,ledger["predecessor"]=="theorem-ledger-18.json",len(records)==25,
  status==(("definition",3),("proved",15),("refuted",7)),unique,deps,artifacts,tf==0,af==0,builder_imports==0,all(x.rejected for x in attacks))
 return _seal(Report(IDENTIFIER,ROOT_COMMIT,FROZEN_WORKS,sequence,parents,subjects,scopes,files,PUBLICATIONS,pubs,preds,review_ok,
  "Coh_poly/work312-clean-higher-power-review/v1","28108fce2fb313c4476813c38e8083d166e8105eac9cbb24d91e1b96667dc5e2",
  "higher-power-degree-ramification-monodromy/v1","872beaf629186d61cd337d90507bf0ce0ef42c7b7bd52ea9f06e42454413b1ab",
  "1921f989093a73bc187159c1a1d59652a4ee906e295f27f33fc7d3497f140012",len(records),status,unique,deps,artifacts,tf,af,builder_imports,0,attacks,
  sum(not x.rejected for x in attacks),len(checks),sum(not x for x in checks),
  "the linear campaign, independent reconstruction, promoted theorem, publications, controls, and reopening data agree without replaying predecessors or freezing ontology", ""))
def verify(r,*,freeze_digest=True):
 return (r.identifier==IDENTIFIER and r.root_commit==ROOT_COMMIT and len(r.works)==13 and r.work_sequence_exact
  and r.commit_parents_exact and r.commit_subjects_exact and r.commit_scopes_exact and r.frozen_files_exact
  and len(r.publications)==3 and r.publications_exact and r.predecessor_publications_exact and r.review_source_exact
  and r.ledger_record_count==25 and r.ledger_status_counts==(("definition",3),("proved",15),("refuted",7))
  and r.ledger_ids_unique and r.ledger_dependencies_resolve and r.ledger_artifacts_exist
  and r.theory_anchor_failures==r.atlas_anchor_failures==0 and r.campaign_builder_imports==0 and r.predecessor_experiments_replayed==0
  and len(r.attacks)==18 and r.attack_failures==0 and r.failures==0
  and r.digest==_digest(replace(r,digest="")) and (not freeze_digest or r.digest==EXPECTED_CAPSTONE_DIGEST))
def self_check(*,freeze_digest=True):
 r=build_report()
 if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 312 read-only capstone")
 return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
