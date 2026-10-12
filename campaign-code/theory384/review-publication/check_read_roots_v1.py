"""Independent tests of v3's narrow read-root addition; no corpus mutation."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,tempfile
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory384';O=D/'review-publication'
old=D/'publication-prep-v2/publication_io_v1.py';new=D/'publication-prep-v3/publication_io_v1.py'
spec=importlib.util.spec_from_file_location('publication_io_under_review',new);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def pin(p):b=p.read_bytes();return dict(path=str(p.relative_to(R))if p.is_relative_to(R)else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
checks=[]
def test(name,condition):checks.append(dict(name=name,pass_=bool(condition)))
def rejected(p,write=False):
 try:m.path_for(p,write=write)
 except ValueError:return True
 return False
new_line="        allowed |= value.is_relative_to(ROOT.parent / 'openai' / 'math')\n"
test('exactly one read-only containment line added',new.read_text()==old.read_text().replace("        allowed |= value.is_relative_to(ROOT.parent / 'poly-assist')\n","        allowed |= value.is_relative_to(ROOT.parent / 'poly-assist')\n"+new_line))
for p in (D/'publication-prep-v2').iterdir():
 if p.is_file()and p.name!='publication_io_v1.py':test('unchanged companion '+p.name,(D/'publication-prep-v3'/p.name).read_bytes()==p.read_bytes())
source=R.parent/'openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex';before=pin(source)
test('actual source376 read allowed and hash matches',m.path_for(str(source))==source.resolve()and m.pin(str(source))['sha256']=='ad372d6f3f97733fa3d6d57df4298319e0979ac2ea51516e13579035458e24f2')
test('actual external source write rejected',rejected(str(source),True))
test('actual outside math sibling rejected',rejected(str(R.parent/'openai/not-math/main.tex')))
with tempfile.TemporaryDirectory(prefix='guard-root-',dir=O)as t:
 base=Path(t);repo=base/'repo';poly=base/'poly-assist';math=base/'openai/math';outside=base/'other';sibling=base/'openai/math-other'
 for p in [repo,poly,math,outside,sibling]:p.mkdir(parents=True,exist_ok=True);(p/'f').write_text('test')
 m.ROOT=repo
 test('virtual repository read accepted',m.path_for('f')==repo/'f')
 test('virtual repository write accepted',m.path_for('f',write=True)==repo/'f')
 test('virtual poly-assist read accepted',m.path_for('../poly-assist/f')==poly/'f')
 test('virtual poly-assist write rejected',rejected('../poly-assist/f',True))
 test('virtual openai/math read accepted',m.path_for('../openai/math/f')==math/'f')
 test('virtual openai/math write rejected',rejected('../openai/math/f',True))
 test('virtual prefix-confusion rejected',rejected('../openai/math-other/f'))
 test('virtual parent traversal rejected',rejected('../openai/math/../../other/f'))
 (repo/'escape').symlink_to(outside,target_is_directory=True)
 test('repository symlink read escape rejected',rejected('escape/f'))
 test('repository symlink write escape rejected',rejected('escape/f',True))
 (math/'escape').symlink_to(outside,target_is_directory=True)
 test('allowed corpus symlink escape rejected',rejected('../openai/math/escape/f'))
 (repo/'source').symlink_to(math,target_is_directory=True)
 test('explicitly allowed source symlink read accepted',m.path_for('source/f')==math/'f')
 test('source symlink write rejected',rejected('source/f',True))
 (repo/'internal').symlink_to(repo/'f')
 test('repository output symlink rejected',rejected('internal',True))
m.ROOT=R
test('actual source bytes unchanged',pin(source)==before)
x=dict(schema='Theory384IndependentPublicationReadRootsReview-v1',status='PASS'if all(c['pass_']for c in checks)else'FAIL',checks=checks,old_io=pin(old),new_io=pin(new),source=before,root_extension=pin(D/'root/publication-readonly-source-extension-v1.json'),writes_restricted_to_repository=True,corpus_mutated=False,temporary_fixtures_removed=True,automatic_promotions=0,protected_effort_credit=0,boundary='Static one-line delta inspection and direct path guard tests. Temporary virtual roots exercise real symlink resolution. No atomic filesystem, TOCTOU or concurrent attacker claim.')
(O/'readonly-source-roots-review-v1.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(dict(status=x['status'],checks=len(checks),failed=[c['name']for c in checks if not c['pass_']]),indent=2))
