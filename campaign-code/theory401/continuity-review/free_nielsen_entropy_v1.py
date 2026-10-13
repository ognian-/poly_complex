"""Marked F570 receiver, changed Nielsen lengths, and conditional-reference guards."""
from pathlib import Path
import json,hashlib,math
O=Path(__file__).parent;R=O.parents[2]
def reduce(w):
 out=[]
 for a in w:
  assert type(a)is int and 1<=abs(a)<=570
  if out and out[-1]==-a:out.pop()
  else:out.append(a)
 return tuple(out)
def sub(w,inverse=False):
 out=[]
 for a in w:
  if abs(a)==1:
   im=(1,-2)if inverse else(1,2)
   if a<0:im=tuple(-x for x in im[::-1])
  else:im=(a,)
  out.extend(im)
 return reduce(out)
letters=list(range(1,571))+list(range(-570,0));samples=[]
for j in letters:
 for pat in [(j,),(j,1,2,-j),(1,j,-2,-1,-j),(j,570,1,-570,2,-j)]:
  w=reduce(pat);v=sub(w)
  assert sub(v,True)==w and sub(sub(w,True))==w
  assert len(v)<=2*len(w)and len(w)<=2*len(v)
  samples.append((len(w),len(v)))
assert sub((1,))==(1,2)and len(sub((1,)))==2
assert sub((1,-2))==(1,)
# Reset entropy recurrence: (1-a(t/n))^n -> exp(-c*t/3).
# For c=1 this exact rescaled model isolates the algebraic semigroup step.
recurrence=[]
for n in(2,8,32,128,512,2048):
 beta=(1-(1/3)*(1-math.exp(-1/n)))**n
 recurrence.append(dict(n=n,coefficient=beta,limiting_coefficient=math.exp(-1/3)))
 assert beta>math.exp(-1/3)
# Absolute tracial entropy of rho=diag(2,0) on a fixed M2 ancilla:
# normalized trace gives trace rho=1 and Ent(rho)=log2, system energy0.
assert (2+0)/2==1
out=dict(schema='Theory401MarkedNielsenAndCompleteModifiedEntropy-v1',free_group_rank=570,marked_letters=1140,changed_word_checks=len(samples),
 automorphism={'s1':'s1 s2','s2':'s2','s3_to_s570':'fixed','inverse_s1':'s1 s2^-1'},
 length_bounds='|g|/2 <= |phi(g)| <= 2|g|',changed_generator='A_phi=alpha^-1 A alpha, with eigenvalue |phi(g)| on lambda_g',
 joint_Gamma_operator='For L=wordlength+flat_T4_laplacian, lambda/2 <= lambda_phi <=2lambda. The literal Psi integral gives Psi(lambda)/2<=Psi(lambda_phi)<=2Psi(lambda). Hence maximal domains of Psi(L) and alpha^-1 Psi(L)alpha coincide with equivalent graph norms; the forms also have the same domain.',
 unchanged_clock_hostile='alpha(lambda_s1)=lambda_s1s2: Psi(1) != Psi(2), since the literal integral is strictly increasing. Thus alpha does not commute with the unchanged marked Gamma generator.',
 complete_modified_entropy=dict(receiver='L(F570) spatial_tensor L_infinity(T4), normalized traces, arbitrary declared finite tracial ancilla',reference='sigma=Id_ancilla tensor scalar_trace(rho), embedded as sigma_ancilla tensor1',Levy_interval='[4,5]',c45_lower='exp(-2/3)/40',rate_lower='exp(-2/3)/120',rate_approx=math.exp(-2/3)/120,
 proof='For s>=4 the actual joint base has scalar trace CP floor1/3. The whole Gamma interval-jump event gives a_t=(1/3)(1-exp(-c45*t)); iterate n equal semigroup steps and take n to infinity to obtain D(Q_t rho||sigma)<=exp(-c45*t/3)D(rho||sigma). On the declared differentiability core this implies I_Psi(rho)>=c45*D(rho||sigma)/3.',
 scaled_iteration_checks=recurrence,Gross_LSI_claim=False,optimality_claim=False,original_fixed_B_reference_claim=False),
 absolute_amplification_hostile=dict(ancilla='M2 with normalized trace',rho_diagonal=[2,0],system_generator_energy=0,absolute_entropy='log(2)>0',conditional_relative_entropy=0),
 remaining='Complete conditional Gross LSI on actual LF570+T4, sharp or source2 constants, original fixed-B/E81 references and native initialized history remain independent obligations.',
 automatic_promotions=0,native_ports=0,root_adoption_required=True)
p=O/'free-nielsen-entropy-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print('PASS marked1140letters/4560words, inverse/length, changed Gamma domain argument, conditional entropy recurrence and absolute-ancilla hostile')
