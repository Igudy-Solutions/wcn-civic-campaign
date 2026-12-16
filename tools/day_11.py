#!/usr/bin/env python3
"""Day 11: Tue 05 Jan 2027. Carousel, 5 slides. Know the Process.

How To Mark Your Presidential Ballot. Presidential election only (Arkcore, 1 Dec 2026).
How to mark the presidential ballot so your vote counts.
Anything procedural or legal is marked VERIFY in captions.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 11
OUT = folder_for(DAY)

SLIDES = [('cover',
  {'title': 'How to mark\nyour presidential\n*ballot right.*',
   'size': 118,
   'photo': 'ai-07-ballot-box.png'}),
 ('list',
  {'kicker': 'Step by step',
   'title': 'Mark it\n*right*',
   'size': 96,
   'items': [('Ink your thumb', 'Use the ink pad at the booth'),
             ('One thumbprint, one box', 'Next to the party you choose'),
             ('Stay inside the box', 'A print across two boxes can void your vote'),
             ('Fold it as shown', "So the ink doesn't smudge onto another box"),
             ('Drop it in yourself', 'In the ballot box, in full view')],
   'photo': 'ai-22-official-explains.png'}),
 ('stat',
  {'lead': "Every party on the presidential ballot,\nin INEC's order.",
   'number': '18',
   'size': 280,
   'label': "parties. *Know your\nchoice's logo.*",
   'photo': 'ai-03-public-count.png'}),
 ('statement',
  {'lead': 'Your ballot is secret.',
   'punch': 'Nobody needs\nto see it.',
   'size': 124,
   'body': "Don't show it or photograph it.",
   'photo': 'ai-01-polling-queue.png'}),
 ('cta',
  {'lead': 'Ink. One box. Fold. Drop.',
   'punch': 'Then do it\non 16 January.',
   'size': 116,
   'body': 'Save this and share it with a first-time voter.',
   'photo': 'ai-02-inked-thumb.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
