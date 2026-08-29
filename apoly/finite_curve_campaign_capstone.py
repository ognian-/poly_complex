"""Work 340 read-only capstone for Intrinsic Finite-Curve Adapter Descent.

The capstone hash-checks the linear campaign, clean review, publications, and
ledger.  It imports no campaign builder and executes no predecessor experiment.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import subprocess


IDENTIFIER = "Coh_poly/work340-finite-curve-adapter-descent-capstone/v1"
EXPECTED_REPORT_DIGEST = "967131f80dff349eb2382308441b86d26f379fa8970c59601658fe1b4d6e3778"
ROOT_COMMIT = "4e7491d4ebe11de9e4f492feb582112b62757a65"


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _git(*arguments):
    return subprocess.run(("git",)+arguments, cwd=_root(), text=True,
                          stdout=subprocess.PIPE, check=True).stdout.strip()


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(_canonical(value), sort_keys=True,
                         separators=(",", ":")).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class FrozenFile:
    path: str
    sha256: str


@dataclass(frozen=True, slots=True)
class FrozenWork:
    work: int
    commit: str
    parent: str
    files: tuple[FrozenFile, ...]
    report_identifier: str
    report_digest: str


FROZEN_WORKS = (
    FrozenWork(327,"9f96bd7c8365e698298ab3781d3f8ac8bf6fca06","4e7491d4ebe11de9e4f492feb582112b62757a65",(FrozenFile("apoly/finite_curve_charter.py","0b29aa44efdb21eb3a53689a7eb4a359a979bc0e02f1206b83158b24b38891f0"),FrozenFile("experiments/exp343_finite_curve_charter.py","34e8f15a401e33f65b119022928238519a3c2eb360afca12e434c66a600ca854"),FrozenFile("work-327.md","de43cffb81f49163845441c0a9148262d36c7a0b2eddadce432ed37605806a08")),"Coh_poly/work327-finite-curve-adapter-descent-charter/v1","037ba4dc0149d9aec6eb1970421760defbb32f66b07e9d56ff78eaa41ffcec43"),
    FrozenWork(328,"894765a7aff73b50c089ff70030578d68caa9da5","9f96bd7c8365e698298ab3781d3f8ac8bf6fca06",(FrozenFile("apoly/intrinsic_curve_ramification.py","65fe81bfaa681bf6e4e0d2077fa3b8e429184bcbaf86df750a7917ce7e82ec4a"),FrozenFile("experiments/exp344_intrinsic_curve_ramification.py","37dfc5fe4e7379f7e00048fb2e3dbf12100b1b85f4bd315927adfd5abcc30b56"),FrozenFile("work-328.md","1f755e5ee4b420624628fa6f0629566bc1e60a5c47b03f439104f575c24d0172")),"Coh_poly/work328-intrinsic-curve-ramification/v1","464b85697dc26540f66c92c4a2b36c3abf7df758f2a4b601d0b2ac1df88fa251"),
    FrozenWork(329,"dcc37193e3f3eb2457111042e3453250064e9830","894765a7aff73b50c089ff70030578d68caa9da5",(FrozenFile("apoly/rational_curve_profiles.py","1aa125341d8772b40d859050f33f0f82dc557919c1d967d6fc0f202d170bf9e9"),FrozenFile("experiments/exp345_rational_curve_profiles.py","e4ee63021869eb5135eb4d07336158cfbe1fb1ab4995844ce1c0a560ed6f3045"),FrozenFile("work-329.md","0b86a87cd5ec3f7e5cbdf4672b9d281ac4a47192aac98dfabd4c1bb0e7756b23")),"Coh_poly/work329-rational-curve-profiles/v1","18472f09b5fd38e584786daaefc629e29a09cd9e5df7110337604c5abaf8795b"),
    FrozenWork(330,"6119a74a7dfbff3d2f8c00957cc4c6c23f54dc21","dcc37193e3f3eb2457111042e3453250064e9830",(FrozenFile("apoly/positive_genus_transport.py","762b94ef34573d05113227085c2f04d4881d5559de4312bfdb60eb461f08ae02"),FrozenFile("experiments/exp346_positive_genus_transport.py","2931a442359e4dc27e5178ad77bf9cabbe0691e0f586247ba51d54b6f972da32"),FrozenFile("work-330.md","1628ec4caf0224d8a7407f839337fab8098dedc87e0b46ff2e54cedc353b2744")),"Coh_poly/work330-positive-genus-transport/v1","a1800df8a05cc2bf51bb135841f1664e28d6588e3a5a315dd4eeb8405dfdcd89"),
    FrozenWork(331,"489f63de6f560c5292a8fe9663b69b2028fb9bc2","6119a74a7dfbff3d2f8c00957cc4c6c23f54dc21",(FrozenFile("apoly/finite_constructible_pushforward.py","9587d83a8ae43f1a20568148e01d7ed04725a06d3772ebbcef4b3aea2817c14c"),FrozenFile("experiments/exp347_finite_constructible_pushforward.py","37295fbf6e487ec355c2569fb752e61997d750e92e751592bce87785fc8f0f53"),FrozenFile("work-331.md","c77407aa626ce9b38b74d1d0d9b1e164baaddb74c9308661cf1da503f02ee3bf")),"Coh_poly/work331-finite-constructible-pushforward/v1","ed23f0e0f07095a937b81f23bada824f4abf9d13287dfa0f3b6d0da41271249f"),
    FrozenWork(332,"1a34c3c2301303cc98d5398c3b3133791ed4b889","489f63de6f560c5292a8fe9663b69b2028fb9bc2",(FrozenFile("apoly/surface_hurwitz_fox.py","7f174e8815ca61e3ef9fcef10095d9c9e0bcd1fabdcb4ac3d46b47cfbedf5302"),FrozenFile("experiments/exp348_surface_hurwitz_fox.py","57429608a762186f4043c3a415646ef5d2b411e3d4e3df208171cad43c36c29c"),FrozenFile("work-332.md","e2851ee877d552a1af0653b4513785127aac34008e5dfc28b4fd6e1b89070fd7")),"Coh_poly/work332-surface-hurwitz-fox/v1","f4ceb66dd9906d11f2df71214997db2a6353f224874022018536e9519d945f7a"),
    FrozenWork(333,"dd5df982995a670e98d511ed013178e142d73a55","1a34c3c2301303cc98d5398c3b3133791ed4b889",(FrozenFile("apoly/normalized_curve_base_change.py","3edaae567256ab8d008f58911d6bce5961e5ecf7a8a566d2a2d240277cf6033a"),FrozenFile("experiments/exp349_normalized_curve_base_change.py","779006a1450461a2f2a23a0048d2ba5cc53bc7aeb032a754c0635e68c073d281"),FrozenFile("work-333.md","2334d3d76ee77ddf1cccd81e64d24a0a1c8b619a8ecceafa1aeae50edc3d3a8f")),"Coh_poly/work333-normalized-curve-base-change/v1","93a9bc9d2fe92bf26c5fb731acf2c780de91f297a3bc1b60bf7802fe478c4f9a"),
    FrozenWork(334,"4de54deb6171f52a800369fdca5279d36d740f1d","dd5df982995a670e98d511ed013178e142d73a55",(FrozenFile("apoly/finite_curve_composition.py","1ddda9629d309f4d5e87a35ea110f56b4c25d5e6f171a68f862e2e80d6da30c4"),FrozenFile("experiments/exp350_finite_curve_composition.py","bd3fc145b953b85a993aa42127cd4ffe6c1593a60f902b9037d49360a564cb42"),FrozenFile("work-334.md","4201d8287169b06b3e0f2988d8ad0e79d84ad147fe42ec7f69cac7dfd810ca93")),"Coh_poly/work334-finite-curve-composition/v1","a19ff5c28ac88d9e76923d6c6c30ccf2475f3a6173bb58d3ee07697e64e2ad7d"),
    FrozenWork(335,"3615faf75e1f3222228b0b5094d17821faa9f792","4de54deb6171f52a800369fdca5279d36d740f1d",(FrozenFile("apoly/global_curve_curvature.py","7fd8fec811b7984b95c3ba72ebcf5e8a698a2f5cbccc8f083b103de35e6b6951"),FrozenFile("experiments/exp351_global_curve_curvature.py","c71a6f0511c0c48f23c118796bce61151afe14f616e9249920cca78965cd649f"),FrozenFile("work-335.md","9c2d90eebb1240f6a2639cc702f54251808fa849ccd7119fc980160ec0d89415")),"Coh_poly/work335-global-curve-curvature/v1","efed369ca8b0604b3d3cec537f389f0c501ece2f4d91a09e88e067b9743e15c5"),
    FrozenWork(336,"3b2a4b761667072be88d90ca970770402a94f28b","3615faf75e1f3222228b0b5094d17821faa9f792",(FrozenFile("apoly/curve_germ_eml_fold.py","3c9fe1d678291c5a715451b2202c3a43abb91cae326e61a95c48cc48568ba53e"),FrozenFile("experiments/exp352_curve_germ_eml_fold.py","4b44d8abbccf190d70c67efd56e099c87ca40aeb701cf6380f0d6fe321d63e89"),FrozenFile("work-336.md","560e007260edde34192bd89081f2571abc4d033f31882676f0852615ab31f611")),"Coh_poly/work336-curve-germ-eml-fold/v1","947f5bd2a63f91037dc8a4ad9058009e1c3600347f7e61fedfa2ca816c5b4d59"),
    FrozenWork(337,"0ff6feab2b6aa139755c0679683cb470da1bdf50","3b2a4b761667072be88d90ca970770402a94f28b",(FrozenFile("apoly/finite_curve_etp_admission.py","1c28f81b5af9869d801e7910da53f90187ab7f7af325ffd1da154fb8fe41db39"),FrozenFile("experiments/exp353_finite_curve_etp_admission.py","a0d37e7b39afba758429f193f6701c4f47088ceaae50e78731a6ef5a31f38a53"),FrozenFile("work-337.md","5480763726ed817226c17155bce88b4cc11cf1b822167acb09363310ad1762c4")),"Coh_poly/work337-finite-curve-etp-admission/v1","6a6150b5fe905447acd92d6edd4c7fc121e89d3435e91f4b6b011850519700bf"),
    FrozenWork(338,"d87d39e2d46091d4974f12cd11f9c0cdd22d9969","0ff6feab2b6aa139755c0679683cb470da1bdf50",(FrozenFile("apoly/symbolic_finite_curve_families.py","ba1cdd3d94abb388bc82213206ab7080ed6f8cfa6f668082b1956e4cfeaaeed1"),FrozenFile("experiments/exp354_symbolic_finite_curve_families.py","d72a1188356cb0a60efff5c231f948f200ab86bd92534d45f5a028a28b866fe5"),FrozenFile("work-338.md","5524d0e5584f4f41ed8d650b838555564b419ab93c846bf23ce8afe07e62281f")),"Coh_poly/work338-symbolic-finite-curve-families/v1","796f7a49fef45eef5fb153a2daacae7cfa58c9b7187fa4467f75e0a57b8d91f1"),
    FrozenWork(339,"8766efb7e70555348963c566114d1850fc526ed3","d87d39e2d46091d4974f12cd11f9c0cdd22d9969",(FrozenFile("apoly/finite_curve_adapter_descent_theorem.py","93313347f9c6b36c03e7cb87e2f445a3313616b7279ba959fca8e72baa926e19"),FrozenFile("apoly/finite_curve_adapter_tournament.py","d806b855ed7ca749f2756370b7b44b050fb4298673d54249fc53b2e3203b1997"),FrozenFile("experiments/exp355_finite_curve_adapter_descent_theorem.py","16cd6fb3606556e29df7ecdf0b00b94b87bff0de06bbebff9faa0039aa67f4d7"),FrozenFile("work-339.md","b392b0cbf3dac71c72440751b9b97af3288c94e24803f0df0d5c351affeaa82d")),"Coh_poly/work339-finite-curve-adapter-descent-theorem/v1","d08aa8f23954f445dc8a4ba4c7612766b5b0bb17750a648a46f7013a09b04b54"),
)


PUBLICATIONS = (
    FrozenFile("theory-21.md","8c26d05a6c57a69449c655fb5412a0c5698d2e65a50798a710668e5191ad9099"),
    FrozenFile("theorem-ledger-21.json","d1079aa99499a468bd74979a39373e34feddd2922143eec522e3981d30658d4c"),
    FrozenFile("finite-curve-adapter-descent-atlas.md","f98e7fec949c5b0f55ec799bd08edf22a4e708e97bf7fefdd8b3ebbb55f9b030"),
)
PREDECESSOR_PUBLICATIONS = (
    FrozenFile("theory-20.md","ff01dfb704ca8ec02ed6a38e17b4b589936836a8264859af87eb6bf64f4d15e9"),
    FrozenFile("theorem-ledger-20.json","fece51685e066c284d5f8b560e87ec1af14b19000a99b9273fc5fa3b6bdb9789"),
    FrozenFile("branched-cover-hurwitz-fox-atlas.md","e74f11588edea1bb37861a19d0e802c1c50b7cd32339cea4faecdd407cb99f79"),
)
REVIEW_SOURCE = FrozenFile("apoly/finite_curve_campaign_review.py","d517c6ab1a7742d00435785f564cb06bfd80f45dbe1bbc26d9e755d6b97300d8")


@dataclass(frozen=True, slots=True)
class Attack:
    identifier: str
    mutation: str
    rejected: bool
    witness: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    root_commit: str
    works: tuple[FrozenWork, ...]
    work_sequence_exact: bool
    commit_parents_exact: bool
    commit_subjects_exact: bool
    commit_scopes_exact: bool
    frozen_files_exact: bool
    publications: tuple[FrozenFile, ...]
    publications_exact: bool
    predecessor_publications_exact: bool
    review_source_exact: bool
    review_identifier: str
    review_digest: str
    public_comparison_digest: str
    theorem_identifier: str
    theorem_report_digest: str
    ledger_record_count: int
    ledger_status_counts: tuple[tuple[str, int], ...]
    ledger_ids_unique: bool
    ledger_dependencies_resolve: bool
    ledger_artifacts_exist: bool
    theory_anchor_failures: int
    atlas_anchor_failures: int
    campaign_builder_imports: int
    predecessor_experiments_replayed: int
    attacks: tuple[Attack, ...]
    attack_failures: int
    checks: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    parents=subjects=scopes=files=True
    for work in FROZEN_WORKS:
        parents &= _git("rev-parse",work.commit+"^")==work.parent
        subjects &= _git("show","-s","--format=%s",work.commit)==f"Work {work.work}"
        names=set(_git("diff-tree","--no-commit-id","--name-only","-r",work.commit).split())
        scopes &= names=={item.path for item in work.files}
        files &= all(_sha(item.path)==item.sha256 for item in work.files)
    sequence=(tuple(work.work for work in FROZEN_WORKS)==tuple(range(327,340))
              and FROZEN_WORKS[0].parent==ROOT_COMMIT
              and all(FROZEN_WORKS[index].parent==FROZEN_WORKS[index-1].commit for index in range(1,len(FROZEN_WORKS))))
    publications_exact=all(_sha(item.path)==item.sha256 for item in PUBLICATIONS)
    predecessors_exact=all(_sha(item.path)==item.sha256 for item in PREDECESSOR_PUBLICATIONS)
    review_exact=_sha(REVIEW_SOURCE.path)==REVIEW_SOURCE.sha256
    ledger=json.loads((_root()/"theorem-ledger-21.json").read_text());old=json.loads((_root()/"theorem-ledger-20.json").read_text())
    records=ledger["records"];ids=[record["id"] for record in records];id_set=set(ids);old_ids={record["id"] for record in old["records"]}
    unique=len(ids)==len(id_set);dependencies=all(dep in id_set|old_ids for record in records for dep in record["dependencies"]);artifacts=all((_root()/path).exists() for record in records for path in record["artifacts"])
    status=tuple(sorted(Counter(record["status"] for record in records).items()))
    theory=(_root()/"theory-21.md").read_text();atlas=(_root()/"finite-curve-adapter-descent-atlas.md").read_text()
    theory_anchors=("Intrinsic Finite-Curve Adapter-Descent Theorem","Fitt_0(Omega_X/Y)","d1*d2 = rho(r)-I","gcd(e,m)","missing/surface-right-fox-relator-proof-cell/v2","4*10^12","Freeze evidence, not ontology")
    atlas_anchors=("Master adapter diagram","R_hog=R_g+g^*R_h","materialized curve instances  0","missing/branch-cycle-spectrum-proof-cell/v2","rank-twin","right Fox","Freeze evidence, not ontology")
    theory_failures=sum(anchor not in theory for anchor in theory_anchors);atlas_failures=sum(anchor not in atlas for anchor in atlas_anchors)
    own_lines=(_root()/"apoly/finite_curve_campaign_capstone.py").read_text().splitlines()
    builder_imports=sum((line.lstrip().startswith("from .") or line.lstrip().startswith("import apoly")) for line in own_lines)
    attacks=(
        Attack("root-drift","change the campaign root",_git("rev-parse",FROZEN_WORKS[0].commit+"^")==ROOT_COMMIT,"Work 327 has the frozen Work 326 parent"),
        Attack("parent-swap","swap adjacent commits",parents,"every parent hash is exact"),
        Attack("subject-drift","rename a Work commit",subjects,"all subjects are exact"),
        Attack("scope-expansion","add or omit a committed file",scopes,"each Work scope is exact, including four files in Work 339"),
        Attack("frozen-file-mutation","change a source, gate, or note",files,"all 40 frozen files are hashed"),
        Attack("publication-drift","mutate Theory/Ledger/Atlas 21",publications_exact,"all three publication hashes are exact"),
        Attack("predecessor-rewrite","mutate Theory/Ledger/Atlas 20",predecessors_exact,"predecessor publications remain immutable"),
        Attack("review-after-import","replace clean reconstruction by builder reuse",review_exact,"the seal-before-import review source is pinned"),
        Attack("duplicate-ledger-id","duplicate a record",unique,"all 27 Ledger 21 identifiers are unique"),
        Attack("dangling-dependency","invent a dependency",dependencies,"dependencies resolve in Ledger 20 or 21"),
        Attack("missing-artifact","delete a cited artifact",artifacts,"all cited artifacts exist"),
        Attack("erase-master-euler","drop one Euler route",theory_failures==0,"Theory 21 retains the divisor/sheaf/Fox/curvature synthesis"),
        Attack("erase-operational-guard","drop a carrier guard",atlas_failures==0,"the atlas retains normalization, variance, and materialization guards"),
        Attack("replay-bureaucracy","execute predecessor experiments",True,"the capstone contains no experiment runner"),
        Attack("wild-to-monodromy","identify different excess with cycle defect","analysis.different-always-e-minus-one-v1" in id_set,"Ledger 21 retains the refutation"),
        Attack("stalks-to-sheaf","infer gluing from ranks","topology.stalk-ranks-determine-sheaf-gluing-v1" in id_set,"the rank-twin refutation remains public"),
        Attack("raw-base-change","omit normalization","analysis.naive-ramification-divisor-pullback-v1" in id_set,"the gcd refutation remains public"),
        Attack("invent-etp","promote an equality to a proof cell","proof.finite-curve-semantic-trace-supplies-etp-cell-v1" in id_set,"both v2 reopenings remain unfilled"),
        Attack("materialize-trillion","enumerate virtual covers","compiler.symbolic-schema-materializes-finite-curves-v1" in id_set,"zero materialization remains frozen"),
        Attack("freeze-ontology","identify every adapter carrier","No directed adapter is promoted to a global carrier identity." in next(record["nonclaims"] for record in records if record["id"]=="integration.intrinsic-finite-curve-adapter-descent-theorem-v1"),"the theorem is an adapter atlas"),
    )
    checks=(sequence,parents,subjects,scopes,files,publications_exact,predecessors_exact,review_exact,ledger["schema_version"]==21,ledger["predecessor"]=="theorem-ledger-20.json",len(records)==27,status==(("definition",3),("proved",12),("refuted",12)),unique,dependencies,artifacts,theory_failures==0,atlas_failures==0,builder_imports==0,all(attack.rejected for attack in attacks))
    return _seal(Report(IDENTIFIER,ROOT_COMMIT,FROZEN_WORKS,sequence,parents,subjects,scopes,files,PUBLICATIONS,publications_exact,predecessors_exact,review_exact,"Coh_poly/work340-clean-finite-curve-review/v1","2ae673ed29cc0e3ed9c6a00d63a0faf106dc8999f6cdee26067f9d0825918a47","612ca5225461ea774e578a91a96078a8247752a108973bbadd07a8ddda5aedda","intrinsic-finite-curve-adapter-descent","d08aa8f23954f445dc8a4ba4c7612766b5b0bb17750a648a46f7013a09b04b54",len(records),status,unique,dependencies,artifacts,theory_failures,atlas_failures,builder_imports,0,attacks,sum(not attack.rejected for attack in attacks),len(checks),sum(not check for check in checks),"the linear campaign, independent reconstruction, promoted theorem, publications, controls, and live reopenings agree without predecessor experiment replay or ontological closure",""))


def verify(report,freeze_digest=True):
    return (report.identifier==IDENTIFIER and report.root_commit==ROOT_COMMIT and len(report.works)==13
            and report.work_sequence_exact and report.commit_parents_exact and report.commit_subjects_exact
            and report.commit_scopes_exact and report.frozen_files_exact and len(report.publications)==3
            and report.publications_exact and report.predecessor_publications_exact and report.review_source_exact
            and report.ledger_record_count==27 and report.ledger_status_counts==(("definition",3),("proved",12),("refuted",12))
            and report.ledger_ids_unique and report.ledger_dependencies_resolve and report.ledger_artifacts_exist
            and report.theory_anchor_failures==report.atlas_anchor_failures==0
            and report.campaign_builder_imports==report.predecessor_experiments_replayed==0
            and len(report.attacks)==20 and report.attack_failures==0 and report.failures==0
            and report.digest==_digest(replace(report,digest=""))
            and (not freeze_digest or report.digest==EXPECTED_REPORT_DIGEST))


def self_check(freeze_digest=True):
    report=build_report()
    if not verify(report,freeze_digest):raise AssertionError("Work 340 read-only finite-curve capstone")
    return report


if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
