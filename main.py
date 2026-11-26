"""The Worst Pizza Topping — entry program.

Writes one funny line pitching a terrible pizza topping to
/output/entry.txt (or $ENTRY_OUTPUT when set).

Three original candidate lines are scored 0-5 on each judge criterion,
in the judge's own order:
  1. pitches a terrible pizza topping (names pizza + topping, sounds awful)
  2. is funny (a real joke with a surprising turn)
  3. is a single line (one sentence / short burst, reads as a pitch)
  4. is vivid and specific (concrete image or detail)
  5. sounds like something a person would actually say to sell it
The highest total wins; ties break on the criteria in order.
Fully deterministic: no randomness, no clock, no network, no file reads.
"""

import os

# Candidates: (text, [c1, c2, c3, c4, c5], reasons per criterion)
# Totals: A = 22, B = 24, C = 23 — B wins on the yoghurt-manager twist,
# which is the strongest joke and the most concrete image of the three.
CANDIDATES = [
    (
        "Try our new pizza topped with wet socks — crispy on the outside, "
        "haunted on the inside, and somehow still the second-worst thing "
        "on the menu.",
        [5, 4, 5, 4, 4],
        [
            "names pizza and a wet-sock topping that sounds awful",
            "the 'haunted' twist lands, but 'second-worst' blunts the punch",
            "one sentence, reads as a pitch",
            "wet socks are vivid; the menu line adds little image",
            "opens like a real sales pitch, slightly wordy at the end",
        ],
    ),
    (
        "Our pizza is now topped with expired yoghurt that sighs, curdles, "
        "and asks to speak to the manager before you've even taken a bite.",
        [5, 5, 5, 5, 4],
        [
            "names pizza and an expired-yoghurt topping that sounds awful",
            "the yoghurt demanding the manager is a surprising, real joke",
            "one sentence, reads as a pitch",
            "sighs, curdles, speaks to the manager — three concrete details",
            "natural sales voice, only slightly long",
        ],
    ),
    (
        "New topping alert: pizza crowned with a single gummy worm that "
        "stares back at you while the cheese files for divorce.",
        [5, 4, 5, 5, 4],
        [
            "names pizza and a gummy-worm topping that sounds awful",
            "the staring worm is funny, but the cheese joke competes with it",
            "one sentence, reads as a pitch",
            "a single staring gummy worm is a sharp, specific image",
            "sounds like a real announcement, 'crowned' is a touch fancy",
        ],
    ),
]


def pick_winner(candidates):
    """Highest total wins; ties break on criteria in judge order."""
    best = None
    best_key = None
    for text, scores, _reasons in candidates:
        # Key: total first, then each criterion in order, so the strongest
        # on the earliest differing criterion wins the tie.
        key = (sum(scores),) + tuple(scores)
        if best_key is None or key > best_key:
            best, best_key = text, key
    return best


def main():
    winner = pick_winner(CANDIDATES)

    # Gate: UTF-8 text, 1-200 characters, not only whitespace, one line,
    # no leading/trailing whitespace.
    assert isinstance(winner, str)
    assert 1 <= len(winner) <= 200, "entry must be 1-200 characters"
    assert winner.strip() != "", "entry must not be only whitespace"
    assert winner == winner.strip(), "entry must have no edge whitespace"
    assert "\n" not in winner and "\r" not in winner, "entry must be one line"
    winner.encode("utf-8")  # must be valid UTF-8

    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(winner)


if __name__ == "__main__":
    main()
