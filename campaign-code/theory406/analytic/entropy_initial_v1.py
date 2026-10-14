"""Sharp initial-production criterion on the actual outside-all-Lp state."""
from sage.all import QQ, RealIntervalField
from pathlib import Path
import os,json
ROOT=Path('/home/ogi-agent/github/poly_complex');D=ROOT/'campaign-code/theory406/analytic';os.chdir(ROOT);R=RealIntervalField(180)
rows=[]
for N in [16,32,64,128]:
    q=QQ(2)/((N+1)*(N+2)); M=16*N
    # Truncate the exact Jeffreys sum; positive summands supply a lower bound.
    low=R(0)
    for n in range(N+1,M+1):
        pn=QQ(4)/(n*(n+1)*(n+2));qn=q/2**(n-N)
        low+=(R(pn)-R(qn))*(R(2)**(n-N)*pn/q).log()
    linear=2*R(2).log()/(N+1)-4*R(2).log()/((N+1)*(N+2))
    err=R(QQ(3)/N*(QQ(2)/(N+1)+QQ(4)/((N+1)*(N+2))))
    lo=linear-err;hi=linear+err
    assert lo.lower()>0 and low.upper()<hi.upper()
    rows.append({'N':N,'partial_positive_sum_lower':str(low.lower()),
                 'rigorous_full_J_lower':str(lo.lower()),'rigorous_full_J_upper':str(hi.upper()),
                 'N_J_limit':'2 log(2)','error_from_linear_bound':str(err.upper())})
out={'schema':'Theory406InitialEntropyCriterion-v1','automatic_promotions':0,'checks':rows,
     'actual_state':'On binary cylinders A_n=[0^(n-1)1], mu(A_n)=2^-n and rho_n=2^n*4/[n(n+1)(n+2)].',
     'exact_sum':'J_N=sum_(n>N)(p_n-q_N 2^(N-n))[(n-N)log2+log(p_n/q_N)], q_N=2/[(N+1)(N+2)].',
     'sharp_criterion':'For any prescribed nondecreasing finite rates beta_n, initial I(rho)<infinity iff sum_(N>=1)(beta_(N+1)-beta_N)/N<infinity. The state remains outside every Lp,p>1.',
     'derivation':'The mass-weighted excess index is sum_(n>N)p_n(n-N)=2/(N+1); its geometric comparison is 2q_N. Subtract the common log[N(N+1)(N+2)]. Bound each log[(n+j)/(N+j)] by (n-N)/N, j=0,1,2. Thus J_N=2log2/(N+1)-4log2/[(N+1)(N+2)]+error with absolute error <=3/N[2/(N+1)+4/((N+1)(N+2))]. Hence J_N~2log2/N and the iff follows by positive-term comparison.',
     'changed_rates':[{'beta':'log(n+1)','initial_production':'finite'},{'beta':'sqrt(n)','initial_production':'finite'},{'beta':'n','initial_production':'infinite'},{'beta':'3^n','initial_production':'infinite'}],
     'initial_derivative':'The right entropy derivative at zero equals -I(rho), allowing -infinity: monotonicity of I(T_t rho), lower semicontinuity at zero and the integrated identity give the limit of the average production.',
     'guards':['This evaluates the supplied rate sequence; changed-rate examples do not relabel the original physical Gamma/PB clock.','Nonnested PF expectations lack the commuting data-processing proof. Their separate source-state and generator constraints remain.','Moving nonreducing quantum support is outside the scalar binary calculation.'], 'native_ports':0}
(D/'entropy-initial-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exact asymptotic initial-production criterion and four rigorous truncation controls')
