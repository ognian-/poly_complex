#!/usr/bin/env python3
"""Integral and modular Young phase, Works 9529--9552."""
from __future__ import annotations
import argparse,json
from theory166_common import ROOT,emit,materialize,phase_common,serial
from theory166_integral import full_panel


ROWS=[
 ("integral-augmentation-lattice","Integral orbit-augmentation lattice","Each exponent flag contributes the free lattice of coefficient-sum-zero vectors in its transitive labelled-lift orbit."),
 ("invariant-lift-obstruction","Invariant-lift obstruction","Every invariant lift is a scalar multiple of the orbit sum, so its augmentation is divisible by the orbit cardinality."),
 ("integral-splitting-criterion","Integral equivariant splitting criterion","A transitive orbit augmentation over Z splits equivariantly exactly for a singleton orbit."),
 ("modular-splitting-criterion","Modular equivariant splitting criterion","Over F_p the transitive augmentation sequence splits exactly when p does not divide the orbit size."),
 ("extension-class-order","Integral extension-class order","For an orbit of size n the connecting class has exact order n in H1 of the augmentation lattice; this records the data erased by rational averaging."),
 ("degreewise-splitting-census","Degreewise splitting census","Every tested Young orbit is classified by degree, size, integral obstruction group, and splitting behavior at p=2,3,5,7."),
 ("non-Maschke-firewall","Non-Maschke firewall","Modular splitting is decided orbit by orbit and is not replaced by a semisimple Specht decomposition when the characteristic divides the Young-group order."),
 ("integral-kernel-complex","Integral Young-kernel complex","Orbit-difference bases make every degree of the occurrence-to-exponent kernel a free integral lattice with an explicit signed boundary."),
 ("free-short-exact-sequence","Free chain short exact sequence","The occurrence, kernel, and exponent augmented chain complexes form a degreewise split sequence of abelian groups, although generally not of Young modules."),
 ("target-closure-contraction","Repeated-exponent target contraction","An ascending closure operator onto a subposet with a minimum contracts every repeated-exponent proper grid over Z."),
 ("source-sphere-orientation","Occurrence-sphere integral orientation","The proper Boolean order complex is an integral sphere whose top class transforms by the product determinant character."),
 ("integral-long-exact-sequence","Integral kernel long exact sequence","The homology long exact sequence transports the Boolean orientation to the kernel when the exponent target is contractible."),
 ("torsion-free-kernel-homology","Torsion-free kernel homology","For repeated exponents the only integral kernel homology is one free product-sign line in degree Omega minus two; no hidden torsion occurs."),
 ("base-change-theorem","Young-kernel base-change theorem","Because the integral homology is free, reduction modulo every prime preserves its dimension and degree without a Tor correction."),
 ("modular-betti-verification","Modular Betti verification","Explicit orbit-difference boundary matrices recover the predicted Betti vector over F_2, F_3, F_5, and F_7 for all census patterns."),
 ("characteristic-two-sign","Characteristic-two orientation collapse","The determinant line survives in characteristic two, but its sign action becomes trivial and can no longer distinguish odd permutations."),
 ("odd-characteristic-sign","Odd-characteristic orientation","At odd primes the surviving top line retains the product-sign action even when lower chain extensions fail to split."),
 ("squarefree-integral-isomorphism","Squarefree integral isomorphism","For squarefree patterns the Young group is trivial, occurrence and exponent complexes agree integrally, and the kernel is zero over every coefficient ring."),
 ("S2-extension-packet","First nonsplit S2 packet","Multiplicity two exhibits the basic order-two integral extension and its failure to split in characteristic two while its kernel homology remains one-dimensional."),
 ("S3-extension-packet","S3 modular extension packet","Multiplicity three separates orbit sizes divisible by two or three and retains one top class over every tested characteristic."),
 ("mixed-Young-extension-packet","Mixed Young extension packet","Mixed multiplicities exhibit simultaneously split and nonsplit orbit summands, proving that group-order divisibility alone is too coarse."),
 ("integral-weighted-complement","Integral residual complement","The augmentation extension remembers occurrence symmetry loss while weighted exponent operators remember quotient addresses; integral coefficients sharpen rather than identify these receivers."),
 ("integral-hostile-controls","Integral and modular hostile controls","Semisimplicity, canonical averaging, torsion, sign, orbit splitting, chain splitting, and homology base change are kept as separate assertions."),
 ("integral-modular-synthesis","Theory 166 integral-modular synthesis","The rational Young packet lifts to a free integral kernel with determinant homology, while explicit finite-order extension classes govern every failed equivariant splitting."),
]
ENTRIES={9529+i:(f"theory166-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={9529+i:f"Theory166-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory166-integral-modular-panel.json"


def checks(work,p):
 packets=p["packets"]; repeated=[x for x in packets if x["repeated"]]; squarefree=[x for x in packets if not x["repeated"]]
 def keyed(mapping,key): return mapping[key] if key in mapping else mapping[str(key)]
 return {**phase_common(work,ENTRIES[work][0]),
  "patterns_present":len(packets)==9,
  "free_integral_homology":all(x["kernel_integral_homology"]["torsion"]==[] for x in packets),
  "repeated_rank_one":all(x["kernel_integral_homology"]["rank"]==1 for x in repeated),
  "targets_contractible":all(x["target_contractible"] for x in repeated),
  "squarefree_zero":all(x["squarefree_kernel_zero"] for x in squarefree),
  "all_modular_homology":all(row["exact"] for x in packets for row in x["modular_homology"]),
  "all_base_change":all(x["base_change_exact"] for x in packets),
  "char_two_trivial":all(keyed(x["modular_sign"],2)=="trivial" for x in repeated),
  "odd_sign_retained":all(keyed(x["modular_sign"],q)=="product-sign" for x in repeated for q in (3,5,7)),
  "nonsplit_observed":p["census"]["integrally_nonsplit"]>0,
  "mixed_modular_behavior":all(keyed(p["census"]["modular_nonsplit"],q)>0 for q in (2,3)),
  "no_semisimplicity_claim":not p["scope_guards"]["integral_semisimplicity"],
  "zero_replays":p["historical_work_replays"]==0,"zero_promotions":p["automatic_promotions"]==0}


def run(work,write=False):
 if work not in ENTRIES:raise ValueError(work)
 if write:materialize(work,ENTRIES,SLUGS)
 p=json.loads(PANEL.read_text()) if write and PANEL.exists() else full_panel()
 if write and not PANEL.exists():PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
 return emit(work,SLUGS[work],{"claim":work-9500,"document":ENTRIES[work][0],"panel":p,
  "source_files":[ENTRIES[work][0],PANEL.name]},checks(work,p),write=write)


def main():
 a=argparse.ArgumentParser();a.add_argument("work",type=int,choices=sorted(ENTRIES));a.add_argument("--write",action="store_true");x=a.parse_args();print(json.dumps(serial(run(x.work,x.write)),sort_keys=True,indent=2))
if __name__=="__main__":main()
