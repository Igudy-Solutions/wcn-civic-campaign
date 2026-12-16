#!/usr/bin/env python3
"""Day 39: Tue 08 Dec 2026. Carousel, 5 slides. Know Your Power.

What A President Actually Controls. Presidential election only (Arkcore, 1 Dec 2026).
What the presidency actually controls, so voters can judge candidates against the real job.
Anything procedural or legal is marked VERIFY in captions.md.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 39
OUT = folder_for(DAY)

SLIDES = [('cover',
  {'title': 'What does a\nPresident actually\n*control?*', 'size': 118, 'photo': 'ai-14-town-hall.png'}),
 ('list',
  {'kicker': 'The federal government',
   'title': "The President's\n*job*",
   'size': 92,
   'items': [('Security', 'Commander-in-Chief of the armed forces'),
             ('The federal budget', 'Proposed by the President every year'),
             ('Foreign affairs and trade', 'Borders, customs, ports, other countries'),
             ('Federal roads, power and rail', 'Projects on the federal list'),
             ('Top appointments', 'Ministers and heads of federal agencies')],
   'photo': 'ai-18-bus-park.png'}),
 ('statement',
  {'lead': 'Prices at the market. Safety on the highway.\nLight in your house.',
   'punch': 'Decisions that\nstart in Abuja.',
   'size': 118,
   'body': 'Not everything, but a lot. That is why this vote matters.',
   'photo': 'ai-11-market-trader.png'}),
 ('statement',
  {'lead': 'So before 16 January, ask every candidate\nthe same question.',
   'punch': 'How will you\nuse these powers?',
   'size': 112,
   'photo': 'ai-13-family-table.png'}),
 ('cta',
  {'lead': 'One vote on 16 January decides who holds\nthese powers for the next four years.',
   'punch': 'Choose\ncarefully.',
   'body': 'Save this. Share it with someone who thinks the presidency is far away.',
   'photo': 'ai-15-bus-stop-phone.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
