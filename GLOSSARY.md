# Home automation analytics

Operators compare model performance for one control using evidence collected under named evaluation variants.

## Language

**Model-condition combination**  
A model evaluated under one named condition. Each condition retains its own evidence, even when conditions overlap.

**Evidence**  
The cumulative holding time in milliseconds for each state, acceptable and unacceptable, and the count of user-initiated transitions in each direction. Each observed model-condition combination has its own evidence within an evaluation variant.

**Observed acceptability**  
The fraction of total holding time spent in the acceptable state. It is undefined when total holding time is zero.

**Stationary acceptability**  
The long-run acceptable-state fraction estimated from holding times and directional transition counts. With holding times A and U and transition counts AU (acceptable to unacceptable) and UA (the reverse), the fraction is (UA × A) / (UA × A + AU × U).

**Rankable combination**  
An observed combination with positive holding time in both states and at least one user-initiated transition. Evidence in only one transition direction qualifies and carries a one-direction warning.

**Unrankable combination**  
An observed combination whose evidence fails one or more rankability requirements. An absent combination has no evidence row in the selected variant.

**Competition rank**  
One plus the number of eligible combinations with strictly higher exact stationary acceptability. Two combinations tied for first are both first, and the next rank is third.

**Global rank**  
Competition rank among all rankable model-condition combinations within one evaluation variant.

**Shared-population rank**  
Competition rank within one variant among combinations rankable in both selected variants. A combination absent or unrankable on either side is excluded from both comparison rankings.

**Before and after**  
The two variants in the operator's chosen comparison direction. Their order carries no claim about observation chronology.

**Rank movement**  
Places gained or lost between the before and after shared-population ranks. Moving from third to first gains two places.

**Stationary acceptability change**  
The after stationary acceptability minus the before stationary acceptability, expressed in percentage points.
