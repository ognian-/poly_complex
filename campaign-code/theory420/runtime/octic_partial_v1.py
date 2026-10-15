"""Exact conditional coefficients from root's corrected four-phase output, no sign choice."""
from common420_v1 import *
from fractions import Fraction as Q
def mul(A,B):return [[sum(A[i][k]*B[k][j]for k in range(2))for j in range(2)]for i in range(2)]
def main():
 source='campaign-code/theory420/root/octic-phase-reduction-output-v2.json';src=read(source);rows=[];I=[[1,0],[0,1]];J=[[0,-1],[1,0]]
 for c in src['finite_marking_candidates']:
  M=c['comparison'];N=[[Q(x)for x in r]for r in c['inverse']]
  assert mul(M,N)==mul(N,M)==I and mul(M,J)==mul(J,M)
  assert mul([list(x)for x in zip(*M)],M)==[[128,0],[0,128]]
  rows.append(dict(comparison=M,inverse=[[str(x)for x in r]for r in N],conditional_coefficients_for_v0=[str(N[0][0]),str(N[1][0])],conditional_coefficients_for_v1=[str(N[0][1]),str(N[1][1])]))
 assert len({tuple(r['conditional_coefficients_for_v0'])for r in rows})==4
 put('octic-conditional-coefficients-v1.json',dict(schema='Theory420OcticConditionalCoefficientPartial-v1',status='PASS-FOUR-CONDITIONAL-ALTERNATIVES',source=pin(source),rows=rows,selected_phase=None,marked_class_constructed=False,missing_producer='Two retained original pairings (C0,A)=256 epsilon and (C0,B)=256 eta; then original24 integral normalization and Chow/family descent.',no_dimension_or_norm_sign_choice=True,native_composable=False,automatic_promotions=0))
 print('PASS four conditional octic alternatives; no marked class selected')
if __name__=='__main__':main()
