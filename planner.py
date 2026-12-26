#!/usr/bin/env python3
"""Empire Reel Planner: timed storyboard for a 30s kid-safe story reel."""
import sys


def plan(rule: str, hero: str, moral: str) -> str:
    beats = [
        ("0-2s HOOK", f'Voice: "{rule}. Except {hero}."',
         "Bright close-up, hero smiling, big simple shapes."),
        ("2-8s PROBLEM", f'Voice: "One day, {hero} saw a friend with nothing."',
         "Friend sad, empty hands, soft music."),
        ("8-16s TRY", f'Voice: "{hero} tried to help. It was not easy."',
         "Small funny fail, then hero thinks."),
        ("16-24s KINDNESS", f'Voice: "Then {hero} shared. {moral}."',
         "Warm light, friends laugh, music lifts."),
        ("24-30s LOOP", f'Voice: "{rule}. Except {hero}."',
         "Same first frame, loop back to hook."),
    ]
    lines = [f"# {hero} — 30s storyboard", f"Rule: {rule}", f"Moral: {moral}", ""]
    for when, voice, visual in beats:
        lines += [f"## {when}", voice, f"Visual: {visual}", ""]
    lines.append("Checklist: hook 2s, simple English, no horror, "
                 "aesthetic text only where needed, original music.")
    return "\n".join(lines)


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) != 3:
        print('Usage: planner.py "<town rule>" "<hero>" "<moral>"')
        raise SystemExit(2)
    print(plan(*args))
