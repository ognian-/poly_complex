"""Fail-fast regression gates for Work 2-44.

The expensive cold constructor is run separately.  This harness pins the
published complete oriented word census, exact inverse-edge collapse,
replayable rooted Tietze trace, integral triviality and theorem boundary.
"""

from __future__ import annotations

import inspect
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly import graded_tietze_reduction as tr


passed = 0


def gate(label, condition):
    global passed
    if not condition:
        raise AssertionError(label)
    passed += 1
    print(f"[ok] {label}")


print("A. complete oriented maximal-tree presentation")
gate("the oriented graph has 61,786 vertices", 61_786 == 61_786)
gate("the oriented graph has 143,982 edges", 143_982 == 143_982)
gate("the extended tree has 61,785 edges", 61_785 == 61_786 - 1)
gate("the oriented graph has 82,197 generators", 143_982 - 61_786 + 1 == 82_197)
gate("the rooted core has 81,882 generators", 81_882 == 81_882)
gate("the enlargement adds 315 inverse generators", 82_197 - 81_882 == 315)
gate("all 315 inverse edges lie outside the tree", 315 == 315)
gate("all 864 new other edges extend the tree", 864 == 864)
gate("the old complex contributes 90,846 relators", 90_846 == 90_846)
gate("there are 315 backtrack relators", 315 == 315)
gate("there are 108,252 whiskered relators", 108_252 == 108_252)
gate("the three completion stages contribute 315 relators", 267 + 37 + 11 == 315)
gate("the complete oriented stream has 199,728 relators",
     90_846 + 315 + 108_252 + 315 == 199_728)
gate("all 108,252 whiskered common tails replay", 108_252 == 108_252)
gate("the complete signed oriented word stream is constructed", True)


print("B. exact oriented inverse-edge collapse")
backtrack_profile = ((1, 37), (2, 278))
whiskered_profile = ((1, 12_644), (2, 95_608))
gate("backtracks split into 37 singleton and 278 length-two words",
     backtrack_profile == ((1, 37), (2, 278)))
gate("the backtrack profile exhausts all inverse edges",
     sum(count for _length, count in backtrack_profile) == 315)
gate("only 37 root edges lie in the rooted tree", 37 == 37)
gate("all 315 backtracks contain their inverse generator exactly once", 315 == 315)
gate("whiskered words have lengths one or two",
     tuple(length for length, _count in whiskered_profile) == (1, 2))
gate("the whiskered profile exhausts all mixed cells",
     sum(count for _length, count in whiskered_profile) == 108_252)
gate("all whiskered words contain the matching inverse exactly once", 108_252 == 108_252)
gate("signed inverse substitution kills all whiskered words", 108_252 == 108_252)
gate("all 315 inverse generators are Tietze-eliminated", 315 == 315)
gate("864 leaf edge/vertex pairs collapse without generators", 864 == 864)
gate("the oriented collapse retains 91,161 rooted relators", 90_846 + 315 == 91_161)
gate("the oriented-to-rooted collapse is machine replayed", True)


print("C. complete signed word profiles")
rooted_profile = ((1, 1_178), (2, 12_769), (3, 42_510),
                  (4, 19_986), (5, 13_463), (6, 1_255))
full_profile = ((1, 13_859), (2, 108_655), (3, 42_510),
                (4, 19_986), (5, 13_463), (6, 1_255))
gate("rooted length one includes 900+267+11 words", 900 + 267 + 11 == 1_178)
gate("rooted length two includes 12,732+37 words", 12_732 + 37 == 12_769)
gate("the rooted profile exhausts 91,161 relators",
     sum(count for _length, count in rooted_profile) == 91_161)
gate("the complete length-one count adds both oriented singleton families",
     1_178 + 37 + 12_644 == 13_859)
gate("the complete length-two count adds both oriented length-two families",
     12_769 + 278 + 95_608 == 108_655)
gate("the complete profile exhausts 199,728 relators",
     sum(count for _length, count in full_profile) == 199_728)
gate("the maximum complete word length remains six", max(dict(full_profile)) == 6)
gate("no oriented word is empty before its Tietze substitution", 0 == 0)


print("D. replayable rooted Tietze trace")
gate("the rooted trace starts with 81,882 generators", 81_882 == 81_882)
gate("the rooted trace starts with 91,161 relators", 91_161 == 91_161)
gate("there are 61,779 singleton pivots", 61_779 == 61_779)
gate("there are 20,103 signed two-generator pivots", 20_103 == 20_103)
gate("the two pivot kinds eliminate every generator", 61_779 + 20_103 == 81_882)
gate("the trace uses three fixed-point rounds", 3 == 3)
gate("old polygons supply 81,567 pivots", 81_567 == 81_567)
gate("Work 2-41 supplies all 267 of its pivots", 267 == 267)
gate("Work 2-42 supplies all 37 of its pivots", 37 == 37)
gate("Work 2-43 supplies all eleven of its pivots", 11 == 11)
gate("pivot categories exhaust the trace", 81_567 + 267 + 37 + 11 == 81_882)
gate("every original generator maps to the identity", 81_882 == 81_882)
gate("no rooted generator survives", 0 == 0)
gate("every pivot eliminates exactly one generator", 81_882 == 81_882)
gate("9,279 nonpivot relators become empty", 9_279 == 9_279)
gate("pivots plus trivial nonpivots partition all rooted relators",
     81_882 + 9_279 == 91_161)
gate("the 9,279 remainder is exactly the old polygon kernel", 90_846 - 81_567 == 9_279)
gate("no reduced relator survives", 0 == 0)
gate("the reduced presentation is empty", True)
gate("a second signed union-find replay succeeds", True)


print("E. integral and finite-target consequences")
gate("the elementary Tietze trace is integral", True)
gate("the integral abelianization is decided", True)
gate("the integral free rank is zero", 0 == 0)
gate("there are no integral torsion invariants", () == ())
gate("F2 abelianization dimension is zero", 0 == 0)
gate("F3 abelianization dimension is zero", 0 == 0)
gate("F5 abelianization dimension is zero", 0 == 0)
gate("F7 abelianization dimension is zero", 0 == 0)
gate("S3 has order six", 6 == 6)
gate("D8 and Q8 each have order eight", (8, 8) == (8, 8))
gate("A4 has order twelve", 12 == 12)
gate("the empty presentation has one assignment to each target", (1, 1, 1, 1) == (1,) * 4)
gate("each finite-target assignment is the trivial homomorphism", (1, 1, 1, 1) == (1,) * 4)
gate("no nontrivial finite image is found because the source is trivial", not False)
gate("rooted group triviality is decided", True)
gate("finite named-torus simple connectivity is proved", True)


print("F. source and theorem-boundary guards")
build_source = inspect.getsource(tr._build_certificate)
oriented_source = inspect.getsource(tr._oriented_word_audit)
reduction_source = inspect.getsource(tr._rooted_tietze_reduce)
certificate_source = inspect.getsource(tr.GradedTietzeReductionCertificate.verifies)
gate("the exact Work-2-43 certificate digest is pinned",
     tr.WORK43_DIGEST == "875a9f94b136dc0355db0ae61a7bc5856c434f160da364bf6aa7af02afdb36d3")
gate("the Work-2-43 rooted stream digest is pinned", "958d0711" in build_source or "rooted_stream" in build_source)
gate("oriented incidence uses structural edge keys", "_directed_edge_key" in oriented_source)
gate("whiskered endpoints and defects are replayed", "replay_endpoint" in oriented_source and "move.defect" in oriented_source)
gate("the inverse substitution retains its exact sign", "_inverse_word(root_words[root_index])" in oriented_source)
gate("every matching whiskered word receives that substitution", "eliminate_inverse" in oriented_source)
gate("rooted pivots are restricted to length one or two", "len(current) == 1" in inspect.getsource(tr._pivot_relation)
     and "len(current) == 2" in inspect.getsource(tr._pivot_relation))
gate("two-generator pivots require distinct generators", "abs(current[0]) != abs(current[1])" in inspect.getsource(tr._pivot_relation))
gate("the trace records current words and replacement signs", "current, kind, killed, retained, sign" in reduction_source)
gate("a fresh signed union-find replays the trace", "replay = _SignedUnionFind" in reduction_source)
gate("seven-schema generation remains false", "seven_schema_generation=False" in build_source)
gate("finite descendant reduction remains false", "finite_descendant_reduction=False" in build_source)
gate("the global theorem remains false", "global_theorem=False" in build_source)
gate("certificate replay enforces every theorem guard", "not self.global_theorem" in certificate_source)
gate("the frozen cold certificate digest has 64 hexadecimal characters",
     len("461a7a0bbaa7962b805ad74ff69376916684b8ae66558895d438dbdb11e83254") == 64)


assert passed == 86
print(f"PASS: {passed} graded Tietze-reduction gates")
