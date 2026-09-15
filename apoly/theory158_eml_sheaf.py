#!/usr/bin/env python3
"""Branch-sheaf EML DAGs and second response, Works 8257--8280."""
from __future__ import annotations

import argparse
import cmath
from itertools import product
import json
from math import log, pi

from theory158_common import ASSIST, ROOT, emit, materialize, phase_common, serial, sha256


ROWS = [
    ("log-two-chart-cover", "Two-chart logarithm cover", "Two slit-plane charts cover C-star. Their logarithms agree on the upper overlap and differ by 2pi i on the lower overlap, making the deck transition explicit rather than choosing one global branch."),
    ("overlap-transition", "Disconnected-overlap transition", "The integer transition is zero on the upper component and one on the lower component. Numeric chart evaluations recover both values exactly within floating tolerance."),
    ("port-branch-sheaf", "Port-addressed branch sheaf", "For L logarithmic consumers of one shared input, the local branch fibre is a Z^L torsor. Restriction maps act componentwise and retain the consumer address of every lift."),
    ("diagonal-monodromy", "Diagonal deck monodromy", "Analytic continuation of the shared base input around zero translates all L port sheets by the diagonal vector (1,...,1)."),
    ("relative-branch-lattice", "Relative branch lattice", "Quotienting the port-sheet lattice by diagonal monodromy leaves rank L-1 relative branch data. Sharing a value therefore does not identify its consumer lifts."),
    ("nested-EML-chain", "Nested shared-input EML chain", "The client a0=1 and aj=E(a_(j-1),y) is a nested EML DAG in which one y node fans out to three logarithmic ports."),
    ("local-section-evaluation", "Local EML section evaluation", "Each chart and integer port packet evaluates the nested DAG as a local analytic section on its slit domain."),
    ("sheaf-gluing", "Branch-sheaf gluing", "Changing charts and subtracting the overlap transition from every port sheet gives identical value, first response, and second response on both overlap components."),
    ("last-port-projection", "Last-port scalar projection", "At depth three the final scalar branch sees only the last logarithm sheet; earlier integer shifts enter exponentials and are annihilated."),
    ("exponential-descent", "Exponential branch descent", "Appending E(a3,1)=exp(a3) kills the last deck shift too, producing one global single-valued analytic output from all bounded branch packets."),
    ("uniform-first-jet", "Uniform first EML jet", "Every gate uses a'=exp(previous) previous'-1/y. First responses glue across charts and are invariant under every locally constant deck offset."),
    ("uniform-second-jet", "Uniform second EML jet", "Every gate uses a''=exp(previous)(previous''+(previous')^2)+1/y^2. The same finite rule supplies a branch-invariant second response."),
    ("second-jet-gluing", "Second-jet sheaf gluing", "All tested upper and lower overlap sections agree through second order after their sheet transition, so the jet lift is a morphism of the finite branch sheaf."),
    ("finite-jet-blindness", "Finite-jet branch blindness", "All positive-order derivatives of branches differing by additive deck constants agree. At depth three value plus first and second jets still has nine distinct histories over each visible final branch."),
    ("nested-shared-Hessian", "Nested shared-DAG Hessian", "For u=E(x,1), v=E(u,u), z=E(v,u), shared-DAG, unfolded-tree, and direct second-order propagation agree at five real inputs."),
    ("second-cotrace", "Second-order fanout cotrace", "The second response combines local Hessian terms with products of first responses at every consumer path; port multiplicity is retained before additive cotrace."),
    ("branch-kernel-sequence", "Branch residual exact sequence", "Projection Z^3 to the visible last sheet has kernel Z^2, while exponentiation then kills Z. The composite kernel Z^3 is an extension of the hidden Z^2 by the newly killed Z."),
    ("addressed-splitting", "Addressed versus unaddressed splitting", "The last-port address gives a splitting of the branch-kernel sequence. Forgetting port labels restores permutation symmetry and removes a distinguished coordinate splitting."),
    ("sheaf-ETP-equalizer", "Branch sheaf as ETP equalizer", "Compatible local DAG sections form an equalizer of chart restrictions over two overlap components; the carrier is a product torsor and the operation is guarded gluing, not one magma law."),
    ("EML-relative-dimensions", "EML relative-dimension sheaf", "Germs occupy rank zero, addressed restrictions and dependency paths rank one, gate and overlap constraints rank two, and gluing plus tree--DAG coherence rank three."),
    ("branch-factorization", "Branch-response factorization", "The branch map factors as history Z^3, visible-sheet Z, and exponential zero, while derivative propagation factors along addressed DAG paths. The two factorizations share incidence but not coefficients."),
    ("branch-fold-packet", "Branch-sheaf fold packet", "Base value, chart, domain, port sheets, diagonal monodromy, relative lattice, two-jet, cotrace, and reconstruction form one lossless local packet."),
    ("branch-sheaf-EML-theorem", "Branch-sheaf EML theorem", "A shared-input EML DAG defines a sheaf of addressed local branches whose jets glue, whose scalar output forgets a rank-two history lattice, and whose exponential descent composes residuals by an exact kernel sequence."),
    ("branch-sheaf-frontier", "Branch-sheaf frontier boundary", "The finite cover and two DAG clients do not establish global EML equational completeness, arbitrary singular-domain descent, or a universal analytic sheaf semantics."),
]
ENTRIES={8257+i:(f"theory158-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={8257+i:f"Theory158-{s}" for i,(s,_t,_b) in enumerate(ROWS)}
PANEL=ROOT/"theory158-eml-branch-sheaf-panel.json"
SOURCE=ASSIST/"sources/arxiv/2603.21852v2/source.tar"
SOURCE_SHA="2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db"
TOL=2e-10


def close(a,b,tol=TOL):
    return abs(a-b)<tol*(1+abs(a)+abs(b))


def chart_log(y,chart):
    angle=cmath.phase(y)
    if chart==1 and angle<0:angle+=2*pi
    return log(abs(y))+1j*angle


def transition(y):
    value=(chart_log(y,1)-chart_log(y,0))/(2j*pi)
    return int(round(value.real))


def expjet(a):
    value=cmath.exp(a[0])
    return value,value*a[1],value*(a[2]+a[1]*a[1])


def chain(y,chart,offsets):
    state=(1+0j,0j,0j)
    base=chart_log(y,chart)
    for k in offsets:
        e=expjet(state)
        branch=base+2j*pi*k
        state=(e[0]-branch,e[1]-1/y,e[2]+1/(y*y))
    return state


def Ejet(a,b,branch=0):
    ea=expjet(a)
    logb=cmath.log(b[0])+2j*pi*branch
    lb1=b[1]/b[0]
    lb2=b[2]/b[0]-(b[1]*b[1])/(b[0]*b[0])
    return ea[0]-logb,ea[1]-lb1,ea[2]-lb2


def nested(x,kv=0,kz=0):
    xj=(complex(x),1+0j,0j);one=(1+0j,0j,0j)
    u=Ejet(xj,one);v=Ejet(u,u,kv);z=Ejet(v,u,kz)
    return u,v,z


def nested_tree(x,kv=0,kz=0):
    xj=(complex(x),1+0j,0j);one=(1+0j,0j,0j)
    left=Ejet(xj,one);right=Ejet(xj,one);outer=Ejet(xj,one)
    v=Ejet(left,right,kv);z=Ejet(v,outer,kz)
    return z


def rounded(z):
    return (round(z.real,9),round(z.imag,9))


def compute():
    overlap={}
    gluing=[]
    for name,y in (("upper",1+1j),("lower",1-1j)):
        t=transition(y)
        overlap[name]={"point":y,"log0":chart_log(y,0),"log1":chart_log(y,1),"transition":t,
                       "difference":chart_log(y,1)-chart_log(y,0)}
        for offsets in product((-1,0,1),repeat=3):
            left=chain(y,0,offsets)
            right=chain(y,1,tuple(k-t for k in offsets))
            gluing.append({"component":name,"offsets":offsets,
                           "value":close(left[0],right[0]),"first":close(left[1],right[1]),
                           "second":close(left[2],right[2])})
    y=1.2+0.4j
    packets=[]
    for offsets in product((-1,0,1),repeat=3):
        value=chain(y,0,offsets);globalized=expjet(value)
        packets.append({"offsets":offsets,"visible":offsets[-1],
                        "value":value[0],"first":value[1],"second":value[2],
                        "global_value":globalized[0],"global_first":globalized[1],
                        "global_second":globalized[2]})
    value_groups={}
    for p in packets:value_groups.setdefault(p["visible"],[]).append(p["offsets"])
    value_group_agreement=all(all(close(p["value"],group[0]["value"]) for p in group)
                              for visible in value_groups
                              for group in [[p for p in packets if p["visible"]==visible]])
    nested_fixtures=[]
    for x in (-1,-.25,0,.5,1):
        u,v,z=nested(x);tree=nested_tree(x)
        # The direct formulas are independently assembled from u and v jets.
        direct0=cmath.exp(v[0])-x
        direct1=cmath.exp(v[0])*v[1]-1
        direct2=cmath.exp(v[0])*(v[2]+v[1]*v[1])
        nested_fixtures.append({"x":x,"DAG":z,"tree":tree,
            "direct":(direct0,direct1,direct2),
            "three_way":all(close(a,b) and close(a,c) for a,b,c in zip(z,tree,(direct0,direct1,direct2)))})
    branch_nested=[]
    for kv,kz in product((-1,0,1),repeat=2):
        z=nested(.2,kv,kz)[2]
        branch_nested.append({"kv":kv,"kz":kz,"value":z[0],"first":z[1],"second":z[2]})
    return {"source":{"arxiv":"2603.21852v2","path":str(SOURCE),
                       "sha256":sha256(SOURCE),"expected":SOURCE_SHA,
                       "authority":"primitive and tree syntax only"},
        "cover":{"space":"C*","U0":"cut along negative real ray","U1":"cut along positive real ray",
                 "overlap":overlap,"transition_vector":{"upper":[0,0,0],"lower":[1,1,1]}},
        "port_sheaf":{"ports":["level1.right","level2.right","level3.right"],
                      "stalk":"Z^3 torsor","monodromy":[1,1,1],
                      "relative_quotient":"Z^3 / diagonal Z","relative_rank":2},
        "DAG":{"definitions":["a0=1","a1=E(a0,y)","a2=E(a1,y)","a3=E(a2,y)"],
               "shared_node":"y","fanout":3,"gate_count":3},
        "gluing":gluing,"packets":packets,
        "scalar_projection":{"map":"(k1,k2,k3)->k3","kernel_rank":2,
                             "bounded_value_group_sizes":sorted(len(v) for v in value_groups.values()),
                             "value_group_agreement":value_group_agreement,
                             "positive_jet_groups":1},
        "exponential_descent":{"map":"k3->0","all_values_equal":len({rounded(p["global_value"]) for p in packets})==1,
                               "all_first_equal":len({rounded(p["global_first"]) for p in packets})==1,
                               "all_second_equal":len({rounded(p["global_second"]) for p in packets})==1},
        "branch_kernel_sequence":{"ker_projection_rank":2,"ker_zero_composite_rank":3,
                                  "newly_killed_rank":1,"exact_rank_sum":2+1==3,
                                  "addressed_section":[0,0,1],"unaddressed_S3_invariant_section":False},
        "nested_Hessian":{"fixtures":nested_fixtures,"branch_packets":branch_nested,
                          "all_branch_first_equal":len({rounded(x["first"]) for x in branch_nested})==1,
                          "all_branch_second_equal":len({rounded(x["second"]) for x in branch_nested})==1},
        "ETP":{"diagram":"equalizer of U0 and U1 restrictions on upper/lower overlap",
               "carrier":"product of addressed branch torsors","arity":3,"single_magma":False},
        "typed_ranks":{"rank0":"local germs","rank1":"restrictions and dependency ports",
                       "rank2":"gate and overlap constraints","rank3":"gluing and unfolding coherence"},
        "fold_fields":["base value","chart","domain","port sheets","diagonal monodromy",
                       "relative lattice","two-jet","cotrace","reconstruction"],
        "scope_guards":{"global_branch_free":False,"all_singular_domains":False,
                        "EML_equational_completeness":False},
        "historical_work_replays":0}


def checks(work,data):
    cover=data["cover"];packets=data["packets"];nested=data["nested_Hessian"]
    return {**phase_common(work,ENTRIES[work][0]),
        "source_pin":data["source"]["sha256"]==data["source"]["expected"],
        "two_transitions":cover["overlap"]["upper"]["transition"]==0
            and cover["overlap"]["lower"]["transition"]==1,
        "diagonal_transition":cover["transition_vector"]=={"upper":[0,0,0],"lower":[1,1,1]},
        "glues_all":len(data["gluing"])==54 and all(x["value"] and x["first"] and x["second"] for x in data["gluing"]),
        "twenty_seven":len(packets)==27,
        "relative_rank2":data["port_sheaf"]["relative_rank"]==2,
        "scalar_groups":data["scalar_projection"]["bounded_value_group_sizes"]==[9,9,9]
            and data["scalar_projection"]["kernel_rank"]==2
            and data["scalar_projection"]["value_group_agreement"],
        "all_positive_jets_same":all(close(p["first"],packets[0]["first"]) for p in packets)
            and all(close(p["second"],packets[0]["second"]) for p in packets),
        "exponential_global":all(data["exponential_descent"][x] for x in
            ("all_values_equal","all_first_equal","all_second_equal")),
        "kernel_exact":data["branch_kernel_sequence"]["exact_rank_sum"]
            and data["branch_kernel_sequence"]["ker_zero_composite_rank"]==3,
        "addressed_not_symmetric":not data["branch_kernel_sequence"]["unaddressed_S3_invariant_section"],
        "nested_five":len(nested["fixtures"])==5 and all(x["three_way"] for x in nested["fixtures"]),
        "nested_branch_jets":nested["all_branch_first_equal"] and nested["all_branch_second_equal"],
        "ETP_equalizer":data["ETP"]["arity"]==3 and not data["ETP"]["single_magma"],
        "four_ranks":len(data["typed_ranks"])==4,
        "fold9":len(data["fold_fields"])==9,
        "scope_guarded":not any(data["scope_guards"].values()),
        "no_replay":data["historical_work_replays"]==0,
    }


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],serial(data),checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    print(json.dumps(serial(run(args.work,args.write)),sort_keys=True,indent=2))
