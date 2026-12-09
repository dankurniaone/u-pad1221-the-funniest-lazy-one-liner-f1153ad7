"""The Funniest Lazy One-Liner — tournament winner.

Candidate tournament (specificity / surprise / freshness, max 15), scored
against the judge brief (lazy subject first, twist payoff, freshness,
tight wording, likably lazy voice) and the verified top-20 pattern
(beat 1 concrete scene, beat 2 escalates or reverses power):

1. alarms (12/15): 14 alarms snoozed, up at 11, nap to recover from alarms.
2. to-do list 2019 (13/15): 3 items from 2019, moved to a new list to
   feel productive without doing any of them.
3. standing desk (13/15): bought March, sitting 9 months, sat beside it
   out of respect.
4. kitchen walk (10/15): forgot why, ate a biscuit, that was the workout.
5. 47 steps (13/15): 43 to the fridge, 4 to check the fridge light.
6. cleaner (13/15): 3 hours cleaning before she arrived, charged anyway.
7. calendar (9/15): 6 a.m. exercise block, body filed a complaint.
8. groceries (11/15): 400 m walk avoided, 2 h delivery, waited lying down.

Maximize round on the to-do list line: named one concrete item
('fix the wobbly table') and sharpened the payoff into a re-dating
twist — copying the list turns 2019 items into 2026 items still undone.
Second pass challengers (alarm 14 snoozes 12/15, tracker giving up
13/15, robot vacuum named 12/15) could not beat it. Winner: 14/15,
verified 167 chars, inside the 1-200 gate.
"""
import os

CANDIDATES = [
    ("I set 14 alarms to wake up at 7. I snoozed all 14, got up at 11, and now I need a nap to recover from the alarms.", 5, 4, 3),
    ("My to-do list still has 3 items from 2019, including 'fix the wobbly table'. Yesterday I copied them onto a fresh list, so now they're 2026 items I still haven't done.", 5, 5, 4),
    ("I bought a standing desk in March. It has been sitting for 9 months. I sit beside it, out of respect, in my chair.", 5, 4, 4),
    ("I walked to the kitchen, forgot why, ate a biscuit, and walked back. That was my workout, my errand, and my lunch.", 4, 3, 3),
    ("My phone says I took 47 steps today. 43 were to the fridge. The other 4 were to check whether the fridge light stays on when I close the door.", 5, 4, 4),
    ("I spent 3 hours cleaning before the cleaner arrived, so she wouldn't know how lazy I am. She took one look and charged me double.", 4, 5, 4),
    ("I put 'exercise' on my calendar for 6 a.m. every day. My calendar now thinks I'm a morning person. My body has filed a formal complaint.", 3, 3, 3),
    ("I ordered groceries online so I wouldn't have to walk 400 metres. The delivery driver took 2 hours. I waited by the door, lying down.", 5, 3, 3),
]


def pick_winner(candidates):
    """Highest tournament score; ties go to the shorter line."""
    return min(candidates, key=lambda c: (-(c[1] + c[2] + c[3]), len(c[0])))[0]


def main():
    line = pick_winner(CANDIDATES)
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, gate is 1-200"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
