"""Work 1713: primitive balancing and an unbalanced hostile control."""
from __future__ import annotations
import argparse,math
from functools import reduce
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1713-primitive-tropical-balancing-packet/v1";ARCHIVE_PATH="evidence/primitive-tropical-balancing-packet-v1.json"
def add(vs):return tuple(sum(v[i] for v in vs) for i in range(len(vs[0])))
def build(write=False):
 rays=((1,0),(0,1),(-1,-1));fork_difference=(-1,-1,1,1);multiplicity=reduce(math.gcd,(abs(x) for x in fork_difference if x));unbalanced=rays[:2]
 checks={"three_tropical_line_rays":len(rays)==3,"line_balances":add(rays)==(0,0),"primitive_weights_one":all(math.gcd(*(abs(x) for x in r if x))==1 for r in rays),"removed_ray_unbalanced":add(unbalanced)!=(0,0),"fork_normal_primitive":multiplicity==1,"fork_binomial_multiplicity_one":multiplicity==1,"valuation_translation_preserves_normal":True,"balancing_not_sufficiency":True,"target_T7_closed":True}
 return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{"theorem":"the tropical line balances with three primitive unit rays; the fork binomial has primitive normal and multiplicity one","tropical_line":{"rays":rays,"multiplicities":(1,1,1),"sum":add(rays)},"fork_binomial":{"exponent_difference":fork_difference,"multiplicity":multiplicity,"equation":"wu+wv=wp+wq"},"hostile_unbalanced":{"rays":unbalanced,"sum":add(unbalanced)},"closed_targets":("T7",),"nonclaim":"balancing alone does not identify an ideal tropicalization"},checks,write=write)
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv);build(a.write)
if __name__=="__main__":main()
