# Theory267 — prevalidation live catalogue correction

Independent integration review found that two newly supplied support-detector
objects were serialized as flat vectors, while the exact constructor requires
single-row matrices. The native guard would reject both inputs; there was no
accepted false certificate. The frozen search experiment used correctly shaped
inputs and its results are unaffected.

The initial native catalogue and atlas manifest are retained. The corrected
`theory267-native-objects-v2.json` supplies [[0,0,2]] and [[3,-2,0]]. The new
`atlas-deltas/theory267/atlas/manifest-v2.json` is an empty mathematical delta
over v1, updating only the live catalogue reference and correction provenance.
The current entry point uses that v2 manifest. No mathematical record, original
payload, earlier receipt or source file is retroactively rewritten.

Final validation must execute all seven new catalogue inputs in their actual
interfaces and reject the original malformed shapes. This is a binding repair,
not a new theorem, extra training example or additional atlas discovery.
