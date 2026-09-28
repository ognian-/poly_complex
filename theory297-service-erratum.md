# Development receiver-label correction

Independent operational review caught an incorrect receiver-equation string
in the first three-service development probe: the actual inherited octic is
`x0^8+x1^8+x3^8+x4^8-x2^8-x5^8=0`, not the all-plus Fermat polynomial.
The supplied scheme equations and inverse-image substitutions were already
those of the signed receiver; no coordinate transport to an all-plus
polynomial was supplied. The label has been corrected and a direct
eight-orbit containment identity added as a regression.

`theory297-native-probes-final.json` and `theory297-search.json` are retained
development history, superseded by `theory297-native-probes-reviewed.json`
and `theory297-search-reviewed.json`. The original two-service
`theory297-native-probes.json` remains a historical intermediate receipt.
Only reviewed versions are current publication inputs. No published atlas
claim or geometric proof used the incorrect label.
