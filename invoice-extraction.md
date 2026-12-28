# Reading invoices

**The task:** 40,000 invoices a day arrive as PDFs and photos. Pull out 12 fields, such as the total, the date and the supplier, and send them to the accounting system.

## Ask first

- Which fields must be right? A wrong total costs money. A wrong address may not matter.
- How many invoices can people check each day?
- Do the invoices come from 50 suppliers or from 50,000?

## Rough numbers

Suppose each field is right 99% of the time, and mistakes are independent. All 12 are right on only 88.6% of invoices. That leaves about 4,500 a day with a mistake somewhere.

So "99% accurate" isn't the end of the project. The real question is whether you know *which* 4,500.

## Design

```mermaid
flowchart LR
  I[Invoice] --> O[Read text and layout]
  O --> M[Model fills in the fields]
  M --> C{Do the checks pass?}
  C -- yes --> A[Accounting system]
  C -- no --> H[A person fixes it]
  H --> A
  H --> E[(Test set)]
```

## Decisions that matter

- **Check with arithmetic, not with the model's confidence.** Do the lines add up to the total? Is the date real? Is the supplier known? These checks cost nothing.
- **Save where each value came from.** Highlight it on the page, and a person can confirm it at a glance.
- **Let the model say "not there".** If every field is required, it will invent one.

## What breaks

| Problem | What to do |
| --- | --- |
| The same invoice is sent twice | Look for the same supplier, number and amount before paying |
| `03/04/2026`: March or April? | Use the supplier's country, and ask a person if it's still unclear |
| A supplier changes their layout | Watch the failure rate for each supplier, not only the average |

## How you'd know it works

The share of invoices that go through untouched **and** turn out to be right. Check a small random sample of the ones that passed, or you'll never see the mistakes your checks miss.
