#!/usr/bin/env python3
"""Work 2162: resolution-sensitive census of the fourteen Work2 failures."""
from __future__ import annotations
import argparse,json
from collections import Counter,defaultdict
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2162-work2-obstruction-census/v1"
ARCHIVE="evidence/Work2-obstruction-census-v1.json"

def build(write=False):
    base=json.loads((ROOT/'evidence/Work2-unit-exchange-generator-census-v1.json').read_text())
    tower=json.loads((ROOT/'evidence/Work2-unit-exchange-context-tower-v1.json').read_text())
    rows=base['boundaries']; n=len(rows)
    intersections=Counter(r['intersection'] for r in rows)
    empty=[r for r in tower['inherited_context_panels'] if r['context']==[]]
    shapes=defaultdict(list)
    for r in empty: shapes[r['context_boundary_digest']].append(r['transport_index'])
    shape_groups=tuple(sorted((tuple(sorted(v)) for v in shapes.values()),key=lambda x:(-len(x),x)))
    addressed={r['boundary_digest'] for r in rows}
    provenance={r['provenance_boundary_digest'] for r in empty}
    ranks={'schema':1,'intersection':len(intersections),'path_shape':len(shapes),'addressed':len(addressed)}
    kernels={k:n-v for k,v in ranks.items()}
    text=(ROOT/'work2-obstruction-census.md').read_text()
    checks={
      "both_parents_pass":base['failures']==tower['failures']==0,
      "fourteen_rows":n==14,
      "all_lower_faces_native":all(r['lower_faces_native'] for r in rows),
      "all_native_filler_lists_empty":all(not r['native_three_generator_ids'] for r in rows),
      "intersection_profile_six_four_four":tuple(sorted(intersections.items()))==((0,6),(1,4),(2,4)),
      "twelve_unaddressed_path_shapes":len(shapes)==12,
      "one_path_shape_triple":sum(len(v)==3 for v in shapes.values())==1,
      "triple_is_49_519_561":shape_groups[0]==(49,519,561),
      "fourteen_addressed_digests":len(addressed)==14,
      "fourteen_provenance_digests":len(provenance)==14,
      "resolution_ranks_1_3_12_14":ranks=={'schema':1,'intersection':3,'path_shape':12,'addressed':14},
      "forgotten_kernel_ranks_13_11_2_0":kernels=={'schema':13,'intersection':11,'path_shape':2,'addressed':0},
      "compression_not_symmetry":"no such action" in text,
      "all_exact_tokens_retained":"fourteen exact obstruction tokens" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "resolution_ladder":{"schema_classes":1,"intersection_groups":dict(intersections),
                           "path_shape_groups":shape_groups,"addressed_digests":tuple(sorted(addressed))},
      "obstruction_ranks":ranks,"forgotten_kernel_ranks":kernels,
      "verdict":"compression classes guide search; no source symmetry quotient is promoted",
      "authority":"exact census of frozen receipts",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
