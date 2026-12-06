import csv,re,os
B='/home/user/aiauthor/books/all-this-time/'
def rd(p): return open(B+p).read()
def demote(t,n):
    out=[]
    for l in t.split('\n'):
        m=re.match(r'^(#+) ',l)
        out.append(('#'*n)+l if m else l)
    return '\n'.join(out)
def esc(x): return (x or '').replace('|','/').replace('\n',' ')
parts=[]
A=parts.append
A("""---
title: "All This Time: Plot and Research"
subtitle: "Spine draft 9 and the research register, 6 December 2026"
author: "Amos Heller (working file prepared by Claude)"
---
""")
A("""# How to read this

Part 1 is the story: the plot summary, the spine's rules and the 60-chapter discovery ladder. Part 2 is the research: the gate review, what the book invents and why it can be believed, the background decisions, the place and procedure sheets, and the open questions. The appendices hold the full fact register, the sources and the glossary.

Working names are temporary: **the Neighbors** (the species), **Lodestone** (the black program), **the Channel** (the diplomat and physicist who keep the arrangement). Older research files use earlier names: Seyari = the Neighbors, Breakers = Lodestone, Keepers = the Channel. Quotes are left as written.

Source of truth: the repo, books/all-this-time/ on branch all-this-time/stage-0-promise. This document is a snapshot.
""")
A("# Part 1: The story\n")
A(demote(rd('plot-summary.md'),1))
A(demote(rd('premise.md'),1))
A(demote(rd('research/decisions/discovery-ladder.md'),1))
A(demote(rd('outline/beats.md'),1))
A(demote(rd('outline/reveals.md'),1))
A(demote(rd('outline/threads.md'),1))
A(demote(rd('outline/villain-timeline.md'),1))
A("# Part 2: The research\n")
A(demote(rd('review/gate-R-research-2026-12-06.md'),1))
A(demote(rd('research/extrapolations.md'),1))
A("## Background decisions\n")
for f in ['escalation-background','race-motive','breakers-design','weapon-and-timeline','disclosure-motive','hero-resume','names']:
    A(demote(rd(f'research/decisions/{f}.md'),2))
A(demote(rd('research/source-notes/us-china-2026-tensions.md'),2) if os.path.exists(B+'research/source-notes/us-china-2026-tensions.md') else '')
A("## Place sheets\n")
for f in sorted(os.listdir(B+'research/places')):
    if f=='place.md': continue
    A(demote(rd('research/places/'+f),2))
A("## Procedure sheets\n")
for f in sorted(os.listdir(B+'research/procedures')):
    if f=='procedure.md': continue
    A(demote(rd('research/procedures/'+f),2))
# questions: current only
q=[l for l in rd('research/questions.md').split('\n') if l.startswith('| Q-')]
cur=[l for l in q if not re.search(r'parked|superseded|CLOSED|closed \(moot\)',l)]
A("## Research questions (current)\n\nParked, superseded and closed questions from the old story are left out.\n\n| ID | Domain | Question | Story need | Priority | Status | Answer |\n|---|---|---|---|---|---|---|\n"+'\n'.join(cur)+"\n")
A("# Appendix A: Fact register\n\nStatus: established (tier 1-2 source), contested (sides or tier 3 only), extrapolation (a reasoned leap, see X-entries), invention (made up for the book).\n")
rows=list(csv.DictReader(open(B+'research/facts.csv')))
t="| ID | Domain | Claim | Status | Sources | Scenes |\n|---|---|---|---|---|---|\n"
for r in rows: t+=f"| {r['id']} | {r['domain']} | {esc(r['claim'])} | {r['status']} | {esc(r['source_ids'])} | {esc(r['scenes'])} |\n"
A(t)
A("# Appendix B: Sources\n\nTiers: 1 primary/official, 2 peer-reviewed or expert, 3 reputable journalism or reference, 4-5 advocacy, testimony or unvetted (belief only).\n")
rows=list(csv.DictReader(open(B+'research/sources.csv')))
t="| ID | Tier | Citation | Link |\n|---|---|---|---|\n"
for r in rows: t+=f"| {r['id']} | {r['tier']} | {esc(r['citation'])} | {esc(r['url'])} |\n"
A(t)
A("# Appendix C: Glossary\n")
rows=list(csv.DictReader(open(B+'research/glossary.csv')))
t="| Term | Meaning | Who says it | How |\n|---|---|---|---|\n"
for r in rows: t+=f"| {esc(r['term'])}{' ('+esc(r['expansion'])+')' if r['expansion'] else ''} | {esc(r['meaning'])} | {esc(r['who_uses_it'])} | {esc(r['how_it_is_said'])} |\n"
A(t)
open('/tmp/build/all.md','w').write('\n\n'.join(parts))
