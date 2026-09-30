"""Exact recovery of pre-source snapshots; never confuse them with current pins."""
from hashlib import sha256
from theory257_adjudication import ROOT

def check():
    rows=[]
    overlap=(ROOT/'theory339-overlap.md').read_text().split('\n## 6. Post-native source challenge and final bounded receipt\n')[0]
    overlap=overlap.replace('were committed at `96fd22705`. The fresh blind role remained unexposed to\nthose questions until its halo froze at SHA-256\n', 'were committed at `96fd22705` after the fresh blind halo froze at SHA-256\n')
    tests=(ROOT/'tests/test_theory339_overlap.py').read_text()
    begin=tests.index('    def test_post_native_source_AW_nonsymmetry_and_Cech_restriction_pilot(')
    end=tests.index('    def test_literal_guards_unknown_fields_mesh_signs_degrees_and_closed_profile(',begin)
    tests=tests[:begin]+tests[end:]
    pole=(ROOT/'theory339-pole.md').read_bytes().split(b'\n## 7. Post-freeze exact-source challenge\n')[0]
    for path,raw,expected in [('theory339-overlap.md',overlap.encode(),'7e25d0910764b9f7d130dad3defe72faaeb8cd441fec2f1be86b01e366b55c07'),('tests/test_theory339_overlap.py',tests.encode(),'f82d8dd951130a3595afd4462f733a384ed84e40abbb6d02098c05743a589d79'),('theory339-pole.md',pole,'64c77535b6f3cfd6883e947c3e7dcc059b518cbd145ae869a6a7bbaf7523c88f')]:
        actual=sha256(raw).hexdigest()
        assert actual==expected,(path,actual,expected)
        rows.append(dict(path=path,historical_sha256=actual,reconstructed_bytes=len(raw),claimed_current_file_pin=False))
    return dict(status='passed',snapshots=rows,authority='exact mechanical reconstruction of historical native bytes;not mathematical proof',automatic_promotions=0)

if __name__=='__main__':
    import json
    print(json.dumps(check(),sort_keys=True))
