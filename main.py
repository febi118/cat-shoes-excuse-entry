"""One-line excuse entry: late because the cat sat on my shoes.

Brief (from the kit): one line, under 160 characters (gate: 1-159
characters of UTF-8 in /output/entry.txt), sent to a boss, teacher or
friend. Judged head to head on how funny it is, how specifically and
relatably it captures the cat-hostage feeling, whether it uses a
concrete detail (warm shoes, an unblinking stare, a missed meeting,
promises made the night before), and whether it works as a natural
excuse. Length for its own sake does not count; a smaller text wins
an exact tie.

Candidates considered, weakest first:

1. "Sorry I'm late, my cat sat on my shoes and won't move."
   The generic version everyone sends. True, on topic, and instantly
   forgettable: no picture, no twist, nothing only this entrant
   could write. This is the one to beat, not to submit.

2. "Sorry I'm late; my cat has both shoes pinned and is negotiating
   from a position of total, furry strength."
   "Negotiating" is a decent hostage image, but "furry strength"
   explains the joke instead of landing it, and there is no concrete
   detail from the actual scene.

3. "My cat sat on my shoes, looked at the 9 a.m. meeting invite, and
   chose violence by doing absolutely nothing."
   The meeting detail is real and "doing absolutely nothing" is the
   cat-hostage truth, but "chose violence" is a borrowed meme phrase
   and the line reads like a caption, not an excuse you'd send.

4. "Sorry I'm late — my cat claimed my shoes, warmed them up, and
   refuses to sign the eviction notice."
   Clean, short, warm-shoes detail, twist saved for the last words.
   Strong, but the cat is only implied; the stare that actually
   keeps you frozen by the door is missing.

5. "Sorry I'm late — my cat is sitting on both shoes, warming them,
   and staring at me like a landlord here to collect overdue rent."
   Both shoes (not one: there is no workaround), the warming detail
   from the brief, the unblinking stare, and one single idea carried
   to the end: the cat owns the place and I am the tenant in
   arrears. It opens like a real message to a boss, the picture is
   instant, and the punch lands on the final words. Under the cap
   with room to spare, so no padding is needed.

Pick: candidate 5. It is the only one that stacks the brief's own
concrete details (warm shoes, stare) inside one joke instead of
listing them, and the landlord twist is specific enough that a
generic "cat won't move" line loses to it on criteria 2-4 at once.

Revision after a first run (127 characters, valid): the stare was
only implied by "staring at me", so it now names the brief's exact
detail — "the unblinking stare of a landlord" — the shoes became
"both my shoes" so whose shoes they are is never in doubt, and
"warming them" became the spoken "warming them up". Same single
joke, sharper picture, still comfortably under the 159 cap.
"""

import os

LINE = (
    "Sorry I'm late — my cat is sitting on both my shoes, warming them up, "
    "and giving me the unblinking stare of a landlord here to collect "
    "overdue rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
