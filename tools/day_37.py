#!/usr/bin/env python3
"""Day 37: How To Report What Goes Wrong. Carousel, 5 slides. Know the Process.

Replaces Meet The Candidates (Arkcore, 30 Nov 2026: candidate profiles dropped).
Words from the caption Arkcore approved. Anything procedural is marked VERIFY
in captions.md and checked against INEC's latest guidance before posting.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from generate_carousel import render_post  # noqa: E402
from plan import folder_for  # noqa: E402

DAY = 37
OUT = folder_for(DAY)

SLIDES = [('cover',
  {'title': 'Something goes\nwrong at your\npolling unit on\n16 January.\n*What do you do?*',
   'size': 116,
   'photo': 'ai-36-notes-on-phone.png'}),
 ('list',
  {'title': 'Four steps,\nin *order.*',
   'size': 96,
   'items': [('Stay calm', 'Your safety comes first'),
             ('Note exactly what happened', 'The time, and who was involved'),
             ('Report to the INEC officer on duty', 'At the polling unit'),
             ('Contact an accredited observer', 'Or a civil society group on the ground')],
   'photo': 'ai-22-official-explains.png'}),
 ('list',
  {'title': 'You can also\nreport *to:*',
   'size': 96,
   'items': [('Situation Room', 'The civil society coalition'),
             ("Your state's Resident Electoral Commissioner", "INEC's office in your state"),
             ('The police', 'If there is violence')],
   'photo': 'ai-38-calm-phone-call.png'}),
 ('statement',
  {'lead': 'Document before you report.\nWhat, when, where, who.',
   'punch': 'A specific report\nis a useful one.',
   'size': 108,
   'photo': 'ai-39-writing-notes.png'}),
 ('cta',
  {'lead': "Save this now.\nYou won't want to search for it on the day.",
   'punch': 'Save. Share.\nShow up.',
   'body': 'Non-partisan. Your vote, your choice. Just use it.',
   'photo': 'ai-24-peace-walk.png'})]

if __name__ == "__main__":
    render_post(SLIDES, OUT, day=DAY)
