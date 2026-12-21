"""Funniest One-Line Excuse for Hitting Snooze.

Drafts ten original one-sentence pleas to an alarm, scores each in-program
(specifics found by regex markers + hand-scored contrast 0-5 + economy
bonus), validates the gate (UTF-8 text, 1-200 characters, single line,
one sentence), re-checks the winner carries at least 3 specifics, and
writes the winner to /output/entry.txt.

Deterministic, standard library only, no network.
"""

import os
import re
import sys

# Each candidate: (text, contrast 0-5, reason for the contrast score).
# Contrast = strength of the turn in the final clause: a reframe or a
# bargain/bribe that flips the plea into a joke.
CANDIDATES = [
    (
        "Please, 6:00 is just 5:55 with confidence — five more, I'll floss.",
        5,
        "Confidence reframe turns 6:00 into 5:55, then floss lands as a desperate bribe.",
    ),
    (
        "Please, 6:47 is still midnight in blanket — five more, I'll floss.",
        4,
        "Midnight-in-blanket reframe is charming; floss bribe closes the bargain.",
    ),
    (
        "Please, third snooze at 6:47 — five more and I'll hug the cold floor.",
        4,
        "Hugging the cold floor is a vivid physical payoff for the plea.",
    ),
    (
        "Wait, 7:03 is 6:58 in pillow time — five more, I'll skip snooze four.",
        3,
        "Pillow time is cute, but skipping snooze four is a weaker bribe.",
    ),
    (
        "Please, my blanket warmed up at 6:12 — five more, I'll do push-ups.",
        3,
        "Warm blanket is relatable; push-ups bargain is familiar rather than fresh.",
    ),
    (
        "Shh, 6:30 is fake, the sun's still in pajamas — five more, please.",
        4,
        "Sun in pajamas is a fresh image; the plea trails off instead of bribing.",
    ),
    (
        "Give me five at 6:55 and I'll thank you instead of throwing you.",
        3,
        "Thank-instead-of-throw turn works, but it threatens more than it begs.",
    ),
    (
        "Please, 6:47, five more — my pillow and I are in a committed relationship.",
        4,
        "Committed-relationship turn is funny, but the line runs long and soft.",
    ),
    (
        "Please, 6:15, my socks are still dreaming — five more, I'll make coffee.",
        4,
        "Dreaming socks give the plea a concrete alibi; the coffee bribe is warm but expected.",
    ),
    (
        "Please, 6:40 is 6:35 in blanket time — five more, I'll skip the kettle.",
        4,
        "Blanket-time reframe mirrors the winner's move; skipping the kettle is a thinner bribe than flossing.",
    ),
]

TIME_RE = re.compile(r"\b\d{1,2}:\d{2}\b")
SNOOZE_RE = re.compile(
    r"\b(?:first|second|third|fourth|fifth)\s+snooze\b|\bsnooze\s+(?:one|two|three|four|five|\d)\b",
    re.IGNORECASE,
)
FIVE_RE = re.compile(r"\bfive\b", re.IGNORECASE)
OBJECT_RE = re.compile(
    r"\b(?:blanket|pillow|floor|coffee|floss|toothpaste|pajamas|sun|push-ups|socks|kettle|alarm)\b",
    re.IGNORECASE,
)


def find_specifics(text):
    """Return the concrete specifics in a line, in order of appearance."""
    found = []
    for pattern in (TIME_RE, SNOOZE_RE, FIVE_RE, OBJECT_RE):
        for match in pattern.finditer(text):
            found.append((match.start(), match.group(0).lower()))
    found.sort(key=lambda item: item[0])
    return [value for _, value in found]


def economy_bonus(text):
    """Reward short, dense lines; the gate allows 200, the benchmark aims <=70."""
    return round(max(0.0, (80 - len(text)) * 0.05), 2)


def score_candidate(text, contrast):
    specifics = find_specifics(text)
    bonus = economy_bonus(text)
    total = round(len(specifics) * 2 + contrast * 2 + bonus, 2)
    return specifics, bonus, total


def validate(text):
    """Gate: UTF-8 text of 1-200 characters, not only whitespace, single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # raises if not encodable
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry length {len(text)} outside 1-200")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one sentence-ending mark, at the end.
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("entry must be one sentence")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end its single sentence")


def validate_winner(text, specifics):
    """Winner gate: the shipped line must clear the benchmark, not just the gate.

    Fails loudly with the offending numbers so a weak re-pick can never
    ship silently: length must sit inside 1-200 characters and the line
    must carry at least 3 concrete specifics.
    """
    validate(text)
    if not (1 <= len(text) <= 200):
        raise ValueError(
            f"winner length {len(text)} outside 1-200 characters: {text!r}"
        )
    if len(specifics) < 3:
        raise ValueError(
            f"winner has only {len(specifics)} specifics {specifics}, need >= 3: {text!r}"
        )


def main():
    scored = []
    for text, contrast, reason in CANDIDATES:
        validate(text)
        specifics, bonus, total = score_candidate(text, contrast)
        scored.append((total, text, contrast, reason, specifics, bonus))
        print(f"score={total} contrast={contrast} specifics={len(specifics)} {specifics} economy={bonus} :: {text}")
        print(f"  contrast reason: {reason}")

    # Highest total wins; ties break to the shorter line, then draft order.
    scored_sorted = sorted(scored, key=lambda row: (-row[0], len(row[1])))

    print("top 3:")
    for rank, (total, text, contrast, reason, specifics, bonus) in enumerate(scored_sorted[:3], start=1):
        print(f"  #{rank} score={total} contrast={contrast} specifics={len(specifics)} economy={bonus} :: {text}")

    winner_total, winner, winner_contrast, winner_reason, winner_specifics, winner_bonus = scored_sorted[0]

    validate_winner(winner, winner_specifics)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(winner)

    print(f"winner score={winner_total} contrast={winner_contrast} economy={winner_bonus}")
    print(f"winner: {winner}")
    print(f"characters: {len(winner)}")
    print(f"specifics ({len(winner_specifics)}): {winner_specifics}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
