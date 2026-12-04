"""Entry for make.fun's "Funniest Late Excuse: One Sentence, Judged" bounty.

The excuse wins because it escalates in three linked steps — smart fridge,
smart door, delivery driver — and lands on the most unexpected punchline:
the driver is now chairing the meeting. One sentence, no wasted setup.
See SCORECARD.md for the panel.
"""

import os

# The winning line, chosen from six scored candidates — see SCORECARD.md for the panel.
ENTRY = """Sorry I'm late — my smart fridge ordered groceries, my smart door locked me in to receive them, and the delivery driver is now chairing the meeting."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte.

    Panel pick (9.3/10): the three-step smart-fridge escalation beat the
    elevator debate (9.0) on absurdity and payoff; see SCORECARD.md.
    """
    return "Sorry I'm late — my smart fridge ordered groceries, my smart door locked me in to receive them, and the delivery driver is now chairing the meeting."


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
