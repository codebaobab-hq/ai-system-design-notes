# A shared gateway for LLM calls

**The task:** twelve teams call several model providers, each in their own way. Nobody knows who spends what. Give them one service to call.

## Ask first

- What hurts most today: cost, outages, or safety?
- May prompts be stored? Some will contain customer data.
- What should happen when a team reaches its limit?

## Rough numbers

At 50 requests a second, each taking 8 seconds, about 400 are open at any moment. The gateway does little work, but it holds many slow connections. Size it by open connections, not by requests per second.

## Design

```mermaid
flowchart TD
  T[Teams' apps] --> A[Check key and budget]
  A --> R[Choose a provider]
  R --> P1[Provider A]
  R --> P2[Provider B]
  P1 --> U[Count tokens and cost]
  P2 --> U
  U --> B[Answer goes back to the app]
```

## Decisions that matter

- **Limit tokens, not only requests.** One request can cost a thousand times more than another.
- **Reserve, then correct.** You don't know the length of the answer in advance. Hold an estimate when the call starts, and fix it when it ends.
- **Stay out of the way.** Pass the answer through as it arrives. If the gateway waits for the whole answer, every app feels slower.

## What breaks

| Problem | What to do |
| --- | --- |
| The gateway is down, so everything is down | Run several copies, keep it simple, and decide what happens if the budget store is unreachable |
| A provider slows down and everyone retries | Retry in one place only, wait longer each time, and stop after a few |
| The fallback model answers differently | Test each prompt on both models before you allow the switch |

## How you'd know it works

Time added to each call, the share of calls that succeed, and whether each team can see its own cost for yesterday.
