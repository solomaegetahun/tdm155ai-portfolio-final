# To finish before Mon Dec 14, 5 pm

## Things only I can fill in (marked `[ ]` or ✏️ in the files)
- [ ] Québec: 3–4 sentences on what voice mode got right and wrong
- [ ] Memes: one line explaining "Grensday"
- [ ] *Boogie Wonderland*: link Anna Clara's version if she's OK with it
- [ ] `PORTFOLIO.md`: read it through, make it sound like me, answer the ✏️ prompts
- [ ] Optional: Love Island script excerpt (with Bella, Janna and Anna Clara's OK)

## Final project
- [ ] Tap the real tempo for *Boogie Wonderland* in the kit and fix the bar counts, then re-download `final-project/plans/boogie-wonderland.plan.json`
- [ ] Fill in the "what we actually did" column of `final-project/honest-test.md`
- [ ] Sat: shoot the episode 2 teaser; run `first_cut.py`; fill in `final-project/episode-2.md`
- [ ] Sun: cut *Behind the Boogie* (`final-project/behind-the-boogie.md`)
- [ ] Share the portfolio site and the kit from claude.ai so the links open for the course team

## Before you submit
- [ ] Put compressed videos in `videos/` (see below)
- [ ] Delete this file, or leave it if you want the course team to see what's unfinished

## Leave out up to two (allowed by the brief)
**Left out: week 3** (Sept 27, no written record; the videos stay linked in `works/week-three-videos.md`). One more could go if you like, but everything else now has a place in a thread.

## Videos (too big to share as-is)
| File | Size |
|---|---|
| Movie on 9-18-26 at 5.46 PM.mov (wk 2) | 431 MB |
| IMG_5966.mov (wk 3) | 189 MB |
| Movie on 9-27-26 at 5.29 PM.mov (wk 3) | 373 MB |
| Movie on 10-28-26 at 5.46 PM.mov (wk 6) | 267 MB |
| Screen Recording 2026-10-27 at 10.39.07 PM.mov (wk 7) | 744 MB |
| boogie-wonderland-draft2.mp4 (midterm) | 347 MB |
| Movie on 11-7-26 at 1.32 PM.mov (midterm reflection) | 427 MB |
| Movie on 11-20-26 at 3.10 PM.mov (wks 8–11) | 513 MB |

The course team offered to help compress these. On a Mac with ffmpeg, this gets most of them under 50 MB:

```bash
ffmpeg -i input.mov -vf "scale=-2:720" -c:v libx264 -crf 28 -preset slow -c:a aac -b:a 96k output.mp4
```

## Already fixed
- Ceramics board: the Slack link pointed to my laptop (`file:///Users/...`). The board is now in `assets/`.
- *Boogie Wonderland* how-to pages: the Slack link was `localhost:3001`. The readable version is the process log.
