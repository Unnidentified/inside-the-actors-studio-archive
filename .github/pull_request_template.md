## What changed

## Why

## How it was verified

- [ ] `pytest`
- [ ] `ruff check .`
- [ ] `itas audit --strict`
- [ ] `itas verify-names --strict`

For archive changes, say where the copy came from and how it compares with
what was there before. When a change relies on inspecting video frames or
visual output (for example resolving a misfiled copy or cut), attach
screenshots or frame captures here as evidence. Keep the PR title short
(roughly 45 characters or fewer before ` (#N)`) so the blue PR number stays
visible on `main`. Generated files (`data/episodes.json`,
`data/drive_snapshot.json`, `available-global.txt`) were regenerated with the
`itas` commands, not edited by hand.
