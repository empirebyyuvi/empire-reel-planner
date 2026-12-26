# Empire Reel Planner

A tiny open-source planner for vertical kids' story reels and Shorts.
Give it a town rule, a hero, and a moral — it prints a timed storyboard
with a hook, beats, voice lines, and a loop ending.

Built for small creators who make original, kid-safe story videos and
want a consistent structure without heavy software.

## Use

```bash
python3 planner.py "In this town, everybody keeps their toys" "Milo" "Sharing makes friends"
```

Output is a 30-second beat sheet: hook (0-2s), problem, try, kindness,
payoff, loop line. No dependencies, Python 3 only.

## Rules baked in

- Hook in the first 2 seconds
- One simple idea per video
- Slow, clear, simple English voice lines
- No horror, no black-bar text, text only where needed
- Original characters and stories

## License

MIT
