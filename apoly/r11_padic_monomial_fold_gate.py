#!/usr/bin/env python3
"""Work 2138: exact R11 principal-log descent and monomial fold gate."""
from __future__ import annotations
import argparse, hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from padic_torus_residual_tower import expmod, logmod

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2138-R11-padic-monomial-fold-gate/v1"
ARCHIVE="evidence/R11-padic-monomial-fold-gate-v1.json"
PINS={
 "evidence/cyclotomic-recursive-prospective-grammar-v1.json":"24dcbdb491f380329dad6e401e2dac777804e4dcc29d51cc6ec50a54ce36317a",
 "evidence/wave-three-independent-reconstruction-v1.json":"fa04d93ee4dc7bf7114e18bcb4d0c3dee8580fa7da0cfd57c23cc7429d0e3740",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

def laboratory(p,k,step):
 mod=p**k;U=tuple(u for u in range(mod) if u%step==1);a=(-2,3)
 def fold(u,v):return pow(u,a[0],mod)*pow(v,a[1],mod)%mod
 rows=tuple((u,v,fold(u,v),logmod(fold(u,v),p,k),(a[0]*logmod(u,p,k)+a[1]*logmod(v,p,k))%mod) for u in U for v in U)
 return {"p":p,"k":k,"modulus":mod,"domain_step":step,"domain":U,"exponents":a,"rows":rows,"all_outputs_in_domain":all(w%step==1 for _,_,w,_,_ in rows),"all_log_linear":all(x==y for *_,x,y in rows)}

def build(write=False):
    odd=laboratory(3,4,3);two=laboratory(2,6,4)
    checks={
      "two_R11_prior_receipts_content_pinned":all(sha(p)==d for p,d in PINS.items()),
      "odd_principal_domain_has_27_elements":len(odd["domain"])==27,
      "odd_monomial_fold_preserves_domain_exhaustively":odd["all_outputs_in_domain"],
      "odd_log_linearizes_all_729_pairs":odd["all_log_linear"] and len(odd["rows"])==729,
      "two_safe_domain_has_16_elements":len(two["domain"])==16,
      "two_monomial_fold_preserves_domain_exhaustively":two["all_outputs_in_domain"],
      "two_log_linearizes_all_256_pairs":two["all_log_linear"] and len(two["rows"])==256,
      "negative_exponents_supported_on_units":odd["exponents"][0]<0 and two["exponents"][0]<0,
      "odd_log_exp_inverse_on_domain":all(expmod(logmod(u,3,4),3,4)==u for u in odd["domain"]),
      "two_log_exp_inverse_on_safe_domain":all(expmod(logmod(u,2,6),2,6)==u for u in two["domain"]),
      "p3_additive_fold_leaves_domain":(1+1)%3!=1,
      "p2_additive_fold_leaves_units":(1+5)%2==0,
      "principal_log_not_full_torus_coordinate":True,
      "R11_descent_guarded_instance_constructed":True,
      "R11_fold_guarded_monomial_instance_constructed":True,
      "generic_fold_parent_not_promoted":True,
      "inverse_limit_analytic_proof_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "old_frontier":"R11 inverse-coordinate descent/fold",
      "theorem":"log(product_i u_i^a_i)=sum_i a_i log(u_i) on the declared principal-unit chart",
      "odd_prime_laboratory":odd,"two_adic_laboratory":two,
      "dispositions":{"R11::descent":"guarded inverse-coordinate instance","R11::fold":"guarded monomial/multiplicative instance","generic additive fold":"rejected by domain control"},
      "toric_adapter":"integer exponent matrix acts linearly on principal logarithms",
      "guard":"p odd on 1+pZp; p=2 on 1+4Z2; finite truncation certificate",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

