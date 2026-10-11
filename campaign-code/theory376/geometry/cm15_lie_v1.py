"""Actual integral su(H) bracket saturation for conductor-annihilating depth."""
from sage.all import *
import json,pathlib,hashlib,datetime,itertools
P=pathlib.Path(__file__).resolve().parent
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):p=P/n;assert not p.exists();p.write_bytes(canon(x)+b'\n')
src=pathlib.Path('/home/ogi-agent/github/openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections/04-theta.tex')
write('CM15-commutator-question-source-seal-v1.json',dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question='Can actual local splitting ratios be annihilated on explicitly computed commutators without knowing their values?',proposal='Compute the saturated integral su(diag(2,2,3-2t)) Lie lattice and the index of its bracket span; use convergent logarithm and effective commutator lifting, retaining good-prime perfectness and source splitting imports.',source=pin(src),literal_lines=src.read_text().splitlines()[539:691],written_query=pin(P/'cm15-commutator-query-v1.json'),actual_phase_values_claimed=False,constructor_executed=False,automatic_promotions=0))
E=CyclotomicField(15);z=E.gen();t=z+1/z;H=diagonal_matrix(E,[2,2,3-2*t]);ep=[z**i for i in range(8)]
def dagger(X):return X.apply_map(lambda a:a.conjugate()).transpose()
def flat(X):return vector(QQ,sum([a.list()for a in X.list()],[]))
def unflat(v):return matrix(E,3,3,[sum(v[8*j+k]*ep[k]for k in range(8))for j in range(9)])
cols=[]
for j in range(72):
 v=vector(QQ,72);v[j]=1;X=unflat(v);cols.append(list(flat(dagger(X)*H+H*X))+X.trace().list())
A=matrix(ZZ,cols).transpose();ker=A.right_kernel();Lb=ker.basis_matrix().transpose();assert Lb.ncols()==32
assert all(x in ZZ for x in Lb.list());assert A*Lb==0
_,piv=Lb.transpose().rref(),Lb.transpose().pivots();inv=Lb.matrix_from_rows(piv).inverse()
basis=[unflat(Lb.column(i))for i in range(32)];brackets=[]
for i,j in itertools.combinations(range(32),2):
 v=flat(basis[i]*basis[j]-basis[j]*basis[i]);w=inv*vector(QQ,[v[k]for k in piv]);assert Lb*w==v and all(a in ZZ for a in w);brackets.append(list(w))
B=matrix(ZZ,brackets).transpose();assert B.rank()==32
S,U,V=B.smith_form();diag=[abs(S[i,i])for i in range(32)];assert all(d>0 for d in diag);e=max(diag);assert all(e%d==0 for d in diag)
# B R = e I gives a fully explicit integral bracket certificate.
R=V[:,:32]*diagonal_matrix(ZZ,[e//d for d in [S[i,i]for i in range(32)]])*U;assert B*R==e*identity_matrix(ZZ,32)
old=json.loads(pathlib.Path('campaign-code/theory375/geometry/CM15-numerical-matrix-level-and-phase-guard-v1.json').read_text());N=ZZ(old['sufficient_OE_matrix_congruence']);bad=set(ZZ(N).prime_divisors()+ZZ(e).prime_divisors()+ZZ(E.discriminant()).prime_divisors()+ZZ(abs(H.det().norm())).prime_divisors()+[2,3]);bounds=[];newN=ZZ(1)
for p in sorted(bad):
 c=ZZ(e).valuation(p);n=max(N.valuation(p),c+4,4 if p==2 else 2);m=2*n+c+2;newN*=p**m;bounds.append(dict(prime=int(p),bracket_c=int(c),old_depth=int(N.valuation(p)),log_depth=int(n),safe_commutator_depth=int(m)))
def mj(M):return [[str(x)for x in r]for r in M.rows()]
write('CM15-integral-Lie-bracket-saturation-v1.json',dict(schema='Theory376CM15IntegralLieBracketSaturation-v1',source_first=pin(P/'CM15-commutator-question-source-seal-v1.json'),field='Q(zeta15)',field_discriminant=str(E.discriminant()),Hermitian_diagonal=[str(H[i,i])for i in range(3)],norm_H_determinant=str(H.det().norm()),ambient_integer_rank=72,Lie_rank=32,constraint_matrix=mj(A),saturated_Lie_basis=mj(Lb),pivot_rows=list(map(int,piv)),bracket_pairs=[list(p)for p in itertools.combinations(range(32),2)],bracket_matrix=mj(B),Smith_diagonal=list(map(str,diag)),bracket_exponent=str(e),bracket_saturation_certificate=mj(R),identity_checked='bracket_matrix * certificate = exponent * I32',old_OE_matrix_level=str(N),local_safe_bounds=bounds,candidate_global_level=str(newN),candidate_global_factorization=str(factor(newN)),authority='Exact computational Lie-lattice and bracket certificate; group-level analytic commutator/splitting comparison separately proved or left guarded.',actual_phase_values_computed=False,actual_same_surface_H1_maps=False,ordered_surface_period=False,all12_exceptional_cycles_pending=True,automatic_promotions=0,native_ports=0))
print(json.dumps(dict(status='PASS-LIE-BRACKET',rank=32,bracket_exponent=str(e),Smith_diagonal=list(map(str,diag)),local_bounds=bounds,candidate_level=str(newN))))
