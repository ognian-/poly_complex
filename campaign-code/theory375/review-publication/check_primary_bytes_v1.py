"""Read-only selected-primary byte/line audit, with no source theorem import."""
from pathlib import Path
import gzip, hashlib, json
R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
P = 'campaign-code/theory375/'
paths = [
    'analytic/primary-source-spans-v1.json',
    'analytic/postfeedback-primary-exposure-v1.json',
    'geometry/before-constructor-primary-reads-v1.json.gz',
    'geometry/authored-source-profiles-and-primary-reads-v1.json.gz',
    'geometry/literal-action-original-primary-reads-v1.json.gz',
    'geometry/after-feedback-source-search-and-primary-reads-v1.json.gz',
    'integral-history/all22-literal-action-primary-spans-v1.json.gz',
    'integral-history/all22-resolved-original-source-primary-spans-v1.json.gz',
    'integral-history/actual-selected-primary-spans-v1.json.gz',
    'integral-history/all772-after-feedback-primary-spans-v1.json.gz',
    'integral-history/compact-ray-after-feedback-complete-source-and-spans-v1.json.gz',
]
files, spans, inputpins, issues, unavailable = {}, {}, [], [], []
def pin(p):
    p = Path(p); b = p.read_bytes()
    try: name = str(p.resolve().relative_to(R))
    except ValueError: name = str(p.resolve())
    return dict(path=name, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def source(ref):
    p = Path(ref['path']); p = p if p.is_absolute() else R / p
    p = p.resolve(); key = str(p)
    if key not in files:
        raw = p.read_bytes()
        files[key] = dict(pin=pin(p), lines=raw.decode(errors='replace').splitlines())
    actual = files[key]['pin']
    assert ref.get('sha256') in [None, actual['sha256']], ('source-digest-mismatch', ref, actual)
    assert 'bytes' not in ref or ref['bytes'] == actual['bytes'], ('source-byte-mismatch', ref, actual)
    return files[key]['lines'], actual
def walk(v, path):
    if isinstance(v, dict):
        try:
            if {'source', 'start_line', 'end_line', 'literal_lines'} <= v.keys():
                lines, actual = source(v['source']); lo, hi = v['start_line'], v['end_line']
                assert v['literal_lines'] == lines[lo - 1:hi], ('literal-line-mismatch', path)
                spans[path] = dict(actual_primary=actual, start_line=lo, end_line=hi,
                                   literal_lines=hi-lo+1, literal_sha256=hashlib.sha256('\n'.join(v['literal_lines']).encode()).hexdigest())
            elif {'primary_anchor', 'text'} <= v.keys():
                a = v['primary_anchor']; lines, actual = source(a); lo, hi = a['start_line'], a['end_line']
                text = '\n'.join(str(k) + ': ' + lines[k - 1] for k in range(lo, hi + 1))
                assert v['text'] == text, ('numbered-primary-line-mismatch', path)
                spans[path] = dict(actual_primary=actual, start_line=lo, end_line=hi, literal_lines=hi-lo+1, literal_sha256=hashlib.sha256(text.encode()).hexdigest())
            elif {'anchor', 'actual_pin', 'span'} <= v.keys():
                a = v['anchor']; lines, actual = source(v['actual_pin']); source(a)
                lo, hi = a['start_line'], a['end_line']; text = '\n'.join(lines[lo - 1:hi])
                assert v['span'] == text and v.get('span_sha256') in [None, hashlib.sha256(text.encode()).hexdigest()], ('primary-span-mismatch', path)
                spans[path] = dict(actual_primary=actual, start_line=lo, end_line=hi, literal_lines=len(lines[lo-1:hi]), literal_sha256=hashlib.sha256(text.encode()).hexdigest())
            elif {'primary_file', 'primary_lines', 'actual_read_start_line', 'actual_read_end_line'} <= v.keys():
                lines, actual = source(v['primary_file']); lo, hi = v['actual_read_start_line'], v['actual_read_end_line']
                assert v['primary_lines'] == [dict(line=k, text=lines[k - 1]) for k in range(lo, hi + 1)], ('primary-prefix-mismatch', path)
                spans[path] = dict(actual_primary=actual, start_line=lo, end_line=hi, literal_lines=hi-lo+1, literal_sha256=hashlib.sha256('\n'.join(lines[lo-1:hi]).encode()).hexdigest())
            elif 'anchor' in v and 'status' in v:
                unavailable.append(dict(record_path=path, anchor=v['anchor'], status=v['status']))
        except Exception as e:
            issues.append(dict(record_path=path, error=str(e)))
        for k, x in v.items(): walk(x, path + '/' + k)
    elif isinstance(v, list):
        for i, x in enumerate(v): walk(x, path + '/' + str(i))
perinput = []
for name in paths:
    p = R / (P + name); inputpins.append(pin(p)); before = len(spans)
    with gzip.open(p, 'rt') if p.suffix == '.gz' else p.open() as f: walk(json.load(f), P + name)
    perinput.append(dict(input=inputpins[-1], actual_selected_span_occurrences=len(spans)-before))
assert [pin(R / x['path']) for x in inputpins] == inputpins
receipt = dict(schema='Theory375SelectedPrimaryBytes-v1', status='PASS' if not issues else 'FAIL',
    authority='Selected physical byte/line correspondence only. It does not independently verify theorem premises, whole proofs, chronology or receiver applicability.',
    inputs=inputpins, perinput=perinput, primary_file_pins=[v['pin'] for v in files.values()],
    span_occurrences=len(spans), distinct_primary_files=len(files), span_checks=list(spans.values()),
    unavailable_or_unread_inputs_retained=unavailable, issues=issues,
    source_theorems_imported=0, root_adjudicated=False, automatic_promotions=0,
    mirror_writes=0, authoritative_writes=0, native_execution=0)
raw = json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2).encode() + b'\n'
assert len(raw) < 100_000_000
out = D / 'literal-primary-byte-checks-v1.json'
assert not out.exists(); out.write_bytes(raw)
print(json.dumps(dict(status=receipt['status'], primary_files=len(files), selected_spans=len(spans), issues=issues, receipt=pin(out))))
