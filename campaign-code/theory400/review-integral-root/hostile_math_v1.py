from pathlib import Path
import json,gzip
D=Path(__file__).parent
x=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'));rels=[r['amalgam_relator']for r in json.load(open('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'))['relators']]
def inv(w):return[-a for a in w[::-1]]
def red(w):
 r=[]
 for a in w:
  if r and r[-1]==-a:r.pop()
  else:r.append(a)
 return r
r=next(row for row in x['outer_actions']if any(f['oriented_relation_disks']for f in row['relation31fillers']));f=next(f for f in r['relation31fillers']if f['oriented_relation_disks']);product=[];bad=[]
for j,c in enumerate(f['oriented_relation_disks']):
 w=rels[c['relation']];g=c['conjugating_word'];sg=c['orientation'];product+=g+(w if sg==1 else inv(w))+inv(g);bad+=g+(w if ((-sg if j==0 else sg)==1)else inv(w))+inv(g)
assert red(product)!=red(bad)
out=dict(schema='Theory400HostileMath-v1',reversed_first_disk_orientation_rejected=True,quotient_matrix=r['quotient_matrix'],original_relation=f['original_relation'],correct_boundary_length=len(red(product)),wrong_boundary_length=len(red(bad)),automatic_promotions=0)
(D/'hostile-math-results-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(out)
