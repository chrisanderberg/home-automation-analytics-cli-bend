# Global ranks

The guest and the mounted host share had no Bend executable. HigherOrderCO/Bend2 redirects to bendlang/bend. The official installer verified the Linux ARM64 release checksum. Bend 2.0.41 is available in this guest through ~/.local/bin/bend. Its checker accepted the 7 × 9 = 63 proof before report implementation. The independent kernel needed Lean 4.34.0, installed under ~/.cache/haa-lean. To repeat both kernel checks:

    export PATH="$HOME/.cache/haa-lean/lean-4.34.0-linux_aarch64/bin:$PATH"
    bend proofs/exact.bend --verdict
    bend proofs/ranking.bend --verdict

The JavaScript backend represents a Bend Nat as a host number. The report uses Bend Word(253n) for arithmetic. Each counter is below 2^63. Both stationary products are below 2^126, so their sum is below 2^127 and a cross product is below 2^253. This bound justifies the fixed width. The kernel checks the word operations used in the formula, the width calculation, and the recursive competition rank equations. The original width check only evaluated an expression on bit counts. It left the bounds on the values themselves unproved.

Run ./haa-report view INPUT VARIANT with Python 3.10+, Node.js and Bend 2.0.41 on PATH. Python handles CSV input and terminal output. Node passes binary words to the compiled Bend functions for eligibility, scores and competition ranks. The first public test failed because the command did not exist. Run python3 tests/global_ranks.py to repeat the public-command checks.

The first Lean proof attempt at `cross_exact` failed because modular multiplication does not reduce to natural multiplication for arbitrary inputs. With the Lean toolchain above on PATH, run `lean proofs/Overflow.lean`. For each four-counter row the proof starts with counters in `Fin (2^63)`. It proves both products, their sum and each cross product equal their natural-number values under unsigned 253-bit arithmetic. Eligibility makes the denominator positive, so comparing the cross products gives exactly the strict rational order. The link to the CLI is at the unsigned-word primitive boundary. The Bend kernel checks the production score and comparator against Word.mul, Word.add and Word.cmp. Lean models those operations with BitVec 253. This assumes the standard unsigned semantics of the Bend library and its backend.
