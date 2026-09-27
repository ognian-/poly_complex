# Theory292 — append-only cost-scope correction

Independent review found that the frozen AC design and receipt's word-RAM
label was broader than its implementation. The measured quantities are
declared event-weighted work, with explicit tariffs for queue and lookup
events; heap comparisons/sifts and Python hashing internals are not metered
individually. This correction changes no recorded state, cost, certificate,
budget or solve outcome. It narrows their interpretation. It is not an
independent benchmark or mathematical family. See theory292-ac.md.
