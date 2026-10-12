from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import runpy,json,gzip,sys
import sympy as S
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory386/integral-history/changed_tag_v1.py').read_text();s=s[:s.index("if __name__=='__main__':")].replace('integer(7),integer(29)','integer(13),integer(51)').replace('integer(29))','integer(51))');ns={'__file__':__file__};exec(s,ns)
rows=[]
for state in (4,5,6,7,12,15,20,31):
 cur=state;stack=[];steps=[]
 for n in range(2):
  vals,audit=ns['evaluate'](Q(cur));out=int(ns['ordinary'](vals[ns['final']]));N=cur.bit_length()-1;bits=[(cur>>j)&1 for j in range(N)];prod0=[1,1,0,0,1];prod1=[1,0,1];outbits=bits[2:]+(prod0 if bits[0]==0 else prod1);want=2**len(outbits)+sum(a*2**j for j,a in enumerate(outbits));assert out==want
  stack.append((N,bits[1]));steps.append({'input':cur,'output':out,'old_length':N,'discarded_bit':bits[1],'audit':audit});cur=out
 final=cur
 for N,b in reversed(stack):
  plen=cur.bit_length()-1-N+2;first=0 if plen==5 else 1 if plen==3 else None;assert first is not None
  tail=cur%2**(N-2);cur=2**N+4*tail+2*b+first
 assert cur==state;rows.append({'input':state,'two_step_output':final,'retained_inverse_stack':stack,'inverse':cur,'steps':steps})
seams=[]
for cur in(Q(63,4),Q(16),Q(65,4),Q(79,4),Q(20),Q(81,4)):
 vals,audit=ns['evaluate'](cur);seams.append({'input':str(cur),'integer_domain':cur.denominator==1,'floor_quarter':str(vals[ns['quot']]),'floor_log2':str(vals[ns['length']]),'digit':str(vals[ns['digit']]),'audit':audit})
# Literal source-tag encoding into actual initialized native machine and first failed transition.
V=runpy.run_path('campaign-code/theory384/integral-history/source376_validator_v1.py');M=json.load(open('campaign-code/theory384/integral-history/validator-m1-rule1-input-v1.json'))['machine'];tr=V['transition'](M,'S:p',['0','E',0]);assert tr['rule']==1 and tr['control']=='A:p|0' and tr['symbol'][0]=='1'
native_defect={'source_state':4,'binary_word':[0,0],'native_encoding':{'control':'S:p','head':0,'work_bits':[0,0],'history_frontier':4,'marks':[]},'literal_native_step':tr,'tag_next':rows[0]['steps'][0]['output'],'encoded_tag_next_control':'S:p','first_mismatch':'Literal native step enters A:p|0 and changes first bit without deletion; encoded tag target is S:p with changed marker length and deleted prefix. This natural direct encoding is injective on states but does not intertwine one step. A multi-instruction compiler/simulation with time change remains required.'}
# Exact old-position tie control from source recurrence, now two prefixes with same clipped state.
s0=Path('campaign-code/theory383/integral-history/source_controls_v1.py').read_text();n0={'__file__':__file__};exec(s0[:s0.index('\nws=')],n0);schedule=n0['schedule'];p4=(3,-1,-1,-1);p5=p4+(-1,);assert [schedule(w)[-1]['I']-schedule(w)[-1]['O']for w in(p4,p5)]==[-4,-5];hist=[{'prefix':w,'trajectory':schedule(w),'continued':schedule(w+(3,3)),'old_position1_accepted':1 in schedule(w+(3,3))[-1]['accepted']}for w in(p4,p5)];assert [r['old_position1_accepted']for r in hist]==[True,False]
# Strictly new HSI quotient and affine-only scalar invariant despite I^2=id.
X,Y,T=S.symbols('X Y T');sub={X:T*T,Y:T};pols=[S.Integer(1),S.Integer(2),X,Y,Y**2,X+Y,X*Y,X**2,Y**4];pairs=[(a,b)for a,b in product(pols,repeat=2)if S.expand(a.subs(sub)-b.subs(sub))==0];checks=0
for a,b in pairs:
 for c,d in pairs:
  for f,g in [(a+c,b+d),(a*c,b*d)]:assert S.expand(f.subs(sub)-g.subs(sub))==0;checks+=1
 for n in range(5):assert S.expand((a**n).subs(sub)-(b**n).subs(sub))==0;checks+=1
u,v=S.symbols('u v');op=lambda a,b:a-b+2;I=lambda a:op(1,a);assert S.expand(I(I(u))-u)==0
# Every S-tree remains affine with integral coefficients; explicit changed complete finite chain for I^2.
chain=[{'expression':'S(1,u)','value':'3-u','domain':'all real u'},{'expression':'S(1,S(1,u))','value':'u','domain':'all real u'}]
# Native chain shadow of augmented history preserves all addressed loops, but commutator kernel survives.
sys.path.insert(0,'apoly');import theory348_integral as C
loops=[C.coordinate_inclusion(1,{(i,):1})for i in(0,1)];word=[1,2,-1,-2];chainshadow={}
for g in word:chainshadow=C.add((chainshadow,1),(loops[abs(g)-1],1 if g>0 else -1))
assert not chainshadow
out={'schema':'Theory387TagHSIFold-v1','tag':{'productions':{'0':'11001','1':'101'},'deletion':2,'node_count':len(ns['nodes']),'signature':['pow','principal_log'],'nodes':[{'id':i,'op':n[0],'args':n[1:]}for i,n in enumerate(ns['nodes'])],'root':ns['final'],'two_step_rows':rows,'seam_audits':seams,'inverse':'Retain old marker length N and discarded second bit at each step; production length5 or3 identifies first bit. Source principal branch Arg(-1)=pi is retained.','native_encoding_probe':native_defect},'retained_old_position':hist,'hsi':{'quotient':'N[X,Y] ->N[T], X->T^2,Y->T','new_relation':'X=Y^2','constant_reflection':'Nonconstant positive-coefficient polynomials map nonconstant; every constant class reflected.','operation_checks':checks,'marked_infinity_guard':'Large exponential algebra retains polynomial part and infinity flag; nonconstant exponents cannot become constants under this quotient.','localization':'Inject into rational function fieldQ(T), reject zero denominators; no Log/inverse primitive is inferred in large HSI itself.'},'scalar_generator':{'M':'x-y','f':'x+1','inverse':'y-1','c':1,'domain':'R, bijective affine f','S':'x-y+2','M_axioms':'M(x,0)=x;M(x,x)=0;M(x,M(y,z))=x-y+z=M(z,M(y,x))','complete_I_II_chain':chain,'new_invariant':'Induction on tree: each S-term over variables andc=1 is affine with integer coefficients. Therefore multiplicationxy, expx andlogx on any open domain cannot be represented. This admissible pair even satisfiesI(I(x))=x, showing that control alone cannot ensure EML completeness.','original_exp_Log_EML_claim_refuted':False},'fold_higher_bridge':{'actual_history_word':word,'native_original_X3_chain_image':[],'kernel_nontrivial':'The reduced commutator remains nonidentity in free history while its actual addressed1chain iszero. Retaining full free word gives an inverse for the augmented tag history; projecting to originalX3 loses it.','chain_map':'Graph free loops map to originalcoordinate loops axes0,1, respecting endpoints and additive chain boundary.','higher_filler_comparison':'Actual signed F7/geometricF3 act on originalcubical chain data and do not recover the forgotten free word. Root nonfree Schur cancellation further separates metric section from chain section.','new_semantic_native_compiler_map':False},'automatic_promotions':0}
(D/'tag-hsi-fold-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=str).encode(),mtime=0));print('changedtag2step',len(rows),'nodes',len(ns['nodes']),'HSI',checks,'oldtie accepted',True,False)
