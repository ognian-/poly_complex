"""Add corrected documentary views without mutating frozen campaign evidence."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import io
import json
import tokenize

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().relative_to(ROOT).as_posix()


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(path, raw):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        assert target.read_bytes() == raw, path
    else:
        target.write_bytes(raw)
    return pin(path)


def main():
    loader_path = 'campaign-code/theory404/publication-engineering/inherited_logic_v1.py'
    spec = importlib.util.spec_from_file_location('frozen_adapter', ROOT / loader_path)
    adapter = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(adapter)
    missed = []
    for role, ref in adapter.SOURCES.items():
        raw = adapter._raw(ref)
        for token in tokenize.generate_tokens(io.StringIO(raw.decode()).readline):
            if token.type == getattr(tokenize, 'FSTRING_MIDDLE', -1):
                corrected = adapter._advance(token.string)
                if corrected != token.string:
                    missed.append(dict(role=role, source=ref, line=token.start[0],
                                       frozen_literal=token.string,
                                       corrected_literal=corrected))
    assert [(r['role'], r['line']) for r in missed] == [
        ('publication-prep/publish_scoped_math_v1.py', 151),
        ('publication-prep/assemble_records_v1.py', 67),
        ('publication-prep/assemble_records_v1.py', 71),
    ], missed
    manifest = json.loads((ROOT / 'theory404-work-evidence-manifest-v1.json').read_bytes())
    rows = []
    for item in manifest['works']:
        assert pin(item['path']) == item
        n = int(Path(item['path']).stem.split('-')[1])
        old_evidence = f'evidence/Theory403-work-{n}-v1.json'
        raw = (ROOT / old_evidence).read_bytes()
        evidence = json.loads(raw)
        assert evidence['schema'] == 'Theory404WorkEvidence-v1'
        assert evidence['admission']['path'].startswith('campaign-code/theory404/')
        new_evidence = freeze(f'evidence/Theory404-work-{n}-v2.json', raw)
        original = (ROOT / item['path']).read_text()
        heading = 'Theory403 root-adjudicated mathematical phase.'
        assert original.count(heading) == original.count(old_evidence) == 1
        corrected = original.replace(heading, 'Theory404 root-adjudicated mathematical phase.')
        corrected = corrected.replace(old_evidence, '../../../' + new_evidence['path'])
        # The nested corrected view needs a repository-relative link, not a new claim.
        work = freeze(f'campaign-code/theory404/work-views/work-{n}-v2.md', corrected.encode())
        assert (ROOT / work['path']).parent.joinpath('../../../' + new_evidence['path']).resolve() == (ROOT / new_evidence['path']).resolve()
        rows.append(dict(work=n, frozen_work=item, frozen_evidence=pin(old_evidence),
                         corrected_work=work, exact_evidence_alias=new_evidence,
                         evidence_bytes_unchanged=True))
    assert [r['work'] for r in rows] == list(range(42254, 42274))
    config_path = 'theory404-search-current-v1.json'
    config = json.loads((ROOT / config_path).read_bytes())
    assert config['schema'] == 'Theory404CurrentSearch-v1'
    old_text = config['documentation_change']
    assert old_text.startswith('Theory403 publishes ')
    assert (ROOT / 'search-current.json').read_bytes() == (ROOT / config_path).read_bytes()
    report = dict(
        schema='Theory404CampaignLabelQualification-v1', status='PASS',
        adjudicated_by='root', automatic_promotions=0,
        authority='Documentary labels and evidence aliases only; all mathematics, service contracts and frozen authority pins remain unchanged.',
        frozen_adapter=pin(loader_path), verifier=pin(HERE),
        cause='Python FSTRING_MIDDLE tokens were omitted by the frozen campaign-name transposition adapter.',
        exhaustive_implementation_scan=missed, implementation_sources_scanned=len(adapter.SOURCES),
        frozen_work_manifest=pin('theory404-work-evidence-manifest-v1.json'), works=rows,
        configuration_qualification=dict(configuration=pin(config_path), field='documentation_change',
            frozen_value=old_text, operative_display_value=old_text.replace('Theory403 publishes ', 'Theory404 publishes ', 1),
            live_alias_kept_equal_to_frozen_configuration=True),
        successor_obligation=dict(existing_test_ordinal=87,
            action='When advancing the publication adapter, include FSTRING_MIDDLE in campaign-identifier transposition and verify these three exact sites on the active Python tokenizer before installation.',
            current_runtime_or_mathematical_replay_required=False),
    )
    target = 'campaign-code/theory404/root/campaign-label-qualification-v1.json'
    result = freeze(target, (json.dumps(report, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode())
    print(json.dumps(dict(status='PASS', corrected_work_views=len(rows), exact_evidence_aliases=len(rows), missed_literal_sites=len(missed), qualification=result)))


if __name__ == '__main__':
    main()
