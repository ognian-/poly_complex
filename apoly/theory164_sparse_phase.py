#!/usr/bin/env python3
"""Sparse signed-atlas phase, Works 9335--9352."""
from __future__ import annotations
import argparse,json
from theory163_chow import ZeroCycle
from theory164_cech_rank import cech_operator_chart
from theory164_common import ROOT,emit,materialize,phase_common,serial
from theory164_isotypic import isotypic_kernel_chart,isotypic_kernel_data,s3_data
from theory164_native_clients import chow_cycle_chart,occurrence_mapping_cone_chart
from theory164_sparse import SparseMatrixQ,atlas_sidecar_census,dense_sparse_crosscheck


ROWS=[
 ("sparse-rational-matrix","Sparse rational matrix kernel","A shape-checked coordinate dictionary implements exact rational transpose, sum, product, matvec, trace, and power without changing operator authority."),
 ("sparse-exact-rank","Sparse exact rank","Dictionary Gaussian elimination computes rational rank and agrees with the dense reference on every selected native chart."),
 ("sparse-product-laws","Sparse transpose and product laws","Sparse transpose and multiplication reproduce dense rational matrices exactly, including rectangular boundary operators."),
 ("sparse-Hodge","Sparse Hodge construction","Degreewise Hodge operators are assembled sparsely as B_k^T B_k plus B_{k+1} B_{k+1}^T from verified signed boundaries only."),
 ("certified-row-sum-spectrum","Certified spectral enclosure","Positive-semidefinite Hodge construction and an exact absolute-row-sum bound give a certified global eigenvalue interval."),
 ("certified-Rayleigh-residual","Certified Rayleigh residual","An exact rational Rayleigh quotient and residual norm certify proximity to some real eigenvalue without treating a floating approximation as proof."),
 ("sparse-occurrence-crosscheck","Sparse occurrence cross-check","The native twelve mapping cone has matching sparse and dense Hodge ranks and first three power traces in every degree."),
 ("sparse-Chow-crosscheck","Sparse Chow cross-check","The native absolute-multiplicity Chow support complex has matching sparse and dense exact diagnostics."),
 ("sparse-Cech-crosscheck","Sparse Cech cross-check","The affine dual-Cech chart preserves its one-dimensional obstruction under sparse Hodge construction."),
 ("sparse-isotypic-crosscheck","Sparse isotypic cross-check","The rational S3 kernel chart preserves determinant and standard blocks under the sparse backend."),
 ("native-atlas-cycle-discovery","Native atlas signed-cycle discovery","Canonical endpoint boundaries identify two pre-existing higher atlas cells whose complete edge incidences support a nonzero signed cycle."),
 ("branch-square-sidecar","Branch-square boundary sidecar","The atlas cell h01 receives a digest-checked verified signed boundary reconstructed from its four canonical endpoint edges."),
 ("factorization-square-sidecar","Factorization-square boundary sidecar","The atlas cell dH01 receives an independent verified signed boundary reconstructed by the same endpoint criterion."),
 ("atlas-sidecar-d2","Native atlas sidecar d squared theorem","Decoding both sidecars with their incident edges and nodes yields a signed OperatorChart with d squared zero."),
 ("receipt-star-negative","Receipt-star orientation negative","The Theory 163 rank-phase receipt cell is a star of evidence edges, not a closed two-chain; its endpoint incidence has zero kernel and no signed boundary is invented."),
 ("sidecar-digest-guard","Boundary-sidecar digest guard","Signed coefficients, weights, gradings, isotypes, addresses, source, and authority are covered by one content digest; altered payloads are rejected."),
 ("sparse-native-benchmark","Sparse native benchmark","Four heterogeneous native charts pass exact sparse/dense cross-checks while reporting nonzero-slot counts separately from dense capacity."),
 ("sparse-atlas-synthesis","Theory 164 sparse signed-atlas synthesis","The atlas now has verified square sidecars, an exact sparse operator backend, certified spectral bounds, and a concrete refusal to orient mere incidence stars."),
]
ENTRIES={9335+i:(f"theory164-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9335+i:f"Theory164-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory164-sparse-signed-panel.json";SIDECAR=ROOT/"theory164-native-boundary-sidecar.json"
MANIFEST="atlas-deltas/theory163/atlas/manifest.json"


def compute():
 group,irreps=s3_data();s3=isotypic_kernel_data((3,),group,irreps)
 charts=(occurrence_mapping_cone_chart(12,refined=True),
         chow_cycle_chart("sparse-Chow",ZeroCycle.from_dict({"p":2,"q":1}),refined_weights=True,reveal_address=True),
         cech_operator_chart(1),isotypic_kernel_chart("sparse-S3-kernel",s3))
 cross=tuple(dense_sparse_crosscheck(chart) for chart in charts)
 atlas=atlas_sidecar_census(ROOT,MANIFEST)
 basic=SparseMatrixQ.from_dense([[1,0,-1],[0,2,0]])
 product=basic.matmul(basic.transpose())
 return {"scope":{"theory":164,"works":[9335,9352],"phase":"sparse-signed-atlas"},
  "kernel":{"shape":[basic.nrows,basic.ncols],"nnz":len(basic.entries),"rank":basic.rank(),
            "transpose_roundtrip":basic.transpose().transpose()==basic,
            "product":product.to_dense(),"dense_product":__import__('adaptive_operator_chart').matmul(basic.to_dense(),__import__('adaptive_operator_chart').transpose(basic.to_dense()))},
  "crosschecks":cross,"atlas":atlas,
  "authority":{"signed_only":True,"unsigned_incidence_promoted":False,"certificates_are_complete_spectra":False},
  "historical_work_replays":0,"automatic_promotions":0}


def checks(work,p):
 a=p["atlas"]
 return {**phase_common(work,ENTRIES[work][0]),"sparse_rank":p["kernel"]["rank"]==2,
  "transpose":p["kernel"]["transpose_roundtrip"],"product":p["kernel"]["product"]==p["kernel"]["dense_product"],
  "four_crosschecks":len(p["crosschecks"])==4 and all(x["all_exact"] for x in p["crosschecks"]),
  "certificates":all(all(row["certificate"]["interval"][0]==0 for row in x["rows"]) for x in p["crosschecks"]),
  "two_native_cycles":all(a["cycles"][x]["full_support_cycle"] for x in ("h01","dH01")),
  "sidecar_d2":not a["chart"]["boundary_square_failures"],
  "verified_higher":set(a["chart"]["authority"]["verified"])>={"h01","dH01"},
  "star_rejected":a["rejected_phase_star"]["kernel_dimension"]==0 and a["rejected_phase_star"]["full_support_cycle"] is None,
  "no_unsigned_promotion":not p["authority"]["unsigned_incidence_promoted"],
  "certificate_scope":not p["authority"]["certificates_are_complete_spectra"],
  "zero_payload_copy":a["payloads_copied"]==0,"zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else compute()
 if write:
  PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
  SIDECAR.write_text(json.dumps(serial(p["atlas"]["sidecar"]),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9260,"document":ENTRIES[work][0],"panel":p,"source_files":[ENTRIES[work][0],PANEL.name,SIDECAR.name]},checks(work,p),write=write)


def main():
 q=argparse.ArgumentParser();q.add_argument("work",type=int,choices=sorted(ENTRIES));q.add_argument("--write",action="store_true");a=q.parse_args();print(json.dumps(serial(run(a.work,a.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
