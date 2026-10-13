"""Extract an actual outer cellular map; JSON input contains a named SL2(F5) matrix."""
from pathlib import Path
import json,gzip,sys,argparse,hashlib
D=Path(__file__).parent
DATA=D/'outer-fox-and-relation-disks-v1.json.gz'
EXPECTED=''
def extract(g):
 if type(g)is not list or len(g)!=4 or any(type(v)is not int or not 0<=v<5 for v in g)or(g[0]*g[3]-g[1]*g[2])%5!=1:raise ValueError('SL2F5-canonical-matrix')
 d=json.load(gzip.open(DATA,'rt'));a=next(a for a in d['outer_actions']if a['quotient_matrix']==g)
 c1=[[0]*22 for _ in range(22)]
 for j,w in enumerate(a['outer22words']):
  for x in w:c1[abs(x)-1][j]+=1 if x>0 else-1
 c2=[[0]*31 for _ in range(31)]
 for j,r in enumerate(a['relation31fillers']):
  for k,c in enumerate(r['C2_coefficients']):c2[k][j]=sum(v for m,v in c)
 old=json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'))
 return {'quotient_matrix':g,'C1':c1,'C2':c2,'d2_augmented':old['augmentation_Fox_matrix'],'d1_augmented':[[0]*22],'outer_words':a['outer22words'],'relation_fillers':a['relation31fillers'],'section_lift':a['section_lift'],'source_sha256':hashlib.sha256(DATA.read_bytes()).hexdigest(),'unaugmented_d1':'column_j = x_j-1 in actual Z[N]','unaugmented_d2_source':'campaign-code/theory399/integral-history/unaugmented-fox-and-associator-v1.json / actual31FoxRows; rows=relations, columns=generators','convention':'C1/C2 matrices act on column chains; stored Fox row maps transpose accordingly. Coefficients are actual N matrices over Z, no augmentation unless C1/C2_augmented requested.','automatic_promotions':0}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--matrix',nargs=4,type=int,required=True);a=p.parse_args();print(json.dumps(extract(a.matrix)))
