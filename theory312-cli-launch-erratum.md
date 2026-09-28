# Theory312 CLI harness launch correction

The first full CLI harness tried to invoke `glibc-local-run` from a Python
process already running inside that compatibility mount namespace. Nested
`unshare` is unavailable. The info, query, grammar and coordinate v1 receipts
therefore record launch failure before the search backend was imported.

The corrected harness invokes its own `sys.executable` directly: subprocesses
inherit the already mounted runtime. Successful command receipts use a v2
suffix. This changes no mathematical evidence, backend, declared interface,
published atlas, or frozen search recipe. The failed receipts are retained.
