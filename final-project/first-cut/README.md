# First cut on the beat

`first_cut.py` turns a Wonderland Kit plan file, the song and a folder of clips into a rough cut. Every cut lands on a bar line: every two bars in verses, every bar in choruses.

## What you need

- Python 3 (already on a Mac)
- ffmpeg: `brew install ffmpeg`

## Name your clips after their section

Use the `clip_prefix` from the plan (the kit's First cut tab lists them):

```
clips/
  intro_1.mov
  verse1_steps.mov
  chorus1_a.mov
  chorus1_b.mov      ← several clips for one section take turns, one per cut
  final_chorus.mov   ← spaces, dashes and underscores are fine
```

Any section without clips shows up as a plain colour card, so you can see what's still missing.

## Run it

Check the cut list first. This doesn't render anything:

```bash
python3 first_cut.py ../plans/boogie-wonderland.plan.json song.mp3 clips/ --dry-run
```

Then make the cut:

```bash
python3 first_cut.py ../plans/boogie-wonderland.plan.json song.mp3 clips/ -o first_cut.mp4
```

You get:
- `first_cut.mp4`: 1280×720, 30 fps, with the song laid over it. Vertical phone clips are fitted with bars on the sides.
- `first_cut_cuts.csv`: every cut with its section, clip, in-point and song timestamps. Use it for notes by timestamp, or to rebuild the cut in CapCut or iMovie.

## How it stays on the beat

The plan stores the length of one bar (`bar_seconds` = 240 ÷ BPM) and where the first downbeat lands. Every cut is counted in frames from the start of the song, so small rounding errors never add up across a three-minute track. When a clip is used more than once, each cut starts further into the clip. When a clip runs out, it loops.

## Tested

I tested it on episode one's plan with synthetic clips: test patterns at 1080p, one vertical clip, three sections left empty, and a decoy named `chorus10_x` to check that it doesn't get picked up as Chorus 1. Result: 87 cuts, a 3:38.7 video at 1280×720 / 30 fps, and audio the same length.
