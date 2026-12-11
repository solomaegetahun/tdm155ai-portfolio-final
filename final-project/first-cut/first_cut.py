#!/usr/bin/env python3
"""First cut on the beat.

Takes the plan file the Wonderland Kit exports, the song, and a folder of
clips, and makes a rough first cut where every cut lands on a bar line.

    python3 first_cut.py plan.json song.mp3 clips/ -o first_cut.mp4

Name clips after the section they belong to, using the plan's clip_prefix:
    intro_1.mov  verse1_steps.mp4  chorus1_a.mov  chorus1_b.mov  finalchorus.mov
Several clips for one section take turns, one per cut. A section with no clips
gets a plain card in its colour so the gap is obvious when you watch it back.

Needs only Python 3 and ffmpeg/ffprobe. Nothing is uploaded anywhere.
"""
import argparse
import csv
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile

FPS = 30
W, H = 1280, 720
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".mkv", ".avi", ".webm"}
CARD = {"intro": "0x8a5a3b", "verse": "0xc98f6b", "chorus": "0xb4532f",
        "break": "0xa8935b", "bridge": "0x6f7f45", "outro": "0x8a5a3b"}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("ffmpeg failed:\n  " + " ".join(cmd) + "\n" + r.stderr[-1500:])
    return r.stdout


def duration(path):
    out = run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
               "-of", "default=nw=1:nk=1", path])
    try:
        return float(out.strip())
    except ValueError:
        return 0.0


def norm(name):
    return re.sub(r"[^a-z0-9]", "", name.lower())


def find_clips(folder, prefixes):
    """A clip belongs to a section when the first words of its name spell the
    section's prefix: 'chorus1_a', 'Chorus 1 take 2' and 'final_chorus' all
    match, and 'chorus10' never steals a 'chorus1' clip. Longest match wins."""
    by_prefix = {p: [] for p in prefixes}
    for f in sorted(os.listdir(folder)):
        stem, ext = os.path.splitext(f)
        if ext.lower() not in VIDEO_EXT:
            continue
        words = [w for w in re.split(r"[\s_\-.]+", stem) if w]
        for k in range(len(words), 0, -1):
            p = norm("".join(words[:k]))
            if p in by_prefix:
                by_prefix[p].append(os.path.join(folder, f))
                break
    return by_prefix


def build_cuts(plan, clips):
    """Return a list of cuts: (section, clip or None, in_point, start, end)."""
    bar = plan["bar_seconds"]
    cuts = []
    cursor = {}  # how far into each clip we've already used
    lead = plan.get("first_downbeat", 0) or 0
    if lead > 0:
        first = plan["sections"][0]
        pool = clips.get(first["clip_prefix"]) or []
        cuts.append((first, pool[0] if pool else None, 0.0, 0.0, lead))
        # the lead-in uses the opening seconds of that clip
        if pool:
            cursor[pool[0]] = lead
    for s in plan["sections"]:
        pool = clips.get(s["clip_prefix"]) or []
        step = s["cut_every_bars"] * bar
        t, i = s["start"], 0
        while t < s["end"] - 1e-6:
            end = min(t + step, s["end"])
            clip = pool[i % len(pool)] if pool else None
            in_pt = 0.0
            if clip:
                in_pt = cursor.get(clip, 0.0)
                cursor[clip] = in_pt + (end - t)
            cuts.append((s, clip, in_pt, t, end))
            t, i = end, i + 1
    return cuts


def render(cuts, durations, song, out, workdir):
    parts = []
    for n, (s, clip, in_pt, start, end) in enumerate(cuts):
        # frame-exact lengths, counted from the song's zero, so nothing drifts
        frames = round(end * FPS) - round(start * FPS)
        if frames <= 0:
            continue
        part = os.path.join(workdir, f"part{n:04d}.mp4")
        fit = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,"
               f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={FPS},format=yuv420p")
        if clip:
            d = durations[clip]
            if d > 0:
                in_pt = in_pt % d  # wrap around once a clip runs out
            src = ["-stream_loop", "-1", "-ss", f"{in_pt:.3f}", "-i", clip]
        else:
            color = CARD.get(s["kind"], "0x3a2a20")
            src = ["-f", "lavfi", "-i", f"color=c={color}:s={W}x{H}:r={FPS}"]
        run(["ffmpeg", "-y", "-v", "error", *src, "-an", "-vf", fit,
             "-frames:v", str(frames), "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "20", part])
        parts.append(part)
    listing = os.path.join(workdir, "parts.txt")
    with open(listing, "w") as f:
        f.writelines(f"file '{p}'\n" for p in parts)
    silent = os.path.join(workdir, "video.mp4")
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", listing,
         "-c", "copy", silent])
    run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", song, "-map", "0:v",
         "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
         "-movflags", "+faststart", out])


def main():
    ap = argparse.ArgumentParser(description="Make a first cut on the beat from a Wonderland Kit plan.")
    ap.add_argument("plan")
    ap.add_argument("song")
    ap.add_argument("clips")
    ap.add_argument("-o", "--out", default="first_cut.mp4")
    ap.add_argument("--dry-run", action="store_true", help="print the cut list, render nothing")
    a = ap.parse_args()

    if not a.dry_run and not shutil.which("ffmpeg"):
        sys.exit("ffmpeg isn't installed. On a Mac: brew install ffmpeg")
    with open(a.plan) as f:
        plan = json.load(f)
    prefixes = [s["clip_prefix"] for s in plan["sections"]]
    clips = find_clips(a.clips, prefixes)

    print(f"{plan['song']} · {plan['bpm']} BPM · one bar = {plan['bar_seconds']:.3f}s\n")
    for s in plan["sections"]:
        got = clips[s["clip_prefix"]]
        names = ", ".join(os.path.basename(c) for c in got) or "none yet: you'll see a colour card"
        print(f"  {s['name']:<14} {s['clip_prefix'] + '_*':<16} {names}")

    durations = {} if a.dry_run else {c: duration(c) for p in clips.values() for c in p}
    cuts = build_cuts(plan, clips)

    cutlist = os.path.splitext(a.out)[0] + "_cuts.csv"
    with open(cutlist, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["cut", "section", "clip", "clip_in", "song_start", "song_end", "length"])
        for n, (s, clip, in_pt, start, end) in enumerate(cuts, 1):
            w.writerow([n, s["name"], os.path.basename(clip) if clip else "(card)",
                        f"{in_pt:.2f}", f"{start:.2f}", f"{end:.2f}", f"{end - start:.2f}"])
    print(f"\n{len(cuts)} cuts. Cut list: {cutlist}")
    if a.dry_run:
        return
    with tempfile.TemporaryDirectory() as work:
        render(cuts, durations, a.song, a.out, work)
    print(f"First cut: {a.out} ({duration(a.out):.1f}s). Now make it yours.")


if __name__ == "__main__":
    main()
