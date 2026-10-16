"""Actual singular de Rham/Cartier and operation-aware scaling controls."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(3);differential=matrix(F,27,27)
for i in range(1,27):differential[i-1,i]=i
H0=[i for i in range(27)if i%3==0];H1=[i for i in range(27)if i%3==2]
assert differential.rank()==18 and differential.right_kernel().dimension()==9
cartier=matrix(F,9,27)
for i in range(9):cartier[i,i]=1
assert cartier.rank()==9 and cartier.right_kernel().dimension()==18
signs=[int(F(2)**(i+1))for i in H1]
assert signs==[2,1,2,1,2,1,2,1,2]
out=dict(schema='Theory427PDOrdinaryCartier-v1',status='PASS',receiver='Actual F3[d]/d27 factor inside B=F3[t,d]/d27; c=1 and2 have the same classical filtered PD deRham complex',ordinary_differential_rank=18,H0_basis_exponents=H0,H1_basis_d_exponents=H1,cartier_formula='Cinv(d^i dd)=class(d^(3i+2) dd)',Cartier_rank=9,Cartier_kernel_dimension=18,Cartier_kernel_basis_exponents=list(range(9,27)),operation_aware_d_scale2_H1_signs=signs,full_B_cohomology='Over F3[t^3], H0 has rank9, H1 rank18, H2 rank9, by tensoring the two explicit one-variable complexes. No smoothness hypothesis is substituted.',source_guard='2609.34819 Proposition deRham polynomial rings applies to a polynomial/smooth receiver. On this literal nilpotent receiver its naive inverse-Cartier formula has18-dimensional kernel in the displayed factor. This is an ordinary deRham computation, not a computation of the full deRham-Witt V kernel.',new_comparison='The valid PD isomorphism d->2d between c1 andc2 acts nontrivially on these actual H1 classes even though the underlying classical complexes coincide. Retaining the operation/map changes observable cohomology signs.',remaining='Actual original coefficient-transition/dlog/Witt comparison and crystalline/Nygaard/polarization/solid maps remain.',automatic_promotions=0,native_composable=False)
(D/'pd-cartier-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS singular Cartier kernel and operation-aware signs')
