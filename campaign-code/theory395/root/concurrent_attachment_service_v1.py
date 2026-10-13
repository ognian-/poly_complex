"""Strict separately callable integral transfer on the named recorder square."""
from pathlib import Path
import json,sys,hashlib
from sage.all import QQ,matrix,vector
R=Path(__file__).resolve().parents[3]
INPUT_SORT='Theory395ConcurrentAttachmentInput'
OUTPUT_SORT='Theory395ConcurrentAttachmentWitness'
RECEIVER='actual-recorder-square-0-0-with-declared-word-power'
def need(x,why):
 if not x:raise ValueError(why)
def enc(A):return [[str(x)for x in row]for row in A.rows()]
def execute(z):
 need(type(z)is dict and set(z)=={'schema','receiver','winding','coefficients'},'exact four input fields required')
 need(z['schema']==INPUT_SORT+'-v1' and z['receiver']==RECEIVER,'named actual square and declared changed attachment required')
 need(z['coefficients']=='Z','integral receiver required; no silent coefficient cast')
 m=z['winding'];need(type(m)is int and -64<=m<=64,'exact integer winding in[-64,64] required')
 p=R/'campaign-code/theory395/root/experiments/concurrent-attachment-transfer-v1.json';raw=p.read_bytes();x=json.loads(raw)
 need(x['schema']=='Theory395ConcurrentAttachmentTransfer-v1'and x['source_states']['product_square']==[0,0],'named receiver fixture required')
 B=matrix(QQ,x['input_differential']);i=matrix(QQ,x['inclusion']);q=matrix(QQ,x['projection']);h=matrix(QQ,x['homotopy'])
 w=vector(QQ,[0,0,0,0,1,1,-1,-1,0]);delta=matrix(QQ,9);delta[:,8]=(m*w).column();d=B+delta;eff=q*delta*i
 need(d*d==0 and h*delta==delta*h==0 and q*i==matrix.identity(QQ,3),'finite source side conditions')
 need(d*i==i*eff and q*d==eff*q and d*h+h*d==matrix.identity(QQ,9)-i*q,'exact retained integral strong retract')
 need(all(A.denominator()==1 for A in [i,q,h,d,eff]),'integral lattice retained')
 base=[('a',1),('b',1),('c',-1),('d',-1)]
 word=(base if m>=0 else [(a,-s)for a,s in reversed(base)])*abs(m)
 v=[int(a=='c')for a,s in word]
 cup=(sum(v[a]*v[b]for a in range(len(v))for b in range(a+1,len(v)))+sum(v[a]for a,(e,s)in enumerate(word)if s<0))%2
 if m%2==0:need(cup==(m//2)%2,'actual word diagonal versus independent Bockstein parity')
 return dict(schema=OUTPUT_SORT+'-v1',automatic_promotions=0,native_composable=False,authority='separately-callable-exact-integral-source-checker',receiver=RECEIVER,winding=m,coefficients='Z',original_square_attachment=(m==1),declared_signed_word=word,differential=enc(d),inclusion=enc(i),projection=enc(q),homotopy=enc(h),effective_differential=enc(eff),second_order_term_zero=True,H1='Z'if m==0 else '0'if abs(m)==1 else 'Z/'+str(abs(m)),H2='Z'if m==0 else '0',nonzero_F2_loop_cocycle=(m%2==0),F2_loop_square=cup if m%2==0 else None,fixture=dict(path=str(p.relative_to(R)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),guards=['Onlym1 is the original square; other word powers are declared changed CW attachments.','Integral transfer retains the loop andface. Rational contraction and naive scaled cubical cup are not substituted.','Source normal-faceG4/cyclicG5, full85/95 attachments, physical state and primitive original single-recorder2cell are not established.'])
def unique(pairs):
 z={}
 for k,v in pairs:need(k not in z,'duplicate JSON key');z[k]=v
 return z
def main():
 try:
  raw=sys.stdin.read(65537);need(len(raw)<=65536,'input size exceeds65536 characters')
  print(json.dumps(execute(json.loads(raw,object_pairs_hook=unique)),sort_keys=True))
 except (ValueError,TypeError,KeyError)as e:
  print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0)));return 2
 return 0
if __name__=='__main__':sys.exit(main())
