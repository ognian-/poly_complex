"""Freeze closure after the fully validated publication is committed."""
import json,re,subprocess
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def close():
 v=read('theory316-validation.json')
 for key in ('publication','mathematics_tests','formal','policy','trajectories','halo','runtime',
             'mechanisms','source_adjudication','blind','corpus','main_integration','staging','sketch_feedback','multiscale'):
  r=v[key];assert pin(r['path'])==r,key
 for r in v['commands']+v['independent_reviews']:assert pin(r['path'])==r
 tests=read('theory316-tests.json')
 counts=[int(re.search(r'Ran (\d+) tests',r['output']).group(1)) for r in tests['runs']]
 assert counts==v['Python_test_counts'] and all(r['exit_code']==0 and r['output'].rstrip().endswith('OK') for r in tests['runs'])
 formal=read('theory316-formal.json');assert formal['kernel_count']==5
 assert all(r['exit_code']==0 and 'sorryAx' not in r['output'] for r in formal['runs'])
 pub=read('theory316-publication.json')
 assert (pub['work_addresses'],pub['grammar_added'],pub['coordinates_added'])==(40,21,14)
 policy=read('theory316-policy.json');assert not policy['training_enabled']
 head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
 assert subprocess.check_output(['git','show',head+':theory316-validation.json'],cwd=ROOT)==(ROOT/'theory316-validation.json').read_bytes()
 names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0')
 def selected(p):
  if not p or p=='theory316-closure.json' or '__pycache__' in p:return False
  if p in ('search-current.json','search-manual.md','global-relation-complex-roadmap.md'):return True
  if any(s in p for s in ('theory316','Theory316','t316-')):return True
  m=re.fullmatch(r'work-(\d+)\.md',p)
  return bool(m and 40320<=int(m[1])<=40359)
 pins=[pin(p) for p in sorted(set(names)) if selected(p) and (ROOT/p).is_file()]
 assert sum(bool(re.fullmatch(r'work-\d+\.md',r['path'])) for r in pins)==40
 install('theory316-closure.json',json_data({'schema':'Theory316Closure-v1',
  'baseline_commit':'09d57415f6b1b75cc084197b85fd40bf785db37b','planning_commit':'1c6328f87',
  'mathematics_commit':'64e6d941b','validated_publication_commit':head,'work_range':[40320,40359],
  'evidence_pins':pins,'publication':pub,'Python_tests':{'campaign':counts[0],'common_operator':counts[1],'failures':0},
  'Lean_kernels':5,'CLI_checks':len(v['commands']),'native_constructed_results':13,'native_hostiles_and_budget_stops':21,
  'active_policy_receipt':v['policy'],'active_trajectories':v['trajectories'],'active_halo_receipt':v['halo'],
  'discoveries':{'cycle_class_field':'K(ell_s ell_t) inside supplied Galois cover; actual rational trace representatives',
   'three_face_coherence':'supported triple correction, separate graph-product realization',
   'filtered_formality':'actual differential endpoint ring Q[r,s]/(rs,r³+s³) and explicit zigzag',
   'geometric_companion':'real unfiltered de Rham of quotient projective bundle O plus O(1) over CP2',
   'relative_Hom':'actual target comparison G F^-1 preserving lower choices',
   'integral_Schur':'modulo3 residual0 or16/3, index3 zero-correction lattice',
   'multiplicative_fold':'one real octonion block followed by automorphism',
   'nonlinear_repair':'distance to compact G2 <= defect/2 inside radius1/2',
   'diffuse_spectrum':'kernel14t, zero gap, density exponent1/2, explicit reduced Mellin strip',
   'uniform_repair_separator':'localized ratio diverges as epsilon^-2 for weight u',
   'Euler_primitive':'all positive polynomial weights in characteristic zero finite linear quotient'},
  'recurring_lanes':{'blind_halo':'two fresh paired roles cover all four clients before corpus',
   'corpus':'three post-blind agent source packets plus root orthogonal packet; mirror read-only',
   'orthogonal':'invariant Euler primitive and actual projective-bundle reopening',
   'independent_review':'mathematics, search, literal services and append-only publication',
   'search':'62 source contacts adjudicated,4 sketches/3 completions/1 separator;11 primitives plus composed path; no new record bindings',
   'trajectory':{'episodes':policy['raw_episodes'],'origins':policy['origin_family_count'],'training':'off, no independent learned holdouts'},
   'unchanged_clients':'all15 broad obligations open; condensed-perfectoid no-change, discrete-Lie adjacent diagnostic; AC untriggered',
   'deferred':'native quotient-channel descent, transverse coherence, rational filtered geometric DB, noncentral correspondence product'},
  'authority':'written proof, exact computation, independent reconstruction, source premises and selective formal kernels remain distinct',
  'successor':'theory316-successor-seed.md','all_fifteen_broad_obligations_open':True,
  'authorized_continuation_position':'one requested extended campaign; no automatic successor',
  'all_required_bounded_work_complete':True,'automatic_promotions':0}))
 print('PASS Theory316 closure',len(pins),'pins',flush=True)
if __name__=='__main__':close()
