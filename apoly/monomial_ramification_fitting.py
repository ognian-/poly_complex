#!/usr/bin/env python3
"""Work 2173: exact monomial Jacobians, maximal minors, and characteristic controls."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import det2

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2173-monomial-ramification-Fitting/v1"
ARCHIVE="evidence/Monomial-ramification-Fitting-v1.json"

def derivative(row,j):
    if row[j]==0:return None
    exp=list(row); coef=exp[j]; exp[j]-=1
    return coef,tuple(exp)
def multiply(a,b):
    if a is None or b is None:return None
    return a[0]*b[0],tuple(x+y for x,y in zip(a[1],b[1]))
def subtract_terms(a,b):
    if a is None and b is None:return ()
    if b is None:return (a,)
    if a is None:return ((-b[0],b[1]),)
    if a[1]==b[1]: return () if a[0]==b[0] else ((a[0]-b[0],a[1]),)
    return (a,(-b[0],b[1]))
def minor2(J,c1,c2): return subtract_terms(multiply(J[0][c1],J[1][c2]),multiply(J[0][c2],J[1][c1]))

def build(write=False):
    square=((2,1),(0,3)); Js=tuple(tuple(derivative(row,j) for j in range(2)) for row in square)
    det_terms=minor2(Js,0,1)
    rectangular=((2,0,2),(0,3,3)); Jr=tuple(tuple(derivative(row,j) for j in range(3)) for row in rectangular)
    rminors=tuple(minor2(Jr,a,b) for a,b in ((0,1),(0,2),(1,2)))
    expected=(((6,(1,2,5)),),((6,(1,3,4)),),((-6,(2,2,4)),))
    text=(ROOT/'monomial-ramification-fitting-strata.md').read_text()
    checks={
      "square_exponent_determinant_six":det2(square)==6,
      "square_Jacobian_determinant_6xy3":det_terms==((6,(1,3)),),
      "general_square_formula_matches":det_terms==((det2(square),tuple(sum(row[j] for row in square)-1 for j in range(2))),),
      "rectangular_three_maximal_minors":len(rminors)==3,
      "rectangular_minors_exact":rminors==expected,
      "dense_rank_minor_nonzero_char_zero":all(m and m[0][0]!=0 for m in rminors),
      "x_boundary_all_minors_vanish":all(any(exp[0]>0 for coef,exp in m) for m in rminors),
      "y_boundary_all_minors_vanish":all(any(exp[1]>0 for coef,exp in m) for m in rminors),
      "z_boundary_all_minors_vanish":all(any(exp[2]>0 for coef,exp in m) for m in rminors),
      "characteristic_two_kills_coefficients":all(m[0][0]%2==0 for m in rminors),
      "characteristic_three_kills_coefficients":all(m[0][0]%3==0 for m in rminors),
      "scalar_ramification_formula_declared":"d x^(d-1)" in text,
      "log_and_ordinary_responses_separated":"ordinary" in text and "Jacobian adds the boundary" in text,
      "Fitting_presentation_guard":"explicitly presented cotangent module" in text,
      "radical_and_divisor_are_separate_observers":"separate observer" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "square":{"exponent":square,"Jacobian":Js,"determinant":det_terms,
                "formula":"det(A)*product x_j^(column_sum_j-1)"},
      "rectangular":{"exponent":rectangular,"Jacobian":Jr,"maximal_minors":rminors,
                     "rank_drop_supports":["x=0","y=0","z=0"]},
      "characteristic_control":{"bad_primes":(2,3),"effect":"all displayed maximal minors vanish"},
      "authority":"explicit Jacobian presentation and maximal-minor rank loci",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
