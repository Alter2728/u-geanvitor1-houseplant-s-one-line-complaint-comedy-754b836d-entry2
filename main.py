"""Write the entry text: one line from a houseplant unwatered for a week.

The joke is an escalation of offers. The cactus, itself built for
drought, offers a loan; the fake fern, which needs nothing, offers
prayers; the owner, the only one who could actually help, offered a
calendar reminder and snoozed it. Sarcasm carries the plant's voice,
the neglect is felt through everyone else stepping in, and the
punchline lands on "snooze" without explaining itself.

Chosen by best-of-5 distinct strategies plus a local judge filter
(top score 77) and a swap-order duel won in both orders.
"""

import os

LINE = (
    "Update: the cactus offered me a loan, the fake fern offered "
    "prayers, and you offered a calendar reminder set to snooze."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
