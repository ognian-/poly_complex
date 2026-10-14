from pathlib import Path
from hashlib import sha256
import json,datetime,subprocess
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p); b=p.read_bytes();return {'path':str(p.relative_to(ROOT) if p.is_absolute() else p),'bytes':len(b),'sha256':sha256(b).hexdigest()}
def dump(name,obj):
 (D/name).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
# Preserve the sealed v1 and create a narrowly versioned read-consistency repair.
p=ROOT/'campaign-code/theory409/root/marking/integral_hodge40_service_v1.py';s=p.read_text()
s=s.replace('D = Path(__file__).resolve().parent\nROOT = D.parents[3]', 'ROOT = Path(__file__).resolve().parents[3]\nD = ROOT / "campaign-code/theory409/root/marking"')
s=s.replace('def read(path):\n    return json.loads((ROOT / path).read_bytes())', '''def bounded_read(path, limit):
    with path.open("rb") as stream:
        raw = stream.read(limit + 1)
    need(len(raw) <= limit, "Pinned file byte bound exceeded")
    return raw''')
s=s.replace('raw = (D / "integral40-service-dependencies-v1.json").read_bytes()', 'raw = bounded_read(D / "integral40-service-dependencies-v1.json", 1351)')
s=s.replace('    for pin in json.loads(raw)["dependencies"]:\n        content = (ROOT / pin["path"]).read_bytes()', '    verified_bytes = {}\n    for pin in json.loads(raw)["dependencies"]:\n        content = bounded_read(ROOT / pin["path"], pin["bytes"])')
s=s.replace('             "Changed dependency " + pin["path"])\n    data = json.loads((D / "integral40-coordinate-output-v1.json").read_bytes())\n    catalog = json.loads((D / "integral-cycle-catalog-v1.json").read_bytes())', '''             "Changed dependency " + pin["path"])
        need(pin["path"] not in verified_bytes, "Duplicate dependency path")
        verified_bytes[pin["path"]] = content
    def read(path):
        need(path in verified_bytes, "Unpinned computation read")
        return json.loads(verified_bytes[path])
    data = read("campaign-code/theory409/root/marking/integral40-coordinate-output-v1.json")
    catalog = read("campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json")''')
s=s.replace('raw = Path(args.input).read_bytes()', 'raw = bounded_read(Path(args.input), 16384)')
s=s.replace('RecursionError) as exc:', 'RecursionError, OSError) as exc:')
s=s.replace('This is a candidate checked service until its dependency manifest, geometric\ncatalog and independent review have been admitted by root.', 'Version 2 review proposal: computation consumes the exact bytes checked against\nthe pinned manifest. This is a content-addressed read set, not an atomic live\nfilesystem snapshot or a generic cache. Root admission remains required.')
(D/'integral_hodge40_service_v2.py').write_text(s)
sourcepaths={
 'mellin':['campaign-code/theory409/analytic/mellin_complex_v1.py','campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh'],
 'allpair':['campaign-code/theory409/integral-history/allpair_recorder_v1.py','campaign-code/theory409/integral-history/allpair_machine_v1.py','campaign-code/theory407/integral-history/radix_geometry_v1.py','campaign-code/theory407/integral-history/rational_pair_machine_v1.py','campaign-code/theory403/root-cantor/integer_filter_v1.py','campaign-code/theory398/root/marked-flux-metric-v1.json'],
 'conditional':['campaign-code/theory409/integral-history/conditional_kernel_recorder_v1.py','campaign-code/theory409/integral-history/conditional_kernel_machine_v1.py','campaign-code/theory409/integral-history/allpair_recorder_v1.py','campaign-code/theory407/integral-history/radix_geometry_v1.py','campaign-code/theory402/root/positive-retained-work2-output-v1.json']}
for key,paths in sourcepaths.items():dump(key+'-dependencies-v1.json',{'schema':'Theory409DetachedReviewDependencies-v1','automatic_promotions':0,'dependencies':[pin(ROOT/p) for p in paths]})
config={'schema':'Theory409RuntimeReviewPreparation-v1','automatic_promotions':0,'frozen_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),'baseline':'24bf27ac18db694a66bf528c7911f9c60059a505','opening':'e5678af51','math_phase':'99e728b897135d9b2bb85ca008b0ace862a93f5e','sources':{k:[pin(ROOT/p)for p in ps]for k,ps in sourcepaths.items()},'configuration':pin(ROOT/'search-current.json'),'grammar':pin(ROOT/'atlas-grammar-v3.json')if (ROOT/'atlas-grammar-v3.json').exists()else json.loads((ROOT/'campaign-code/theory409/root/runtime87/frozen-cases-v1.json').read_text())['grammar'],'claims':'Runtime review, conditioned trajectory test, no mathematical theorem inferred, no promotion, no native port.'}
dump('baseline-pins-v1.json',config)
print('Prepared versioned integral40 snapshot proposal and exact transitive pins')
