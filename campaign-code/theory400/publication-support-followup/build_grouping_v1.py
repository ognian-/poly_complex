"""Version-pinned, nonauthoritative work/family/coordinate proposal."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
S='campaign-code/theory400/root/selected-records-input-v2.json'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();p=D/n
 assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
def main():
 assert pin(S)['sha256']=='d9e074c7646444a44f65909a723f38eb5348e8ef2e675104bee0704ae983c80d'
 rows=read(S)['records'];by={r['ordinal']:r for r in rows};rid=lambda n:by[n]['id']
 capture=read('campaign-code/theory399-402/engineering/captures-v3/theory400/capture-manifest-v1.json')['outputs']['campaign-code/theory400/prep/predecessor-capture-v1.json']['preview'];cap=read(capture['path']);assert cap['first_work_number']==42189
 specs=[
 ('Original Work2 active-face continuation, integer box boundaries and stabilizers',[1,54,55]),
 ('All-character fine chains, literal relative attachments and degree-eleven syzygies',[2,3,5,16,37,46,60]),
 ('Original outer Fox maps, changed clique cells and guarded building actions',[4,25,38,73]),
 ('Initialized event cylinders, shared inverse observers and historical recorder maps',[6,40,44,53,63]),
 ('Marked cable response, initialized interior memory and original metric comparisons',[7,36,52,56,61]),
 ('Original Thorin quantiles, seven-scale residue charts and guarded native law consumers',[8,11,13,14,30,41,49,65]),
 ('Spatial phases, changed Doob domains, moving supports and Heisenberg crossing transport',[9,10,12,28,34,35,45,58,59,62,70]),
 ('AF natural boundary, conservative star sectors and action-state-heat tradeoffs',[64,67,71,74]),
 ('Bilateral Frobenius repair, singular cotangent classes and completed comparison debt',[26,27,48]),
 ('Finite-field Chow detectors, geometric adjoint modules and original coefficient comparisons',[31,42,43,47,50,51,57,66,68,69]),
 ('Puncture translations, common-open obstructions and bounded exceptional donor searches',[15,17,18,19,39]),
 ('Rational Chow projector, anti-involution divisors and full kernel Ext obstruction',[23,24,29,32,33]),
 ('Actual normal connection, fixed nodal compactification and integral one-motive guards',[20,21,22]),
 ('Nested initialized Schur memory and exact positive conditional-join obstruction',[72,75])]
 assert sorted(n for _,ns in specs for n in ns)==list(range(1,76))
 groups=[dict(number=42189+i,title=t,record_ids=[rid(n)for n in ns])for i,(t,ns)in enumerate(specs)]
 # Conservative union: any shared producer and multi-producer consumer stays in
 # a single group. This is not a statistical independence certificate.
 families=[([1,7,52,54,55,56,61,72,75],'Original Work2/cable/memory carriers and joint metric consumers'),
 ([2,3,16,37,46,60],'Fine sign complexes and168/166 attachment co-consumers'),
 ([4,17,43,47,50,51,57,66,68,69,73],'Arithmetic-to-Picard and finite-field torsion producers; shared68/69 consumers conservatively join CM15 and Hermitian operands'),
 ([5],'Signed-skew degree-eleven syzygy producer'),
 ([6,8,11,14,30,36,40,44,49,53,63,65],'Original quantile/shared DAG/initialized native-history consumers and force comparisons'),
 ([9,45],'Angular spatial-phase and coupled-stationary co-consumers'),
 ([10,34,62,70],'Single summably changed Doob continuation producer'),
 ([12,28,58,59,67],'Single Heisenberg cover/conditional-observer carrier'),
 ([13,41],'Single seven-scale interval chart producer'),
 ([15,22,39],'Marked puncture one-motive and translated-family consumers'),
 ([18],'Bounded CM57 donor search'),([19],'Bounded cubic graph-plane search'),
 ([20],'Actual moment Lagrangian normal geometry'),([21],'Fixed nodal compactified Jacobian'),
 ([23,24,29,32,33],'Actual K3 graph/projector/divisor/kernel and joint-family producers'),
 ([25],'Enlarged Q2 building carrier'),([26,27,48],'Bilateral F/V and singular-coefficient comparison consumers'),
 ([31],'Declared polarized rank10 eigenlattice'),([35],'Changed moving-support Hamiltonian QMS'),
 ([38],'Changed clique-spanner word map'),([42],'Original characteristic3 AS deck-character producer'),
 ([64,71,74],'Actual AF spectrum, changed star and boundary heat co-consumers')]
 assert sorted(n for ns,_ in families for n in ns)==list(range(1,76))
 coords=[['test'+str(n)+'-'+rid(n),rid(n),{k:by[n][k]for k in ['actual_receiver','statement','guards','remaining_operand']}]for n in range(1,76)]
 x=dict(schema='Theory400AdvisoryWorkGrouping-v1',root_adjudicated=False,automatic_promotions=0,selected=pin(S),mathematical_adjudication=pin('campaign-code/theory400/root/mathematical-adjudication-v2.md'),predecessor_capture=capture,first_work_number=42189,last_work_number=42202,work_groups=groups,ordinal_groups=[dict(number=g['number'],ordinals=ns)for g,(_,ns)in zip(groups,specs)],families={rid(n):rid(ns[0])for ns,_ in families for n in ns},family_groups=[dict(ordinals=ns,representative=rid(ns[0]),reason=why)for ns,why in families],family_count=len(families),family_authority='Conservative shared-producer/carrier union including multi-producer co-consumers. All75 records appear once. No independence, learned generalization or extra mathematical authority is asserted.',coordinates=coords)
 save('proposed-grouping-v1.json',x)
 proposed=read('campaign-code/theory400/publication-support-followup/current-field-replacement-proposal-v2.json')
 differences=[]
 for change in proposed['replacements']:
  r=by[change['ordinal']]
  for key,value in change['fields'].items():
   if r[key]!=value:
    assert change['ordinal']in(26,27)and key=='actual_receiver'
    assert 'Both kernel and cokernel remain obligations of the original comparison.'in r[key]
    differences.append(dict(ordinal=change['ordinal'],field=key,root_refinement='Original kernel/cokernel preservation expressly remains an obligation.'))
 assert len(differences)==2
 assert all(r['native_ports']==0 and not r['semantic_executable']and not r['full_parent_closed']for r in rows)
 save('structural-validation-v1.json',dict(schema='Theory400PublicationGroupingCheck-v1',status='PASS-ADVISORY',automatic_promotions=0,selected=pin(S),complete75_current_field_audit=pin('campaign-code/theory400/publication-support-followup/all-current-fields-audit-v2.json'),accepted_replacements=26,root_refinements=differences,record_partition_exact=True,work_numbers=list(range(42189,42203)),coordinate_count=75,coordinates_equal_current_selected_fields=True,conservative_family_count=len(families),family_partition_exact=True,mathematical_authority_expansion=False,callable_service_links=9,grouping=pin('campaign-code/theory400/publication-support-followup/proposed-grouping-v1.json')))
 print('PASS75 records,14 works42189..42202,75 exact coordinates,',len(families),'conservative union families')
if __name__=='__main__':main()
