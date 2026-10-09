"""Frozen prospective questions against the actual pre-construction backend."""
from datetime import datetime, timezone
import gzip, hashlib, json, shlex, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'apoly'))
from theory361_live_search_current import AtlasObjectBoundSearch
OUT=ROOT/'campaign-code/theory362/root-discovery'
assert not OUT.exists();OUT.mkdir()
def pin(path):
 p=ROOT/path;b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,value):
 p=OUT/name;assert not p.exists();p.write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
queries=[
 dict(id='genus-four-anti-quotient',question='Can actual lower-dimensional quotient maps resolve the genus-four normalized-cover anti-part while retaining fields, polarizations and prime3 lattice defects?',query='normalized conic Prym genus four anti involution quotient elliptic isogeny denominator conductor marked lattice',parents=['compiler-genus2-jacobian-gluing','compiler-cm-primitive-field-extension','hermitian-integral-saturation','affine-pochhammer-full-period-producer'],proposal='Inspect actual normalized covers and quotient mechanisms before selecting rational maps; check degree, field and polarization independently of rank.',guards=['actual S:4w^3=s^6-1','actual sigma(s,w)=(-s,w)','no dimension-to-map inference','rational isogeny not integral marked equality','retain affine and full-history debt']),
 dict(id='rational-projector-cycle-transfer',question='Which exact correspondence identities and descent guards suffice for the carried rational projector and narrowly specified X/E powers Hodge receiver?',query='generically finite morphism blowup rational Chow projector cubic elliptic powers divisor Hodge tensor descent Artin',parents=['retained-splitting-parallel-transfer','hodge-kuga-satake-tensor','compiler-gale-higher-target-cycle-producer','compiler-global-retained-choice'],proposal='Reconstruct graph-composition, blowup and invariant tensor paths locally; challenge coefficient and field changes before root admission.',guards=['all CP1-CP9','degree9 may invert3 only','marked K versus unmarked Q','Chow versus Betti','different standing target no inferred adapter']),
 dict(id='mixed-sink-filling',question='What exact filling and dual certificate decides the changed Work2 opposite-sign sink-mismatch receiver?',query='coupled stars distinct sinks exact minimax integral filling dual cut ratio arbitrary parameters',parents=['work2-original-nonuniform-radius','ordered-circuit-work2-relift','poly-work2-polynomial-extension'],proposal='Use the actual retained constraint matrix and distinct sinks; compare new primal/dual chambers with the candidate rather than replay known uniform cones.',guards=['actual324faces486edges85constraints','sign/order matters','small amplitude lift guard','arbitrary global phases remain parent debt']),
 dict(id='relative-smooth-joint-entropy',question='Can an actual faithful smooth joint-carrier density and fixed-algebra conditional expectation satisfy a relative entropy-production estimate?',query='relative entropy joint geometric deck jump generator finite ancillary fixed algebra smooth covariance Bernstein clock',parents=['gamma-relative-optimal-entropy','rdic-normalized-diffuse-gamma','gamma-native-finite-ancilla','ricci-spectral-rdic-bridge'],proposal='Bind one changed smooth density and covariance-compatible fixed expectation; use source inequalities only after domain and fixed algebra match.',guards=['actual M81(LinfF)','geometric form seams','nonprimitive fixed81','finite ancillary positive logarithm','optimal/diffuse/infinite parents open']),
 dict(id='full-history-fold-adapter',question='Which source-preserving full-domain history data is required for the actual recorder/whole-box transition and its native oriented prism?',query='recorded reversible transition two predecessor branches arbitrary initialized tail neighbor history finite alphabet prism',parents=['376-fold-full-tail-history','t356-true-recorder','dispatch-recorder-native-compiler-adapter','recorder-native-chain-forcing-observer'],proposal='Investigate the complete actual branch alphabet and off-initialized predecessor test before choosing a reversible history or chain adapter.',guards=['actualsource376/table','arbitrary admitted tails','floor seams retained','complete simplex/prism boundaries','geometric quotient fold is separate receiver'])
]
for q in queries: assert 0<len(set(t.casefold() for t in shlex.split(q['query'])))<=32
write('freeze.json',dict(schema='Theory362RootProspectiveDiscovery-v1',created_utc=datetime.now(timezone.utc).isoformat(),baseline=pin('theory362-baseline.json'),blind=pin('campaign-code/theory362/blind/freeze-manifest.json'),scope=pin('campaign-code/theory362/execution-scope-v1.json'),configuration=pin('search-current.json'),runner=pin('campaign-code/theory362/root_discovery.py'),questions=queries,constructor_selection_after_queries=True,automatic_promotions=0))
cfg=json.loads((ROOT/'search-current.json').read_text());rows=[]
live=AtlasObjectBoundSearch(given=(),use_catalogue=False,config=cfg['data'])
try:
 live.verify()
 for q in queries:
  result=live.source.query(q['query'],limit=5)
  assert result['literature_candidates']['native_checker_calls']==0 and result['automatic_promotions']==0
  path=OUT/(q['id']+'.json.gz');raw=json.dumps(result,sort_keys=True,separators=(',',':')).encode();path.write_bytes(gzip.compress(raw,mtime=0))
  rows.append(dict(id=q['id'],query=q['query'],parents=q['parents'],raw=pin(str(path.relative_to(ROOT))),native_checker_calls=0,automatic_promotions=0))
  print('PASS root prospective '+q['id'],flush=True)
 live.verify()
finally: live.close()
write('receipt.json',dict(schema='Theory362RootProspectiveDiscoveryReceipt-v1',status='PASS',freeze=pin('campaign-code/theory362/root-discovery/freeze.json'),backend=cfg['backend'],queries=rows,native_checker_calls=0,automatic_promotions=0,authority='retrieved hypotheses; root receiver-local adjudication required',source_counts_not_success=True))
