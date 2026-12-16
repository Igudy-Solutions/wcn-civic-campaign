#!/usr/bin/env python3
"""Day 30: How A Vote Becomes A Winner. Carousel, 5 slides. Know the Process.

Replaces Meet The Candidates (Arkcore, 30 Nov 2026: candidate profiles dropped).
Words from the caption Arkcore approved. Anything procedural is marked VERIFY
in captions.md and checked against INEC's latest guidance before posting.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 30
OUT = folder_for(DAY)

SLIDES = [('cover',
  {'title': 'How does your\nvote become\n*a President?*', 'size': 130, 'photo': 'ai-07-ballot-box.png'}),
 ('list',
  {'title': 'Five steps.\nAll in *public.*',
   'size': 96,
   'items': [('You mark your ballot', ''),
             ('It is counted in public at your unit', ''),
             ('Results go on the EC8A', 'Signed by all agents'),
             ('The sheet goes on the wall and to IReV', ''),
             ('Collation', 'Ward, LGA, state, national')],
   'photo': 'ai-03-public-count.png'}),
 ('statement',
  {'lead': 'Only after all that\ndoes INEC declare\nthe President.',
   'punch': 'The chain is public\nat every step.',
   'size': 104,
   'photo': 'ai-26-results-wall.png'}),
 ('statement',
  {'lead': 'That is why watching the count\nat your unit matters.',
   'punch': 'You are the\nfirst link.',
   'size': 124,
   'body': 'A chain that cannot be changed without evidence.',
   'photo': 'ai-01-polling-queue.png'}),
 ('cta',
  {'lead': "Vote, then stay.\nKnow your unit's result before you leave.",
   'punch': 'Save. Share.\nShow up.',
   'body': 'Non-partisan. Your vote, your choice. Just use it.',
   'photo': 'ai-23-inked-group.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
