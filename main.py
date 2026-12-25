"""One-line review of my own life in 2026 — workshop notes.

Candidates genuinely considered while drafting:

1. "My 2026: a suspense masterpiece where every month my paycheck
   walked in, rent took a bow, and my savings played the corpse."
   Clean film-review framing and a real bill in it, but paycheck-vs-rent
   is well-trodden ground; the corpse gag carries a familiar setup.

2. "My 2026 was a hostage drama: I set a 6 a.m. alarm daily,
   negotiated with it for an hour, and surrendered until noon anyway."
   Specific habit and a nice negotiation turn, but snooze-button jokes
   are common and "surrendered until noon" lands a touch soft.

3. "2026's boldest performance: I bought gym clothes in January and
   by December was using them as pajamas with pockets."
   Tight, with January/December bookends showing the resolution rotting
   over the year. Strong runner-up; the pockets detail is the best
   single image of the bunch, but the line is one beat, not two.

4. "A gripping drama: I spent 2026 telling people 'new year, new me'
   while my screen time, rent, and 47 unread emails quietly renewed
   for another season."
   The "renewed for another season" turn is neat, but three list items
   pad the middle and slow the read-aloud rhythm.

5. Winner: "My 2026, ★★☆☆☆: I paid monthly for a gym and a bakery,
   then honored both by eating pastries in my workout clothes."

Why the winner won: it stacks two concrete, opposing monthly bills
(gym membership, bakery subscription) so the setup itself is specific
to a real year of broken resolutions, then breaks it in one visual
punchline — pastries eaten in workout clothes — that honors neither
purchase properly and both absurdly. The star rating gives the critic
frame instantly without a "would not rewatch" cliche, the laugh is
entirely at the writer's expense, and at 114 characters it reads in
one breath with no padding. Candidate 3 was funnier per word, but the
winner has the sharper turn: the reader expects one subscription to
win, and instead both lose to the same outfit.
"""

import os

LINE = (
    "My 2026, ★★☆☆☆: I paid monthly for a gym and a bakery, "
    "then honored both by eating pastries in my workout clothes."
)


def validate_line(line: str) -> None:
    """Raise if the review line falls outside the 1-200 character limit."""
    if not 1 <= len(line) <= 200:
        raise ValueError(
            f"review line must be 1-200 characters, got {len(line)}: {line!r}"
        )


def main() -> None:
    validate_line(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
