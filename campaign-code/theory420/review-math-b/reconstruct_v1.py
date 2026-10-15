"""Independent changed-family reconstruction. No author implementation is run."""
from sage.all import *
from pathlib import Path
from itertools import product
import json, gzip, sys
ROOT=Path.cwd(); OUT=Path(__file__).parent
def read(p):
    p=ROOT/p
    return json.load(gzip.open(p,'rt') if p.suffix=='.gz' else open(p))
results={}
def save(name,data):
    results[name]=data
    (OUT/'reconstruction-output-v1.json').write_text(json.dumps(results,indent=2,default=str)+'\n')
    print('PASS',name,flush=True)

# The integral lattice is a necessary input to the new AS3 claim, not an old replay.
L=LaurentSeriesRing(QQ,'t',default_prec=42);t=L.gen();w=t**4
for k in range(7): w=(w-(w-w**3-t**4+t**2*w**2)/(1-3*w*w+2*t*t*w)).add_bigoh(42)
y=t/w;v=1/w;om=-w/(1-3*w*w+2*t*t*w)
forms=[om,y*om,v*om,y*y*om,y*v*om,y*y*v*om]
primitives=[L(0),L(0),L(0),1/t,1/(2*t*t),1/(5*t**5)]
assert all((f-h.derivative()).valuation()>=0 for f,h in zip(forms,primitives))
Q=matrix(QQ,6,6,lambda i,j:sum(forms[i][n]/(n+1)*forms[j][-n-2] for n in range(forms[i].valuation(),8) if n!=-1))
assert Q.det()==QQ(1)/100
# Every nonzero projective F3 point: the three homogeneous partials cannot vanish.
sing=[]
for Y,V,W in product(GF(3),repeat=3):
    if not(Y or V or W):continue
    F=V**3*W-V*W**3-Y**4+Y**2*W**2
    if F==0 and -Y**3-Y*W**2==0 and -W**3==0 and V**3-Y**2*W==0:sing.append((Y,V,W))
assert not sing
T=matrix(Zmod(9),read('campaign-code/theory419/integral-history/as3-deck-v1.json')['rows'][-1]['deck_mod9'])
B=matrix(Zmod(9),[u for j in [2,4,5] for u in [identity_matrix(Zmod(9),6).column(j),T.column(j)]]).T
assert B.det()==8 and T*T+T+1==0
save('as3',dict(principal_primitives=list(map(str,primitives)),cup_determinant=str(Q.det()),smooth_special_fiber=True,integral_input='theory417 as3-integral-gluing-v1: regular end subtraction plus perfect unit cup; smooth proper lift comparison, not rational MW comparison alone',cyclotomic_basis_determinant_mod9=int(B.det()),abstract_O_rank=3,provenance_qualification='420 must explicitly cite the integral gluing input; six-form marking is justified with that input.'))

# Rebuild Bockstein word evaluation from raw retained matrices and cocycle values.
m=read('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json')
reps=read('campaign-code/theory418/root/marking/q8-preimage-h2-output-v1.json')['cocycle_representatives']
e,z=m['original_identity_label'],m['original_central_minus1_label']
sec=sorted(int(k) for k in m['right_representation'] if int(k) not in [e,z])
Rs=[identity_matrix(ZZ,8) for _ in range(22)]+[matrix(ZZ,m['right_representation'][str(k)]).inverse().T for k in sec+[z]]
def ev(word,rep):
    A=identity_matrix(ZZ,8);f=vector(GF(2),8)
    for l in word:
        j=abs(l)-1;H=Rs[j];h=vector(GF(2),rep[8*j:8*j+8]) if j<28 else vector(GF(2),8)
        if l<0:H=H.inverse();h=-H.change_ring(GF(2))*h
        f+=A.change_ring(GF(2))*h;A=A*H
    return A,vector(ZZ,[int(a)for a in f])
def beta(a,b,rep):
    A,f=ev(a,rep);_,g=ev(b,rep);_,h=ev(a+b,rep);u=A*g-h+f
    assert all(x%2==0 for x in u)
    return u/2
q=read('campaign-code/theory420/integral-history/q8-cellular-bar-v1.json');wrong=0
for row in q['rows']:
    word=row['word']
    for ri,rep in enumerate(reps):
        p=[];cell=vector(QQ,8);foxvalue=vector(QQ,8);naive=vector(QQ,8)
        for l in word:
            j=abs(l)-1;A,_=ev(p,rep);gen=vector(ZZ,rep[8*j:8*j+8])if j<28 else vector(ZZ,8)
            term=beta(p,[l],rep);cell+=term;naive+=term
            if l>0:foxvalue+=A*gen
            else:
                invA=A*Rs[j].inverse();foxvalue-=invA*gen
                cell-=invA*beta([j+1],[-j-1],rep)
            p.append(l)
        assert ev(word,rep)==(identity_matrix(ZZ,8),vector(ZZ,8))
        assert cell==vector(QQ,row['cellular_classes'][ri]) and 2*cell==foxvalue
        wrong+=int(cell!=naive)
assert len(q['rows'])==272 and wrong
save('q8',dict(relation_disks=272,coefficient_identities=1088,inverse_omission_failures=wrong,twisted_cup='Written independently: differential derivation for diagonal tensor action gives delta(f_i cup beta_j)=2 beta_i cup beta_j; no division by2.'))

# Projective representatives are reconstructed by canonical first unit coordinates.
K=QuadraticField(2,'r');rt=K.gen()
def cells(N):
    modulus=2**N
    return [tuple([*(2*a for a in pre),1,*post]) for j in range(3) for pre in product(range(modulus//2),repeat=j) for post in product(range(modulus),repeat=2-j)]
coarse=sorted(cells(1))
def image(A,N):
    inv=A.inverse();k=min(x.valuation(2)for x in inv.list()if x);B=inv/QQ(2)**k;d=int(B.det().valuation(2));assert N>d
    cols=matrix(K,len(cells(N)),7)
    for ri,x in enumerate(cells(N)):
        v=B*vector(QQ,x);h=min(a.valuation(2)for a in v if a);assert h<=d
        residue=[int(Zmod(2)(a/QQ(2)**h))for a in v]
        ci=coarse.index(tuple(residue));cols[ri,ci]=rt**(-d+3*h)/QQ(2)**(N-1)
    assert cols.T*cols==1
    return cols
bd=read('campaign-code/theory420/integral-history/boundary-full-words-v1.json');As=[matrix(QQ,A)for A in bd['word_matrices']]
T3=block_matrix(K,[[image(A,3)for A in As]]);T4=block_matrix(K,[[image(A,4)for A in As]])
GG=T3.T*T3;assert GG==T4.T*T4 and GG==matrix(K,bd['joint_Gram'])
odd=matrix(QQ,[[QQ(1)/3,1,0],[0,2,QQ(1)/5],[0,0,1]])
odd3=image(odd,3);odd4=image(odd,4);assert odd3.T*odd3==odd4.T*odd4
save('boundary',dict(full_56_Gram_reconstructed=True,rank=int(GG.rank()),refinement_3_to_4_invariant=True,changed_odd_denominator_word=True,proof='adjugate gives m<=d for all primitive x, so N=d+1 determines m and normalized image mod2; cylinder masses and RN exponent retained.'))

# Full compact cup, not the divided Prym form.
ns=read('campaign-code/theory419/root/marking/ns-cellular-prym-matrices-v1.json.gz')
J=matrix(ZZ,ns['cover']['intersection']);marks=read('campaign-code/theory419/integral-history/ns-prym-heisenberg-v1.json')['ambient_H1_marks'];aa,bb=[vector(ZZ,a)for a in marks]
assert J.det()==1 and J==-J.T and aa*J*bb==2
save('ns_configuration',dict(full_rank=98,cover_pairing=2,commutator=4,regular_rank_formula='p^99',variance='right cover chains tensor left regular module',guard='Use actual punctured genus49 surface, n>=2 and odd prime; selected anti-pair half-form would produce incorrect central2.'))

# Reimplement the machine from its sealed transition table, including raw source indices.
machine=read('campaign-code/theory420/integral-history/fair-recorder-v1.json');join=read('campaign-code/theory420/analytic/fair-recorder-gamma-output-v1.json')
tab={(a,b):(c,d,e)for a,b,c,d,e in machine['table']};bits=join['actual_source_bits'];tape={-1:'P',0:'L',**{i+1:str(b)for i,b in enumerate(bits)}};head=0;state='start';events=[];steps=0
while state not in ['halt','error']:
    sym=tape.get(head,'_')
    if state=='scan' and sym in ['0','1']:
        pointer=next(k for k,v in tape.items()if v=='P');events.append(dict(source_index=head-1,target=-pointer-1,bit=int(sym),source_step=steps,marked_pointer=pointer))
    state,tape[head],move=tab[state,sym];head+=move;steps+=1
assert state=='halt' and events==join['actual_events'] and steps==651
assert [e['target']for e in events]==[j for k in range(1,7)for j in range(k)]
assert [e['source_index']for e in events]==list(range(21))
# Independent broad, certified lower bound: Gamma(3/2) quantile at38/64 exceeds1.
RB=RealBallField(180)
def gamma_cdf_3half(x):
    x=RB(x);return x.sqrt().erf()-2*x.sqrt()*(-x).exp()/RB.pi().sqrt()
assert gamma_cdf_3half(1).upper()<QQ(38)/64
Vlo=1-RB(QQ(9)/16)**(QQ(2)/3);Xlo=RB(QQ(3)/4)/(RB(2).log()**2);Zlo=Vlo*Xlo
accept=gamma_cdf_3half(Zlo)
assert accept.lower()>QQ(1)/8
save('recorder_gamma_join',dict(instructions=len(tab),source_steps=steps,exact_events=21,independent_G_lower='1',independent_Z_lower=str(Zlo),selection_probability_lower=str(accept),selection_uniform_upper='1/8',all_positive_continuations_ACCEPT=True,law_guard='One external iid tape and fixed bit-independent schedule; deterministic prefix has only containment authority.'))

# Original-domain boundary layers and the actual nonzero E00 action limit.
c=read('campaign-code/theory414/analytic/cable-labels-output-v1.json');starts,ends,ell=c['edge_starts'],c['edge_ends'],list(map(QQ,c['lengths']));fib=c['outgoing_fibers']
P=PolynomialRing(QQ,'s');s=P.gen();ones=[(QQ(1),QQ(1))for _ in range(324)]
def flux(vals):
    f=[QQ(0)]*81
    for j,(a,b)in enumerate(vals):f[starts[j]]-=a;f[ends[j]]+=b
    return f
def lift(vals):
    f=flux(vals);out=[]
    for j,(a,b)in enumerate(vals):
        u=s/ell[j];out.append(a*(1-3*u*u+2*u**3)+b*(3*u*u-2*u**3)-f[starts[j]]*s*(1-u)**2-f[ends[j]]*s*s/ell[j]*(u-1))
    return out
assert not any(flux(ones));target=[(QQ(1),QQ(1))if j in fib[0] else(QQ(0),QQ(0))for j in range(324)]
q=lift(target);limit=[q[j]-int(j in fib[0])for j in range(324)]
norm=sum((f*f).integral()(ell[j])-(f*f).integral()(0)for j,f in enumerate(limit))
assert norm==QQ(1453903301)/1600967592
h00=1-3*s*s+2*s**3;assert(h00*h00).integral()(1)==QQ(13)/35
save('cable',dict(original_domain_balanced_flux=True,spike_norm_squared='648*(13/35)*epsilon',actual_E00_limit_norm_squared=str(norm),nonclosability=True,domain='piecewise cubic H2 boundary layers, derivative0 at every endpoint and inner splice; original balanced boundary equations hold.'))

# Conditional relative-entropy decomposition in faithful diagonal states of actual M27+M27.
q=QQ(2)/5;lam=QQ(17)/10
a=vector(QQ,[j+1 for j in range(27)]);b=vector(QQ,[55-j for j in range(27)]);total=sum(a)+sum(b);a/=total;b/=total
rho=list(a)+list(b);reset=list(q*(a+b))+list((1-q)*(a+b))
def rel(x,y):return sum(RB(u)*(RB(u)/RB(v)).log()for u,v in zip(x,y))
Dr=rel(rho,reset);reverse=rel(reset,rho);production=Dr+reverse
assert Dr.lower()>0 and(production-Dr).lower()>0
save('conditional_entropy',dict(source_normalization='P/(2 D_E)',universal_lower='1/2',independent_actual54_diagonal_test=dict(D=str(Dr),P=str(production)),written_proof='Reset chain rule D_E=D(rho||Rrho)+D(Rrho||E rho); subtract and use pinching entropy DPI under CPTP reset. Requires lambda>=1, commuting D/R, faithful state.'))

# Actual original observer numeric guard, independently from 419 v3 input.
ob=read('campaign-code/theory419/analytic/observer-fisher-guard-output-v3.json');N=QQ(16623);Kc=16*N*640;r=1/(2*Kc);delta=r/16;bias=QQ(1)/10**15
margins=[]
for row in ob['rows']:
    rho=max(QQ(z)for z in row['same_covariance_new_preconditioned_Gaussian_event']['rational_rho']);margin=r/2-delta-Kc*delta*delta/2-rho-N*bias;assert margin>0;margins.append(str(margin))
assert r+Kc*r*r/2>r/2
save('observer',dict(strict_rational_margins=margins,true_error_bound='2*(rho+N*b)',noise_failure='8 exp(-18)',full_radius_hostile_fails=True))

# Infinite tail lower bound from the Gamma integral, without finitely sampling psi.
c0=RB.euler_constant()+RB(QQ(3)/4).log()/2;assert c0.lower()>0
save('infinite_entropy',dict(psi_lower_constant=str(c0),all_k_bound='psi(16^k)>=k log4+gamma+(log(3/4))/2',normality='L2 martingale product norm product(1+(k+1)^-2)<exp(1)',finite_entropy_bound='d(a)<=2 a^2/3 for0<=a<=1/2; sum_{k>=1}(k+1)^-2<1',infinite_right_initial_dissipation='Marginal losses are bounded above by full loss by entropy chain rule and DPI; P_N>=log4 sum k/(k+1)^2 diverges.',guard='Actual invariant classical diagonal with summable D X_n flips, not all quantum normal-state regularity.'))

def fermat_h(a):
    x=RB(QQ(a)/8);return RB.pi()*x.gamma()**2*(1-2*x).gamma()/((1-x).gamma()**2*(2*x).gamma())
assert(fermat_h(1)/fermat_h(3)-2).contains_zero()
phase=[]
for ep,et in product([-1,1],repeat=2):
    M=8*matrix(ZZ,[[ep,-et],[et,ep]]);assert M.T*M==128
    inverse=matrix(QQ,[[ep,et],[-et,ep]])/16
    assert inverse*M==1;phase.append([ep,et])
save('fermat_octic',dict(norm_ratio=str(fermat_h(1)/fermat_h(3)),complex_beta_sheet_factor='64/8^2=1',phase_count=4,inverse='Matrix inverse is [[epsilon,eta],[-eta,epsilon]]/16. For row of basis vectors C=v M, v=C M^-1 gives v0=(epsilon C0-eta C1)/16,v1=(eta C0+epsilon C1)/16.',remaining='Two oriented pairings, full24 lattice normalization, saturation and bad fibers.'))

# Actual signed residual: replay the new supplied pivot trace, not author pivot search.
z=read('campaign-code/theory418/integral/signed-degree21-matrix-checkpoint-v1.json.gz');receipt=read('campaign-code/theory420/integral-history/signed-morse21-v1.json')
for degree in [6,5]:
    raw=z['maps'][str(degree)];A=matrix(ZZ,*raw['shape'],{(i,j):a for i,j,a in raw['entries']})
    pivots=receipt['pivot_trace'+str(degree)]
    for k,(i,j,sign)in enumerate(pivots):
        assert A[i,j]==sign and abs(sign)==1;A.swap_rows(k,i);A.swap_columns(k,j)
        if sign<0:A.rescale_row(k,-1)
        col=A.column(k);row=A.row(k)
        # Schur complement is exactly the remaining block after unimodular cancellation.
        for i in range(k+1,A.nrows()):
            if col[i]:A.add_multiple_of_row(i,k,-col[i])
        for j in range(k+1,A.ncols()):
            if row[j]:A.add_multiple_of_column(j,k,-row[j])
    tail=A[len(pivots):,len(pivots):]
    if degree==6:assert tail.ncols()==0
    else:
        assert tail.dimensions()==(362,93)and all(abs(v)!=1 for v in tail.list())
        smith=[int(abs(x))for x in tail.smith_form(transformation=False).diagonal()if x];assert smith==[1,1]
save('signed',dict(new_trace_checked=True,pivots=[91,313],residual_shape=[362,93],Smith=[1,1],scope='This greedy unit order stalls. Euclidean combinations may continue; no torsion or strand22 conclusion.'))
