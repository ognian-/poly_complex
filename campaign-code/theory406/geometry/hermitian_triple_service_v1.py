"""Exact bounded geometric-two-torsion checker for actual Hermitian deck triples."""
import json,sys,pathlib,hashlib
HERE=pathlib.Path(__file__).resolve().parent
RECEIVER='J7-F729-to-E3-via-Mhalf-deck'
EVIDENCE_SHA256='b5ffef030661fb0e2e78843c5fb1bf20fb910a478d0be9cff2ba7d16f77dfd36'
def rank2(A):
 A=[r[:]for r in A];rank=0
 for col in range(len(A[0])):
  piv=next((i for i in range(rank,len(A))if A[i][col]),None)
  if piv is None:continue
  A[rank],A[piv]=A[piv],A[rank]
  for i in range(len(A)):
   if i!=rank and A[i][col]:A[i]=[x^y for x,y in zip(A[i],A[rank])]
  rank+=1
 return rank
def run(obj):
 if not isinstance(obj,dict)or set(obj)!={'receiver','shifts'}:raise ValueError('exact keys receiver,shifts required')
 if obj['receiver']!=RECEIVER:raise ValueError('wrong receiver: actual baseF729 J7 and fixed Mhalf required')
 ss=obj['shifts']
 if not isinstance(ss,list)or len(ss)!=3 or any(type(x)is not int or not 0<=x<=6 for x in ss)or len(set(ss))!=3:raise ValueError('three distinct literal integer shifts in0..6 required')
 p=HERE/'Hermitian-all2-output-v1.json';raw=p.read_bytes()
 if hashlib.sha256(raw).hexdigest()!=EVIDENCE_SHA256:raise ValueError('fixed geometric evidence digest mismatch')
 data=json.loads(raw);images=data['rows'];coord={'0,1,0':[0,0],'0,0,1':[1,0],'1,0,1':[0,1],'2,0,1':[1,1]};vv=[coord[','.join(r['image'])]for r in images]
 A=[[vv[(j+s)%7][i]for j in range(6)]for s in ss for i in range(2)];r=rank2(A)
 return {'status':'odd-degree-isogeny-certified'if r==6 else'no-odd-degree-certificate','receiver':RECEIVER,'shifts':ss,'two_torsion_matrix':A,'rank_mod2':r,'isogeny_of_odd_degree':r==6,'exact_degree':None,'field_of_definition':'F729','evidence_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'authority':'separately callable exact checker on fixed geometric maps; root registry admission pending','automatic_promotions':0,'guard':'rank<6 does not exclude an even-degree isogeny; no F3 descent or original state map'}
if __name__=='__main__':
 try:
  obj=json.load(open(sys.argv[1]))if len(sys.argv)==2 else json.load(sys.stdin);out=run(obj)
 except (ValueError,KeyError,TypeError)as e:out={'status':'guard-rejected','reason':str(e),'automatic_promotions':0}
 print(json.dumps(out,indent=2))
