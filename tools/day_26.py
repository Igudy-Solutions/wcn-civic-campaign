#!/usr/bin/env python3
"""Day 26: Mon 21 Dec 2026. Carousel, 5 slides. Know the Candidates.

Watch The Presidential Debate Like A Hiring Panel. Presidential election only (Arkcore, 1 Dec 2026).
Four questions to score any candidate's debate answers, the same for everyone.
Anything procedural or legal is marked VERIFY in captions.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 26
OUT = folder_for(DAY)

SLIDES = [('cover',
  {'title': 'Watch the\npresidential debate\n*like a hiring\npanel.*',
   'size': 112,
   'photo': 'ai-30-lecture-debate.png'}),
 ('list',
  {'kicker': 'Score every answer',
   'title': 'Four\n*questions*',
   'size': 96,
   'items': [('Did they answer the question?', 'Or change the subject?'),
             ('Is there a how?', 'Steps, money, timeline'),
             ('Does it match the manifesto?', 'And what they said before?'),
             ('Could you check it later?', 'A promise you can measure')],
   'photo': 'ai-29-buka-compare.png'}),
 ('statement',
  {'lead': 'Watch out for the line that gets the cheer.',
   'punch': 'A good line\nis not a plan.',
   'size': 124,
   'photo': 'ai-13-family-table.png'}),
 ('statement',
  {'lead': 'After the debate, talk it through.',
   'punch': 'Compare notes,\nnot insults.',
   'size': 124,
   'body': 'Disagree with your friends. Stay friends.',
   'photo': 'ai-04-friends-debate.png'}),
 ('cta',
  {'lead': 'Missed it? Watch the full recording\nfrom a trusted broadcaster.',
   'punch': 'Watch. Score.\nChoose.',
   'body': 'Non-partisan. Your vote, your choice. Just use it.',
   'photo': 'ai-34-watching-count.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
