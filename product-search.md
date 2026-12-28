# Search for an online shop

**The task:** 5 million products. People type anything from `XR-2041 filter` to "something warm for a toddler".

## Ask first

- What counts as success: a click, a sale, or a product that isn't returned?
- How quickly must a price or stock change show up?
- How many languages?

## Rough numbers

One vector of 768 numbers at 4 bytes each is about 3 KB. For 5 million products that's 15.4 GB, which fits in memory on one machine. Stored as single bytes it's 3.8 GB, with a small loss of accuracy to measure.

At 100 searches a second, reranking the top 50 means scoring 5,000 pairs a second. That is the expensive step, so it decides the size of the system.

## Design

```mermaid
flowchart TD
  Q[Search text] --> K[Keyword search]
  Q --> V[Vector search]
  K --> F[Merge by rank]
  V --> F
  F --> R[Rerank the top 50]
  R --> S[Remove out of stock, apply shop rules]
  S --> U[Results]
```

## Decisions that matter

- **Use both searches.** Keywords find part numbers. Vectors find "warm for a toddler". Each fails where the other works.
- **Keep price and stock out of the vector.** They change all day. Look them up at the end.
- **Filter early when the filter is strict.** If someone picks "size 4", filtering after the search can leave an empty page.

## What breaks

| Problem | What to do |
| --- | --- |
| New products never appear, because nobody has clicked them | Give new items some places on purpose, and measure them separately |
| You change the embedding model | Old and new vectors can't be compared. Build a second index, then switch |
| The reranker is slow | Set a time limit, and fall back to the merged list |

## How you'd know it works

Offline: people label results for a few hundred real searches, including rare ones. Online: an A/B test on sales per search. Read the searches with no results every week; they tell you what to fix next.
