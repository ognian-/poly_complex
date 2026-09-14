# Strassen cost frontier

Claim 147.156. At one level, naive cost is 8M+4A and Strassen cost is 7M+18A.  Strassen wins
only when one multiplication costs more than fourteen additions under this
minimal scalar model.  Hardware extraction must also price communication,
parallel depth, layout, and temporary storage.

> **Freeze evidence, not ontology.**
