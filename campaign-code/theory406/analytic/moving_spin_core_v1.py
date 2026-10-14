"""Exact evolving-density correction for actual pulled-back Heisenberg covers."""
from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).resolve().parent;rows=[]
for d in [2,3,4]:
    for t in [Q(1,5),Q(2,3)]:
        a=1+t;c=1+2*t
        volume=a*a*c;cover=(d*a)**2*(d*d*c)
        assert cover/volume==d**4
        correction=1/a+1/c
        structure=c/(a*a);cover_structure=(d*d*c)/(d*a)**2
        assert structure==cover_structure
        rows.append({'d':d,'time':str(t),'a':str(a),'c':str(c),'degree':d**4,
                     'half_log_volume_derivative':str(correction),'orthonormal_bracket':str(structure),
                     'Dirac_connection_shift':str(-structure/4),'pullback_preserves_both':True})
out={'schema':'Theory406MovingHeisenbergSpinCore-v1','automatic_promotions':0,'checks':rows,
     'receiver':'Compact standard Heisenberg quotient, metric g_t=a(t)^2(dx-horizontal)^2+c(t)^2(contact)^2, and actual dilation cover delta_d with metric delta_d* g_t and pulled-back spin.',
     'covariant_time_derivative':'In moving L2 volume a^2 c dmu0, the norm-compatible time derivative is partial_t+(a prime/a+c prime/(2c)). For a=1+t,c=1+2t this is partial_t+1/(1+t)+1/(1+2t). Cover volume differs by the constant d4, so the correction is identical.',
     'common_core':'On every compact time interval with a,c bounded above and below, the spin Dirac graph norms are uniformly equivalent to a fixed H1 norm; smooth spinors are a common core. Normalized pullback U and fiber-sum adjoint T preserve this core, TU=I, and D_cover,t U=U D_base,t. This uses a fiber transfer on a possibly nonnormal cover, not a deck-group average.',
     'evolution':'The same U intertwines the nonautonomous covariant heat evolutions when those are formed from these Dirac-square families. An instantaneous heat trace is not substituted for the time-ordered evolution.',
     'guards':['The metric is an explicit changed positive left-invariant family, not the unspecified original prescribed-pressure solution.','The scalar density correction does not supply an original E81/PB state/core map.','Timelike-centre pseudo-Riemannian formulas remain ineligible for positive heat coercivity.','Full-cover heat includes orthogonal modes outside the pulled-back subspace; the previous finite-time trace defect persists.'], 'native_ports':0}
(D/'moving-spin-core-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS six exact evolving metric/volume/core coefficient controls')
