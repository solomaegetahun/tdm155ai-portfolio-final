# The Wonderland Kit

*Final project · TDM 155AI · Solomae Getahun · fall 2026*

**Open the kit:** https://claude.ai/artifact/Te5EBYQ8tnEJqM8vZDTdnz

Making *Boogie Wonderland*, I learned that AI is best at "the back end work that no one really wants to do," which left us free to "do all the fun stuff." The Wonderland Kit builds that split into a tool. You give it a song and your people. It does the back end of a campus music video: the plan, the shot list and a first cut on the beat. Then it hands the video back to you with five questions only your group can answer.

*Boogie Wonderland* is episode one, and the kit opens with it loaded.

## What's in this folder

| | What it is |
|---|---|
| [`kit/index.html`](kit/index.html) | **The kit**, also published at the link above. It's one page and works offline (the Claude button needs the published version). |
| [`first-cut/first_cut.py`](first-cut/first_cut.py) | **First cut on the beat.** Takes the kit's plan file, the song and a folder of clips, and makes a rough cut where every cut lands on a bar line. [How to run it](first-cut/README.md) |
| [`plans/boogie-wonderland.plan.json`](plans/boogie-wonderland.plan.json) | Episode one's plan file, exported from the kit |
| [`honest-test.md`](honest-test.md) | The kit's plan for *Boogie Wonderland* next to our October storyboard and how the video actually got made |
| [`episode-2.md`](episode-2.md) | Episode two: what's next, and how the kit makes it |
| [`behind-the-boogie.md`](behind-the-boogie.md) | Treatment for *Behind the Boogie*, a short behind-the-scenes film |
| [`PROPOSAL.md`](PROPOSAL.md) | The original proposal and the day-by-day plan |

## How the kit works

1. **Your song and your people.** Enter the title, the tempo (or tap along with the Tap button), where the first downbeat lands, and the sections in bars. Then add your cast, who's filming, your locations (the first one is home base, where every chorus happens) and when people are free.
2. **The pack updates as you type:**
   - **Song map:** every section with its bars and timestamps, and what changes at each boundary
   - **Shot list:** wide, medium, close and one special shot per section; choruses go back to home base
   - **Storyboard:** a sketch frame for every section, drawn from the song title (palm trees and a sunset for *Paradise*, a moon and rain for a night song), the location (library shelves, steps, arches, washing machines, a beach, a rooftop…) and the size of the cast. Choruses show everyone doing the same move. **Draw new sketches** gives a fresh set.
   - **Choreography:** four 8-count moves simple enough for background dancers, plus a V formation with your cast's names in it so every face shows
   - **Call sheet:** groups the sections by location and fits them into your free windows. If they don't fit, it says so.
   - **Make it yours:** five questions about what only your group can add
   - **First cut:** the plan file for `first_cut.py`, which you can copy or download
3. **Ask Claude for a concept** (optional, in the published version). Claude reads your song, people and places and suggests a concept, an idea for each section, four moves and five "make it yours" questions. The rest of the pack works without it.
4. **Shoot.** Name each clip after its section (`chorus1_a.mov`, `verse2_steps.mov`).
5. **Run the first cut.** `python3 first_cut.py plan.json song.mp3 clips/` gives you a rough cut on the beat and a cut list, then you give notes by timestamp, the way I did with *Boogie Wonderland*.
6. **Make it yours.** Go back to your answers and add the layer the kit can't: your characters, your running joke, your Super Rainbow.

Everything you type is saved in your browser, so the plan is still there when you come back.

## What the AI does, and what you do

| The kit (the back end) | Your group (the fun part) |
|---|---|
| Counts bars and timestamps | Picks the song |
| Plans a shot for every section | Chooses the places that mean something |
| Schedules around free windows | Invents the moves that are yours |
| Cuts the footage on the beat | Performs |
| Asks what's missing | Adds the layer only you could: the characters, the joke, the rainbow |

## Why it's "a level or two up"

- **A system that produces media:** it works for any song and any group, not one video.
- **A series:** *Boogie Wonderland* becomes episode one, and the kit makes episode two.
- **More complex AI use:** for the midterm I prompted page by page and cut the video in a chat. Now the plan, the shot list and the first cut are one pipeline built in Claude Code.

## Honest limits

- Episode one's tempo and section lengths are my estimate. The kit says so and asks you to tap along and adjust.
- The storyboard sketches are drawn by code from keywords in the song title and location names, not generated images. They're for blocking. If a place isn't recognized, it gets a generic campus backdrop.
- The first cut is rough on purpose. It puts footage on the beat. Choosing the best take is still your job.
- The songs are copyrighted, so the episodes are for class screening only. The kit itself contains no audio.
