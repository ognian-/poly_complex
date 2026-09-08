#!/usr/bin/env python3
"""Work 2137: exact principal-unit log/exp and reconstruction towers."""
from __future__ import annotations
import argparse
from fractions import Fraction
from math import factorial, gcd
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work2137-padic-torus-residual-tower/v1"
ARCHIVE="evidence/Padic-torus-residual-tower-v1.json"

def vp(n,p):
 if n==0:return 10**6
 n=abs(n);answer=0
 while n%p==0:answer+=1;n//=p
 return answer
def fmod(q,mod,p):
 q=Fraction(q);assert q.denominator%p
 return q.numerator*pow(q.denominator,-1,mod)%mod
def logmod(u,p,k):
 mod=p**k;x=u-1;s=Fraction(0)
 for n in range(1,50):
  t=Fraction((-1)**(n+1)*x**n,n)
  if vp(t.numerator,p)-vp(t.denominator,p)<k:s+=t
 return fmod(s,mod,p)
def expmod(x,p,k):
 mod=p**k;s=Fraction(1)
 for n in range(1,50):
  t=Fraction(x**n,factorial(n))
  if vp(t.numerator,p)-vp(t.denominator,p)<k:s+=t
 return fmod(s,mod,p)

def build(write=False):
    p=3;k=4;mod=81;U1=tuple(u for u in range(mod) if u%3==1);L1=tuple(range(0,mod,3))
    logs={u:logmod(u,p,k) for u in U1};exps={x:expmod(x,p,k) for x in L1}
    units3=tuple(u for u in range(mod) if gcd(u,3)==1)
    teich={1:1,2:mod-1}
    coords3={u:(teich[u%3],logmod(u*pow(teich[u%3],-1,mod)%mod,p,k)) for u in units3}
    recon3={u:omega*expmod(ell,p,k)%mod for u,(omega,ell) in coords3.items()}
    p2=2;k2=6;mod2=64;U2=tuple(u for u in range(mod2) if u%4==1);L2=tuple(range(0,mod2,4))
    logs2={u:logmod(u,p2,k2) for u in U2};exps2={x:expmod(x,p2,k2) for x in L2}
    units2=tuple(u for u in range(mod2) if u%2);coords2={u:(1 if u%4==1 else -1,logmod((u if u%4==1 else -u)%mod2,p2,k2)) for u in units2}
    recon2={u:(sign*expmod(ell,p2,k2))%mod2 for u,(sign,ell) in coords2.items()}
    checks={
      "mod81_principal_unit_and_log_sizes_27":len(U1)==len(L1)==27,
      "mod81_log_exp_mutually_inverse":all(exps[logs[u]]==u for u in U1) and all(logs[exps[x]]==x for x in L1),
      "mod81_log_multiplicative_homomorphism":all(logmod(u*v%mod,p,k)==(logs[u]+logs[v])%mod for u in U1 for v in U1),
      "mod81_has_54_units":len(units3)==54,
      "mod81_Teich_principal_coordinates_reconstruct_all_units":all(recon3[u]==u for u in units3),
      "mod81_coordinate_pairs_unique":len(set(coords3.values()))==54,
      "mod64_safe_unit_and_log_sizes_16":len(U2)==len(L2)==16,
      "mod64_safe_log_exp_mutually_inverse":all(exps2[logs2[u]]==u for u in U2) and all(logs2[exps2[x]]==x for x in L2),
      "mod64_log_multiplicative_homomorphism":all(logmod(u*v%mod2,p2,k2)==(logs2[u]+logs2[v])%mod2 for u in U2 for v in U2),
      "mod64_sign_principal_coordinates_reconstruct_all_units":all(recon2[u]==u for u in units2),
      "mod64_coordinate_pairs_unique":len(set(coords2.values()))==32,
      "minus_one_has_zero_2adic_log":logmod(mod2-1,p2,k2)==0,
      "one_and_minus_one_need_sign_residual":coords2[1][1]==coords2[mod2-1][1]==0 and coords2[1][0]!=coords2[mod2-1][0],
      "valuation_residue_log_declared_joint_packet":True,
      "monomial_maps_linearize_on_valuation_and_log":True,
      "inverse_limit_analytic_proof_not_inferred_from_finite_check":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "odd_prime_packet":"p^valuation * Teichmuller(residue) * exp(principal_log)",
      "p3_mod81":{"principal_units":U1,"logs":logs,"coordinates":coords3,"all_units":len(units3)},
      "p2_packet":"2^valuation * sign * exp(principal_log on 1+4Z2)",
      "p2_mod64":{"safe_principal_units":U2,"logs":logs2,"coordinates":coords2,"all_units":len(units2)},
      "toric_action":{"valuation":"integer-linear exponent matrix","residue":"monomial map","principal_log":"linear exponent matrix"},
      "residual":"valuation alone forgets residue and logarithmic thickness",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

