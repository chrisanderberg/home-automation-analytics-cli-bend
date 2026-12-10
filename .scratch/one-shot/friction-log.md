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

The integrated review found that tabs let long condition names and unrankable statuses shift later columns. The grid and both detail tables now pad each column to its longest displayed value. Identifiers use visible ASCII escapes for Unicode, backslashes and controls. A public-command test checks column positions with a long condition, a wide character, a tab and an unrankable row. Both commands now share one Bend compile and Node execution path.

The observed-fraction proof previously stopped at Word.add. In Overflow.lean, observed_sum proves the decoded sum equals the natural sum for every pair of export counters. observed_unavailable checks the zero case and observed_value checks the rational value. The no_recovery and no_loss theorems check the two stationary endpoints using the word numerator and denominator identified by ranking.bend. These checks use the same unsigned-word model as the ranking proof.

The integrated CodeRabbit pass raised three unverified questions about the Python/Node boundary. Public-command runs confirmed that counters M and M−1 at M=9223372036854775807 produce distinct ranks even when both scores display 50.000000%, that a competitor unrankable only in AFTER disappears from both comparison populations, and that 00 and 0 produce identical detailed output. The CSV reader canonicalizes counters before JSON serialization, the driver constructs words directly from BigInt strings, and both population folds call include_shared with both eligibility flags.

CodeRabbit found that default comparison rows still used tab stops. The summary now pads each field to a consistent column width. A public-command regression checks the rank, movement and change columns for short and long model names.

The next review found ambiguous identities when identifiers contain the comparison separator and missing endpoint warnings in the default comparison. The summary escapes literal slashes and names each side with one-direction evidence. A command test covers both cases.

The fresh full-diff review after the comparison fixes was rejected at setup by the free CLI rate limit. CodeRabbit reported a 38-minute reset interval. Ticket 04 remains open until a fresh review of the final integrated commit returns zero findings.

Review found that column padding concealed boundary spaces and that counting higher scores retained one stack frame per competitor. The public view now escapes boundary spaces. The Bend count carries a running total, with kernel-checked empty and step equations and a loop in the generated JavaScript.

The candidate containing ticket closure received a tracker finding because the first clean review had yet to finish. Ticket 04 is open for this pass. The direct CLI receipt is retained under the Git directory so that recording the final receipt does not change the reviewed content.

## Reproduce the integrated checks

Review found that the earlier commands covered individual tickets. With the Lean executable on PATH as described above, run the complete suite from the repository root:

    set -e
    python3 -B -m unittest discover -s tests -p '*.py'
    for p in proofs/*.bend; do bend "$p" --verdict; done
    for p in proofs/*.lean; do lean "$p"; done

Discovery includes both global ranks and comparison tests. The Bend loop includes the observed-fraction verdict.

CodeRabbit completed its fresh full-diff review from ced48ba through 30f0d1c with zero findings. That result closes ticket 04. The final handoff also requires a fresh receipt covering this tracker update.
