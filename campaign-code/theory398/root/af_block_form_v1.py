"""Actual congruence block filtration and changed form spectral data."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json
D=Path(__file__).parent;R=D.parents[2]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def prime(n):return n>1 and all(n%d for d in range(2,int(n**.5)+1))
def main():
 rows=[];N=0
 for p in [n for n in range(3,52,2)if prime(n)]:
  order=p*(p*p-1);m=0
  while 6**m<order:m+=1
  prev=N;N+=m;mu=F(46*6**(N-1)-6,5);low=F(26*6**prev-6,5)
  rows.append(dict(prime=p,group_order=order,block_copies=m,previous_end=prev,end=N,block_eigenvalue=str(mu),first_original_eigenvalue=str(low),maximum_form_ratio=str(mu/low),block_multiplicity=419004*(36**N-36**prev)))
 assert [(x['block_copies'],x['end'])for x in rows[:3]]==[(2,2),(3,5),(4,9)]
 j=dict(schema='Theory398ActualAFBlockForm-v1',automatic_promotions=0,inputs=[pin('campaign-code/theory397/root/faithful-af-action-v1.json'),pin('campaign-code/theory396/root/shifted-af-zeta-derivation-v1.md')],rows=rows,
 actual_receiver='Original nine-component PF base with labelled uniform six-copy tails; block ends are cumulative padding lengths of consecutive odd-prime SL2 regular actions.',
 generator='Keep original base eigenvalue4 and kernel. For each j replace all original b_n,t_n for N_(j-1)<=n<N_j by mu_j=t_(N_j-1).',
 exact_domain_result='E_original<=E_block; strict D(E_block) subset D(E_original), because block lengths and mu_j/b_Nprevious are unbounded.',
 heat_result='Both heat traces finite for t>0. Changed block trace has liminf t²H_block(t)=0 and positive limsup, whereas original log-periodic coefficient has positive lower bound.',
 zeta_domain='Absolute convergence Re(s)>2, divergence of positive real sum at s=2; no meromorphic continuation or Gamma identity outside this domain inferred.',
 action='Actual faithful F2 action commutes with every block-end expectation; PF state, modular localization and relative base gauge are retained. It does not commute with original interior expectations.',
 changed_amenable_receiver='c0(F2) tensor A with beta_h(f)(g)=alpha_h(f(h^-1g)); proper central translation supplies exact amenability witness delta_g. This AF algebra is nonunital, with no invariant state; original A is one moving corner and embeds equivariantly only as constants in the multiplier algebra.',
 original_invariant_state_no_retraction='No equivariant unital positive retraction from the new multiplier center l-infinity(F2) to original A can preserve the invariant PF state: composition would be invariant mean on F2.',
 native_composition=False,whole_parent_closed=False)
 (D/'af-block-form-v1.json').write_text(json.dumps(j,sort_keys=True,indent=2)+'\n');print('PASS15 congruence blocks; exact coarsened eigenvalues and dimensions; first ends2,5,9')
if __name__=='__main__':main()
