"""Actual source/certificate pins beyond the generic envelope audit.

Advisory review history uses several SHA field shapes. Check current versions
explicitly, preserving historical pins without requiring them to equal files
that were deliberately changed before freezing. This is not a theorem prover.
"""
import json
from hashlib import sha256
from pathlib import Path
import theory335_overlap as overlap
import theory335_pole as pole
import theory335_uniform as uniform
from theory257_adjudication import ROOT, file_sha, install, json_data

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def need(test,message):
    if not test:raise ValueError(message)

def check():
    files=[];passages=[]
    def verify(path,digest):
        need(file_sha(ROOT/path)==digest,'changed source '+path)
        files.append({'path':path,'sha256':digest})
    for source in read('theory335-corpus-uniform.json')['sources']:
        for k in ('source_archive','metadata','file'):verify(source[k],source[k+'_sha256'])
        lines=(ROOT/source['file']).read_text().splitlines(keepends=True)
        for p in source['passages']:
            lo,hi=p['lines'];digest=sha256(''.join(lines[lo-1:hi]).encode()).hexdigest()
            need(digest==p['sha256'],'changed passage '+source['file']+' '+str(p['lines']))
            passages.append({'path':source['file'],'lines':p['lines'],'sha256':digest})
    source=read('theory335-corpus-overlap.json')['source']
    verify(source['archive'],source['archive_sha256']);verify(source['tex'],source['tex_sha256'])
    lines=(ROOT/source['tex']).read_text().splitlines(keepends=True)
    for p in read('theory335-corpus-overlap.json')['passages']:
        lo,hi=p['lines'];passages.append({'path':source['tex'],'lines':p['lines'],
          'sha256':sha256(''.join(lines[lo-1:hi]).encode()).hexdigest(),'root_read':True})
    for source in read('theory335-corpus-pole.json')['sources']:
        archive=str(Path(source['tex']).parent.parent/'source.tar')
        verify(archive,source['archive_sha256']);verify(source['tex'],source['tex_sha256'])
        lines=(ROOT/source['tex']).read_text().splitlines(keepends=True)
        for lo,hi in source['read_anchors']:
            passages.append({'path':source['tex'],'lines':[lo,hi],
              'sha256':sha256(''.join(lines[lo-1:hi]).encode()).hexdigest(),'root_read':True})
    p=read('theory335-pole.json')
    for path,digest in p['file_pins'].items():verify(path,digest)
    need({k:v for k,v in p.items() if k not in ('file_pins','validation','genealogy')}==pole.certificate(),
         'frozen metric certificate differs from current receiver')
    need(read('theory335-overlap.json')==overlap.certificate(),'geometric certificate drift')
    need(read('theory335-uniform.json')==uniform.certificate(),'uniform certificate drift')
    review=read('theory335-independent-review.json')
    current=dict(review['file_sha256_pins'])
    for receipt in review.get('followup_review_receipts',[]):
        current.update(receipt['file_sha256_pins'])
    for path,digest in current.items():verify(path,digest)
    need(review['overall']['tests_passed']==42,'peer test inventory')
    pub=read('theory335-publication.json')
    need(pub['grammar_added']==13 and pub['coordinates_added']==6 and pub['work_addresses']==18,'publication inventory')
    geometry=overlap.analyze(overlap.fixture())['analysis']['result']
    coord={c['id']:c for c in read('theory335-coordinate-delta.json')['records']}
    need(coord['coord-t335-map-degree-cup']['values']==[geometry['geometric_map']['degree'],
      geometry['cohomological_law_transport']['target_a_b'],geometry['cohomological_law_transport']['source_a_b']], 'map coordinate drift')
    need(coord['coord-t335-transported-filler-periods']['values']==geometry['class_filler_transport']['transported_route_difference_periods'],'transport coordinate drift')
    need(coord['coord-t335-composition-filler-periods']['values']==geometry['native_map_composition']['binary_cup_filler_comparison']['difference_periods'],'composition coordinate drift')
    state=uniform.analyze(uniform.fixture('representative-change'))['result']
    need(coord['coord-t335-shared-support-bounds']['values']==[state['point_outer_support_bound'],state['absorbed_point_outer_support_bound']],'support coordinate drift')
    need(coord['coord-t335-polar-inverse-bounds']['values']==[pole.energy_bounds(4,1)['coordinate_Hminus_m_inverse_bound'],pole.energy_bounds(5,2)['coordinate_Hminus_m_inverse_bound']], 'inverse coordinate drift')
    out={'schema':'Theory335EvidenceSourceAudit-v1','status':'passed','checker':pin('apoly/theory335_evidence_check.py'),
      'source_files_checked':files,'passages_checked':passages,'current_peer_versions_checked':current,
      'historical_review_pins_preserved_not_mistaken_for_current':True,
      'native_certificates_equal_current_outputs':3,'coordinate_cross_checks':5,
      'generic_audit_limitation':'Generic walk(path,sha256) sees none of the reader archive/tex/dictionary pins; this additional audit verifies their actual schemas.',
      'authority':'exact byte/value checks plus root reading; not a mathematical proof or automatic promotion',
      'automatic_promotions':0}
    install('theory335-evidence-source-audit.json',json_data(out))
    print('PASS current evidence and actual corpus pins',len(files),len(passages),flush=True)

if __name__=='__main__':check()
