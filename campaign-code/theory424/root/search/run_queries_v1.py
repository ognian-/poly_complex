import json,pathlib,sys,subprocess,hashlib,time
R=pathlib.Path.cwd();D=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
from reviewed_frontier_qualified import QualifiedReviewedFrontier
qs=[('sphere-current','written','C49 branched sphere Hurwitz integral homology ribbon intersection marking'),('sphere-corpus','corpus','monodromy homology Riemann surface'),('octic-current','written','octic unit monodromy invariant vanishing cycles Pham projector cone'),('octic-corpus','corpus','hypersurface vanishing cycle invariant monodromy'),('surprise-current','written','central polarization effective divisor graph fiber rational cycle')]
def save(p,d):
 p=D/p;assert not p.exists();p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
save('question-freeze-v1.json',dict(schema='Theory424RootProspectiveSearch-v1',queries=qs,automatic_promotions=0,context='Informed by423 and proposed degree36 cover route; frozen before424 root mathematical implementation. Blind packet already frozen.'))
c=json.load(open('theory423-search-current-v1.json'));o=QualifiedReviewedFrontier(c,root=R)
try:
 for name,kind,q in qs:
  if kind=='written':r=o.query(q,6)
  else:
   p=subprocess.run([sys.executable,'apoly/corpus_card_search.py',q,'--limit','6'],capture_output=True,text=True,check=True);r=json.loads(p.stdout)
  save(name+'-v1.json',r)
 o.verify();save('source-pins-v1.json',dict(pins=o._pins,automatic_promotions=0))
finally:o.close()
print('Five prospective root queries frozen and executed.')
