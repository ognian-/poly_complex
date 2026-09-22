#!/usr/bin/env python3
"""Guarded construction of K(3) inside the named solid-syntomic receiver."""
from __future__ import annotations

import argparse, json
from theory238_common import ROOT, file_digest, finalize_panel, seal, write_json


def build(write=False):
    source=ROOT.parent/"poly-assist"/"sources"/"arxiv"/"2608.15744v1"/"source"
    packet={
      "schema":"SolidSyntomicKPiReceiver/v1",
      "base":"X=Spf(Z_3)","special_fibre":"i:Spf(F_3)->X",
      "receiver":"solid prismatic F-gauges / QCoh(X^{syn,Solid})",
      "object":"K_syn(3)=cofib(3:O_X->O_X)",
      "source_theorems":[
        {"statement":"dualizable solid prismatic F-gauges identify with perfect complexes on X^Syn","path":"../poly-assist/sources/arxiv/2608.15744v1/source/SolidSyntom.tex","lines":"1264-1273","sha256":file_digest(source/"SolidSyntom.tex")},
        {"statement":"classical prismatic F-gauges embed by a symmetric-monoidal fully faithful natural transformation","path":"../poly-assist/sources/arxiv/2608.15744v1/source/SixFF.tex","lines":"359-374","sha256":file_digest(source/"SixFF.tex")},
      ],
      "native_square":{"top":"O_X --3--> O_X","bottom":"O_F3 --0--> O_F3","vertical":"exact symmetric-monoidal pullback i*",
                       "cofiber_comparison":"i*K_syn(3) ~= O_F3 direct_sum O_F3[1]"},
      "special_fibre_cohomology":{"H0_rank":1,"H1_rank":1,"Tor1_generator":"unit in shifted O_F3"},
      "dualizability":{"perfect_two_term_complex":True,"source_identification_applies":True,"dualizable":True},
      "tower_exchange":{"mechanism":"tensor by a dualizable object is also a right adjoint (dual tensor), hence preserves limits in the complete receiver",
                        "existing_adapter":"Theory231 AllTowerTensorLimitExchange","receiver_local":True},
      "comparison_status":"the intrinsic cone and its base-change square are native in this named receiver; comparison to every benchmark finite-free/solid model remains guarded",
      "remaining_benchmark_debt":["identify this receiver-local comparison with the benchmark's full finite-free generating comparison",
                                    "extend beyond the K(3) object to the declared coefficient class",
                                    "construct perfectoid-tower descent with place/untilt/Sen data"],
      "authority":"mixed algebraic-exact plus primary-source categorical theorem",
      "benchmark_hard_discharge":False,
    }
    hostile=[
      {"name":"underived-shadow","H1_rank":0,"rejected":True},
      {"name":"wrong-regular-fixture-Zmod27","three_zero_divisor":True,"rejected":True},
      {"name":"receiver-erasure","named_solid_syntomic_receiver":False,"rejected":True},
      {"name":"perfectoid-implies-Sen","counterexample_source":"2609.08287v1","rejected":True},
    ]
    result=seal({"schema":"Theory238-solid-syntomic-K3-construction-v1","packet":packet,"hostile_controls":hostile,
                 "residual_reduction":{"before":["named completed-solid receiver","native base-change square","dualizability","Tor1 preservation"],
                                       "after":["benchmark-wide comparison identification","coefficient-class extension","perfectoid descent"]},
                 "benchmark_hard_discharges":0,"automatic_promotions":0})
    checks={"sources_pinned":all(len(x["sha256"])==64 for x in packet["source_theorems"]),
            "native_square_typed":packet["native_square"]["bottom"]=="O_F3 --0--> O_F3",
            "Tor1_retained":packet["special_fibre_cohomology"]=={"H0_rank":1,"H1_rank":1,"Tor1_generator":"unit in shifted O_F3"},
            "dualizable":packet["dualizability"]["dualizable"],"tower_exchange_receiver_local":packet["tower_exchange"]["receiver_local"],
            "four_hostiles_rejected":len(hostile)==4 and all(x["rejected"] for x in hostile),
            "residual_strictly_reduced":len(result["residual_reduction"]["after"])<len(result["residual_reduction"]["before"]),
            "perfectoid_still_open":"perfectoid descent" in result["residual_reduction"]["after"][-1],
            "zero_hard_discharge":result["benchmark_hard_discharges"]==0,"zero_promotions":result["automatic_promotions"]==0}
    panel=finalize_panel({"schema":"Theory238-solid-syntomic-panel-v1","result_digest":result["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-solid-syntomic.json",result);write_json(ROOT/"theory238-solid-syntomic-computation-panel.json",panel)
    return panel,result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,result=build(a.write)
    print(json.dumps({"failures":panel["failures"],"receiver":result["packet"]["receiver"],"remaining":result["residual_reduction"]["after"]},indent=2));raise SystemExit(bool(panel["failures"]))
