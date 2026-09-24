# Theory257 — a named receiver exposes a missing identity guard

This is a **purposive binding pilot**, additional to the frozen random tranche;
its failure must not be included in a random-sample error-rate estimate.

The inherited grammar P19943 produces BuildPrimeIndexObserverResult, whereas
P19947 advertises a generic TypedPacket input and BuildRecursiveLucasDAGResult
output. These declarations do not compose directly. Inspection of the actual
Theory193 receiver reveals a further necessary guard: a dictionary key used as
the root integer must equal the integer N inside its certificate.

`arithmetic_checks(packet)` in `apoly/theory193_recursive_lucas.py` checks the
packet's N. Its recursive wrapper previously did not compare that N with the
requested root/key. Consequently

    recursive_verify(9, {9: source_packet_for_3}) == True

using the actual source packet N=3, P=-8, Q=-7, D=92 and factorization N+1=2².
The arithmetic for3 is valid, but9=3·3 is composite. This does not invalidate
the originally named, internally consistent finite source certificates. It
does invalidate using that function as a verifier for arbitrary untrusted
key/packet families without its missing precondition.

`apoly/theory257_named_lucas.py` supplies a new, explicitly named receiver. It
checks literal integer fields, exact key/N identity, descending dependency
addresses, complete factor syntax and supplied child certificates. It calls the
inherited arithmetic gates with a fresh private cache only after those checks.
A budget stop is distinguished from certificate failure. It introduces neither
a factorization oracle nor a universal parameter-production claim.

The actual N=17 packet, with N+1=2·3² and the supplied N=3 child, passes.
Substituting the N=3 certificate under key9, omitting a child, deleting a factor,
or replacing N by a floating value is rejected. The old source stays unchanged.

This is a checked specialization of the certificate-verification part of the
old advertised construction, not an implementation of arbitrary P19947 or a
binding from the prime-index observer. Full factor acquisition remains an open
producer obligation. The practical lesson is precise: source-correct values
must still be bound to their named target before search may reuse a verifier.
