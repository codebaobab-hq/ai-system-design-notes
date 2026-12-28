# A customer support assistant

**The task:** customers ask questions in a chat. Answer from the help pages and their own account, and hand over to a person when needed.

## Ask first

- What may it *do*, or does it only answer? A wrong answer is bad; a wrong refund is worse.
- What happens today, and what does a good result look like: fewer tickets, faster replies, happier customers?
- Which topics must always go to a person?

## Rough numbers

200,000 customers, and 5% ask something each day: 10,000 chats. At 6 messages each, that's 60,000 model calls a day, or 0.7 a second on average. Plan for 5 times that at the busiest hour.

At 3,000 tokens in and 250 out for each call, that's 180 million tokens in and 15 million out a day. Most of the bill is text you send, so what you put in the prompt matters more than how long the answer is.

## Design

```mermaid
flowchart TD
  C[Customer] --> G{Must go to a person?}
  G -- yes --> P[Support team]
  G -- no --> S[Search help pages]
  S --> M[Model writes an answer]
  G -- no --> A[Look up their account]
  A --> M
  M --> K{Backed by a source?}
  K -- yes --> R[Reply to the customer]
  K -- no --> P
```

## Decisions that matter

- **Fetch account data as the customer.** The lookup uses their own access, so the model can never see another account.
- **Handing over is a feature.** Pass on the whole chat and a short summary, so nobody has to repeat themselves.
- **Show the source.** A link to the help page lets the customer check, and lets you find the page that is out of date.

## What breaks

| Problem | What to do |
| --- | --- |
| A help page is out of date | Put the date on each page in the index, and update the index when a page changes |
| It answers confidently with no source | Check for a source before sending, and hand over if there is none |
| A customer pastes text that contains instructions | Treat it as data, and keep risky actions out of the model's reach |

## How you'd know it works

Before launch: a set of real past questions, with the page that answers each one. After launch: how often people come back with the same problem within a week. "Chats closed without a person" looks good even when customers give up.
