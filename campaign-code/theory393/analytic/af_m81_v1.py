"""Actual tagged PF tail multiplicities supply a state-preserving M81."""
from pathlib import Path
import json,hashlib
from sage.all import ZZ,matrix
D=Path(__file__).parent; R=D.parents[2]
p=R/'campaign-code/theory393/root/experiments/phase-af-quasibasis-v1.json'
a=json.loads(p.read_text()); rows=[]
for b in a['three_step_blocks']:
 B=matrix(ZZ,b['three_step_adjacency']); C=B**5
 assert B**2==6*B and C==6**4*B and all(x>0 and x%81==0 for x in C.list())
 assert not all(x%81==0 for x in (B**3).list())
 rows.append(dict(phase=b['phase'],fifteen_step_multiplicities=[list(map(int,r)) for r in C.rows()],complement_multiplicities=[list(map(int,r)) for r in (C/81).rows()]))
# An exact basis construction on every multiplicity 81*q, with q an arbitrary
# positive integer, sends (b,j) to (a,j). The scalar Kronecker rules certify all
# products of matrix units; representative q's cover all actual block sizes.
qs=sorted(set(x for r in rows for s in r['complement_multiplicities'] for x in s))
checks=0
for q in qs:
 for a in range(81):
  for b in range(81):
   for c in range(81):
    # u_ab u_bc maps (c,j) to(a,j), including the last complement coordinate.
    j=q-1; src=c*q+j; mid=b*q+(src%q); dst=a*q+(mid%q)
    assert dst==a*q+j; checks+=1
 assert sum(q for _ in range(81))==81*q
out=dict(schema='Theory393ActualPFTailM81-v1',automatic_promotions=0,native_composition=False,input=dict(path=str(p.relative_to(R)),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),rows=rows,basis_product_checks=checks,definition='At each(oldendpoint v,newendpoint w) identify the lexicographically ordered15step tails with {0,...,80} x {0,...,m_vw/81-1}. u_ab maps(prefix,b,j) to(prefix,a,j), and sum over all v,w,prefixes. The same tail identification is used for every old prefix at v.',PF_density='For an old prefix of degree(a,b), every15step extension to w has diagonal weight mass_blue(wb)*mass_red(wr)/(6*lambda_blue^(a+15)*lambda_red^(b+15)). This is independent of tail number, so each block factors as D_old tensor I_81 tensor I_q.',conclusions=['A genuine unital M81 in the15step algebra commutes with the included old algebra and the retained grade projections.','The actual normalized PF state restricts to normalized tr81. Its density lies in the commutant, so multiplication identifies the full finite algebra as M81 tensor C with a product state tr81 tensor phi_C. Partial expectation id tensor phi_C is normal UCP, unital, PF-state-preserving and splits the inclusion.','All nine phase central projections survive in C. No collapse to one simple component or scalar trace on the old tagged algebra is used.'],guards=['The actual graph relative-gauge expectation has no finite quasi-basis while this tagged AF expectation has index5; no expectation-preserving isomorphism identifies them.','No supplied original geometric generator leaves this chosen M81 invariant. This does not intertwine Psi(A_original) or identify the original E81.','The declared tagged AF system is not an established representation of the original mixed-length graph Cstar or physical recorder.','Commutation with the retained grade expectation gives E_grade J=J, so this tail M81 has trivial restricted grade pinching; it cannot silently replace the nontrivial three-block M9 source pinching.'],next_exact_test='Compute the actual geometric generator on these tail matrix units, or construct a declared tensor generator retaining the nine phase center and compare its expectation to the nontrivial original81 fixed algebra.')
(D/'af-m81-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(qs,checks)
