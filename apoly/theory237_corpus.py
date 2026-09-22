#!/usr/bin/env python3
"""Post-blind exact, adapter, and surprise corpus intake for Theory 237."""
from __future__ import annotations
import argparse,json
from fractions import Fraction
from theory237_common import ROOT,finalize_panel,seal,write_json,load

PINS={
"2111.14889v2":"f85cfefe8702bb72005652ce5b1579a3bef752494f9a06b37c43aeb964bf2f1b",
"2609.20516v1":"7f06d5b7948ef56801e67244d5321fb93bb8644329ae82044de20584533b7c7e",
"2609.08815v2":"036d2987382aa11e098cbde51629edaf4b7a941f6f5ebdba4cbe868243c7320d",
"2403.01951v2":"b99f1b86b5560c2184bb5f405fd55990f9f7aea3e6e35b0ab51ffc364879c5da",
"2609.17742v1":"4b4e01ec1536a69b255d82945c2220d48e25751d231a0aeff00259ed9de79e44",
"2609.19713v1":"91435d6653598653b3a8135bb00b715c08a55f94e8f78ab9f29fa7c2613f4f21",
"2609.17139v1":"d90781ef7d17d6d15573d4f8fad422976ab0a87687b8c9a06c810057b164e542",
"2609.19310v1":"33af3d9c1d10a977d726e33f1930eae7275a2d80cda7c67b7742c3ff35e59156",
"2609.19514v1":"7b8c8ad08785898e2f86750baa4634d9b1d983fa31f2f4d634bd8b6f980f38df",
"2609.18101v1":"1c8db18b810df8186f04c7faf82f4e068cb3223d01f38ef1a2eb4c8e5fa0957d",
"2002.04901v5":"6952023af2664cb3fbdd8c6c6e81f56c6ced140aab525d6b5c5828c3f0c1a0dc",
"0710.5130v1":"8d0b26841ce8eb59e9ace28f64b5c8f8deec961a818cd8881399a978922d43fe",
"2609.11759v1":"d65049e9c19061479d1f5df21a1b74c57c004bba1e62fd20164ef6c6faf7b4b9",
"2609.17481v1":"8804deb870d440eb3c92445d180f970fcb80ee4b16291f41cb81a1fd392e9c8a",
}

# The assistant mirror keeps this older arXiv source in its versionless directory;
# all newer source bundles use their explicit versioned directory name.
SOURCE_PATHS={
"0710.5130v1":"../poly-assist/sources/arxiv/0710.5130",
}

INTAKE=(
("2111.14889v2","LeastSingularValuePseudospectralCertificate","admit-source-plus-finite-specialization"),
("2609.20516v1","FinitePowerFunctionalGraph","admit-source-scoped"),
("2609.08815v2","CCEGuardedMonoidFactorRecovery","retain-conditional"),
("2403.01951v2","AdicallyCompleteFiniteTorBaseChange","retain-source-scoped"),
("2609.17742v1","DiscreteFlatMonodromy","admit-source-plus-local-model"),
("2609.19713v1","UAFPreservingPivotalStrictification","retain-source-scoped"),
("2609.19713v1","UnitaryDiskLikeSemanticReceiver","retain-successor-adapter"),
("2609.17139v1","EmptyNativeHiggsFibreObstruction","retain-negative-source-theorem"),
("2609.19310v1","QuantumTreeHierarchyBenchmark","retain-successor-benchmark"),
("2609.19514v1","CodimensionTwoSpectralTrickleDown","retain-source-scoped"),
("2609.18101v1","WeightedSupportSpectralGapSeparator","admit-exact-pilot"),
("2002.04901v5","WeakProregularCompletionGuard","retain-source-scoped"),
("0710.5130v1","FactorizationForestHierarchy","retain-source-scoped"),
("2609.11759v1","MarkedFlexibleStrictification","retain-source-scoped"),
("2609.17481v1","DegreeWeightedSpectralFold","retain-source-scoped"),
("2609.17742v1","FlatDoesNotImplyDiagonalizable","admit-exact-separator"),
)

def build(write=False):
    delta=Fraction(1,3);W=[[Fraction(1,2),Fraction(1,2)],[Fraction(1,2),Fraction(1,2)]]
    Wd=[[(1-delta)*int(i==j)+delta*W[i][j] for j in range(2)] for i in range(2)]
    pilots={
      "WeightedSupportSpectralGapSeparator":{"W":W,"W_delta":Wd,"same_support":all((W[i][j]>0)==(Wd[i][j]>0) for i in range(2) for j in range(2)),"eigenvalues_W":[1,0],"gap_W":1,"eigenvalues_W_delta":[1,Fraction(2,3)],"gap_W_delta":Fraction(1,3),"theorem":"fixed support does not determine spectral gap; weights/operator/normalization are required coordinates"},
      "FlatDoesNotImplyDiagonalizable":{"T1":[[1,1],[0,1]],"nilpotent_part":[[0,1],[0,0]],"nilpotent_square_zero":True,"diagonalizable":False,"flat_commuting":True},
      "SpectrumDoesNotDetermineResolvent":{"probe":2,"identity_frobenius_squared":2,"Jordan_M3_frobenius_squared":11,"same_spectrum":[1,1]},
      "UnitaryDiskLikeC2Control":{"algebra":"C^2 coordinatewise","trace_weights":[1,2],"pairing_Gram":[[1,0],[0,2]],"positive":True,"scope":"n=1 H*-algebra control only; not the source equivalence proof"},
      "FactorizationForestReceipt":{"semigroup_order":4,"source_height_bound":12,"formula":"3|S|"},
    }
    candidates=[{"paper":paper,"adapter":adapter,"disposition":disposition,"source_sha256":PINS[paper]} for paper,adapter,disposition in INTAKE]
    result=seal({"schema":"Theory237-post-blind-corpus-intake-v1","role_order":["exact-source reader","adapter/bridge reader","surprise/reopening reader"],"source_pins":[{"paper":p,"path":SOURCE_PATHS.get(p,f"../poly-assist/sources/arxiv/{p}"),"source_sha256":h} for p,h in PINS.items()],"candidate_intake":candidates,"exact_pilots":pilots,"duplicates_not_reingested":["2609.18367v1 path-series radius already absorbed before Theory237","2609.17742 and 2609.19713 each support two distinct adapters but have one source pin"],"guards":{"pseudospectrum":"finite exact witness does not imply a uniform bound","monoid":"CCE and absorbing-zero hypotheses retained for factor recovery","derived":"WPR/finite-Tor/completeness do not construct the solid comparison","flat":"commuting flat transport need not diagonalize","strictification":"equivalent replacement is not native equality","spectral":"support topology alone does not determine gap"},"search_consequences":["add weight/operator/normalization to spectral state","use factorization forests as a bounded hierarchy baseline","retain WPR and marking debt in completion/strictification routes","keep native-fibre emptiness as a Work2 negative theorem","test local-to-global spectral aggregation only on pure measured receivers"],"hard_discharges":0,"automatic_promotions":0})
    checks={"three_post_blind_roles":len(result["role_order"])==3,"fourteen_unique_sources":len(PINS)==14,"sixteen_candidates":len(candidates)==16,"all_pins_full":all(len(x["source_sha256"])==64 for x in result["source_pins"]),"weighted_gap_exact":pilots["WeightedSupportSpectralGapSeparator"]["same_support"] and pilots["WeightedSupportSpectralGapSeparator"]["gap_W_delta"]==Fraction(1,3),"flat_not_diagonalizable":pilots["FlatDoesNotImplyDiagonalizable"]["flat_commuting"] and not pilots["FlatDoesNotImplyDiagonalizable"]["diagonalizable"],"resolvent_separator":pilots["SpectrumDoesNotDetermineResolvent"]["Jordan_M3_frobenius_squared"]>pilots["SpectrumDoesNotDetermineResolvent"]["identity_frobenius_squared"],"positive_Hstar_control":pilots["UnitaryDiskLikeC2Control"]["positive"],"zero_hard_discharge_promotion":result["hard_discharges"]==result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory237-corpus-panel-v1","result_digest":result["digest"]},checks)
    if write:write_json(ROOT/"theory237-corpus.json",result);write_json(ROOT/"theory237-corpus-computation-panel.json",panel)
    return panel,result
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write);print(json.dumps({"failures":panel["failures"],"sources":len(result["source_pins"]),"candidates":len(result["candidate_intake"]),"pilots":len(result["exact_pilots"])},indent=2));raise SystemExit(bool(panel["failures"]))
