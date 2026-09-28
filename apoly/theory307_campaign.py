"""Main-reviewed campaign specification, not a generated theorem count."""
from theory257_adjudication import install,json_data
from theory307_interfaces import SPECS
COMPONENTS=[
 ('Prym','Rational singular tau and repaired boundary Chow projectors','theory307-prym.md','theory307-characters.json',['Prym','Hodge','factorization','object-per-dimension'],'Exact E_eta versus graph-average equality and octic correspondence remain open.'),
 ('repair','Noncommutative one-sided projector repair','theory307-prym.md','theory307-projectors.json',['Work2','factorization','fold'],'No canonical or multiplicative graded split from cumulative data alone.'),
 ('lattice','Exact norm-bearing radical code','theory307-integral.md','theory307-integral.json',['poly','factorization','fold','Hodge'],'Rank127 orthogonal residual and63 zero-tail directions; no ambient saturation.'),
 ('metric','Port-complete compositional metric realizations','theory307-metric.md','theory307-metric.json',['spectral','Work2','fold','metrics'],'Native cellular gluing and future undeclared ports need new producers.'),
 ('search','Question-to-interface local constructions','theory307-search.md','theory307-native-probes.json',['search','meta-grammar'],'No historical source-to-port bindings or ranking gain.'),
 ('halo','Fresh benchmark and corpus review','theory307-conditioned-halo.md','theory307-conditioned-halo.json',['benchmarks'],'All15 broad gates remain open.'),
 ('policy','Verifier-constrained trajectory readiness','theory307-policy.md','theory307-policy.json',['search','trajectory'],'No independent holdouts; training disabled.')]
SCHEMAS=[(name,[ins],out,slug,['literal rational instance; exact guards']) for (name,ins,out,_),slug in zip(SPECS,['Prym','repair','metric'])]
SCHEMAS += [
 ('RationalSingularTau',['ExponentTwoQuotient','SingularLocalization','RationalToddAndHonestKernels'],'RationalPrymFourierCorrespondence','Prym',['source-scoped geometric hypotheses; varieties still over C']),
 ('BoundaryRepair',['RationalPrymFourierCorrespondence','PointSupportedEtaCharacter','OneSidedCumulativeIdentities'],'RationalGradedBoundaryProjectors','repair',['actual Chow identities, not only realization']),
 ('NormFrame',['ActualOcticIntegralGram','RationalOrthogonalFrame','IntegralCodeWord'],'CertifiedRadicalCosetMinimum','lattice',['signed word integrality and full correction lattice required']),
 ('NativeNormOrbit',['CertifiedRadicalCosetMinimum','ActualIntegralS4Action'],'SignedMinimumEightOrbit','lattice',['retain all radical coordinates and carries']),
 ('RetainedPortComposition',['SymmetricPencils','PositiveMetrics','AllFutureCouplingPorts'],'ComposedObservedHiddenSpectrum','metric',['fixed metric; symmetric energy coupling, not native chain gluing'])]
WORKS=[]
def works(slug,*titles):WORKS.extend((t,'theory307-'+slug+'.md') for t in titles)
works('prym','Exponent-two rational localization on singular quotients','Honest Fourier kernels and rational Todd coefficients','Boundary support and correct perverse grading','One-sided Chow projector repair','Graph averaging comparison residual')
works('integral','Exact48-frame lower bound','Binary integrality code and2^44 minima','Signed144 native minimum-eight orbits','Full radical tails and strict noncode gap','Exact enumeration and floating-LDL hostile')
works('metric','All-port Krylov composition theorem','Retired ports and hidden determinant memory','Actual K7 invisible-mode activation','Feedback transfer and future-port reopening')
works('search','Frozen source-contact adjudication','Three literal constructors and hostile receivers')
works('conditioned-halo','Fresh blind four-client and conditioned source review')
works('policy','Grouped trajectory readiness and no training')
works('main-integration','Independent reviews and selective ring formalization')
COORDS=[
 ['eta-grades',[1,2,1],['H2','H3','H4'],'Prym','CharacterBettiVector',{'coefficient':'Q','scope':'point-supported eta; repaired rational Chow realizations'}],
 ['norm-frame',[175,48,127,44],['lattice','frame','orthogonal residual','code dimension'],'lattice','NormFrameProfile',{'coefficient':'Z','scope':'code binary section not a subgroup claim'}],
 ['radical-tails',[111,48,63],['radical','tail rank','zero-tail kernel'],'lattice','RankProfile',{'coefficient':'F2','scope':'actual full radical'}],
 ['signed-orbits',[144,8,8,6,8,12],['classes','minimum','orbits of6','size6','orbits of12','size12'],'lattice','NativeNormOrbitProfile',{'coefficient':'Z','scope':'signed weight-two family only'}],
 ['K7-composition',[21,11,11,10,0],['full','port retained','external minimal','old hidden','new hidden'],'metric','ObservedStateDimensions',{'coefficient':'Q','scope':'actual K7 chain component with noncellular rational spring'}]]
if __name__=='__main__':
 install('theory307-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))
