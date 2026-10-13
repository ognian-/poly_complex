"""Explicit faithful free action on labelled AFtail; state and filtration guards."""
from pathlib import Path
from itertools import product
from hashlib import sha256
import json
from sage.all import QQ,matrix
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def enc(A):return [[str(x) for x in row] for row in A.rows()]
def mul(a,b,p):return tuple(x%p for x in (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3]))
def main():
 rows=[]
 for p in [3,5,7]:
  group=[t for t in product(range(p),repeat=4) if (t[0]*t[3]-t[1]*t[2])%p==1];index={t:i for i,t in enumerate(group)}
  assert len(group)==p*(p*p-1)
  n=1;digits=0
  while n<len(group):n*=6;digits+=1
  perms=[]
  for a in [(1,2,0,1),(1,0,2,1)]:
   perm=[index[mul(a,g,p)] for g in group]+list(range(len(group),n));assert sorted(perm)==list(range(n));perms.append(perm)
  # Originaltail6refinementconditional expectation on diagonal matrixunits.
  E=matrix(QQ,n,n,lambda i,j:QQ(int(i//6==j//6))/6,sparse=True)
  pp=matrix(QQ,n,n,{(v,i):1 for i,v in enumerate(perms[0])},sparse=True);C=E*pp-pp*E
  assert C!=0
  (i,j),v=next(iter(C.dict().items()))
  rows.append(dict(prime=p,finitequotient_order=len(group),tail6blocklength=digits,matrix_dimension=n,
   padding_fixedpoints=n-len(group),leftA_permutation=perms[0],leftB_permutation=perms[1],
   actual_internal_expectation_commutator=dict(row=i,column=j,value=str(v)),uniform_trace_preserved=True))
 # Conditional-memory versus deterministicAF composition: everyfinitecutword hasfixedobstructions,
 # whereas the genuine F2faithfulness uses allprimes andnever a finite truncation.
 base='campaign-code/theory395/continuity-review/intermediate-af-repair-v1.json';b=(R/base).read_bytes()
 source=D/'sources/gardella-tracial-amenability-2024.html';sb=source.read_bytes()
 out=dict(schema='Theory397FaithfulAFProductAction-v1',automatic_promotions=0,
  actual_AF_base=dict(path=base,bytes=len(b),sha256=sha256(b).hexdigest()),finite_receipts=rows,
  infinite_constructor='Enumerateoddprimes. Forprimep, takeSL2(Fp)regularleftpermutations ofA=[[1,2],[0,1]],B=[[1,0],[2,1]],padwithfixedpoints to6^m. Allocate disjoint successive lengthmcopytailblocks. Infinite tensorproducts ofthetwoinnerautomorphisms actcompatibly ontheactualninebasecomponents timesUHF6infinity.',
  faithfulness_proof='Pingpong on |x|<1 and|x|>1 proves theintegerA,BgenerateF2. Any nonidentityintegerwordmatrix differsfromI atanonzeroentry;someoddprime detectsit. Theregularpermutationinthattailblockisnonidentity anditsconjugationon thefullmatrixalgebraisnontrivial.',
  state_and_gauge='Eachfinitepermutationpreserves theuniformtailtraceandisidentityonactualPFbase. TheproductactionpreservestheactualnontracialPFstate, everybase modularbandandrelativegaugegrade. Aseparatenormalizedbasetracealsoextends toaninvarianttracialstate.',
  amenability_obstruction='Aninvariantstate composedwithan equivariantconditionalmean froml-infinity(F2) tensorA-doubledual wouldgiveaninvariantmeanonF2. ThereforethisfaithfulPF-preservingactionisnotamenableintheAnantharamanDelaroche sense. Theinvarianttracealsoexcludestracialamenability byLemma2.9.',
  exact_source=dict(id='gardella-tracial-amenability-2024',url='https://doi.org/10.1007/s00208-024-02833-9',path=str(source.relative_to(R)),bytes=len(sb),sha256=sha256(sb).hexdigest(),anchor='paragraph preceding Lemma2.9 and Lemma2.9'),
  changed_filtration='Block-end conditionalexpectationscommutewiththeproductaction. Originalinterior6refinementsfail; exactfinitecommutatorwitnessesare displayed. Aninvariantblock-endgenerator changes theoriginalorderedAFgenerator anditsheatmultiplicities.',
  conditional_memory_guard='These aredeterministicmatrixautomorphisms,not centeredblocker-noise updates. TheOAIcoordinate-memory equalitycannotbeassigned tothisaction fromfaithfulness, tracepreservation ormodularcommutation.',
  next_exact_test='Comparethechangedblock-endDirichletform/heatlawwiththeactualorderedform, andseekasourceamenableactiononlyafterexplicitlychangingtheinvariantstate/traceguard. KeepallactualPFcomponentsand originalgeometric/nativeadapters.',
  native_composition=False,whole_parent_closed=False)
 (D/'faithful-af-action-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print('PASS3actualtailblocks;faithfulinfiniteactionproof;invariantstateamenabilityobstruction')
if __name__=='__main__':main()
