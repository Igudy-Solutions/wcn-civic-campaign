#!/usr/bin/env python3
"""Day 33: What INEC Can And Cannot Do. Carousel, 5 slides. Know the Process.

Replaces Meet The Candidates (Arkcore, 30 Nov 2026: candidate profiles dropped).
Words from the caption Arkcore approved. Anything procedural is marked VERIFY
in captions.md and checked against INEC's latest guidance before posting.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 33
OUT = folder_for(DAY)

SLIDES = [('cover', {'title': 'What can INEC\ndo in the\n*presidential\nelection?*', 'size': 140, 'photo': 'ai-05-bvas-accreditation.png'}),
 ('list',
  {'title': 'INEC *can:*',
   'size': 104,
   'items': ['Conduct the election',
             'Accredit voters',
             'Count votes in public',
             'Upload results to IReV',
             'Declare the President'],
   'photo': 'ai-08-pvc-collection.png'}),
 ('list',
  {'title': 'INEC *cannot:*',
   'size': 104,
   'items': ['Pick your candidate',
             'Guarantee outcomes',
             ('Stop you from voting', 'If you are in the queue')],
   'photo': 'ai-27-wheelchair-voter.png'}),
 ('list',
  {'title': 'What you can do\nthat INEC *cannot.*',
   'size': 92,
   'items': ['Show up', 'Bring your PVC', 'Watch the count', 'Know the result at your unit before you leave'],
   'photo': 'ai-16-pvc-proud.png'}),
 ('cta',
  {'lead': 'INEC runs the process.',
   'punch': 'You run the\nparticipation.',
   'size': 120,
   'body': 'Save this, and send it to someone who thinks it is all out of our hands.',
   'photo': 'ai-40-after-the-count.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
