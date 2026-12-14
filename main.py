"""One Line, Real Laughs: Life With AI Assistants.

Writes one funny line about daily life with an AI assistant to
/output/entry.txt. The gate allows 1 to 140 characters; the judge
weighs a recognisable assistant moment first, then an unexpected
turn landing on a single reading, a fresh angle, tight wording,
and truth to the experience.

Candidates drafted, then cut against the judge's order and the
field's crowded clusters (perfect memory as witness, apologetic
"Certainly!", the reminder the assistant itself forgot, emotional
support, make-it-shorter, unreadable handwriting):
- "Surprise me" answered with fourteen clarifying questions and a
  risk assessment: recognisable, but clarifying-question jokes are
  a busy neighbourhood and the setup eats the punch.
- A five-minute break turned into a recovery roadmap, a booked
  nap, and an offer to put it in a table: the table beat is true
  to assistant life, yet three beats spread the laugh thin.
- "Per my last message" from an assistant nobody raised to be
  passive-aggressive: sharp, but it borrows office-email comedy
  more than it finds an assistant-specific moment.
The scheduled-spontaneity line won: calendars and reminders are
the assistant's home turf, so booking spontaneity for a precise
Tuesday minute is the contradiction in one image, and guarding
that booking with three reminders "in case I tried to wing it"
turns the assistant into the anxious manager of the one thing
that cannot be managed. Every word works: "scheduled" against
"spontaneity", the oddly exact 7:40, and "wing it" landing last
as the human rebellion the reminders were sent to prevent.
"""

import os

ENTRY = (
    "My AI scheduled my spontaneity for Tuesday 7:40, then sent "
    "three reminders in case I tried to wing it."
)


def main() -> None:
    # Gate guard: 1-140 characters, one line, not blank. Checked
    # here so a future edit to ENTRY fails loudly at build time
    # instead of silently at the sealed scorer.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
