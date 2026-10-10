"""Fresh read-only primary-source questions, before owner constructor choice."""
import json, hashlib
from pathlib import Path
from datetime import datetime, timezone
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
def pin(p):
    b=p.read_bytes(); return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,obj):
    p=OUT/name
    if p.exists(): raise FileExistsError(p)
    p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
sources=[
 ('bounded-variation-signature-tree-quotient',ROOT.parent/'poly-assist/sources/arxiv/2609.12283v2/source/hambly_lyons_20260528.tex',[(66,84),(135,231),(275,370)],
  'Continuous based BV paths: total signature identifies tree-like equivalence; fixed truncations satisfy Chen but are not declared universally faithful. A forgotten backtrack is a hostile for retained history.'),
 ('halfline-initialized-all-rectangle-route',ROOT.parent/'openai/math/preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026/build/guarded-history.tex',[(514,670)],
  'Filled left history, separately constant tails, permanent absolute seam, three-cell append guard; source and image rectangles separately disjoint; mean-corrected Hamiltonian route valid near every rectangle. Force is manufactured from this chosen flow.'),
 ('upper-cylinder-prescribed-operations',ROOT.parent/'openai/math/preprints/The-Grothendieck-homotopy-hypothesis-via-elementary-expansions-September-24-2026/build/sections/03-partial-cylinders.tex',[(205,350)],
  'Original free construction order, preceding face operations, prescribed two endpoints, Yoneda representing maps and compatible glued boundary are required before a higher filler. No chain-only cell can be cast as a free coherator operation.'),
]
rows=[]
for sid,p,spans,reading in sources:
    lines=p.read_text().splitlines(keepends=True); sr=[]
    for a,b in spans:
        dest=OUT/'sources'/f'{sid}-{a}-{b}.tex';dest.parent.mkdir(exist_ok=True)
        if dest.exists(): raise FileExistsError(dest)
        dest.write_text(''.join(lines[a-1:b])); sr.append(dict(start=a,end=b,pin=pin(dest)))
    rows.append(dict(source_id=sid,full_source=pin(p),spans=sr,receiver_reading=reading,source_authority='source-scoped primary statement; independent receiver proof still needed'))
write('fresh-source-before-choice-v1.json',dict(schema='Theory368HigherHistoryFreshPrimaryPass-v1',created_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,owner='higher_history',constructors_selected=False,mirror_read_only=True,sources=rows,original_assignment=pin(ROOT/'campaign-code/theory368/scope-design/higher_history-context-v1.json')))
write('new-source-question-v1.json',dict(schema='Theory368ProspectiveNewDiscoveryRequests-v1',created_utc=datetime.now(timezone.utc).isoformat(),automatic_promotions=0,owner='higher_history',constructors_selected=False,original_293_unchanged=True,source_pass=pin(OUT/'fresh-source-before-choice-v1.json'),requests=[dict(request_id='new-discovery.higher-history.time-enriched-signature',question='For the actual initialized16symbol8controlbase49 recorder can a time-enriched bounded variation signature or exact moment observer retain ordered finite history and whole affine boxes while rejecting tree-like erasure and fixed-level universal faithfulness?',original_parents=['376-object-retained-transition','376-fold-full-tail-history','t356-true-recorder','recorder-native-chain-forcing-observer'],guards=['Total signature theorem has tree-like quotient and based continuous BV assumptions.','A fixed finite truncation requires an explicit history bound and marked clock; no universal history port.','Whole-box cochain prism requires literal branch maps, complete history, every seam and all-box route.','No solver for independently specified forcing and no automatic native promotion.'],falsifiers=['Forward then backward scalar path has trivial total signature while its two-step history is nonempty.','Different equal-net-displacement words have identical level-one signatures.','Remove initialized seam or branch tag and equal endpoint is not full retained history equality.'],first_origin_boundary='New source-specific request after original298 standalone arm, before this owner specific constructor selection; cannot claim original293 first origin.')]))
print('Fresh source pass and one genuinely new prospective question frozen; no constructor selected.')
