# Videos

Most of my work this term is video, and the files are large (190–745 MB each). The originals are on the course Slack, and each page in `../works/` links to its video there.

| Video | Where it's described |
|---|---|
| Week 2 voice mode trip planning (Sept 18) | [`works/quebec-voice-mode.md`](../works/quebec-voice-mode.md) |
| Week 3 submission (Sept 27), left out | [`works/week-three-videos.md`](../works/week-three-videos.md) |
| Oct 27 choreography brainstorm | [`works/boogie-wonderland-process.md`](../works/boogie-wonderland-process.md) |
| Oct 28 course notebook reflection | [`works/boogie-wonderland-process.md`](../works/boogie-wonderland-process.md) |
| *Boogie Wonderland*, draft 2 (my cut) | [`works/boogie-wonderland.md`](../works/boogie-wonderland.md) |
| *Boogie Wonderland* reflection (Nov 7) | [`works/boogie-wonderland.md`](../works/boogie-wonderland.md) |
| Weeks 8–11 reflection (Nov 20) | [`works/reflection-weeks-8-11.md`](../works/reflection-weeks-8-11.md) |

To make a small copy of any of them (on a Mac with ffmpeg):

```bash
ffmpeg -i input.mov -vf "scale=-2:720" -c:v libx264 -crf 28 -preset slow -c:a aac -b:a 96k output.mp4
```
