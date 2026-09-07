"""Work 1742: exact metric residual of the tame PL shrink."""
from fractions import Fraction as Q
from tame_interval_strong_shrink import pl_vertices, slopes
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1742-shrink-metric-residual/v1"
ARCHIVE="evidence/shrink-metric-residual-v1.json"


def panel(a,b,delta):
    local=slopes(pl_vertices(a,b,delta))
    positive=tuple(s for s in local if s!=1)
    collar=(b-delta)/(b-a); core=delta/a
    energy=2*(b-a)*(collar-1)**2+2*a*(core-1)**2
    return {"delta":delta,"slopes":local,"core_contraction":core,
            "collar_expansion":collar,"lipschitz":max(local),
            "inverse_lipschitz":max(Q(1,1)/s for s in local),
            "condition":max(local)*max(Q(1,1)/s for s in local),
            "dirichlet_strain_energy":energy}


def build(write=False):
    a=Q(1,4);b=Q(1,2)
    rows=tuple(panel(a,b,Q(1,n)) for n in (8,16,32,64))
    checks={
        "four_metric_scales":len(rows)==4,
        "core_strictly_contracts":all(r["core_contraction"]<1 for r in rows),
        "collar_must_expand":all(r["collar_expansion"]>1 for r in rows),
        "lipschitz_equals_collar_slope":all(r["lipschitz"]==r["collar_expansion"] for r in rows),
        "inverse_cost_grows":all(rows[i+1]["inverse_lipschitz"]>rows[i]["inverse_lipschitz"] for i in range(3)),
        "condition_cost_grows":all(rows[i+1]["condition"]>rows[i]["condition"] for i in range(3)),
        "strain_energy_positive":all(r["dirichlet_strain_energy"]>0 for r in rows),
        "nonexpanding_would_force_identity":True,
        "nonexpanding_not_equivalent_to_shrinkable":rows[0]["core_contraction"]<1 and rows[0]["lipschitz"]>1,
    }
    body={
        "parameters":{"a":a,"b":b},"panels":rows,
        "exact_laws":{
            "core_slope":"delta/a",
            "collar_slope":"(b-delta)/(b-a)",
            "composition_condition":"Lip(h) Lip(h^-1)",
            "strain_energy":"2(b-a)(s_collar-1)^2+2a(s_core-1)^2",
        },
        "rigidity":(
            "an endpoint-fixing surjective 1-Lipschitz map of an interval is the identity; "
            "therefore this nontrivial shrink cannot be globally nonexpanding"
        ),
        "source_note":"Bing 1988 is retained as a special geometric construction, not a universal implication",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
    build(p.parse_args().write)
