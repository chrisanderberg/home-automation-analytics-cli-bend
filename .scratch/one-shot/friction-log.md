# Global ranks

The guest and the mounted host share had no Bend executable. HigherOrderCO/Bend2 redirects to bendlang/bend. The official installer verified the Linux ARM64 release checksum. Bend 2.0.41 is available in this guest through ~/.local/bin/bend. Its checker accepted the 7 × 9 = 63 proof before report implementation. The independent kernel needed Lean 4.34.0, installed under ~/.cache/haa-lean. To repeat both kernel checks:

    export PATH="$HOME/.cache/haa-lean/lean-4.34.0-linux_aarch64/bin:$PATH"
    bend proofs/exact.bend --verdict
    bend proofs/ranking.bend --verdict

The JavaScript backend represents a Bend Nat as a host number. The report uses Bend Word(253n) for arithmetic. Each counter is below 2^63. Both stationary products are below 2^126, so their sum is below 2^127 and a cross product is below 2^253. This bound justifies the fixed width. The kernel checks the word operations used in the formula, the width calculation, and the recursive competition rank equations. The original width check only evaluated an expression on bit counts. It left the bounds on the values themselves unproved.

Run ./haa-report view INPUT VARIANT with Python 3.10+, Node.js and Bend 2.0.41 on PATH. Python handles CSV input and terminal output. Node passes binary words to the compiled Bend functions for eligibility, scores and competition ranks. The first public test failed because the command did not exist. Run python3 tests/global_ranks.py to repeat the public-command checks.

The first Lean proof attempt at `cross_exact` failed because modular multiplication does not reduce to natural multiplication for arbitrary inputs. With the Lean toolchain above on PATH, run `lean proofs/Overflow.lean`. For each four-counter row the proof starts with counters in `Fin (2^63)`. It proves both products, their sum and each cross product equal their natural-number values under unsigned 253-bit arithmetic. Eligibility makes the denominator positive, so comparing the cross products gives exactly the strict rational order. The link to the CLI is at the unsigned-word primitive boundary. The Bend kernel checks the production score and comparator against Word.mul, Word.add and Word.cmp. Lean models those operations with BitVec 253. This assumes the standard unsigned semantics of the Bend library and its backend.

For comparison, the Bend checker rejected a match on a computed Boolean. Matching the two eligibility arguments directly let the kernel verify each case of include_shared. The production driver folds this step over the union of evidence identities. Run bend proofs/comparison.bend --verdict for the step and cross-product equations, lean proofs/Population.lean for the fold, one-sided insertion and rank reversal, and lean proofs/Overflow.lean for the full-range signed rational and reversal properties. The Lean models assume the host fold, BigInt decoding, integer arithmetic, and Bend unsigned words have their standard semantics. Public command tests exercise that boundary and rounding.

For paired details, the first five-row comparison test exited with status 2 because only view accepted --details. Both commands now accept the flag and use the same formatter for Bend's stationary and observed fractions. The comparison keeps each present side's original counters even when its partner is absent or unrankable.
Git had no author configured in this worktree. The commit uses the existing Codex repository author through per-command Git options.
