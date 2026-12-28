# Payment fraud detection

**The task:** score each card payment before it goes through, then allow it, block it or ask for one more check.

## Ask first

- What does each mistake cost? Blocking a good customer has a price too.
- How long may the decision take?
- How do we learn the truth, and how late?

## Rough numbers

2 million payments a day is 23 a second. If 0.1% are fraud, that's 2,000 a day. A model that always says "fine" is 99.9% accurate, so accuracy tells you nothing.

Say the model catches 80% of fraud, and 1 in 4 of the payments it flags is really fraud. It catches 1,600 and flags 6,400. If a person spends 5 minutes on each, that's 533 hours a day: about 67 people. **The number of reviewers sets the threshold, not the model.**

## Design

```mermaid
flowchart TD
  P[Payment] --> F[Look up recent activity]
  F --> M[Model gives a score]
  M --> D{Rules and thresholds}
  D -- low --> A[Allow]
  D -- middle --> X[Ask for one more check]
  D -- high --> B[Block]
  A --> T[(What happened later)]
  X --> T
  T --> R[Train again]
```

## Decisions that matter

- **The middle answer is the useful one.** An extra check costs a good customer a few seconds, not their purchase.
- **Store the inputs with each decision.** Train on the values you saw at that moment. If you rebuild them later, facts from the future slip in.
- **Keep rules next to the model.** When a new attack starts today, a rule takes minutes and a new model takes days.

## What breaks

| Problem | What to do |
| --- | --- |
| Reports of fraud arrive weeks later | Leave recent payments out of training until the truth has had time to arrive |
| You never learn whether a blocked payment was fine | Allow a very small random share, with a limit on the amount |
| The recent-activity store is down | Decide in advance: use the rules alone, with a lower limit |

## How you'd know it works

Money lost to fraud, and good customers wrongly stopped. Show them side by side, because it's easy to improve one by hurting the other.
