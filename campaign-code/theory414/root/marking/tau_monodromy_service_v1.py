"""Integral transport on the actual rank10 branch/tau local system only."""
from pathlib import Path
from hashlib import sha256
import argparse,json,sys
ROOT=Path(__file__).resolve().parents[4]
DATA='campaign-code/theory414/root/marking/tau-family-monodromy-output-v1.json'
SCHEMA='Theory414TauMonodromyRequest-v1'
RECEIVER='Original-a-family-branch-tau-integral-rank10'
def need(ok,msg):
 if not ok:raise ValueError(msg)
def unique(pairs):
 d={}
 for k,v in pairs:need(k not in d,'Duplicate key');d[k]=v
 return d
def mul(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def construct(req):
 need(type(req)is dict and set(req)=={'schema','receiver','loops'},'Exact request fields required')
 need(req['schema']==SCHEMA and req['receiver']==RECEIVER,'Wrong schema or receiver')
 word=req['loops'];alphabet={'+1':'positive_loop_plus1','-1':'positive_loop_minus1','0':'positive_loop_zero','infinity':'positive_loop_infinity'}
 need(type(word)is list and len(word)<=512 and all(type(x)is str and x in alphabet for x in word),'At most512 literal positive local loops required')
 raw=(ROOT/DATA).read_bytes();data=json.loads(raw)
 # The candidate dependency manifest and registry pin DATA; direct calls
 # additionally verify the immutable construction digest embedded below.
 need(sha256(raw).hexdigest()==DATA_SHA256,'Changed marking data')
 I=[[int(i==j) for j in range(10)] for i in range(10)];M=I
 for x in word:M=mul(M,data[alphabet[x]])
 G=data['Gram'];need(mul(mul(M,G),list(map(list,zip(*M))))==G,'Cup preservation failed')
 return dict(schema='Theory414TauMonodromyResponse-v1',status='CONSTRUCTED',automatic_promotions=0,
     receiver=RECEIVER,retained_ordered_loops=word,rank=10,matrix=M,
     trivial_on_this_lattice=M==I,cover_deck_exponents=[(word.count('+1')+2*word.count('infinity'))%3,(word.count('-1')+2*word.count('infinity'))%3],
     data=dict(path=DATA,bytes=len(raw),sha256=sha256(raw).hexdigest()),
     limits=['Actual branch/tau rank10 only; no fullNS18, transcendental4 or original134 action.',
             'Identity here does not contract the ordered loop word or remove its action on other receivers.',
             'Checked candidate pending independent review and root registry admission; no native composition.'])
DATA_SHA256='0b77d43900712c8f7a44b4318a797c64a36c964b7ed1f20cf6ea6987646f5159'
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
 try:
  raw=Path(a.input).read_bytes();need(len(raw)<=16000,'Input byte limit exceeded');out=construct(json.loads(raw,object_pairs_hook=unique))
 except (ValueError,TypeError,KeyError,OSError)as e:
  print(json.dumps(dict(schema='Theory414TauMonodromyResponse-v1',status='GUARD-REJECTED',automatic_promotions=0,reason=str(e))));return 2
 print(json.dumps(out,indent=2));return 0
if __name__=='__main__':sys.exit(main())
