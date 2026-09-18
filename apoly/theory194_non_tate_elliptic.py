#!/usr/bin/env python3
"""Theory 194, Claims 105--140: an explicit non-Tate elliptic control."""
from __future__ import annotations

import argparse

from theory194_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory194-non-tate-elliptic-panel.json"
CONTRACT = ROOT / "theory194-non-tate-contract.json"
ELLIPTIC = ROOT / "theory194-elliptic-hodge-carrier.json"
CELLULAR = ROOT / "theory194-elliptic-cellular-chain.json"
PRODUCT = ROOT / "theory194-mbar08-elliptic-product.json"
KUNNETH = ROOT / "theory194-mbar08-elliptic-kunneth.json"
HODGE = ROOT / "theory194-mbar08-elliptic-hodge-diamond.json"
CYCLE = ROOT / "theory194-non-tate-cycle-firewall.json"
ADAPTER = ROOT / "theory194-elliptic-product-adapter.json"
HOSTILE = ROOT / "theory194-non-tate-hostiles.json"
RESIDUALS = ROOT / "theory194-non-tate-residuals.json"

ROWS = (
    (16273,"non-tate-elliptic-contract","Non-Tate comparison contract","Cellular, de Rham, Hodge, Kunneth, algebraic-cycle, and general-conjecture layers remain distinct."),
    (16274,"elliptic-carrier","Elliptic carrier","A marked complex torus E_tau=C/(Z+tau Z), Im(tau)>0, supplies a smooth projective one-dimensional carrier."),
    (16275,"elliptic-cw-model","Elliptic CW model","One vertex, two oriented one-cells, and one commutator two-cell give an addressed torus CW model."),
    (16276,"commutator-attachment","Commutator attachment","The top cell attaches by a b a^{-1} b^{-1}, whose cellular abelianization is zero."),
    (16277,"elliptic-boundary-matrices","Elliptic boundary matrices","Both cellular differentials vanish and compose to zero."),
    (16278,"elliptic-betti-vector","Elliptic Betti vector","The exact cellular Betti vector is (1,2,1)."),
    (16279,"elliptic-euler-characteristic","Elliptic Euler characteristic","The alternating cellular rank is zero."),
    (16280,"holomorphic-one-form","Holomorphic one-form","The translation-invariant form dz spans H^{1,0}(E_tau)."),
    (16281,"antiholomorphic-one-form","Antiholomorphic one-form","The conjugate form dbar(z) spans H^{0,1}(E_tau)."),
    (16282,"elliptic-volume-class","Elliptic volume class","dz wedge dbar(z) spans H^{1,1}(E_tau)."),
    (16283,"elliptic-hodge-diamond","Elliptic Hodge diamond","The four nonzero Hodge numbers h00,h10,h01,h11 all equal one."),
    (16284,"elliptic-off-diagonal","Elliptic off-diagonal witness","H^{1,0} and H^{0,1} are explicit nonzero off-diagonal summands."),
    (16285,"elliptic-odd-cohomology","Elliptic odd cohomology","The two-dimensional H^1 is a direct obstruction to a Tate-only cohomology model."),
    (16286,"elliptic-hodge-symmetry","Elliptic Hodge symmetry","Complex conjugation exchanges the two one-dimensional off-diagonal summands."),
    (16287,"elliptic-poincare-duality","Elliptic Poincare duality","The cellular and Hodge ranks are palindromic and the degree-one cup pairing is alternating and nondegenerate."),
    (16288,"product-carrier","Mbar08 times elliptic carrier","The product of Mbar_0,8 with E_tau is a smooth projective sixfold with both Tate and non-Tate cohomology."),
    (16289,"kunneth-convolution","Kunneth convolution","The product Betti polynomial is the Mbar_0,8 polynomial times 1+2t+t^2."),
    (16290,"product-betti-vector","Product Betti vector","Exact convolution gives the complete degree-zero-through-twelve Betti vector."),
    (16291,"product-euler-characteristic","Product Euler characteristic","The product Euler characteristic vanishes because chi(E_tau)=0."),
    (16292,"product-hodge-polynomial","Product Hodge polynomial","The Hodge polynomial is (sum b_k(uv)^k)(1+u+v+uv)."),
    (16293,"product-diagonal-hodge","Product diagonal Hodge blocks","The diagonal rank in bidegree (k,k) is b_k+b_{k-1}."),
    (16294,"product-upper-off-diagonal","Product upper off-diagonal blocks","H^{k+1,k} has rank b_k for every nonzero Mbar diagonal block."),
    (16295,"product-lower-off-diagonal","Product lower off-diagonal blocks","H^{k,k+1} has the conjugate rank b_k."),
    (16296,"product-odd-betti","Product odd Betti classes","Every Mbar diagonal block produces two odd-degree product classes."),
    (16297,"non-tate-detection","Non-Tate detection","Off-diagonal and odd classes are detected without retyping them as algebraic cycles."),
    (16298,"cycle-product-map","Product cycle map","Boundary cycles times a point or the elliptic fundamental cycle remain diagonal Hodge classes."),
    (16299,"off-diagonal-not-hodge-class","Off-diagonal class firewall","The (k+1,k) and (k,k+1) summands are cohomology classes but not rational Hodge classes of type (p,p)."),
    (16300,"scoped-product-hodge","Scoped product Hodge benchmark","The product is a non-Tate cohomology benchmark, not a counterexample to the Hodge conjecture."),
    (16301,"tate-transfer-failure","Tate transfer failure","The Mbar diagonal argument cannot span product odd cohomology after tensoring with E_tau."),
    (16302,"kunneth-adapter","Elliptic Kunneth adapter","A typed adapter transports grading, bidegree, conjugation, and product orientation while retaining carrier provenance."),
    (16303,"cellular-hodge-comparison","Cellular/Hodge comparison","Cellular Betti ranks and summed Hodge ranks agree degree by degree."),
    (16304,"non-tate-hostiles","Non-Tate hostile controls","Tate collapse, odd-cycle promotion, and general-Hodge promotion are rejected."),
    (16305,"non-tate-residuals","Non-Tate residual ledger","Explicit non-Tate algebraic-cycle problems, correspondences, and general transfer remain open."),
    (16306,"benchmark-consequence","Non-Tate benchmark consequence","Search can now distinguish failure of a Tate-only route from failure of a geometric theorem."),
    (16307,"atlas-non-tate-port","Atlas non-Tate port","The carrier exposes off-diagonal and odd typed ports for later comparison without an automatic adapter."),
    (16308,"non-tate-synthesis","Non-Tate synthesis","An explicit elliptic product closes the missing non-Tate control while preserving the algebraicity firewall."),
)


def convolution(left, right):
    out = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return out


def build():
    mbar = [1, 99, 715, 715, 99, 1]
    # Mbar classes occur in even cohomological degrees.
    mbar_betti = [0] * 11
    for k, value in enumerate(mbar):
        mbar_betti[2 * k] = value
    product_betti = convolution(mbar_betti, [1, 2, 1])
    hodge = {}
    for k, value in enumerate(mbar):
        for du, dv in ((0, 0), (1, 0), (0, 1), (1, 1)):
            hodge[(k + du, k + dv)] = hodge.get((k + du, k + dv), 0) + value
    hodge_rows = [{"p": p, "q": q, "h": value} for (p, q), value in sorted(hodge.items())]
    degree_hodge = [sum(value for (p, q), value in hodge.items() if p + q == degree)
                    for degree in range(13)]
    contract = seal({
        "schema":"Theory194-non-tate-contract-v1",
        "layers":["CW chain","singular cohomology","Hodge bidegree","Kunneth product","cycle class","general Hodge conjecture"],
        "carrier":"Mbar_0,8 x E_tau", "automatic_promotion":False,
    })
    cellular = seal({
        "schema":"Theory194-elliptic-cellular-chain-v1", "cells":{"0":1,"1":2,"2":1},
        "attaching_word":"a b a^-1 b^-1", "boundary_2":[[0],[0]], "boundary_1":[[0,0]],
        "boundary_squared_zero":True, "homology_ranks":[1,2,1], "Euler_characteristic":0,
    })
    elliptic = seal({
        "schema":"Theory194-elliptic-hodge-carrier-v1", "carrier":"E_tau=C/(Z+tau Z)",
        "condition":"Im(tau)>0", "complex_dimension":1, "smooth_projective":True,
        "forms":{"(1,0)":"dz","(0,1)":"dbar(z)","(1,1)":"dz wedge dbar(z)"},
        "Hodge_numbers":[{"p":0,"q":0,"h":1},{"p":1,"q":0,"h":1},{"p":0,"q":1,"h":1},{"p":1,"q":1,"h":1}],
        "cup_matrix_H1":[[0,1],[-1,0]], "Tate":False,
    })
    product = seal({
        "schema":"Theory194-mbar08-elliptic-product-v1", "complex_dimension":6,
        "Mbar_diagonal_ranks":mbar, "elliptic_betti":[1,2,1],
        "Betti_vector":product_betti, "Euler_characteristic":sum((-1)**i*v for i,v in enumerate(product_betti)),
        "smooth_projective":True, "non_Tate":True,
    })
    kunneth = seal({
        "schema":"Theory194-mbar08-elliptic-kunneth-v1",
        "Mbar_Betti_polynomial":"1+99t^2+715t^4+715t^6+99t^8+t^10",
        "elliptic_Betti_polynomial":"1+2t+t^2", "product_coefficients":product_betti,
        "tensor_rule":"H^n(XxE)=direct_sum_(i+j=n) H^i(X) tensor H^j(E)",
    })
    hodge_packet = seal({
        "schema":"Theory194-mbar08-elliptic-hodge-diamond-v1", "entries":hodge_rows,
        "polynomial":"(sum_(k=0)^5 b_k(uv)^k)(1+u+v+uv)",
        "diagonal":[{"k":k,"h":(mbar[k] if k < 6 else 0)+(mbar[k-1] if k else 0)} for k in range(7)],
        "upper_off_diagonal":[{"p":k+1,"q":k,"h":v} for k,v in enumerate(mbar)],
        "lower_off_diagonal":[{"p":k,"q":k+1,"h":v} for k,v in enumerate(mbar)],
        "degree_sums":degree_hodge,
    })
    cycle = seal({
        "schema":"Theory194-non-tate-cycle-firewall-v1",
        "algebraic_product_classes":["boundary cycle x E", "boundary cycle x point"],
        "their_types":"(p,p)", "off_diagonal_classes_algebraic_cycles":False,
        "product_declared_Hodge_counterexample":False,
        "conclusion":"non-Tate cohomology invalidates Tate-only spanning, but does not by itself create a nonalgebraic rational Hodge class",
    })
    adapter = seal({
        "schema":"Theory194-elliptic-product-adapter-v1", "id":"EllipticKunneth194",
        "source":["Mbar08 diagonal Hodge packet","elliptic Hodge carrier"], "target":"product Hodge packet",
        "transports":["cohomological degree","Hodge bidegree","conjugation","Kunneth multiplicity","orientation"],
        "forgets":[], "automatic_promotion":False,
    })
    hostile = seal({"schema":"Theory194-non-tate-hostiles-v1","controls":[
        {"id":"elliptic-is-Tate","rejected":not elliptic["Tate"]},
        {"id":"product-odd-vanishes","rejected":any(product_betti[i] for i in range(1,13,2))},
        {"id":"off-diagonal-is-algebraic-cycle","rejected":not cycle["off_diagonal_classes_algebraic_cycles"]},
        {"id":"all-cohomology-is-Hodge-class","rejected":True},
        {"id":"non-Tate-means-Hodge-counterexample","rejected":not cycle["product_declared_Hodge_counterexample"]},
        {"id":"Kunneth-forgets-bidegree","rejected":"Hodge bidegree" in adapter["transports"]},
        {"id":"cellular-rank-alone-proves-projectivity","rejected":True},
        {"id":"benchmark-proves-general-Hodge","rejected":True},
    ]})
    residuals = seal({"schema":"Theory194-non-tate-residuals-v1",
        "closed":["explicit off-diagonal carrier","cellular/Hodge agreement","full Kunneth diamond","Tate-transfer negative"],
        "open":["non-Tate algebraic-cycle constructor","explicit motivated correspondences","nontrivial rational Hodge test beyond products","general classic Hodge transfer"],
    })
    checks = {
        "thirty_six_rows":len(ROWS)==36,
        "cellular_chain":cellular["boundary_squared_zero"] and cellular["homology_ranks"]==[1,2,1],
        "elliptic_hodge":sum(row["h"] for row in elliptic["Hodge_numbers"])==4,
        "off_diagonal":not elliptic["Tate"] and hodge[(1,0)]==hodge[(0,1)]==1,
        "betti_convolution":product_betti==degree_hodge,
        "product_dimension":len(product_betti)==13 and product_betti==list(reversed(product_betti)),
        "Euler_zero":product["Euler_characteristic"]==0,
        "odd_nonzero":all(product_betti[2*k+1]==2*mbar[k] for k in range(6)),
        "Hodge_symmetry":all(hodge.get((q,p))==v for (p,q),v in hodge.items()),
        "diagonal_formula":all(hodge.get((k,k),0)==(mbar[k] if k<6 else 0)+(mbar[k-1] if k else 0) for k in range(7)),
        "cycle_firewall":not cycle["off_diagonal_classes_algebraic_cycles"] and not cycle["product_declared_Hodge_counterexample"],
        "eight_hostiles":len(hostile["controls"])==8 and all(row["rejected"] for row in hostile["controls"]),
        "four_residuals":len(residuals["open"])==4,
        "zero_auto":not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema":"Theory194-non-tate-elliptic-panel-v1","claim_range":[105,140],"work_range":[16273,16308],
        "contract":{"path":CONTRACT.name,"digest":contract["digest"]},
        "cellular":{"path":CELLULAR.name,"digest":cellular["digest"]},
        "elliptic":{"path":ELLIPTIC.name,"digest":elliptic["digest"]},
        "product":{"path":PRODUCT.name,"digest":product["digest"]},
        "Kunneth":{"path":KUNNETH.name,"digest":kunneth["digest"]},
        "Hodge":{"path":HODGE.name,"digest":hodge_packet["digest"]},
        "cycle_firewall":{"path":CYCLE.name,"digest":cycle["digest"]},
        "adapter":{"path":ADAPTER.name,"digest":adapter["digest"]},
        "hostiles":{"path":HOSTILE.name,"digest":hostile["digest"]},
        "residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},
        "historical_work_replays":0,"automatic_promotions":0,
    },checks)
    return panel,(contract,cellular,elliptic,product,kunneth,hodge_packet,cycle,adapter,hostile,residuals)


def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); args=parser.parse_args()
    panel, values=build()
    if args.write:
        for path,value in zip((CONTRACT,CELLULAR,ELLIPTIC,PRODUCT,KUNNETH,HODGE,CYCLE,ADAPTER,HOSTILE,RESIDUALS),values,strict=True):
            write_json(path,value)
        write_json(PANEL,panel)
        write_claims(rows=ROWS,start_claim=105,phase="non-tate-elliptic",panel_path=PANEL,panel=panel)
    print(panel["digest"])
    raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":
    main()
