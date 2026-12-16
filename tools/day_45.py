#!/usr/bin/env python3
"""Day 45: How To Read A Manifesto. Carousel, 5 slides. Know the Process.

Replaces Meet The Candidates (Arkcore, 30 Nov 2026: candidate profiles dropped).
Words from the caption Arkcore approved. Anything procedural is marked VERIFY
in captions.md and checked against INEC's latest guidance before posting.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 45
OUT = folder_for(DAY)

SLIDES = [('cover',
  {'title': 'Every presidential\ncandidate has\na manifesto.\n*Most of us never\nread one.*',
   'size': 118,
   'photo': 'ai-28-bus-stop-reading.png'}),
 ('list',
  {'title': 'Three things to\ncheck *first.*',
   'size': 96,
   'items': [('Is the problem real?', 'Does it match what you see where you live?'),
             ('Is the solution specific?', 'How, by when, and how will we know it worked?'),
             ('Who pays for it, and how?', 'Every promise has a price. Look for the plan behind it.')],
   'photo': 'ai-29-buka-compare.png'}),
 ('statement',
  {'lead': 'If the answers are fuzzy,\nyou have learnt something too.',
   'punch': 'A vague promise\nis not a plan.',
   'size': 112,
   'photo': 'ai-30-lecture-debate.png'}),
 ('statement',
  {'lead': 'Then ask one more question:\nhas this person done something\nlike this **before?**',
   'punch': 'A manifesto is a\njob application.',
   'size': 108,
   'body': 'Read it like one.',
   'photo': 'ai-31-tree-meeting.png'}),
 ('cta',
  {'lead': 'Pick one presidential manifesto\nthis week.\nCheck it against the three questions.',
   'punch': 'Read. Compare.\nShow up.',
   'body': 'We will never tell you who to vote for, only that you should.',
   'photo': 'ai-32-kitchen-notes.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
