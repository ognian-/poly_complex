#!/usr/bin/env python3
"""Fresh bounded publication integrity review, before root admission.

Checks current sealed inputs and adapted engineering. Never edits authority.
Later continuity and public installation are separately reviewed.
"""
from pathlib import Path
from hashlib import sha256
import copy, importlib.util, json, subprocess, sys

ROOT=Path(__file__).resolve().parents[3]
D='campaign-code/theory404/'
sys.path[:0]=[str(ROOT/D/'publication-prep'),str(ROOT/D/'publication-engineering')]
import inherited_logic_v1 as adapter
import preflight_v1 as preflight
from campaign_context_v1 import load_capture

def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def read(path):return json.loads((ROOT/path).read_bytes())
def checked(ref):
    assert pin(ref['path'])=={k:ref[k]for k in ('path','bytes','sha256')},ref['path']
    return read(ref['path'])
def write(path,obj):
    raw=(json.dumps(obj,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
    target=ROOT/path
    if target.exists():assert target.read_bytes()==raw,'Refuse changed immutable evidence'
    else:target.write_bytes(raw)

def main():
    seals=[]
    for lane in ('geometry','analytic','integral-history','root/marking','review-geometry','review-analytic','review-integral'):
        path=D+lane+'/seal-v1.json';seal=read(path)
        assert type(seal['automatic_promotions'])is int and seal['automatic_promotions']==0
        for ref in seal['files']:
            assert pin(ref['path'])==ref,ref['path']
        seals.append(dict(seal=pin(path),files_checked=len(seal['files'])))
    for ref in adapter.dependencies():
        assert pin(ref['path'])==ref
    for relative in adapter.SOURCES:
        compile(adapter.source_for(relative),relative,'exec')
    # Changed source digests and future discussion generations fail closed.
    hostile=[]
    try:adapter._raw(dict(next(iter(adapter.SOURCES.values())),sha256='0'*64))
    except ValueError:hostile.append('changed-inherited-source-pin')
    else:raise AssertionError('Changed implementation accepted')
    import compact_questions_v1 as compact
    try:compact.discussion_keys({'root_theory405_discussion_contexts':[]})
    except ValueError:hostile.append('future-discussion-generation')
    else:raise AssertionError('Future context accepted')
    current=load_capture()
    assert current['execution_scope']['path']==D+'root/execution-scope-v1.json'
    blind=preflight.blind_packet_path()
    assert blind==D+'blind-halo/advisory-packet-v1.json'
    namespace=read(D+'publication-prep/blind-reference-namespace-v1.json')
    preflight.check_declared_packet_refs(blind,declaration=namespace)
    assert namespace['packet']==pin(blind)
    # Root authority wrapper must reject boolean zero and changed packet.
    original=preflight.read
    for name,change in [('boolean-promotion-zero',lambda o:o.update(automatic_promotions=False)),('changed-blind-pin',lambda o:o['packet'].update(sha256='0'*64))]:
        obj=copy.deepcopy(original(D+'root/blind-adjudication-v1.json'));change(obj)
        preflight.read=lambda path:obj if path==D+'root/blind-adjudication-v1.json' else original(path)
        try:
            try:preflight.blind_packet_path()
            except ValueError:hostile.append(name)
            else:raise AssertionError('Hostile blind authority accepted')
        finally:preflight.read=original
    reviews={lane:read(D+lane+'/advisory-packet-v1.json')for lane in ('review-geometry','review-analytic','review-integral')}
    assert not reviews['review-analytic']['blocking_findings'] and not reviews['review-integral']['blocking_findings']
    for correction in reviews['review-geometry']['corrections']:
        checked(correction['operative'])
        assert correction['frozen_primary_retained']is True
    test=subprocess.run([sys.executable,'-B',D+'publication-engineering/test_engineering_v1.py'],cwd=ROOT,text=True,capture_output=True)
    assert test.returncode==0,test.stderr
    test_receipt=dict(command=[sys.executable,'-B',D+'publication-engineering/test_engineering_v1.py'],returncode=test.returncode,tests=5,scope='Changed context, source pins, global positions and final clean boundary; no historical mathematical replay.',implementation=pin(D+'publication-engineering/test_engineering_v1.py'))
    files=subprocess.check_output(['git','ls-files','-z','--cached','--others','--exclude-standard'],cwd=ROOT).decode().split('\0')
    sizes=sorted(((ROOT/p).stat().st_size,p)for p in set(files)if p and (ROOT/p).is_file())
    assert all(n<104_857_600 for n,p in sizes)
    campaign_sizes=[(n,p)for n,p in sizes if p.startswith(D)]
    assert all(n<100_000_000 for n,p in campaign_sizes)
    qualification=read(D+'root/publication-engineering-qualification-v1.json')
    assert qualification['mathematics_changed']is False
    out=dict(schema='Theory404IndependentEvidenceIntegrityReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,mathematical_promotion=False,
      stage='PRE-ADMISSION-SEALED-EVIDENCE-AND-ENGINEERING',seals=seals,inherited_implementations_checked=len(adapter.SOURCES),context_extension_checked=adapter.CONTEXT,
      adopted_capture=pin(D+'publication-engineering/opening-capture-advisory-v1.json'),actual_opening=current['execution_scope'],
      blind_override=pin(D+'publication-prep/preflight_v1.py'),blind_namespace=pin(D+'publication-prep/blind-reference-namespace-v1.json'),blind_pin_occurrences=namespace['pin_occurrence_count'],
      root_engineering_qualification=pin(D+'root/publication-engineering-qualification-v1.json'),engineering_regression=test_receipt,hostile_rejections=hostile,
      required_mathematical_qualifications=[
       'Use reviewed geometry service contract and reviewed order8 moving octic output; unbound field tokens and unsupported higher jet coefficients remain frozen as corrected controls.',
       'Conic equations use an explicitly named positive or inverse Poincare convention. Do not treat abstract marked 40-class reconstruction as the original Pham comparison.',
       'Adaptive period quadrature is compared at equal final64-cell count, not equal total checker cost. Rank2 interval cycles share a deck factor and differ by branch phase.',
       'Original marking certificate was independently checked at one local step and code/proof reviewed globally; no independent complete512-step reconstruction or exact rational4x16 matrix claim.',
       'Use corrected numerical radius metadata in actual-original-pham-period-comparison; original lexical summary is qualified.',
       'Degree15 signed algebra output is the saturated first map only. Cubical cup classes do not identify the original marked characteristic maps.',
       'Ordinary W3, Q8 module actions, bounded finite machine and numerical cable solves retain their receiver, proof-depth and resource qualifications.',
       'Weighted-Fermat finite-map source normalization is flagged; future degree64 cycle transfer needs independently verified multiplicities and exceptional corrections.',
       'All literal/source/discovery association counts describe shared producer coverage, not independent mathematical experiments or automatic promotions.'
      ],
      authority_inputs=[pin(D+lane+'/advisory-packet-v1.json')for lane in reviews],
      artifact_size_snapshot=dict(tracked_and_untracked_files=len(sizes),all_under_GitHub100MiB=True,all_current_campaign_under_decimal100MB=True,legacy_above_decimal100MB=[dict(path=p,bytes=n)for n,p in sizes if n>=100_000_000],largest=[dict(path=p,bytes=n)for n,p in sizes[-3:]]),
      schema_path_qualifications=['The guidance example opening path is stale; the adopted capture points to root/execution-scope-v1.json and is the checked authority.','The preflight override is explicitly qualified against the original adapter wrapper. No historical implementation bytes were rewritten.','Independent binding review is an explicit root decisions pin; zero new closures do not exempt it.'],
      pending_separate_reviews=['root selected records and actual adopted service/trajectory role bridge','complete successor semantic coverage and global context conservation','actual public installation, runtime activation and final repository/remote state'],
      limitation='Evidence and engineering integrity only. Mathematical reviews remain scoped to their stated depth; root alone adjudicates. This receipt is independent of root publication decisions and cannot imply public activation.')
    write(D+'review-publication/evidence-review-v1.json',out)
    print(json.dumps(dict(status=out['status'],sealed_files=sum(x['files_checked']for x in seals),inherited_implementations=len(adapter.SOURCES),hostile_rejections=len(hostile),all_files_under_GitHub100MiB=True,current_campaign_under_decimal100MB=True)))

if __name__=='__main__':main()
