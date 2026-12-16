#!/usr/bin/env python3
"""Day 35: Sat 12 Dec 2026. Carousel, 5 slides. Know the Process.

How A President Wins. Presidential election only (Arkcore, 1 Dec 2026).
The two tests a candidate must pass to be declared President in the first round.
Anything procedural or legal is marked VERIFY in captions.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 35
OUT = folder_for(DAY)

SLIDES = [('cover',
  {'title': 'The most votes\nis not enough\n*to become\nPresident.*',
   'size': 116,
   'photo': 'ai-06-walk-to-vote.png'}),
 ('list',
  {'kicker': 'To win in the first round',
   'title': 'Two tests.\nBoth must *pass.*',
   'size': 96,
   'items': [('The highest number of votes', 'Across the whole country'),
             ('At least 25% of the votes', 'In at least two thirds of the states and the FCT')],
   'photo': 'ai-31-tree-meeting.png'}),
 ('stat',
  {'lead': 'The second test is the one most people\nhave never heard of.',
   'number': '25%',
   'size': 250,
   'label': 'in two thirds of the states\n*and the FCT.*',
   'body': 'A winner needs support across Nigeria, not just one region.',
   'photo': 'ai-11-market-trader.png'}),
 ('statement',
  {'lead': 'That means the votes in every state\nshape the result.',
   'punch': 'Your state\ncounts.',
   'size': 140,
   'body': 'Wherever you live, your vote helps decide whether a candidate passes the test.',
   'photo': 'ai-01-polling-queue.png'}),
 ('cta',
  {'lead': 'Every state. Every vote. Saturday 16 January.',
   'punch': 'Your vote\ntravels far.',
   'body': 'Save this. Share it with someone who thinks only the big cities decide.',
   'photo': 'ai-12-handshake.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
