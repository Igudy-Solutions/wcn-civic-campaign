#!/usr/bin/env python3
"""Day 41: Who Watches The Election. Carousel, 5 slides. Know the Process.

Replaces Meet The Candidates (Arkcore, 30 Nov 2026: candidate profiles dropped).
Words from the caption Arkcore approved. Anything procedural is marked VERIFY
in captions.md and checked against INEC's latest guidance before posting.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 41
OUT = folder_for(DAY)

SLIDES = [('cover', {'title': 'Who watches the\n*presidential\nelection?*', 'size': 140, 'photo': 'ai-37-agents-watch-count.png'}),
 ('list',
  {'title': 'Five sets\nof *eyes.*',
   'size': 96,
   'items': [('INEC officials', 'They run it'),
             ('Party agents', 'They observe it'),
             ('Accredited civil society groups', 'They monitor it'),
             ('International observers', 'They report on it'),
             ('You', 'You watch the count at your polling unit')],
   'photo': 'ai-33-observers-clipboards.png'}),
 ('statement',
  {'lead': 'Of all five, one matters most.',
   'punch': 'You.',
   'size': 260,
   'body': 'You were there. You saw the count.',
   'photo': 'ai-34-watching-count.png'}),
 ('statement',
  {'lead': 'After the count, the result sheet\ngoes on the wall and on **IReV.**',
   'punch': 'Saw something\ndifferent? Speak up.',
   'size': 104,
   'body': "If what you saw and what is announced don't match, speak up through the right channels.",
   'photo': 'ai-26-results-wall.png'}),
 ('cta',
  {'lead': 'Five sets of eyes.\nMake sure yours are one of them.',
   'punch': 'Vote. Stay.\nWatch the count.',
   'body': 'Non-partisan. Your vote, your choice. Just use it.',
   'photo': 'ai-35-waiting-for-count.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
