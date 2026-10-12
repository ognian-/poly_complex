from pathlib import Path
from hashlib import sha256
import ast,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
pre=(ROOT/'campaign-code/theory391/publication-prep/preflight_v1.py').read_text().replace('from hashlib import sha256','from hashlib import sha256\nfrom pathlib import Path')
start=pre.index('def check_refs(');end=pre.index('\n\ndef validate(',start)
pre=pre[:start]+'''def reference_path(path, reference_base=None):
    """Explicit basename-local pins only; never infer a directory or fallback."""
    if reference_base is None:
        return path
    require(type(path)is str and type(reference_base)is str, 'Literal reference path/base required')
    source=Path(path);relative_base=Path(reference_base)
    require(not source.is_absolute() and '..' not in source.parts, 'Unsafe explicitly based reference path')
    require(not relative_base.is_absolute() and '..' not in relative_base.parts and relative_base.parts, 'Unsafe explicit reference base')
    base=(ROOT/relative_base).resolve()
    require(base.is_relative_to(ROOT) and base!=ROOT and not (ROOT/relative_base).is_symlink(), 'Explicit reference base must be contained')
    if len(source.parts)!=1:
        return path
    require(not (ROOT/source).exists() and not (ROOT/source).is_symlink(), 'Ambiguous basename exists at repository root')
    target=base/source
    require(target.resolve().parent==base and not target.is_symlink(), 'Local reference escapes base or is a symlink')
    return str(target.relative_to(ROOT))


def check_refs(value, seen=None, reference_base=None):
    seen = set() if seen is None else seen
    if isinstance(value, dict):
        if {'path','bytes','sha256'} <= value.keys():
            qualified=reference_path(value['path'],reference_base)
            key = qualified, value['bytes'], value['sha256']
            if key not in seen:
                expected = dict(path=qualified,bytes=value['bytes'],sha256=value['sha256'])
                require(pin(qualified, value['bytes'] if qualified==LEDGER else None) == expected,
                        'Pinned evidence changed: '+qualified)
                seen.add(key)
        for child in value.values():
            check_refs(child, seen, reference_base)
    elif isinstance(value, list):
        for child in value:
            check_refs(child, seen, reference_base)
    return seen
''' +pre[end:]
old="            check_refs(read(path), seen)"
new="            check_refs(read(path), seen, reference_base=D+'blind' if path==D+'blind/advisory-v1.json' else None)"
if pre.count(old)!=1:raise ValueError('Unexpected required-document check site count')
pre=pre.replace(old,new)
pub=(OUT/'proposed-publication-v6/publish_scoped_math_v5.py').read_text().replace('from preflight_v1 import','from preflight_v2 import')
asm=(OUT/'proposed-publication-v5/assemble_records_v5.py').read_text().replace('from preflight_v1 import','from preflight_v2 import')
fin=(ROOT/'campaign-code/theory391/publication-prep/finalize_continuity_v1.py').read_text().replace('from preflight_v1 import','from preflight_v2 import')
run=(OUT/'proposed-publication-v6/run_publication_v6.py').read_text().replace('from preflight_v1 import','from preflight_v2 import').replace("'publish':'publish_scoped_math_v5.py','assemble':'assemble_records_v5.py'","'publish':'publish_scoped_math_v6.py','assemble':'assemble_records_v6.py'").replace("'continuity':'finalize_continuity_v1.py'","'continuity':'finalize_continuity_v2.py'")
files={'preflight_v2.py':pre,'publish_scoped_math_v6.py':pub,'assemble_records_v6.py':asm,'finalize_continuity_v2.py':fin,'run_publication_v7.py':run}
for name,source in files.items():
 ast.parse(source);p=OUT/'proposed-publication-v7'/name
 if p.exists()and p.read_text()!=source:raise ValueError('Immutable proposal differs')
 p.write_text(source)
t=(OUT/'proposed-transition-v4/transition_v4.py').read_text()
for before,after in [('preflight_v1.py','preflight_v2.py'),('run_publication_v6.py','run_publication_v7.py'),('publish_scoped_math_v5.py','publish_scoped_math_v6.py'),('assemble_records_v5.py','assemble_records_v6.py'),('finalize_continuity_v1.py','finalize_continuity_v2.py'),('engine-sources-v5.json','engine-sources-v6.json'),('staging-v4/','staging-v5/'),('captures-v4/','captures-v5/')]:t=t.replace(before,after)
ast.parse(t);p=OUT/'proposed-transition-v5/transition_v5.py'
if p.exists()and p.read_text()!=t:raise ValueError('Immutable proposal differs')
p.write_text(t)
def pin(path):
 b=path.read_bytes();return dict(path=str(path.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
m=json.loads((OUT/'proposed-transition-v4/engine-sources-v5.json').read_bytes());m['schema']='SequentialCampaignEngineSources-v6'
replace={'preflight_v1.py':'preflight_v2.py','run_publication_v6.py':'run_publication_v7.py','publish_scoped_math_v5.py':'publish_scoped_math_v6.py','assemble_records_v5.py':'assemble_records_v6.py','finalize_continuity_v1.py':'finalize_continuity_v2.py'}
for row in m['sources']:
 old=row['destination_role'].rsplit('/',1)[1]
 if old in replace:
  name=replace[old];role='publication-prep/'+name;ref=pin(OUT/'proposed-publication-v7'/name);ref['path']='campaign-code/theory391/'+role
  row.update(destination_role=role,source_campaign=391,source=ref)
b=(json.dumps(m,indent=2,sort_keys=True)+'\n').encode();p=OUT/'proposed-transition-v5/engine-sources-v6.json'
if p.exists()and p.read_bytes()!=b:raise ValueError('Immutable proposal differs')
p.write_bytes(b)
print('Prepared one contained blind-pin publication amendment; prior proposals untouched.')
