"""Fridge at midnight — one-liner entry.

Revision 1 (improvement pass): the first version's "I have never
felt more like" was a generic framing beat and nobody actually
opened or ate anything — the brief is about opening the fridge.
Fresh challengers (shredded cheese by the handful like a goblin
who pays rent; the roommate's labeled lasagna left as a signed
confession; seventeen sauces and half a lemon) all had a concrete
action the incumbent lacked. Merging the strongest action into the
incumbent's scene beat every challenger head-to-head: opening the
fridge, barefoot, eating shredded cheese by the handful, with the
mortgage twist kept as the closer.

Revision 2 (compression / read-aloud pass): front-loading "At
midnight" buried the brief's exact action, and "and eat" landed
flat read aloud. Moving the action up front ("I open the fridge
at midnight") and switching to a participial "eating" tightens
the rhythm into one breath that pauses on the dash before the
mortgage punchline. "somehow" stays — it is the bewilderment
that makes the twist land.
"""

import os

LINE = (
    "I open the fridge at midnight, barefoot, light in my eyes, "
    "eating shredded cheese by the handful — a raccoon who somehow "
    "has a mortgage."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
