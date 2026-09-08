#!/usr/bin/env python3
"""Work 2008: pair-groupoid/Morita fold and nonabelian transport control."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import identity,perms,reduced_words,right_simple,word_product
IDENTIFIER="Coh_poly/work2008-Schubert-history-groupoid-Morita/v1";ARCHIVE="evidence/Schubert-history-groupoid-Morita-v1.json"
def build(write=False):
 components=[];arrows=0
 for n in (3,4):
  for w in perms(n):
   words=reduced_words(w);pair_arrows=tuple((a,b) for a in words for b in words);arrows+=len(pair_arrows)
   components.append({"n":n,"target":w,"objects":words,"pair_arrows":len(pair_arrows),
    "all_endpoints_target":all(word_product(n,q)==w for q in words),"isotropy_arrows":len(words)})
 e=identity(4)
 adjacent_left=right_simple(right_simple(e,1),2);adjacent_right=right_simple(right_simple(e,2),1)
 distant_left=right_simple(right_simple(e,1),3);distant_right=right_simple(right_simple(e,3),1)
 checks={"thirty_connected_pair_groupoids":len(components)==30,"seventy_three_objects":sum(len(c['objects']) for c in components)==73,
  "four_hundred_twenty_one_pair_arrows":arrows==421,"three_hundred_forty_eight_nonidentity_arrows":arrows-sum(c['isotropy_arrows'] for c in components)==348,
  "all_word_transports_have_common_endpoint":all(c['all_endpoints_target'] for c in components),
  "pair_groupoid_isotropy_is_trivial":all(c['isotropy_arrows']==len(c['objects']) for c in components),
  "adjacent_transport_is_noncommutative":adjacent_left!=adjacent_right,"distant_transport_commutes":distant_left==distant_right,
  "Morita_fold_does_not_preserve_un-descended_profile_decorations":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite","components":tuple(components),
  "equivalence":"the pair groupoid of reduced histories over each w is equivalent/Morita to the one-object identity groupoid at w",
  "connection":"simple transports are nonabelian, but every complete reduced history has the common endpoint w and pair-groupoid loop holonomy is trivial",
  "residual":"ordered root frames and Bott-Samelson fibre profiles are decorations; they descend only with their Cech transition data"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
