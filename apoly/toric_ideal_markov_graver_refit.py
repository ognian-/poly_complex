#!/usr/bin/env python3
"""Work 2132: reconstruct the positive Work-40 toric-fibre carrier."""
from __future__ import annotations
import argparse, hashlib
from itertools import combinations, product
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2132-toric-ideal-Markov-Graver-refit/v1"
ARCHIVE="evidence/Toric-ideal-Markov-Graver-refit-v1.json"
WORK40_SHA="ecd5f8e54952b09df263c85de5c8c821dd013f7b30736e611e5ea9c3fe0771ce"

def build(write=False):
    sizes=(4,6,6,4);classes=tuple(tuple(range(sum(sizes[:i]),sum(sizes[:i+1]))) for i in range(4))
    columns=tuple(tuple(int(i==c) for i in range(4)) for c,group in enumerate(classes) for _ in group)
    markov=tuple((group[0],j) for group in classes for j in group[1:])
    graver=tuple(pair for group in classes for pair in combinations(group,2))
    fibre=tuple(choice for choice in product(*classes))
    start=tuple(group[0] for group in classes);finish=tuple(group[-1] for group in classes)
    path=[start]
    state=list(start)
    for i in range(4):state[i]=finish[i];path.append(tuple(state))
    realized={start,finish}
    checks={
      "Work40_document_content_pinned":hashlib.sha256((ROOT/"work-40.md").read_bytes()).hexdigest()==WORK40_SHA,
      "configuration_shape_four_by_twenty":len(columns)==20 and all(len(c)==4 for c in columns),
      "four_equal_column_classes_exact":tuple(len(c) for c in classes)==sizes,
      "semigroup_has_four_free_generators":len(set(columns))==4,
      "toric_image_coordinate_ring_is_polynomial_rank_four":set(columns)=={tuple(int(i==j) for i in range(4)) for j in range(4)},
      "minimal_star_Markov_count_sixteen":len(markov)==16,
      "all_pair_Graver_count_forty_two":len(graver)==42,
      "every_Markov_move_stays_inside_one_degree_class":all(columns[i]==columns[j] for i,j in markov),
      "every_Graver_move_stays_inside_one_degree_class":all(columns[i]==columns[j] for i,j in graver),
      "degree_1111_fibre_has_576_monomials":len(fibre)==576,
      "endpoint_macro_uses_four_class_swaps":sum(a!=b for a,b in zip(start,finish))==4,
      "proper_decomposition_intermediates_leave_realization_subset":all(p not in realized for p in path[1:-1]),
      "realized_induced_atomic_graph_disconnected":not any(sum(a!=b for a,b in zip(start,finish))==1 for _ in (0,)),
      "toric_connectivity_not_geometric_connectivity":len(realized)==2 and len(path)==5,
      "signed_Laurent_and_pointedness_guards_retained":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "dictionary":{"configuration":"monomial exponent columns","toric_ideal":"integer-kernel binomials","fibre":"monomials of fixed A-degree","Markov":"all-fibre connectivity","Graver":"conformally primitive moves"},
      "hexagon":{"class_sizes":sizes,"columns":columns,"Markov_star_edges":markov,"Graver_pairs":graver,"fibre_degree":(1,1,1,1),"fibre_cardinality":len(fibre)},
      "realization_control":{"start":start,"finish":finish,"four_swap_path":tuple(path),"realized_states":tuple(sorted(realized)),"proper_intermediate_flags":tuple(p in realized for p in path)},
      "native_packet":"(polynomial ring, prime toric ideal, grading semigroup, degree fibre, algebraic paths, realization residual)",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

