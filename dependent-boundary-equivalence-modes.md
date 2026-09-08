# Dependent boundaries and seven equivalence modes

An executable boundary type now records carrier, coefficient, domain,
branch, seven-rank vector, variance, equivalence mode, and authority.  Exact
matching compares every field; changing only the domain and mode is enough
to block an exact composition.

Seven modes remain distinct: exact, guarded exact, chain homotopy, Morita,
source model, approximate, and search only.  Composition is explicit.
Search-tainted paths stay search-only, source transport stays a source
model, and incomparable chain-homotopy/Morita claims create an obligation.

Three first dependent schemas demonstrate why the types matter:
totalization derives degree from both geometric axes, Cech raises only its
own coordinate, and relative fold sets leaf rank to zero while producing a
residual indexed by the removed rank.  None overwrites the native input
type.

