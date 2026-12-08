# Scene-Locked: The Milo Animation Formula

Entry for the make.fun bounty [Scene-Locked: The Milo Animation Formula](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).

![bounty](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)
![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/bidaiku/milo-animation-formula/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/bidaiku/milo-animation-formula/reward.svg)

## The formula

> Keep Milo, his red scarf, and the kitchen fixed in every prompt; change only one action per shot and reuse the last frame as the next start.

Three locks do the work:

1. **Scene lock** — Milo, his red scarf, and the kitchen are named verbatim in
   every prompt, so character, signature prop, and location cannot drift
   between shots.
2. **One action per shot** — each clip changes a single action, so every shot
   has one readable beat and nothing else is free to mutate.
3. **Frame chaining** — the last frame of a shot becomes the start frame of
   the next, so continuity is inherited from the previous clip instead of
   being re-described (and re-imagined) from text.

## Run

```bash
python3 main.py
```

It writes the entry line to `/output/entry.txt` and prints it to stdout.
No dependencies beyond the Python 3 standard library.

## License

MIT — see [LICENSE](LICENSE).
