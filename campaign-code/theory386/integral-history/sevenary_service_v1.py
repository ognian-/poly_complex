from pathlib import Path
import runpy,json,sys,argparse,signal,hashlib
D=Path(__file__).resolve().parent;S=runpy.run_path(str(D/'sevenary_sparse_v1.py'))
def execute(z):
 if type(z)is not dict or set(z)!={'schema','power','axes','vertex','characters'}or z['schema']!='SevenaryDescentInput-v1':raise ValueError('ExactSevenaryDescentInput-v1')
 m,I,v,chars=[z[k]for k in('power','axes','vertex','characters')]
 if type(m)is not int or not 1<=m<=3 or type(I)is not list or len(I)>3 or any(type(i)is not int or not 0<=i<4 for i in I)or I!=sorted(set(I)):raise ValueError('power1..3 andsortedaxesdegree<=3')
 if type(v)is not list or len(v)!=4 or any(type(a)is not int or not 0<=a<=2 for a in v):raise ValueError('actualsubdivisionvertex0..2')
 if type(chars)is not list or len(chars)!=7 or any(type(ch)is not list or len(ch)!=4 or any(type(a)is not int or a not in(-1,1)for a in ch)for ch in chars):raise ValueError('Sevenliteralrankonecharacters')
 def project(p):
  out={}
  for cs,a in p.items():
   cc=[]
   for(w,J),ch in zip(cs,chars):
    for i,t in enumerate(w):a*=ch[i]**(t//3)
    cc.append((tuple(t%3 for t in w),J))
   S['acc'](out,tuple(cc),a)
  return out
 def boundary(p):
  out={}
  for cs,a in p.items():
   before=0
   for j,((w,J),ch)in enumerate(zip(cs,chars)):
    for pos,i in enumerate(J):
     K=J[:pos]+J[pos+1:];b=list(w);b[i]=(b[i]+1)%3;sg=(-1)**(before+pos)
     S['acc'](out,cs[:j]+((tuple(b),K),)+cs[j+1:],a*sg*(ch[i]if w[i]==2 else 1));S['acc'](out,cs[:j]+((w,K),)+cs[j+1:],-a*sg)
    before+=len(J)
  return out
 c=(tuple(v),tuple(I));u=project(S['defect'](7,c,m));f=project(S['F'](7,c,m));lhs=boundary(f)
 for face,a in S['bd'](c).items():
  for cs,b in project(S['F'](7,face,m)).items():S['acc'](lhs,cs,-a*b)
 assert lhs==u
 src=[]
 for i in range(4):
  x=1
  for ch in chars:x*=ch[i]
  src.append(x**m);w=list(v);w[i]+=3;assert project(S['F'](7,(tuple(w),tuple(I)),m))=={cs:src[-1]*a for cs,a in f.items()}
 return dict(schema='SevenaryDescentResult-v1',status='checked',power=m,axes=I,vertex=v,characters=chars,source_character=src,defect_terms=len(u),filler_terms=len(f),nonzero=bool(u),defect_sha256=hashlib.sha256(json.dumps(S['encode'](u),sort_keys=True).encode()).hexdigest(),filler=S['encode'](f),chain_identity=True,all4_deck_equivariance_checks=True,coefficient_rule='Source(prodchi_i)^m;mergetargetcharactersbeforelowercomparison/diagonalinsertion',integral_quotient_contraction=False,automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args();signal.signal(signal.SIGALRM,lambda*a:(_ for _ in()).throw(TimeoutError('180seconds')));signal.alarm(180)
 try:
  f=Path(a.input)
  if f.stat().st_size>5000:raise ValueError('5000bytebound')
  print(json.dumps(execute(json.loads(f.read_text()))));sys.exit(0)
 except TimeoutError as e:print(json.dumps(dict(status='bounded-resource-stop',reason=str(e))));sys.exit(3)
 except(ValueError,KeyError,TypeError,OSError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));sys.exit(2)
