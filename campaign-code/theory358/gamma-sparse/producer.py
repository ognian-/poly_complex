"""Actual finite ancillary deck channels on sparse matrices plus symbolic identity.

The identity denotes the literal81n-dimensional identity, not a limit object.
No dense81n identity is constructed. Nativecoefficients areexactQ insideC.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import json,hashlib
SCHEMA='Theory358SparseAncillaInput-v1'
G=tuple(product(range(3),repeat=4))
def index(v):return sum(a*3**(3-i) for i,a in enumerate(v))
def vertex_translation(vertex,shift):return index(tuple((a+b)%3 for a,b in zip(G[vertex],shift)))
def canonical(d):return {key:F(value) for key,value in d.items() if value}
@dataclass
class SparsePlusIdentity:
 n:int
 scalar:F
 entries:dict
 def __post_init__(self):
  if type(self.n) is not int or self.n<1:raise ValueError('positivefinite ancillaryinteger')
  self.scalar=F(self.scalar);self.entries=canonical(self.entries)
  if any(not(0<=r<81*self.n and 0<=c<81*self.n) for r,c in self.entries):raise ValueError('literalnativeM81tensorMn address')
 @property
 def dimension(self):return 81*self.n
 def scaled(self,q):return SparsePlusIdentity(self.n,self.scalar*q,{k:v*q for k,v in self.entries.items()})
 def plus(self,other):
  if self.n!=other.n:raise ValueError('sameactualancillaryreceiver required')
  d=dict(self.entries)
  for k,v in other.entries.items():d[k]=d.get(k,F(0))+v
  return SparsePlusIdentity(self.n,self.scalar+other.scalar,d)
 def multiply(self,other):
  if self.n!=other.n:raise ValueError('sameactualancillaryreceiver required')
  d={k:self.scalar*v for k,v in other.entries.items()}
  for k,v in self.entries.items():d[k]=d.get(k,F(0))+other.scalar*v
  rows={}
  for (r,c),v in other.entries.items():rows.setdefault(r,[]).append((c,v))
  for (r,k),a in self.entries.items():
   for c,b in rows.get(k,[]):d[r,c]=d.get((r,c),F(0))+a*b
  return SparsePlusIdentity(self.n,self.scalar*other.scalar,d)
 def expectation(self):
  d={}
  for shift in G:
   for (r,c),v in self.entries.items():
    rv,ra=divmod(r,self.n);cv,ca=divmod(c,self.n)
    key=(self.n*vertex_translation(rv,shift)+ra,self.n*vertex_translation(cv,shift)+ca)
    d[key]=d.get(key,F(0))+v/F(81)
  return SparsePlusIdentity(self.n,self.scalar,d)
 def trace(self,normalized=True):
  t=self.scalar*81*self.n+sum((v for (r,c),v in self.entries.items() if r==c),F(0))
  return t/F(81*self.n) if normalized else t
 def entry(self,r,c):
  if type(r) is not int or type(c) is not int or not 0<=r<81*self.n or not 0<=c<81*self.n:raise ValueError('actualfinite address range')
  return self.entries.get((r,c),F(0))+(self.scalar if r==c else F(0))
 def packet(self):
  return {'n':self.n,'dimension':81*self.n,'identity_scalar':str(self.scalar),'identity_stored_as_scalar':True,'sparse_entries':[{'row':r,'column':c,'value':str(v)} for (r,c),v in sorted(self.entries.items())],'normalized_trace':str(self.trace()),'stored_nonzero_sparse_entries':len(self.entries),'dense_identity_allocated':False}


def fixture(n=257):
 return {'schema':SCHEMA,'n':n,'epsilon':'249/500','gram_vectors':[[{'vertex':0,'ancilla':0,'value':'1'},{'vertex':1,'ancilla':1,'value':'1'}]],'channel_weight':'1/3','clock_time':'1/2','evaluation_pairs':[[0,0,1,1],[0,0,0,0],[2,0,2,0]],'automatic_promotions':0,'source_card_cast':False}

def rational(raw):
 if type(raw) is not str or len(raw)>128:raise ValueError('literalbounded rational string required')
 q=F(raw)
 if str(q)!=raw or max(abs(q.numerator).bit_length(),q.denominator.bit_length())>256:raise ValueError('canonical bounded exactrational required')
 return q

def receive_packet(packet):
 if type(packet) is not dict or set(packet)!=set(fixture()):raise ValueError('literalnative sparseancilla packet fields')
 if packet['schema']!=SCHEMA or type(packet['automatic_promotions']) is not int or packet['automatic_promotions']!=0 or packet['source_card_cast'] is not False:raise ValueError('nativeauthority/sourcecast guard')
 n=packet['n']
 if type(n) is not int or n<1 or n.bit_length()>256:raise ValueError('positivefinite ancillaryinteger withinnative256bitport')
 eps,q=rational(packet['epsilon']),rational(packet['channel_weight'])
 u=rational(packet['clock_time'])
 if u<0:raise ValueError('nonnegativeactualGamma clocktime required')
 verify_clock_sources()
 if eps<=0:raise ValueError('faithfulpositive scalar required')
 if not 0<=q<=1:raise ValueError('convexchannelweight in[0,1]')
 vectors=packet['gram_vectors']
 if type(vectors) is not list or not 1<=len(vectors)<=4:raise ValueError('one..fouractualGram vectors required')
 entries={};literal_vectors=[]
 def address(v,a):
  if type(v) is not int or type(a) is not int or not 0<=v<81 or not 0<=a<n:raise ValueError('actualn*vertex+ancilla address guard')
  return n*v+a
 for vector in vectors:
  if type(vector) is not list or not 1<=len(vector)<=8:raise ValueError('one..eightliteral supportentries perGram vector')
  parsed={}
  for row in vector:
   if type(row) is not dict or set(row)!={'vertex','ancilla','value'}:raise ValueError('literalGram supportrow required')
   a=address(row['vertex'],row['ancilla']);c=rational(row['value'])
   if not c or a in parsed:raise ValueError('distinctnonzeroGram supportentry')
   parsed[a]=c
  literal_vectors.append(parsed)
  for r,a in parsed.items():
   for c,b in parsed.items():entries[r,c]=entries.get((r,c),F(0))+a*b
 P=SparsePlusIdentity(n,F(0),entries);A=SparsePlusIdentity(n,eps,entries)
 EA=A.expectation();E2=EA.expectation();assert E2==EA
 assert A.trace()==EA.trace()
 Z=A.trace();rho=A.scaled(1/Z);erho=EA.scaled(1/Z);channel=rho.scaled(q).plus(erho.scaled(1-q));assert channel.trace()==1 and channel.expectation()==erho
 evaluations=[]
 if type(packet['evaluation_pairs']) is not list or len(packet['evaluation_pairs'])>16:raise ValueError('finiteactualevaluationpairs required')
 for pair in packet['evaluation_pairs']:
  if type(pair) is not list or len(pair)!=4:raise ValueError('actualrow/column vertex/ancilla pair')
  r=address(*pair[:2]);c=address(*pair[2:]);evaluations.append({'pair':pair,'native_row_address':r,'native_column_address':c,'rho':str(rho.entry(r,c)),'E_rho':str(erho.entry(r,c)),'channel':str(channel.entry(r,c))})
 # Productsuse sparse supportandtwoidentity scalars, notNallocation.
 square=rho.multiply(rho);commutator=rho.multiply(erho).plus(erho.multiply(rho).scaled(-1))
 unital=SparsePlusIdentity(n,F(1),{});assert unital.expectation()==unital
 witness=vectors==fixture(n)['gram_vectors']
 spectral={}
 if witness:
  EP=P.expectation();assert P.multiply(P)==P.scaled(2)
  assert EP.multiply(EP)==EP.scaled(F(2,81))
  assert P.multiply(EP)==P.scaled(F(2,81)) and EP.multiply(P)==P.scaled(F(2,81))
  assert not commutator.entries and not commutator.scalar
  spectral={'actual_entangled_witness':True,'Gram_rank':1,'Gram_nonzero_eigenvalue':'2','E_Gram_rank':81,'E_Gram_nonzero_eigenvalue':'2/81','ambient_dimension':81*n,'orthogonal_translated_vectors':81,'density_normalizer':str(eps+F(2,81*n)),
   'channel_unnormalized_eigenvalues':[{'value':str(eps+2*q+F(2,81)*(1-q)),'multiplicity':1},{'value':str(eps+F(2,81)*(1-q)),'multiplicity':80},{'value':str(eps),'multiplicity':81*n-81}],
   'E_density_unnormalized_eigenvalues':[{'value':str(eps+F(2,81)),'multiplicity':81},{'value':str(eps),'multiplicity':81*n-81}],
   'relative_entropy_closed_form':'[f(epsilon+2q+2(1-q)/81)+80f(epsilon+2(1-q)/81)-81f(epsilon+2/81)]/(81*n*epsilon+2), f(x)=x*log(x)',
   'entropy_authority':'written exacteigenvalue/blockproof; numericprobes separate','global_best_CL_rate_claim':False}
 return {'accepted':True,'input_sort':'Theory358SparseAncillaInput','output_sort':'Theory358SparseAncillaConstruction','mode':'all-finite-symbolic-identity-native-deck','n':n,'actual_address':'n*vertex+ancilla','epsilon':str(eps),'channel_weight':str(q),'clock_time':str(u),'density':rho.packet(),'expected_density':erho.packet(),'channel_density':channel.packet(),'density_square':square.packet(),'commutator_with_expectation':commutator.packet(),'evaluations':evaluations,'trace_normalization':'Tr/(81*n)','normalizer':str(Z),'expectation_idempotent':True,'expectation_unital':True,'probability_trace_preserved':True,'positive_Gram_plus_identity':'epsilon>0 andactualsum v vT','complete_positivity_authority':'explicit81unitaryconjugations; allfinitecomplexmatrixproof written separately, nativecoefficientsQreal','spectral_witness':spectral,'scalar_refresh_is_actual_gamma_clock':False,'actual_Gamma_clock':actual_clock_construction(n,eps,u,P,rho,erho,Z,witness),'dense_identity_allocated':False,'infinite_or_solid_extension':False,'global_entropy_optimality':False,'automatic_promotions':0,'source_card_cast':False}


def verify_clock_sources():
 root=Path(__file__).resolve().parents[3]
 pins=json.loads((Path(__file__).resolve().parent/'source-pins.json').read_text())['pins']
 for row in pins:
  if hashlib.sha256((root/row['path']).read_bytes()).hexdigest()!=row['sha256']:raise ValueError('actualGamma source dependency changed')

def kernel_coefficients(vertex):
 """Actualfinite Fourierweight sum, coefficients of1,e1,e2,e3,e4."""
 h=sum(a!=0 for a in G[vertex]);out=[]
 for s in range(5):
  total=sum(comb(h,j)*comb(4-h,s-j)*(-1)**j*2**(s-j) for j in range(s+1) if j<=h and 0<=s-j<=4-h)
  out.append(F(total,81))
 return tuple(out)

def actual_clock_construction(n,eps,u,P,rho,erho,Z,witness):
 # Eachcoefficient block is an actualsparsematrix, not only a multiplicity.
 blocks=[SparsePlusIdentity(n,eps/Z if s==0 else F(0),{}) for s in range(5)]
 for vertex,shift in enumerate(G):
  moved={}
  for (r,c),v in P.entries.items():
   rv,ra=divmod(r,n);cv,ca=divmod(c,n)
   moved[n*vertex_translation(rv,shift)+ra,n*vertex_translation(cv,shift)+ca]=v/Z
  A=SparsePlusIdentity(n,F(0),moved)
  for s,coefficient in enumerate(kernel_coefficients(vertex)):
   blocks[s]=blocks[s].plus(A.scaled(coefficient))
 assert blocks[0].trace()==1 and blocks[0].expectation()==erho
 assert all(b.trace()==0 and b.expectation()==SparsePlusIdentity(n,F(0),{}) for b in blocks[1:])
 # Actualsymbolic square ofTu(rho) via 15quadraticmonomials, noNidentity.
 squares={}
 for i,a in enumerate(blocks):
  for j,b in enumerate(blocks):
   monomial=tuple(sorted(x for x in (i,j) if x))
   term=a.multiply(b)
   squares[monomial]=squares.get(monomial,SparsePlusIdentity(n,F(0),{})).plus(term)
 rates=[{'s':s,'lambda':3*s,'multiplier':'1' if s==0 else 'exp(-('+str(u)+')*Psi('+str(3*s)+'))'} for s in range(5)]
 laws=[]
 for vertex in range(81):laws.append({'vertex':vertex,'group_element':list(G[vertex]),'Hamming_weight':sum(a!=0 for a in G[vertex]),'probability_coefficients':list(map(str,kernel_coefficients(vertex)))})
 out={'clock':'actual353normalizedGamma-Psi0=0;negative-Laplace','time':str(u),'symbolic_multiplier_basis':rates,'Psi_definition':'(1/2)integral0infinity exp(-x)log(1+3*a/(4*x^2))dx','probability_orbit':laws,'normalization_coefficients':['1','0','0','0','0'],'matrix_coefficient_blocks':[{'multiplier_index':i,'matrix':b.packet()} for i,b in enumerate(blocks)],'square_coefficient_blocks':[{'multiplier_indices':list(monomial),'matrix':b.packet()} for monomial,b in sorted(squares.items())],'E_Tu_density_equals_E_density_coefficientwise':True,'normalized_trace_equals1_coefficientwise':True,'positive_law_authority':'p_u(g)=integralordinaryC3^4heat(g,t)mu_u(dt);actualpositive353law/354proof sourcepremise','scalar_refresh_comparison':'u>0 hasdistinct e1/e2 sincePsi3<Psi6, sorefresh qI+(1-q)E isnot thisclock;u0identityonly','dense_identity_allocated':False}
 if witness:
  # OrthogonalactualGram orbit:81distinctrankonevectors, normsquared2.
  for b in blocks:assert not rho.multiply(b).plus(b.multiply(rho).scaled(-1)).entries
  out['actual_clock_spectral_witness']={'all81orbiteigenvalues':'[epsilon+2*p_u(g)]/Z,oneperg;complement epsilon/Z repeated81*n-81','Hamming_shell_multiplicities':[1,8,24,32,16],'relative_entropy':'[sum_(h=0..4)N_h*f(epsilon+2*p_h(u))-81*f(epsilon+2/81)]/(81*n*epsilon+2),f(x)=xlogx','original_clock_used':True,'allfinite_n_ge2':'sameactual81rankorbit;ancillaryidentityremainssymbolic','global_entropy_optimality':False}
 return out
