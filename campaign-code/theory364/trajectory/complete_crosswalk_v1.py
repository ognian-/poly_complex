"""Lossless author/root attachment crosswalk and final family audit; no probes."""
from hashlib import sha256
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent

def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)
def digest(x):return sha256(canonical(x).encode()).hexdigest()
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def write(name,x):
 p=OUT/name;assert not p.exists(),str(p);p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n');return pin(p)

ROOT_MAP={
 'cm-graph-hodge':['t364-fermat-graph-matrix-tensor-cycle-compiler','t364-fermat-graph-hodge-tensor-compiler'],
 'hermite-H9':['t364-equivariant-averaged-chow-projector-lift'],
 'all-S-affine':['t364-joint-snc-all-conic-affine-lifts'],
 'normal-araki-clock':['t364-quantitative-fullmetric-original-clock-entropy','t364-araki-normal-ancillary-clock-decay'],
 'beta-gem-selected':['t364-original-clock-dirichlet-gamma-realization','t364-original-selected-measure-Stein-characterization','t364-positive-cut-FoxH-clock-mixture'],
 'orientation-paired-nambu':['t364-global-orientation-density-tensor','t364-ordered-nambu-matrix-hostiles'],
 'unequal-full-cone':['t364-unequal-star-nonuniform-work2-radius'],
 'genuine-threecell-derived':['t364-heisenberg-mapping-torus-three-cell','t364-native-graph-Heisenberg-higher-receiver'],
 'admitted-history-local-prism':['t364-recorder-heisenberg-history-collision','t364-selected-branch-singular-prism-compiler'],
 'real-unital-eml-germ':['t364-real-EML-threejet-family','t364-analytic-germ-operation-congruence','t364-unital-HSI-enriched-Fold-boundary']}

def main():
 assert read('campaign-code/theory364/postchange/receipt.json')['status']=='PASS'
 manifest=read('campaign-code/theory364/trajectory/manifest-v1.json')
 validation=read('campaign-code/theory364/trajectory/validation-v1.json');assert validation['status']=='PASS'
 book=read('theory364-discovery-candidates-v2.json');assert book['adjudicated_by']=='root'and book['automatic_promotions']==0
 plan=read('campaign-code/theory364/trajectory/questions-actions-freeze-v5.json')
 ids={f['facet_id']:i for i,f in enumerate(book['facets'])}
 assert len(ids)==19 and set(ids)=={i for v in ROOT_MAP.values()for i in v}
 assert sum(len(v)for v in ROOT_MAP.values())==19
 rows=[]
 for family,rootids in ROOT_MAP.items():
  actions=[a for a in plan['actions']if a['mathematical_family']==family];assert len(actions)==4
  rows.append(dict(proposal_family=family,action_ids=[a['action_id']for a in actions],
   frozen_historical_author_attachment_ids=actions[0]['root_family_ids'],
   historical_field_name='root_family_ids',historical_field_interpretation='These frozen preparation strings are author attachment metadata, not asserted root facet identities.',
   exact_root_facet_ids=rootids,root_views=[dict(manifest=pin('theory364-discovery-candidates-v2.json'),json_pointer='/facets/'+str(ids[i]),record_canonical_sha256=digest(book['facets'][ids[i]]))for i in rootids],
   correspondence_authority='Manually explicit bounded author/root scope crosswalk; all actual root labels and guards remain in referenced records',
   new_authority_granted=False,independent_training_sample_increment=0,automatic_promotions=0))
 crosswalk=write('author-root-family-crosswalk-v1.json',dict(schema='Theory364AuthorRootFamilyCrosswalk-v1',rows=rows,root19_facet_coverage=True,
  root_book=pin('theory364-discovery-candidates-v2.json'),root_guard_review=pin('campaign-code/theory364/root/policy-action-review-v1.json'),
  frozen_actions=pin(OUT/'questions-actions-freeze-v5.json'),all40_actions_crosswalked=True,author_ids_equal_root_ids_claimed=False,automatic_promotions=0))
 refs=[pin(p)for p in sorted(OUT.glob('*'))if p.is_file()and p.name!='freeze-manifest.json']
 final=write('manifest-v2.json',dict(schema='Theory364TrajectorySupplementManifest-v2',prior_manifest=pin(OUT/'manifest-v1.json'),
  retained_projection_validation=pin(OUT/'validation-v1.json'),author_root_crosswalk=crosswalk,
  root_guard_review=pin('campaign-code/theory364/root/policy-action-review-v1.json'),
  source_branch_capture='All146 actual prospective calls and every full postchange branch; no assertion-only substitution',
  mathematical_companions='Graph3750/7500, cone159=24new+135inputs, GEM105 and all recorder rows stay in single respective families',
  source_queries=0,new_guard_checks=0,native_checker_calls=0,effective_independent_training_samples=0,readiness='closed',
  first_origin_discovery_claim=False,model_fitted=False,training_performed=False,weights_created=False,automatic_promotions=0))
 seal=write('final-freeze-manifest-v2.json',dict(schema='Theory364TrajectoryFinalFreezeManifest-v2',manifest=final,crosswalk=crosswalk,
  validation=pin(OUT/'validation-v1.json'),artifact_refs=refs+[final],all_reference_hashes_valid=all(pin(r['path'])==r for r in refs),
  source_queries=0,native_checker_calls=0,new_guard_checks=0,effective_independent_training_samples=0,automatic_promotions=0))
 print(canonical(dict(final_manifest=final,seal=seal,root_facets=19,actions=40,new_guard_checks=0)))
if __name__=='__main__':main()
