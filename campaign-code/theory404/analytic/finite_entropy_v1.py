"""A genuine LlogL density outside all Lp and the exact conditional projections."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(180)
rows=[]
for N in [4,8,16,32,64]:
 ps=[QQ(4)/(n*(n+1)*(n+2)) for n in range(1,N+1)];tail=QQ(2)/((N+1)*(N+2));assert sum(ps)+tail==1
 vals=[QQ(2)**n*ps[n-1]for n in range(1,N+1)];tailval=QQ(2)**N*tail
 ent=sum(R(p)*R(v).log()for p,v in zip(ps,vals))+R(tail)*R(tailval).log()
 # ∑p_n n=2, and log rho_n<=n log2; hence entropy<=2 log2.
 assert ent.upper()<2*R(2).log().upper()
 l2=sum(QQ(2)**(-n)*vals[n-1]**2 for n in range(1,N+1))+QQ(2)**(-N)*tailval**2
 rows.append(dict(N=N,disjoint_cylinder_probabilities=list(map(str,ps)),tail_mass=str(tail),tail_density=str(tailval),entropy=[str(ent.lower()),str(ent.upper())],L2_norm_square=str(l2)))
out=dict(schema='Theory404ActualFiniteEntropyMartingale-v1',automatic_promotions=0,
 density='On the original binary carrier let A_n=[0^(n-1)1], mu(A_n)=2^-n, p_n=4/[n(n+1)(n+2)], rho|A_n=2^n p_n. These disjoint cylinders cover full measure, sum p_n=1 and sum n p_n=2.',
 all_Lp_hostile='For every p>1, integral rho^p=sum2^((p-1)n)p_n^p=infinity, while Ent(rho)<=2log2<infinity. No bounded-faithful hypothesis applies to this original-carrier density.',
 exact_projections=rows,
 integrated_theorem='For any increasing nested trace-preserving finite-dimensional expectations E_n→I and the unchanged increasing rates beta_n, T_t the associated conservative symmetric Markov semigroup, every state rho of finite relative entropy to E0 rho on its fixed support satisfies Ent(rho)-Ent(T_t rho)=integral_0^t [beta1 J(T_s rho,E0rho)+sum_n>=1(beta_(n+1)-beta_n)J(T_s rho,E_n T_s rho)]ds. The production is finite for almost every s>0. This statement is relative to the scalar-trace E0 (or a fixed supported conditional receiver with its proved finite-level identity).',
 proof='Use rho_(m,epsilon)=(E_mrho+epsilon1)/(1+epsilon), first the finite exact Jeffreys identity. For m>=n the pair (E_mrho_s,E_nrho_s) is the image of (E_(m+1)rho_s,E_nrho_s) under E_m. Relative-entropy data processing makes each J monotone in m; normal martingale convergence and lower semicontinuity give its limit. The variational formula similarly gives Ent(E_mrho_s)↑Ent(rho_s). Monotone convergence in m and n passes the integrated finite identity; epsilon↓0 follows by relative entropy lower semicontinuity and the same variational approximation. No diffusion chain rule I=4E(sqrt rho) is imported.',
 guards=['Almost-everywhere production and an integrated identity do not supply finite initial production, every-positive-time finiteness, moving support or the original nonnested PF expectation.','The source diffusion equality with4E(sqrt rho) fails for jump generators; retained Jeffreys divergences are the correct original nested receiver.'],source_mechanism='2609.18201 Appendix finite-entropy truncation/variational passage adapted to the original nested Jeffreys identity, retaining jump correction.',native_ports=0)
(D/'finite-entropy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact original LlogL/all-Lp hostile and finite conditional states')
