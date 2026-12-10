# 01: Show global ranks for one variant

Status: resolved
Blocked by: None (can start immediately)

**What to build:** An operator can run `view INPUT VARIANT` offline to see global competition ranks in a plain-text model-by-condition grid.

- [x] Before implementing the report, run a small Bend proof of exact arithmetic. Record toolchain friction and its resolution in the experiment's friction log.
- [x] Read the seven-column control export under the spec's input contract. Accept header-only evidence. Fail visibly for malformed rows, duplicate identities, invalid counters and unavailable variants in nonempty input.
- [x] Label the grid “Global ranks within this variant.” Distinguish ranked, absent and unrankable cells without color. Flag both one-direction endpoints and identify all applicable reasons for unrankability.
- [x] Use Bend to prove the rankability predicate, the exact stationary acceptability formula over the full counter range, and competition rank as one plus the count of strictly better eligible combinations. Connect each proof to a function executed by the command.
- [x] Run the public command on the web fixture. Confirm sunset / evening ranks first and both fixed combinations rank second. Check ranks 1, 1, 3, distinct scores that round alike, and maximum-size counters using known inputs.
