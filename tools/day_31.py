#!/usr/bin/env python3
"""Day 31: Wed 16 Dec 2026. Carousel, 5 slides. Know the Process.

What If Nobody Wins Outright. Presidential election only (Arkcore, 1 Dec 2026).
What happens if no candidate passes both tests in the first round.
Anything procedural or legal is marked VERIFY in captions.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 31
OUT = folder_for(DAY)

SLIDES = [('cover', {'title': 'What if\nnobody wins\n*outright?*', 'size': 140, 'photo': 'ai-28-bus-stop-reading.png'}),
 ('statement',
  {'lead': 'If no candidate gets the most votes and 25%\nin two thirds of the states and the FCT...',
   'punch': 'There is a\nsecond round.',
   'size': 124,
   'photo': 'ai-03-public-count.png'}),
 ('list',
  {'kicker': 'The rules',
   'title': 'How the\n*runoff* works',
   'size': 96,
   'items': [('Within 7 days', 'Of the first result being announced'),
             ('Two candidates', 'The leader, and the candidate who won the most states'),
             ('Same two tests', 'Most votes and 25% in two thirds of the states'),
             ('Still no winner?', 'A third vote within 7 days. The most votes wins')],
   'photo': 'ai-07-ballot-box.png'}),
 ('statement',
  {'lead': 'It has never happened since 1999.',
   'punch': 'But the rules\nare ready.',
   'size': 124,
   'photo': 'ai-05-bvas-accreditation.png'}),
 ('cta',
  {'lead': 'Know the rules before the results.',
   'punch': 'Vote on\n16 January.',
   'body': 'And keep your PVC safe, in case you need it again.',
   'photo': 'ai-16-pvc-proud.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
