<!--
Keep it short and plain: a few paragraphs, no section headers.
Say what changed, why, and how it was verified.
For archive changes, say where the copy came from and how it compares
with what was there before. When a change relies on inspecting video
frames or visual output, embed screenshots or frame captures as evidence.
Include visual evidence whenever it is available.
Keep the PR title short (roughly 45 characters or fewer before ` (#N)`)
so the blue PR number stays visible on `main`.
Generated files (`data/episodes.json`, `data/drive_snapshot.json`,
`docs/episodes.md`, `reddit-post.txt`) were regenerated with the `itas` commands,
not edited by hand.
-->

- [ ] `pytest`
- [ ] `ruff check .`
- [ ] `itas audit --strict`
- [ ] `itas verify-names --strict`
