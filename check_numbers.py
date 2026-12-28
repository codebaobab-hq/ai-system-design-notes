"""Checks the calculations used in the designs."""

DAY = 24 * 60 * 60


def check(name, value, expected, digits=0):
    assert round(value, digits) == expected, f"{name}: {value}, expected {expected}"
    print(f"ok  {name}: {expected}")


# Support assistant
chats = 200_000 * 0.05
calls = chats * 6
check("support: chats a day", chats, 10_000)
check("support: calls a day", calls, 60_000)
check("support: calls a second", calls / DAY, 0.7, 1)
check("support: million tokens in a day", calls * 3_000 / 1e6, 180)
check("support: million tokens out a day", calls * 250 / 1e6, 15)

# Product search
check("search: GB of vectors", 5_000_000 * 768 * 4 / 1e9, 15.4, 1)
check("search: GB as single bytes", 5_000_000 * 768 / 1e9, 3.8, 1)
check("search: pairs a second", 100 * 50, 5_000)

# Payment fraud
fraud = 2_000_000 * 0.001
caught = fraud * 0.80
flagged = caught / 0.25
hours = flagged * 5 / 60
check("fraud: payments a second", 2_000_000 / DAY, 23)
check("fraud: cases a day", fraud, 2_000)
check("fraud: caught", caught, 1_600)
check("fraud: flagged", flagged, 6_400)
check("fraud: review hours", hours, 533)
check("fraud: reviewers on 8-hour days", hours / 8, 67)

# Invoices
all_right = 0.99**12
check("invoices: percent with every field right", all_right * 100, 88.6, 1)
check("invoices: with a mistake, to the nearest hundred", 40_000 * (1 - all_right), 4_500, -2)

# LLM gateway
check("gateway: open requests", 50 * 8, 400)

# Agent
check("agent: percent of 8-step runs that work", 0.97**8 * 100, 78)
check("agent: tokens read over 8 steps", sum(3_000 + 1_500 * step for step in range(8)), 66_000)
check("agent: tokens in the last step", 3_000 + 1_500 * 7, 13_500)
