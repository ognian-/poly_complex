#!/usr/bin/env python3
"""Work 2174: Smith-mediated complex/p-adic response compatibility."""
from __future__ import annotations
import argparse
from math import gcd
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import image_mod,smith_factors

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2174-complex-padic-rectangular-response/v1"
ARCHIVE="evidence/Complex-padic-rectangular-response-v1.json"
A=((1,0,1),(0,1,1)); B=((2,0,2),(0,3,3))

def packet(M,p,k):
    modulus=p**k; counts=image_mod(M,modulus)
    target=modulus**len(M); counts['modulus']=modulus; counts['target']=target
    counts['image_index']=target//counts['image']; counts['free_kernel_factor']=modulus**(len(M[0])-len(M))
    counts['torsion_kernel_factor']=counts['kernel']//counts['free_kernel_factor']
    return counts

def build(write=False):
    cases={(2,3):packet(B,2,3),(3,3):packet(B,3,3),(5,2):packet(B,5,2)}
    controls={(2,3):packet(A,2,3),(3,3):packet(A,3,3),(5,2):packet(A,5,2)}
    expected={(p,k):gcd(6,p**k) for p,k in cases}
    text=(ROOT/'complex-padic-rectangular-response.md').read_text()
    checks={
      "B_Smith_one_six":smith_factors(B)==(1,6),
      "complex_identity_component_dimension_one":len(B[0])-len(B)==1,
      "complex_component_order_six":smith_factors(B)[-1]==6,
      "mod8_index_two":cases[(2,3)]['image_index']==2,
      "mod8_kernel_sixteen":cases[(2,3)]['kernel']==16,
      "mod27_index_three":cases[(3,3)]['image_index']==3,
      "mod27_kernel_eighty_one":cases[(3,3)]['kernel']==81,
      "mod25_surjective":cases[(5,2)]['image_index']==1,
      "mod25_kernel_twenty_five":cases[(5,2)]['kernel']==25,
      "indices_equal_local_Smith_gcd":all(cases[key]['image_index']==expected[key] for key in cases),
      "kernel_image_counting_all_cases":all(v['domain']==v['kernel']*v['image'] for v in cases.values()),
      "primitive_A_surjective_all_controls":all(v['image_index']==1 for v in controls.values()),
      "primitive_A_only_free_kernel":all(v['torsion_kernel_factor']==1 for v in controls.values()),
      "compatibility_is_arithmetic_not_object_identity":"not a canonical identification" in text,
      "analytic_domains_separated":"chosen local branch" in text and "principal-unit" in text,
      "boundary_response_deferred_to_Fitting":"Fitting-strata observer" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "integral_spine":{"B":B,"smith":smith_factors(B),"complex_kernel":"C* times mu_6"},
      "p_adic_finite_observers":tuple({'prime':p,'exponent':k,**cases[(p,k)]} for p,k in cases),
      "primitive_controls":tuple({'prime':p,'exponent':k,**controls[(p,k)]} for p,k in controls),
      "compatibility":"common Smith factors; typed analytic realization domains remain distinct",
      "authority":"exact finite quotient counts plus standard Smith-module consequences",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

