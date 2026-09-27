/* Read-only independent reconstruction: no producer or prior tracer imports. */
const fs = require('fs');
const crypto = require('crypto');
const assert = require('assert').strict;
const path = require('path');
const root = path.resolve(__dirname, '..');
const read = p => JSON.parse(fs.readFileSync(path.join(root, p), 'utf8'));
const hash = p => crypto.createHash('sha256').update(fs.readFileSync(path.join(root, p))).digest('hex');
const digest = x => crypto.createHash('sha256').update(JSON.stringify(x)).digest('hex');
const watched = ['theory287-ac-design.md', 'theory287-ac-design.json', 'theory287-ac.json',
  'apoly/theory287_ac.py', 'apoly/theory285_ac.py', 'apoly/theory284_ac.py',
  'apoly/theory281_ac.py', 'apoly/theory279_ac.py', 'apoly/theory271_ac.py',
  'apoly/theory264_ac_receiver.py', 'theory287-ac-independent-review-design.md'];
const before = watched.map(p => ({path: p, sha256: hash(p)}));
const design = read('theory287-ac-design.json'), data = read('theory287-ac.json');
const clone = x => JSON.parse(JSON.stringify(x));
const inverse = w => [...w].reverse().map(x => -x);
function reduce(w) {
  const stack = [];
  for (const a of w) {
    assert(Number.isInteger(a) && Math.abs(a) >= 1 && Math.abs(a) <= 2);
    if (stack.length && stack[stack.length - 1] === -a) stack.pop(); else stack.push(a);
  }
  return stack;
}
const length = s => s[0].length + s[1].length;
function trace(source, moves) {
  let state = clone(source);
  const states = [clone(state)];
  for (const id of moves) {
    assert(Number.isInteger(id) && id >= 0 && id < 14);
    if (id < 2) state[id] = inverse(state[id]);
    else if (id < 6) {
      const i = Math.floor((id - 2) / 2), j = 1 - i;
      state[i] = reduce(state[i].concat(id % 2 === 0 ? state[j] : inverse(state[j])));
    } else {
      const i = Math.floor((id - 6) / 4), a = [1, -1, 2, -2][(id - 6) % 4];
      state[i] = reduce([a].concat(state[i], [-a]));
    }
    states.push(clone(state));
  }
  const sizes = states.map(length);
  return {states, target: state, vector: [moves.length, Math.max(...sizes), sizes.reduce((a,b) => a+b, 0)]};
}
function certificate(c, source, moves, t) {
  assert.equal(c.spec, 'ac-r2-v1');
  assert.deepEqual(c.source, source); assert.deepEqual(c.moves, moves);
  assert.deepEqual(c.target, t.target);
  assert.deepEqual([c.atomic_length, c.peak_total_length, c.work], t.vector);
  assert.equal(c.states_digest, digest(t.states));
}
function orbit(source) {
  const keys = [];
  for (const permutation of [[0,1],[1,0]]) for (const a of [1,-1]) for (const b of [1,-1]) {
    const signs = [a,b], image = {};
    permutation.forEach((v,i) => {image[v+1] = signs[i]*(i+1);});
    keys.push(JSON.stringify(permutation.map((v,i) => {
      const w = source[v].map(x => Math.sign(x)*image[Math.abs(x)]);
      return signs[i] === 1 ? w : inverse(w);
    })));
  }
  return keys.sort()[0];
}
const historical = Array.from({length: 9}, (_,i) => `theory${265+i}-ac-freeze.json`)
  .concat(['theory274-ac-design.json','theory279-ac-design.json','theory280-ac-design.json']);
const exclusions = new Set();
function collect(v) {
  if (!v || typeof v !== 'object') return;
  if (!Array.isArray(v) && Array.isArray(v.source) && v.source.length === 2
      && v.source.every(w => Array.isArray(w) && w.every(a => Number.isInteger(a) && [1,2].includes(Math.abs(a))))) {
    if (v.source.every(w => JSON.stringify(reduce(w)) === JSON.stringify(w))) exclusions.add(orbit(v.source));
  }
  for (const child of Object.values(v)) collect(child);
}
for (const p of historical) collect(read(p));
for (let n=281; n<=286; n++) {
  const p = `theory${n}-ac-design.json`; historical.push(p);
  for (const row of read(p).cases || []) exclusions.add(orbit(row.source));
}
assert.equal(exclusions.size, design.excluded_orbits);
function hashedWord(n, label) {
  const out = [];
  for (let block=0; out.length<n; block++) {
    const bytes = crypto.createHash('sha256').update(`${design.salt}${label}:${block}`).digest();
    for (const byte of bytes) {
      const alphabet = [1,-1,2,-2].filter(a => !out.length || a !== -out[out.length-1]);
      if (byte >= 256 - 256 % alphabet.length) continue;
      out.push(alphabet[byte % alphabet.length]); if (out.length === n) break;
    }
  }
  return out;
}
function determinant(s) {
  const exponent = (w,g) => w.reduce((s,a) => s+(Math.abs(a)===g ? Math.sign(a) : 0),0);
  return exponent(s[0],1)*exponent(s[1],2)-exponent(s[0],2)*exponent(s[1],1);
}
const seen = new Set(), regenerated = [], draws = [];
for (const lengths of [[5,6],[7,8],[9,10],[11,12]]) {
  let accepted = 0, draw = 0;
  while (accepted < 6) {
    const label = `(${lengths[0]}, ${lengths[1]}):${draw}`;
    const source = lengths.map((n,i) => hashedWord(n, `${label}:${i}`));
    const key = orbit(source);
    if (Math.abs(determinant(source)) === 1 && !exclusions.has(key) && !seen.has(key)) {
      seen.add(key); regenerated.push({id:`escape-${lengths[0]}-${accepted}`, source, draw}); accepted++;
    }
    draw++;
  }
  draws.push({lengths, draws:draw, accepted});
}
assert.deepEqual(regenerated, design.cases);
assert.equal(data.cases.length, 72);
let attempts = 0, steps = 0, finalCertificates = 0, descentPaths = 0, descentSteps = 0;
let completionStops = 0, acquisitionStops = 0, nondecreasingAcquisitions = 0;
const summary = {}, gains = [];
for (const budget of design.budgets) summary[budget] = Object.fromEntries(design.arms.map(a => [a,
  {successes:0,calls:0,solved:[],escape_budget_stops:0}]));
for (const row of data.cases) {
  const original = design.cases.find(x => x.id === row.id);
  assert.deepEqual(row.source, original.source);
  assert(design.budgets.includes(row.budget));
  for (const arm of design.arms) {
    const r = row.arms[arm], base = r.base;
    assert.deepEqual(r.attempts.slice(0,base.attempts.length),base.attempts);
    assert.equal(base.calls,base.attempts.reduce((s,a) => s+a.native_calls_total,0));
    assert.deepEqual(base, row.arms.overlap.base);
    let paid = 0;
    for (const a of r.attempts) {
      assert(2*a.requested_moves.length <= row.budget-paid);
      const t = trace(row.source,a.attempted_native_moves);
      assert.deepEqual(t.states,a.literal_states);
      assert.deepEqual(t.vector,[a.attempted_native_moves.length,a.observed_peak,a.observed_work]);
      assert.equal(a.native_execution_calls,t.vector[0]); assert.equal(a.native_replay_calls,t.vector[0]);
      assert.equal(a.native_calls_total,2*t.vector[0]);
      certificate(a.prefix_replay,row.source,a.attempted_native_moves,t);
      if (a.certificate) certificate(a.certificate,row.source,a.attempted_native_moves,t);
      assert.equal(a.status,'completed'); assert.deepEqual(a.requested_moves,a.attempted_native_moves);
      assert(t.vector[0]<=96 && t.vector[1]<=96 && t.vector[2]<=8192);
      paid += a.native_calls_total; attempts++; steps += t.vector[0];
    }
    assert.equal(paid,r.calls); assert(paid<=row.budget);
    if (r.certificate) {
      const t=trace(row.source,r.certificate.moves);
      certificate(r.certificate,row.source,r.certificate.moves,t);
      assert.deepEqual(t.target,[[1],[2]]);
      assert(r.attempts.some(a => JSON.stringify(a.certificate) === JSON.stringify(r.certificate)));
      assert.equal(r.status,'found'); finalCertificates++;
    } else assert.equal(r.status,'bounded_no_certificate');
    const plans = [{source:row.source,plan:base.descent}];
    for (const s of r.symbolic_escape) {
      const acquisition = r.attempts.find(a => a.phases[0] === 'escape-row' && a.attempted_native_moves[0]===s.move);
      assert(acquisition);
      const endpoint=acquisition.prefix_replay.target;
      assert(length(endpoint)>=length(row.source)); nondecreasingAcquisitions++;
      plans.push({source:endpoint,plan:s.descent});
    }
    for (const {source,plan} of plans) {
      const t=trace(source,plan.path); assert.deepEqual(t.target,plan.target);
      let current=source, joined=[];
      for (const s of plan.rounds) {
        assert.deepEqual(s.source,current);
        const step=trace(current,s.moves); assert.deepEqual(step.target,s.target);
        assert.equal(length(s.target),s.new_length); assert(length(s.target)<length(current));
        current=s.target; joined.push(...s.moves);
      }
      assert.deepEqual(joined,plan.path); assert.deepEqual(current,plan.target);
      descentPaths++; descentSteps+=plan.path.length;
    }
    for (const e of r.escape_events) {
      if (e.status==='completion_budget_stop') {
        assert(e.needed>e.remaining && e.remaining>=0);
        const acquired=r.attempts.filter(a => a.phases[0]==='escape-row' && a.attempted_native_moves[0]<=e.move);
        assert.equal(e.remaining,row.budget-base.calls-acquired.reduce((s,a)=>s+a.native_calls_total,0));
        completionStops++;
      } else if(e.status==='acquisition_budget_stop') {assert(row.budget-r.calls<2); acquisitionStops++;}
    }
    const s=summary[row.budget][arm]; s.calls+=r.calls;
    if(r.certificate){s.successes++;s.solved.push(row.id);}
    s.escape_budget_stops+=r.escape_events.filter(e=>e.status.endsWith('budget_stop')).length;
  }
  if(row.arms['row-escape'].certificate&&!row.arms.overlap.certificate) gains.push({
    id:row.id,budget:row.budget,calls:row.arms['row-escape'].calls,
    source:row.source,certificate:row.arms['row-escape'].certificate});
}
assert.deepEqual(summary,data.summary);
assert.equal(attempts,data.independently_traced_attempts);
assert.equal(steps,data.additional_review_steps);
for(const pin of data.pins)assert.equal(hash(pin.path),pin.sha256);
for(const pin of before)assert.equal(hash(pin.path),pin.sha256);
console.log(JSON.stringify({schema:'Theory287ACIndependentReview-v1',automatic_promotions:0,
  reviewer:'path/source author, not AC producer',implementation:'separate JavaScript; no inherited decoder/reducer/tracer/orbit imports',
  design:'theory287-ac-independent-review-design.md',verdict:'accept within frozen panel and native budget scope',
  original_source_attempts_reconstructed:attempts,additional_native_review_steps:steps,
  final_certificates_reconstructed:finalCertificates,symbolic_descent_paths_reconstructed:descentPaths,
  symbolic_descent_review_steps:descentSteps,nondecreasing_acquisitions_checked:nondecreasingAcquisitions,
  completion_budget_stops_checked:completionStops,acquisition_budget_stops_checked:acquisitionStops,
  source_freshness:{cases:24,regenerated_all_draws:true,distinct_signed_orbits:seen.size,
    historical_excluded_orbits:exclusions.size,draws,historical_pins:historical.map(p=>({path:p,sha256:hash(p)})),
    limit:'fresh only modulo the declared eight signed row/ambient transformations; not all AC-equivalent presentations'},
  summary,gains,pins:before,watched_files_unchanged:true,full_search_rerun:false,
  caveats:['paid budget counts native execution plus replay, not symbolic CPU work',
    'all current attempts complete; cap-violating attempt behavior inspected but not exercised by these receipts',
    'noncertified sources are not claimed nontrivial or unreachable',
    'new row-escape questions share AC mechanism lineage; no independent learning holdout'],
  code_review_note:'run mutates inherited terminal.ALLOWANCE globally; safe in this sequential build, not a thread-safe public parallel service'},null,2));
