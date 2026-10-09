# Conditional local filesystem profile

The metadata profile requires trustworthy local metadata: every relevant byte
or path-route mutation changes at least one monitored dev/inode/size/mode,
mtime_ns/ctime_ns, uid/gid or link-count field. The process and kernel are
trusted. No adversarial concurrent writer may alter a pin or its route during
the guarded source operation. Root activation explicitly accepts this profile;
the booleans in the runtime describe these assumptions, rather than proving
them by inspecting the filesystem type.

Metadata restoration, metadata spoofing, coarse timestamps, untrusted remote
filesystems and filesystem snapshot restoration are outside this profile.
Matching metadata is not cryptographic equivalence on arbitrary filesystems.
The fixture demonstrating ordinary ctime behavior is only a finite software
control. Before/after checks cannot provide an operating-system read lease
around an unleased consumer. That stronger threat requires immutable storage,
read-only mounts/leases or consumers reading verified descriptors.

The complete inherited Parent362 and current extension checks run during
construction. The eager current-data source receiver is constructed and every
one of its pins must already match the backend map before sealing. The seal
hashes every physical pin and records every path component and symlink hop.
Later checks use three coherent metadata batches. Every changed signature
requires stable descriptor SHA256 with matching pre/post descriptor and route
signatures. Expected content digests never change. Physical symlink target
changes reject even when target bytes coincide. Nonblocking open and regular
descriptor checks reject file-type substitutions without a blocking FIFO read.

Failure stops and poisons the instance. It cannot trigger full-SHA fallback or
digest rebinding. An explicit `verification_mode='full-sha'` construction retains
the full inherited checks for unsupported metadata environments. The existing
`source_proposals()` API explicitly transitions an already valid instance into
permanent strict-full-SHA mode before selected-source expansion. Its new local
adapter preserves the exact inherited repository containment, selected/status
SHA and conflict guards. It hashes the complete proposed union at already
authorized physical occurrences, including external prefix pins. The old
whole-union `checked_path` loop rejected those authorized external pins; this
local correction does not admit a newly selected external source. The exact
strict pin map is the sealed prefix plus separately validated repository
expansions. This transition is separate from error recovery. No automatic metadata
reseal occurs; old native envelopes retain their exact source-pin comparison.

Native operations still run their complete inherited verifier and source SHA
loops. This profile accelerates backend brackets around advisory retrieval;
it does not replace native verification, source-card verification, reviewed
registry `records()` checks or advisory corpus/issued-source checks.

Prepared Theory365 retains this exact conditional algorithm and trusted-process boundary. Its eager closure combines retained Theory363 and new Prepared Theory365 pins before initialization; metadata restoration and arbitrary in-memory tampering remain outside the profile.
