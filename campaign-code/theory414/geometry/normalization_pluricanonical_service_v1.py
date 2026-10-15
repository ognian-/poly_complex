"""Bounded exact canonical-section bases on the actual Theory414 normalization."""
import json,sys
SCHEMA='Theory414NormalizationPluricanonicalRequest-v1'
RECEIVER='same-W-actual-smooth-normalization-a2'
def reject(msg):return dict(schema='Theory414NormalizationPluricanonicalResponse-v1',status='guard-rejected',reason=msg,automatic_promotions=0,native_composable=False)
def d3(n):return [[a,b]for b in range(3)for a in range(n//3+1)if 3*a+5*b<=n]
def elliptic(n):return [[a,b]for b in range(2)for a in range(n//2+1)if 2*a+3*b<=n]
def run(req):
 if type(req)is not dict or set(req)!={'schema','receiver','m','basis_budget'}:return reject('Exact schema,receiver,m,basis_budget keys required')
 if req['schema']!=SCHEMA or req['receiver']!=RECEIVER:return reject('Only the actual smooth same-W normalization is supported; ambient Ext and other covers reject')
 m,budget=req['m'],req['basis_budget']
 if type(m)is not int or not 1<=m<=40:return reject('m must be an integer in1..40')
 if type(budget)is not int or not 1<=budget<=100000:return reject('basis_budget must be an integer in1..100000')
 evenD=d3(9*m);evenE=elliptic(m);oddD=d3(9*m-3);oddE=elliptic(m-1)
 count=len(evenD)*len(evenE)+len(oddD)*len(oddE)
 if count>budget:return reject('Exact basis exceeds supplied budget')
 assert count==(10 if m==1 else 18*m*(m-1)+6)
 return dict(schema='Theory414NormalizationPluricanonicalResponse-v1',status='checked',receiver=RECEIVER,m=m,h0=count,untwisted_component=dict(D3_monomials_t_w=evenD,Eomega_monomials_X_Y=evenE,dimension=len(evenD)*len(evenE),canonical_deck_eigenvalue=(-1)**m),L_inverse_component=dict(D3_monomials_t_w=oddD,Eomega_monomials_X_Y=oddE,dimension=len(oddD)*len(oddE),canonical_deck_eigenvalue=(-1)**(m+1)),interpretation='Tensor-product monomial bases relative to K_D3=6infinity,L_D3=3infinity,L_E=O; components come from pi_*O_N=O plus L^-1; the actual canonical deck character includes (-1)^m from the ramification generator.',authority='Exact finite basis on the proved actual normalization; no ambient Ext or semiregularity claim',automatic_promotions=0,native_composable=False)
def pairs(xs):
 d={}
 for k,v in xs:
  if k in d:raise ValueError('Duplicate JSON key')
  d[k]=v
 return d
if __name__=='__main__':
 try:
  if len(sys.argv)>2:raise ValueError('One request file or stdin only')
  f=open(sys.argv[1],'rb')if len(sys.argv)==2 else sys.stdin.buffer;b=f.read(4097)
  if len(b)>4096:raise ValueError('Request exceeds4096bytes')
  req=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('Nonfinite JSON')));out=run(req)
 except(ValueError,TypeError,UnicodeError,OSError)as e:out=reject(str(e))
 print(json.dumps(out,sort_keys=True))
