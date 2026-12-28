# AI System Design Notes

Six short designs for systems that use machine learning or an LLM. Each one takes about five minutes to read and follows the order you'd use in an interview.

| Design | What it does |
| --- | --- |
| [A customer support assistant](support-assistant.md) | Answers from your help pages, and knows when to pass the chat to a person |
| [Search for an online shop](product-search.md) | Finds the right product from exact codes and from loose descriptions |
| [Payment fraud detection](payment-fraud.md) | Decides in a moment, and learns the truth weeks later |
| [Reading invoices](invoice-extraction.md) | Turns documents into data, and sends the doubtful ones to a person |
| [A shared gateway for LLM calls](llm-gateway.md) | One place for keys, limits, costs and fallbacks |
| [An agent that takes actions](agent-with-tools.md) | Does the work, and asks before anything it cannot undo |

These are outlines, not the only answer. If you'd choose differently and can say why, that's the point.

## The order

1. **Ask.** What is it for, what may it do, and what does a mistake cost?
2. **Do the rough numbers.** They often show which part is hard.
3. **Draw the simplest design that works.** One path from the request to the answer.
4. **Defend two or three decisions.** Say what you gave up.
5. **Break it.** Late data, a slow provider, a strange input.
6. **Say how you'd know it works,** before launch and after.

People often skip steps 2 and 6. They're also where you can stand out.

## Mistakes that cost the most

- Naming tools before saying what the system is for
- Using an agent where three fixed steps would do
- Giving one accuracy number, with no word on what the errors cost
- Trusting the prompt to protect private data
- Leaving people out of the design, when someone has to review the doubtful cases

## Check the numbers

The traffic figures are made up. The calculations are checked by a small script:

```sh
python3 check_numbers.py
```

## Contributing

Found a mistake, or a weak decision? Open an issue or a pull request. Please don't share interview questions you agreed to keep private.

## About

Made by [CodeBaobab](https://codebaobab.com), interview practice for engineers who code with AI.

See also: [ML and LLM Interview Questions](https://github.com/codebaobab-hq/ml-llm-interview-questions) and the [AI Engineering Reading List](https://github.com/codebaobab-hq/ai-engineering-reading-list).

The text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under [MIT](LICENSE-CODE).
