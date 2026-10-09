"""Actual finite integral chain/cohomology shadow; no continuous-map claim."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from itertools import combinations
from hashlib import sha256
from collections import Counter
import gzip,json,time

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
PRIMES=ROOT/'campaign-code/theory367/orthogonal/native-Milnor-marked-flags-receipt-v1.json'
PROOF=ROOT/'campaign-code/theory367/orthogonal/native-Milnor-full-integral-adapter-proof-v1.md'
DLOG=ROOT/'campaign-code/theory367/continuity-prep/dlog-orthogonal-v1/advisory-proof-v1.md'

def pin(p):
    raw=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)
def save_new(name,value):
    path=HERE/name;raw=(json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
    with path.open('xb')as stream:stream.write(gzip.compress(raw,mtime=0)if name.endswith('.gz')else raw)
    return pin(path)
def enc(chain):return [[a,int(value)]for a,value in sorted(chain.items())if value]
def class_label(kind,value):
    if kind=='beta':return 'beta_'+str(value)
    return '1' if not value else 'xi_'+''.join(map(str,value))

def main():
    started=time.monotonic()
    marked=json.loads(PRIMES.read_text())['marked_extra_cohomology_generators']
    assert len(marked)==80
    graph=[dict(index=0,kind='zero-meridian',coordinate_axis=0,orientation=1)]
    for row in marked:
        v=row['cohomology_label'][1];bits=row['polynomial_bits'];degree=bits.bit_length()-1
        assert 2<=degree<=9
        for j in range(degree):graph.append(dict(index=len(graph),kind='root-meridian',v=v,root_index=j,
            polynomial_bits=bits,polynomial_degree=degree,orientation=1))
    assert len(graph)==570
    axes=(1,2,3)
    q={d:[(None,I)for I in combinations(axes,d)]+[(g['index'],I)for g in graph for I in combinations(axes,d-1)]if d else[(None,())]for d in range(4)}
    qi={d:{cell:i for i,cell in enumerate(q[d])}for d in range(4)}
    assert [len(q[d])for d in range(4)]==[1,573,1713,1711]
    classes=[]
    for d in range(4):
        classes.extend(dict(degree=d,kind='xi',axes=list(I),label=class_label('xi',I))for I in combinations(range(4),d))
        if d==3:classes.extend(dict(degree=3,kind='beta',v=row['cohomology_label'][1],
            label=class_label('beta',row['cohomology_label'][1]))for row in marked)
    assert len(classes)==95
    # Freeze the complete expected rows by the independent geometric marking
    # prescription BEFORE constructing F or evaluating any native cochain.
    expected=[];witnesses=[]
    for record in classes:
        d=record['degree']
        if record['kind']=='xi':
            I=tuple(record['axes']);cell=(0,tuple(i for i in I if i!=0))if 0 in I else(None,I)
            row={qi[d][cell]:1}
        else:
            row={qi[3][(g['index'],(1,2))]:1 for g in graph if g.get('v')==record['v']}
        expected.append(dict(label=record['label'],degree=d,cochain=enc(row)))
        witnesses.append(dict(label=record['label'],degree=d,Q_cell=min(row)))
    expected_ref=save_new('independent-expected-goal-v1.json',dict(schema='Theory367IndependentQChainShadowGoal-v1',
        source_cohomology_ranks=[1,4,6,84],Q_cell_counts=[1,573,1713,1711],Q_differentials_zero=True,
        coefficient='Z',pullback_rows=expected,primitive_independence_witness_cells=witnesses,
        all95_preserved=True,new_native_interfaces=0,actual_cellular_map_claimed=False))
    freeze_ref=save_new('freeze-manifest-v1.json',dict(schema='Theory367PuncturedSkeletonChainShadowFreeze-v1',
        baseline_role='existing full95 source algebra and literal80prime degrees are necessary inputs',
        pins=[pin(p)for p in(PRIMES,PROOF,DLOG,Path(__file__).resolve())]+[expected_ref],
        graph_generators=graph,graph_generator_count=570,root_generators=569,coefficient='Z',
        root79_omitted=True,graph_orientation='Positive meridians; graph factor before increasing torus axes1,2,3',
        geometric_root_values_or_joining_paths_supplied=False,root_indices_are_retained_formal_marks=True,
        Source_instances=0,automatic_promotions=0))
    sys.path.insert(0,str(ROOT/'apoly'))
    import theory348_integral as N
    assert N.CELL_COUNTS[:4]==(81,324,486,324)
    top=N.top_basis(79);duals=N.top_dual(79)
    coord={d:{I:N.coordinate_inclusion(d,{I:1},N.RETAINED)for I in combinations(range(4),d)}for d in range(4)}
    F={};baseline={};boundary_checks=0;columns=[]
    for d in range(4):
        F[d]=[];baseline[d]=[]
        for address,(g,I)in enumerate(q[d]):
            base=coord[d][I]if g is None else coord[d][(0,*I)]if g==0 else{}
            chain=dict(base)
            if d==3 and g not in(None,0)and I==(1,2):
                assert graph[g]['kind']=='root-meridian'
                chain=dict(top[('boundary',graph[g]['v'])])
            assert all(type(a)is int and type(c)is int and c for a,c in chain.items())
            assert not N.boundary(d,chain,N.RETAINED)
            boundary_checks+=1;F[d].append(chain);baseline[d].append(dict(base))
            columns.append(dict(degree=d,Q_address=address,graph_index=g,torus_axes=list(I),
                baseline_X_chain=enc(base),X_chain=enc(chain),inserted_beta_v=graph[g]['v']if d==3 and g not in(None,0)and I==(1,2)else None))
    assert boundary_checks==3998
    source_cochains=[];source_tables=[]
    for record in classes:
        d=record['degree']
        if record['kind']=='xi':
            I=tuple(record['axes']);cochain={a:1 for a in range(81)}if d==0 else N.cubical.seam_cochain(I)
            primal=coord[d][I]
        else:cochain=duals[('boundary',record['v'])];primal=top[('boundary',record['v'])]
        source_cochains.append(cochain)
        source_tables.append(dict(record,actual_X_cochain=enc(cochain),actual_X_primal_cycle=enc(primal)))
    source_closure_checks=0
    for record,cochain in zip(classes,source_cochains):
        if record['degree']<3:
            for boundary in N.boundary_columns(record['degree']+1,N.RETAINED):
                assert N.evaluate(cochain,boundary)==0;source_closure_checks+=1
    actual=[];pullbacks=[];baseline_beta_evaluations=0;pull_evaluations=0
    for record,cochain in zip(classes,source_cochains):
        d=record['degree'];row={}
        for j,chain in enumerate(F[d]):
            value=N.evaluate(cochain,chain);pull_evaluations+=1
            if value:row[j]=value
        if record['kind']=='beta':
            for chain in baseline[3]:
                assert N.evaluate(cochain,chain)==0;baseline_beta_evaluations+=1
        pullbacks.append(row);actual.append(dict(label=record['label'],degree=d,cochain=enc(row)))
    assert canonical(actual)==canonical(expected)
    bydegree={d:[i for i,r in enumerate(classes)if r['degree']==d]for d in range(4)}
    for d,indices in bydegree.items():
        for i in indices:
            for j in indices:
                assert pullbacks[i].get(witnesses[j]['Q_cell'],0)==int(i==j)
    # Primitive95column minor: every graded block is the exact identity.
    witness_ref=save_new('primitive95-witness-v1.json',dict(coefficient='Z',
        cells=witnesses,graded_identity_block_sizes=[1,4,6,84],determinant=1,
        module_leftinverse='Evaluate at the displayed95same-degree Qcell witnesses; no ring-leftinverse claim.'))
    def q_basis_product(a,b,max_degree=3):
        g,I=a;h,J=b
        if(g is not None and h is not None)or set(I)&set(J):return None,0
        degree=len(I)+len(J)+int(g is not None)+int(h is not None)
        if degree>max_degree:return None,0
        sign=(-1)**(len(I)*int(h is not None)+sum(i>j for i in I for j in J))
        return(g if g is not None else h,tuple(sorted(I+J))),sign
    def q_cup(d,A,e,B):
        if d+e>3:return{}
        out={}
        for a,ca in A.items():
            for b,cb in B.items():
                cell,sign=q_basis_product(q[d][a],q[e][b])
                if sign:
                    target=qi[d+e][cell];out[target]=out.get(target,0)+sign*ca*cb
        return{a:c for a,c in out.items()if c}
    cup_records=[];actual_native_cups=0
    for i,left in enumerate(classes):
        for j,right in enumerate(classes):
            d,e=left['degree'],right['degree']
            q_product=q_cup(d,pullbacks[i],e,pullbacks[j])
            if d+e>3:actual_pull={}
            else:
                native=N.cubical.cup(d,source_cochains[i],e,source_cochains[j]);actual_native_cups+=1
                actual_pull={a:value for a,chain in enumerate(F[d+e])if(value:=N.evaluate(native,chain))}
            assert actual_pull==q_product,(left['label'],right['label'])
            cup_records.append(dict(left=left['label'],right=right['label'],degree=d+e,Q_product=enc(q_product)))
    assert len(cup_records)==9025 and actual_native_cups==253
    # Hostile: extend the same additive chain map to the FULL4D product
    # by F4=0. Since dQ=0 this is still a chain map, but the full cup fails.
    q4=[(g['index'],(1,2,3))for g in graph];q4i={cell:i for i,cell in enumerate(q4)}
    assert len(q4)==570
    full_fourfold={(0,(1,2,3)):1}
    assert q4i[(0,(1,2,3))]==0
    full_beta_defects={record['label']:[[q4i[(g['index'],(1,2,3))],1]for g in graph if g.get('v')==record['v']]
                       for record in classes if record['kind']=='beta'}
    assert len(full_beta_defects)==80 and sum(map(len,full_beta_defects.values()))==569
    hostile_ref=save_new('full4D-additive-extension-hostile-v1.json',dict(schema='Theory367FullQAdditiveExtensionCupHostile-v1',
        full_Q_cell_counts=[1,573,1713,1711,570],all_Q_differentials_zero=True,
        F4_columns=[dict(Q4_address=i,graph_index=g,X4_chain=[])for i,(g,I)in enumerate(q4)],
        original_X_C4_is_zero=True,original_C4_added=0,full_F_remains_additive_chain_map=True,
        full_F_induced_pullback_is_not_ring_homomorphism=True,
        coordinate_fourfold_cup=dict(source='xi_0 xi_1 xi_2 xi_3 = 0 in H*(X)',
            full_Q_product=[[q4i[cell],c]for cell,c in full_fourfold.items()],nonzero_primitive=True),
        beta_times_xi3_cup_defects=full_beta_defects,
        conclusion='dF=0 and all cup checks on the3skeleton do not supply an actual continuous map or cochain-DGA producer.'))
    qtables_ref=save_new('Q-chain-map-columns-v1.json.gz',dict(schema='Theory367ActualFiniteQToXCubicalChainShadow-v1',
        coefficient='Z',Q_differentials='All zero; graph×minimalT3 product three-skeleton',
        Q_cell_counts=[1,573,1713,1711],graph_generators=graph,
        Q_orientation='Graph factor before increasing torus axes1,2,3; positive graph meridians',
        X_orientation='Actual signed cubical axes0<1<2<3 in the retained81/324/486/324 source',
        retained_X_root=79,X_C4_added=0,columns=columns))
    source_ref=save_new('source95-primal-dual-tables-v1.json.gz',dict(source='Actual existing marked H*(X;Z) basis; necessary input',
        native_source_cell_counts=[81,324,486,324],root=79,classes=source_tables))
    pull_ref=save_new('full95-actual-pullback-v1.json',dict(coefficient='Z',rows=actual,
        expected_goal=expected_ref,primitive95_witness=witness_ref))
    cups_ref=save_new('all95-basis-cup-identities-v1.json.gz',dict(Q_product='Truncated graph exterior ring: graph×graph=0; torus exterior with graph-first Koszul sign',
        source_basis_pairs=9025,actual_source_cubical_cups_evaluated=253,identities=cup_records))
    imports=[]
    for module in sys.modules.values():
        path=getattr(module,'__file__',None)
        if path:
            path=Path(path).resolve()
            if path.is_relative_to(ROOT/'apoly')and path.suffix=='.py':imports.append(pin(path))
    for ref in json.loads((HERE/'freeze-manifest-v1.json').read_text())['pins']:
        assert pin(ROOT/ref['path'])==ref
    receipt=dict(schema='Theory367ActualPuncturedSkeletonChainShadowReceipt-v1',status='PASS',
        authority='Actual finite Z-chain construction and exact marked cohomology/cup shadow; independent expected tables; root adjudication separate',
        freeze=freeze_ref,expected_goal=expected_ref,Q_chain_map=qtables_ref,source95_tables=source_ref,
        actual95_pullback=pull_ref,primitive95_witness=witness_ref,all_basis_cups=cups_ref,
        full4D_hostile=hostile_ref,actual_source_import_pins=sorted(imports,key=lambda r:r['path']),
        Q_cell_counts=[1,573,1713,1711],Q_total_cells=3998,Q_differentials_zero=True,
        actual_dF_zero_column_checks=boundary_checks,source_cochain_closure_checks=source_closure_checks,
        actual_degreewise_cochain_pull_evaluations=pull_evaluations,
        baseline_beta_evaluations_checked_zero=baseline_beta_evaluations,
        nonzero_chain_columns=[sum(bool(chain)for chain in F[d])for d in range(4)],
        source_cohomology_ranks=[1,4,6,84],all95_pullbacks_equal_complete_expected_goal=True,
        primitive95_minor_determinant=1,all9025_basis_cup_identities_verified=True,
        actual_source_cubical_cups_evaluated=253,full4D_additive_extension_ring_hostile_verified=True,
        graph_generators=570,root_generators=569,coefficient='Z',retained_root79=True,
        original_C4_added=0,actual_cellular_map_constructed=False,
        actual_pinch_neighborhoods_or_whiskers_supplied=False,singular_cochain_or_DGA_map_claimed=False,
        Source_instances=0,new_native_interfaces=0,automatic_promotions=0,
        old_source_checker_scripts_replayed=False,wall_seconds=round(time.monotonic()-started,6),
        remaining_debt=['Supply actual graph meridians/basepoints/joiningpaths and cellular baseline realization.',
            'Retain actual relative3cell pinch neighborhoods, based whiskers and sphere maps, with attaching-map compatibility.',
            'Compare actual singular/cochain pullback; this chain/cohomology shadow alone is not a DGA or continuous producer.'],
        existing_pending_facet_input_only=True,activated_scientific_admissions_changed=0)
    save_new('exact-receipt-v1.json',receipt)
    print(json.dumps(dict(status='PASS',Q_cell_counts=receipt['Q_cell_counts'],dF_columns=boundary_checks,
        all95_expected=True,cup_identities=9025,primitive_minor=1,full4D_hostile=True,
        wall_seconds=receipt['wall_seconds'],Source_instances=0),sort_keys=True),flush=True)

if __name__=='__main__':main()
