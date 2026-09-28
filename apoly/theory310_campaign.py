"""Main-reviewed Theory310 publication specification."""
from theory257_adjudication import install,json_data
from theory310_interfaces import SPECS
COMPONENTS=[
 ('Hodge','Fixed genus-three quotients produce a non-Fermat algebraic sector','theory310-hodge.md','theory310-hodge.json',['Hodge','poly','factorization','fold'],'Remaining4200 is projector rank, not Hodge dimension;128 type-only directions still lack a producer; no general Hodge proof.'),
 ('lattice','Exact residual gluing and native minimum-six orbit','theory310-residual.md','theory310-residual.json',['RDIC','poly','factorization','fold','Hodge'],'All other nonframe minima, global zero-tail minimum, effectivity and saturation remain open.'),
 ('metric','Integral spectral gluing and four-port reopening','theory310-metric.md','theory310-metric.json',['Work2','poly','metrics','spectral','object-per-dimension'],'No regular-polyhedral realization; gluing labels do not determine hidden visibility; full hidden metric and operators remain necessary.'),
 ('Prym','Normalized Tate factors of the boundary curve retract','theory310-prym.md','theory310-prym.json',['Prym','Hodge','factorization','object-per-dimension'],'No octic/Prym bridge; no numerical pivot or explicit cycle equation; odd corner not covered by rank-one normalization.'),
 ('search','Four guarded services and predecessor-contact adjudication','theory310-search.md','theory310-native-probes.json',['search','meta-grammar','automata'],'Post-proof execution, not autonomous discovery or measured ranking gain; recipe is not expanded cycle equations.'),
 ('halo','Fresh blind and conditioned benchmark/corpus lanes','theory310-conditioned-halo.md','theory310-conditioned-halo.json',['benchmarks'],'All15 broad receiver obligations remain open.'),
 ('policy','Origin-grouped trajectory readiness','theory310-policy.md','theory310-policy.json',['search','trajectory'],'No independent temporal or lineage holdouts; no model training.')]
SCHEMAS=[(name,[ins],out,slug,['literal typed receiver only; retained output scope']) for (name,ins,out,_),slug in zip(SPECS,['Hodge','lattice','metric','Prym'])]
SCHEMAS += [
 ('FixedGenusThreeQuotient',['SmoothNativeOcticCurve','NamedEighthRoot'],'ConstantGenusThreeFactor','Hodge',['s² !=4; degree4; actual morphism; elliptic quotient is a subfactor']),
 ('CrossedSurfaceCorrespondence',['SignedFermatSurface','ResolvedDegreeEightGraph','PairCharacterFour'],'NativeHyperellipticTensorCorrespondence','Hodge',['64 base-point blowups; exceptional character exclusion; second-factor deck adapter']),
 ('RationalOrbitCycleSpanning',['NativeCrossedCycle','CompleteRationalCharacterOrbit','NonzeroAllCharacterCoefficients','OrthogonalCurveChannels'],'NativeRank336CycleReceiver','Hodge',['Vandermonde independence; all smooth s,t; old32 contained not disjoint']),
 ('OrthogonalResidualGluing',['NativeRank175Gram','ActualOrthogonalFrame','IntegralIntersectionLattices'],'ResidualAffineCosetNormDecomposition','lattice',['index16 gluing; degree not trace rank; no arbitrary independent integer projections']),
 ('CompleteCosetMinimumTransport',['EvenIntegralNativeRadical','NormSixWitness','CompleteThroughFourEnumeration','NativeIsometries'],'NativeTwelveClassMinimumSixOrbit','lattice',['full175 parity; nonframe; incomplete universal traversal is not used']),
 ('ProjectionGluingExponent',['RationalComplementaryLatticeSplit','ExactProjection'],'GluingExponentEqualsProjectorDenominator','metric',['order need not equal exponent; no metric premise for exponent statement']),
 ('NativeHiddenPortReopening',['ActualHiddenOperator','ExactMultiplicityFourEigenspace','FourNativeIntegerPorts'],'FourPortsNecessaryAndSufficient','metric',['native K7 unit metric; observed11 hidden10; retain lattice glue and load variance']),
 ('NormalizedCurveTateCorner',['NativeEvenCurveChowIdempotent','RankOneTateRealization','NonzeroRationalPivot','FiniteDimensionalCurveNilpotence'],'NormalizedBoundaryTateIsomorphism','Prym',['actual graded maps; factor16; not equality with preferred point projector; no general nilpotence'])]
WORKS=[]
def works(slug,*titles):WORKS.extend((t,'theory310-'+slug+'.md') for t in titles)
works('hodge','Fixed genus-three quotients before elliptic truncation','All-fibre orthogonality of four actual channels','Degree-eight surface resolution and exceptional exclusion','Second-factor deck conjugacy adapter','Rational orbit cycles and Vandermonde spanning','Rank336 native transport and304 new directions','Type-only rank128 residual retained')
works('residual','Rank127 norm residual with four-bit gluing','Actual nonframe zero-tail witness','Complete lower-norm enumeration and evenness','Twelve-class minimum-six native orbit','Incomplete universal search distinguished from exact coset proof')
works('metric','Saturated observed and hidden integer intersections','Projection denominator equals gluing exponent','Bilinear discriminant anti-isometry and1536-class gluing','Full metric-pencil reconstruction and load variance','Four-port reopening necessity and sufficiency','Zero glue label with nonzero hidden visibility')
works('prym','Finite rational pivot normalization of even curve corners','Source-scoped nilpotence and actual Tate retraction')
works('search','Frozen predecessor contacts and manual adjudication','Four guarded recipe and constructor services')
works('conditioned-halo','Fresh blind and corpus-conditioned benchmark halo')
works('policy','Four dependent origin families and closed learning gate')
works('main-integration','Independent review and campaign synthesis')
COORDS=[
 ['fixed-curve',[6,6,2,2,16],['h1','h2','f+','f-','total'],'Hodge','ConstantCurveFactorRanks',{'coefficient':'Q','scope':'actual smooth C_s; f1,f2 already included in h1,h2'}],
 ['nonfermat-growth',[10203,304,10507,4200],['previous covered projector','new algebraic directions','covered projector','complementary projector'],'Hodge','NativeAlgebraicityProjectorRanks',{'coefficient':'Q','scope':'all smooth named two-parameter fibres; remainder is not Hodge dimension'}],
 ['crossed-sector',[192,192,48,336,128],['AC','AD','overlap','proved union','type-only unpaid'],'Hodge','CrossedCycleSupportProfile',{'coefficient':'Q','scope':'rank128 not promoted; union contains old32'}],
 ['residual-glue',[127,48,2,16],['residual rank','frame rank','exponent','index'],'lattice','NativeResidualLatticeGluing',{'coefficient':'Z','scope':'full rank175 integer lattice, not a fractional cell'}],
 ['minimum-six',[6,12,4468],['proved minimum','native orbit size','complete exclusion nodes'],'lattice','NativeNonframeMinimumProfile',{'coefficient':'Z','scope':'one specified zero-tail orbit; not a global minimum oracle'}],
 ['K7-glue',[2,2,2,2,2,48],['Smith generator0','1','2','3','4','5'],'metric','NativeSpectralGluingInvariantFactors',{'coefficient':'Z','scope':'quotient order1536; exponent48; full lifts retained'}],
 ['K7-ports',[7,8,9,10],['e1','add e2','add e7','add e12'],'metric','NativeHiddenPortOpeningRanks',{'coefficient':'Q','scope':'four new integer scalar ports; original observed rank11'}],
 ['Tate-corners',[1,1],['D1 in degree2','D3 in degree4'],'Prym','NormalizedBoundaryTateRanks',{'coefficient':'Q','scope':'twists and16 transfer retained; D2 not rank-one Tate'}]]
if __name__=='__main__':install('theory310-publication-spec.json',json_data({'components':COMPONENTS,'schemas':SCHEMAS,'works':WORKS,'coordinates':COORDS}))
