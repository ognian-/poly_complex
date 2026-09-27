/* Local-delta publication audit; deliberately no full atlas materialization. */
const fs=require('fs'),path=require('path'),crypto=require('crypto'),assert=require('assert').strict;
const {execFileSync}=require('child_process');
const root=path.resolve(__dirname,'..');
const absolute=p=>path.isAbsolute(p)?p:path.join(root,p);
const read=p=>JSON.parse(fs.readFileSync(absolute(p),'utf8'));
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(absolute(p))).digest('hex');
const sort=x=>Array.isArray(x)?x.map(sort):(x!==null&&typeof x==='object'?Object.fromEntries(Object.keys(x).sort().map(k=>[k,sort(x[k])])):x);
const canonical=x=>JSON.stringify(sort(x)).replace(/[\u007f-\uffff]/g,c=>'\\u'+c.charCodeAt(0).toString(16).padStart(4,'0'));
const digest=x=>crypto.createHash('sha256').update(canonical(x)).digest('hex');
const lines=p=>fs.readFileSync(absolute(p),'utf8').trim().split('\n').filter(Boolean).map(JSON.parse);
const spec=read('theory287-publication-spec.json'),pub=read('theory287-publication.json');
const atlas=read(pub.current.atlas),grammar=read(pub.current.grammar),coords=read(pub.current.coordinates);
let pins=0;
function allPins(x){
  if(!x||typeof x!=='object')return;
  if(typeof x.path==='string'&&typeof x.sha256==='string'&&/^[a-f0-9]{64}$/.test(x.sha256)){
    assert.equal(hash(x.path),x.sha256,x.path);pins++;
  }
  for(const v of Object.values(x))allPins(v);
}
for(const p of ['theory287-publication.json',pub.current.atlas,pub.current.coordinates,
  'theory287-policy.json','theory287-corpus.json','theory287-conditioned-halo.json','halo-deltas/theory287/manifest.json'])allPins(read(p));
assert.equal(spec.works.length,35);assert.equal(spec.schemas.length,16);assert.equal(spec.coordinates.length,12);
const saved={};
for(const [kind,pin] of Object.entries(pub.parent)){
  const old=execFileSync('git',['rev-parse',`4a719a077e991d952d7a7a534bce4a0eb481b29b:${pin.path}`],{cwd:root,encoding:'utf8'}).trim();
  const current=execFileSync('git',['hash-object',pin.path],{cwd:root,encoding:'utf8'}).trim();
  assert.equal(current,old);assert.equal(hash(pin.path),pin.sha256);
  saved[kind]=pin;
}
for(const p of ['theory286-policy.json','theory286-policy-correction.json','theory286-policy-clarification.md']){
  const blob=execFileSync('git',['show',`4a719a077e991d952d7a7a534bce4a0eb481b29b:${p}`],{cwd:root});
  assert.equal(crypto.createHash('sha256').update(blob).digest('hex'),hash(p));
}
assert.equal(hash(atlas.parent_manifest),atlas.parent_manifest_sha256);
const parent=read(atlas.parent_manifest);
assert.equal(atlas.parent_semantic_digest,parent.target_semantic_digest);
const rows={};
for(const [collection,delta] of Object.entries(atlas.deltas)){
  assert.equal(hash(delta.path),delta.file_sha256);
  const data=lines(delta.path),meta=atlas.collections[collection];
  assert.equal(data.length,delta.record_count);assert.equal(data.length,pub.new_counts[collection]);
  assert.equal(meta.parent_length,parent.collections[collection].target_length);
  assert.equal(meta.target_length,meta.parent_length+data.length);
  assert.equal(meta.target_length,pub.global_counts[collection]);
  data.forEach((r,i)=>{assert.equal(r.collection,collection);assert.equal(r.ordinal,meta.parent_length+i);allPins(r);});
  rows[collection]=data.map(r=>r.payload);
  assert.equal(new Set(rows[collection].map(r=>r.id)).size,data.length);
}
const nodeIds=new Set(rows.nodes.map(r=>r.id));
const parentNodeIds=new Set(lines(parent.deltas.nodes.path).map(r=>r.payload.id));
for(const e of rows.edges){assert(nodeIds.has(e.source)||parentNodeIds.has(e.source));assert(nodeIds.has(e.target)||parentNodeIds.has(e.target));}
const edges=new Map(rows.edges.map(e=>[e.id,e]));
assert.deepEqual([edges.get('t287-e-supplied-contour-service').source,edges.get('t287-e-supplied-contour-service').target],['t287-native','t287-mellin']);
assert.deepEqual([edges.get('t287-e-supplied-path-service').source,edges.get('t287-e-supplied-path-service').target],['t287-native','t287-search']);
for(const c of rows.higher_cells){assert(c.status.includes('not equality'));for(const e of c.incidence)assert(edges.has(e));}
for(const n of rows.nodes){assert.equal(n.semantic_executable,false);assert.equal(n.automatic_promotions,0);}
assert.equal(hash(grammar.parent_manifest),grammar.parent_manifest_sha256);
const pg=read(grammar.parent_manifest);
assert.equal(grammar.parent_length,pg.target_length);assert.equal(grammar.parent_target_digest,pg.target_digest);
assert.equal(hash(grammar.delta_path),grammar.delta_sha256);
const gr=lines(grammar.delta_path);
assert.equal(gr.length,16);assert.equal(grammar.target_length,44640);
gr.forEach((r,i)=>{assert.equal(r.ordinal,44624+i);assert.equal(r.payload.id,'P'+(44625+i));assert.equal(r.payload.arity,r.payload.input_sorts.length);assert.equal(r.payload.automatic_promotions,0);assert(r.payload.guards.length>=5);allPins(r);});
assert.deepEqual(gr.filter(r=>r.payload.semantic_executable).map(r=>r.payload.executor).sort(),['paired-gamma-contour-exact','path-algebra-defect-exact']);
assert.equal(hash(coords.jsonl),coords.jsonl_sha256);assert.equal(coords.target_count,695);assert.equal(coords.new_count,12);
assert.equal(coords.parent_count,read(coords.parent_manifest.path).target_count);
const cr=lines(coords.jsonl);assert.deepEqual(cr,coords.records);
for(const c of cr){
  assert.equal(c.shape[0],c.values.length);assert.equal(c.axes[0].labels.length,c.values.length);
  assert.equal(c.raw_value_hash,digest(c.values));assert.equal(c.shape_hash,digest(c.shape));
  const typed=Object.fromEntries(['carrier','coefficient','coordinate_type','values','axes','receiver_scope'].map(k=>[k,c[k]]));
  assert.equal(c.typed_value_hash,digest(typed));
  const local={...c};delete local.semantic_hash;assert.equal(c.semantic_hash,digest(local));allPins(c);
}
const cm={...coords};delete cm.digest;assert.equal(coords.digest,digest(cm));
const phase=atlas.top_level_overlay.phase_grouped_work_records;
assert.deepEqual([phase.first,phase.last,phase.count],[39361,39395,35]);
for(let i=0;i<35;i++){
  const w=phase.records[i],e=read(w.evidence.path);
  assert.equal(w.work,39361+i);assert.equal(e.work,w.work);assert.equal(e.title,spec.works[i][0]);
  assert.equal(e.source.path,spec.works[i][1]);assert(e.authority.includes('not an additional theorem'));
  allPins(w);allPins(e);
}
const config=read('search-current.json');assert.deepEqual(config,read('theory287-current-config.json'));
assert.deepEqual(config.data,pub.current);assert.equal(config.backend,'theory287_live_search_current');
assert.equal(hash('search-manual.md'),hash('theory287-search-manual-snapshot.md'));
const policy=read('theory287-policy.json');
assert.equal(policy.inherited_policy_correction.path,'theory286-policy-correction.json');
assert.deepEqual(policy.native_service_grouped_with,{'paired-gamma-contour-exact':'mellin','path-algebra-defect-exact':'search'});
assert.equal(policy.families,7);assert.equal(policy.trajectories.length,7);
assert.equal(new Set(policy.trajectories.map(t=>t.family)).size,7);
for(const key of ['training_enabled','reinforcement_learning_enabled','return_conditioning_enabled','temporal_holdout'])assert.equal(policy[key],false);
assert.equal(policy.effective_independent_sample_size,null);
for(const t of policy.trajectories){assert.equal(t.curated_after_outcomes,true);assert.equal(t.historical_execution_log,false);for(const s of t.steps)assert.equal(s.state_hash,digest(s.state));}
const blind=read('theory287-blind-halo.json'),halo=read('theory287-conditioned-halo.json');
const cards=halo.clients.flatMap(c=>c.obligations.map(({statement,...o})=>({client_id:c.client_id,...o}))).sort((a,b)=>a.id.localeCompare(b.id));
assert.deepEqual(cards,blind.obligation_cards);assert.equal(cards.length,15);
for(const c of halo.clients){assert.deepEqual(c.standing_residual_after,c.residual_before);assert.equal(c.hard_gate_status,'unchanged-open');}
const active=atlas.top_level_overlay.active_search;
assert.deepEqual([active.supplied_native_rules,active.supplied_native_interfaces,active.literal_catalogue_objects],[92,98,54]);
assert.equal(active.all_atlas_records_are_composable,false);
console.log(JSON.stringify({schema:'Theory287PublicationLocalAudit-v1',automatic_promotions:0,
  scope:'local deltas, source/evidence byte pins, parent metadata/prefix ordinal links; no full atlas/grammar semantic reconstruction',
  pins_checked:pins,baseline_parent_bytes_unchanged:true,old_policy_and_correction_bytes_unchanged:true,
  counts:pub.global_counts,delta_counts:pub.new_counts,works:[phase.first,phase.last,phase.count],
  grammar:{added:16,target:44640,executable_added:2},coordinates:{added:12,target:695,typed_hashes_valid:true},
  native_metadata_counts:[92,98,54],separate_service_crossedges:true,all_new_atlas_nodes_nonexecutable:true,
  policy:{families:7,dependent:true,training_enabled:false,explicit_parent_correction:true,service_mapping:policy.native_service_grouped_with},
  hard_obligations:{count:15,status:'unchanged-open',exact_cards_and_ASTs_preserved:true},
  current_configuration_matches_snapshot:true,current_manual_matches_snapshot:true,
  reviewed_pins:['theory287-publication-spec.json','apoly/theory287_publication.py','apoly/theory287_native.py',
  'apoly/theory287_live_search_current.py','theory287-main-integration.md','theory287-publication.json',
    pub.current.atlas,pub.current.grammar,pub.current.coordinates,'theory287-policy.json',
    'theory287-corpus.json','theory287-corpus-scope.md','theory287-polynomial-ideal-clarification.md',
    'theory287.md','search-manual.md','search-current.json'].map(p=>({path:p,sha256:hash(p)}))},null,2));
