from pathlib import Path
import json,hashlib
D=Path('campaign-code/theory413/geometry')

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
A='campaign-code/theory413/analytic/';I='campaign-code/theory413/integral-history/';R='campaign-code/theory413/root/marking/'
M={
 'quotient':([R+'mixed-torsion-points-output-v1.json'],'The actual mixed kernel is now named in the retained geometric period coordinates. This does not expand all quotient equations or supply the original higher cochain/deRham maps.'),
 'work2':([I+'work2-next-primal-v1.json',I+'work2-multiparameter-v1.json'],'The next actual primal Work2 chamber ends at a dual release after all81sector checks; global84/minimax and full native histories remain.'),
 'metric':([I+'work2-poincare-metric-v2.json'],'The actual discrete primal3cochain/dualgraph PD map and compact quotient metric agree through a signed unimodular matrix. Original deRham/current maps, complex/Hodge marking and physical generators remain.'),
 'inverse':([I+'pointset-morse-v1.json'],'The actual point-set map from W3 wedge175 addressed links is now a homotopy equivalence, using97relative Morse pairs and universal-cover link generators. Expanded inverse on prescribed Heisenbergcells, original attachments and diagonal remain.'),
 'q8':([I+'q8-lower-row-v1.json.gz'],'Actual original31/22cochain lower-row corrections are supplied overZ[1/15]. Higher section homotopies and totalH6 lifts/extensions remain; zero lower-row substitution fails.'),
 'building':([I+'building-infinite-v1.json',I+'padic-state-v1.json'],'An infinite bounded Hilbert boundary is supplied on chosen building cores. A separate compact Haar carrier has a faithful invariant trace-class state, but no injective bounded intertwiner transports the old bilateral-shift counting orbit; original equivariance/observer remain.'),
 'signed':([I+'signed-higher-strands-v1.json.gz'],'Exact signed LEFT strands12and13 are checked; the wrong sign fails. No all-degree acyclicity or original full resolution follows.'),
 'physical':([I+'physical-polynomial-v1.json'],'The actual pressure leading-term argument excludes every uniformly finite spatial polynomial velocity under the original endpoint data. Nonpolynomial solutions and the original full clock/operator comparison remain.'),
 'memory':([I+'cable-full-memory-v1.json'],'All324edge bubbles give the exact operator memory equation with retained initial detail and original observation reconstruction. Dropping detail loses edge means; entrywise kernel positivity and original nonlinear force are not inferred.'),
 'adder':([I+'linear-recorder-validation-v1.json',I+'digital-topology-v1.json'],'Fixed linear-form arithmetic compiles into one actual source scan with6T+2recorder steps. Finite or a.s.finite terminal-word decodings stay atomic and haveTV1 against atomless laws; adaptive arithmetic/native/physical clock remain.'),
 'dpp':([I+'dpp-history-couplings-v1.json',I+'digital-topology-v1.json'],'Actual maximal rational couplings retain distinct original history laws. Wasserstein prefix estimates do not implyTV convergence to an atomless clock or construct a random source.'),
 'as3':([I+'as3-actual-quotients-v1.json'],'The actual tracezeroAS3 quotient has corrected deck(y+1,v+y−1); old deck belongs to a trace−3quotient. Actual full crystalline/polarization/gluing operands remain.'),
 'filtered':([A+'witt-cech-output-v1.json'],'Actual regular-base degreezeroW4 Cech carry is supplied. Original positive ordinaryWitt forms, full derivedPD/Nygaard and solidlimit are distinct remaining maps.'),
 'octic':([I+'octic-actual-slice-v1.json'],'The actual(q,z8)center coordinate map exists; nonflatReesbasechange retains q-torsion and blocks automatic transfer of the ambient resolution. Stricttransform and24marks remain.'),
 'CIR':([A+'thorin-radius-output-v1.json',A+'atomic-modular-output-v1.json'],'The actual k2observer has a conservative quantitative radius; the actual edge-form and atomic scalar Hilbert domains remain distinct. Original physicalclock/globalinverse and full modular-covariant regularization need their literal adapters.'),
 'Thorin':([A+'thorin-radius-output-v1.json'],'A rigorous actualk2local radius is supplied; it is neither the oldk1radius nor a global inverse or native arbitrary-precision mechanism.'),
 'Mellin':([A+'normalizer-positive-output-v4.json',A+'normalizer-changed-output-v2.json'],'Higher-order subtraction improves the original selected normalizer under checked parameter and error bounds. Arbitrary parameter precision, original physical law and native Mellin compilation remain separate.'),
 'Gamma':([A+'normalizer-positive-output-v4.json',A+'thorin-radius-output-v1.json'],'Actual selected-normalizer higher subtraction and quantitativek2observer data are supplied. Their checked domains do not identify the original Gamma metric/history/clock or a global native compiler.'),
 'rotation':([A+'npt-tangent-output-v1.json'],'Six actual Cayley angular directions produce a strict simultaneous entropy-quotient decrease. All54state stationarity/global optimum and original smooth metric remain.'),
 'state':([A+'atomic-modular-output-v1.json',A+'entropy-receiver-output-v1.json'],'Full extension-state modular covariance has an explicit irregular-tail obstruction; bounded-density infiniteQMS entropy convergence has its own regularity guards. Neither supplies arbitrary normal-state/physical-clock comparisons.'),
 'AF':([A+'af-corner-adapter-output-v1.json'],'A declared noncentral five-projection compression has an actual state/expectation-preserving matrix-factor adapter. It is not the full inclusion, a Jones subfactor, Suzuki action or graph expectation with finite quasibasis.'),
 'spin':([A+'atomic-modular-output-v1.json'],'Actual degree-one edge-form smoothing is distinguished from degree-zero atomic vertex failure; head covariance differs from full extension-state covariance. The original physical generator/state/observer seam remains.'),
 'Witt':([A+'witt-cech-output-v1.json'],'The actual Witt difference includes nonlinear carry and satisfies the Cech identity. Degreezero regular-base cochains do not provide singular positive-degree forms, total filtered/solid maps or actualAS3crystal.'),
 'entropy':([A+'entropy-receiver-output-v1.json'],'Actual GEM differential-entropy convergence and a bounded-density infiniteQMS entropy estimate are supplied under their explicit analytic bounds. Digital finite laws remainTV-separated from atomless receivers.'),
 'PF':([A+'entropy-receiver-output-v1.json',A+'af-corner-adapter-output-v1.json'],'The completed PF density controls the new bounded-densityQMS estimates and actual unequal compressed-corner state weights. Neither proves arbitrary-state regularization or the original physicalClock.'),
 'period':([A+'period-de-rham-output-v1.json'],'The actual Eplus second-kind differential has marked Legendre coefficient3 and degree8pullbackcup24; full original134/Work2 chain-level multiplication and global family transport remain.')}
rows=[]
for role in ['analytic','integral-history']:
 old=json.load(open(f'campaign-code/theory412/{role}/proposed-records-v1.json'))['records']
 for r in old:
  fam=r.get('family_ids',r.get('semantic_family_ids'));assert set(fam)<=set(M)
  paths=sorted({p for k in fam for p in M[k][0]});assert all(Path(p).exists()for p in paths)
  rows.append(dict(ordinal=r['ordinal'],actual_receiver=r['actual_receiver'],owner=role,actual_current_evidence=[pin(p)for p in paths],statement=' '.join(M[k][1]for k in fam),remaining_operand='All exact inherited original completion predicates and the receiver-specific residuals in the listed current outputs remain, except the explicitly supplied scoped operands.',source='Exact current primary outputs read and compared; final peer proposed record was pending at capture.',proposed_record_pending_at_capture=not Path(f'campaign-code/theory413/{role}/proposed-records-v1.json').exists(),independent_execution_credit=0,automatic_promotions=0))
(D/'peer-actual-evidence-handles-v1.json').write_text(json.dumps(dict(schema='Theory413GeometryPeerActualEvidenceHandles-v1',rows=rows,duplicate_execution_credit=0,automatic_promotions=0),indent=2)+'\n')
print('PASS',len(rows),'actual peer evidence handles')
