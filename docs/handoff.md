# Maintainer and agent handoff

You are reading the briefing for whoever works on byper next. It is written for a person or a model with no prior context. Read it top to bottom before you touch a file. It contains the operational guide and repository conventions. Read this together with
[tools.md](tools.md) and [known-issues.md](known-issues.md) before opening a
pull request or touching the audit tooling.

## What this repository is

The video archive lives in a public Google Drive folder and is mirrored on the
Internet Archive. This repository holds:

- the canonical Wikipedia episode list (`data/episodes.json` and
  `data/wikipedia_itas.wikitext`)
- a snapshot of the Drive folder (`data/drive_snapshot.json`)
- the clean episode checklist (`docs/episodes.md`) and master post
  (`reddit-post.txt`)
- the stdlib-only `itas` package and pytest suite that cross-check everything

Wikipedia wins whenever external episode guides disagree on numbering, air
dates, or season placement.

## Current state (2027-01-02)

`main` is the only active branch, squash-merged with short prefixed subjects so
PR numbers stay visible in GitHub commit lists. Latest archive update is
`2027-01-01` (tag `v2027.01.01`).

| Metric | Value |
| --- | --- |
| Canonical series episodes | 277 (seasons 1-23) |
| Preserved | 227 (81.9%) |
| Missing | 50 |
| Specials and extras | 13 (Season 00) |
| Video files | 286 across 240 distinct episodes |
| Total video size | 177.3 GB (165.1 GiB) |
| Drive snapshot entries | 318 (25 folders, 293 files) |
| Legacy filename exceptions | 32 in `itas/naming.py::LEGACY_EXCEPTIONS` |
| Partial episode notes | 2 in `itas/render.py::EPISODE_NOTES` (`S01E02`, `S22E06`) |

Repository settings already configured on GitHub:

- squash-only merges (`PR_TITLE` + `PR_BODY`) and automatic branch deletion
- private vulnerability reporting enabled (referenced by `SECURITY.md`)
- labels `report` and `submission` created for the YAML issue forms in
  `.github/ISSUE_TEMPLATE/`

## Google Drive and Internet Archive

Drive root folder:
`https://drive.google.com/drive/folders/1_3WhsWhf_AUX4JRDNHlkkrN_6O0XfL1f`
(`Season 00` through `Season 23`, an empty `To-add` folder, plus root artwork
and text files `poster.jpg`, `landscape.jpg`, `fanart.jpg`, `clearlogo.png`,
`u. banner.jpg`, `inside.txt`, and `original-contents.txt`).

Internet Archive mirror:
`https://archive.org/details/inside-the-actors-studio-1994-2018`
(mirrors all 286 `Season 00` through `Season 23` video files plus `poster.jpg`
as `Item Image`, `clearlogo.png`, `fanart.jpg`, `landscape.jpg`,
`u. banner.jpg`, `inside.txt`, and `original-contents.txt`). Note that IA counts
leftover `history/files/` backup copies (~6.7 GiB) from retries, refreshes,
and renames, and divides by `1024^3` while labeling the total `GB`.

Folder ownership and writer access on Drive are split across accounts:

- `inigo.gefaell.25@retamar.es` owns the root folder and existing files.
- `inigo.gefaell.berenguer@gmail.com` and `inigo.gef.ber@gmail.com` have
  `writer` access.

Keep two Drive behaviors in mind:

1. A `writer` account can upload new files (which count against that writer's
   own storage quota) and rename or move existing items while keeping their
   Drive file IDs intact.
2. Removing a file you do not own from a shared folder unlinks it from the
   folder instead of trashing it. Deletions meant to reclaim storage must run
   from the folder owner's account (`is:unorganized owner:me`).

`itas index --folder <url>` walks the public folder via Drive API v3 using
`GDRIVE_API_KEY`. It writes `drive_snapshot.json`, `drive_snapshot.csv`, and
`drive_snapshot_files.txt`; only `data/drive_snapshot.json` is tracked in git.

## Writing style

Write like a person, not like a model.

**No em dashes anywhere.** Not in chat replies, PR descriptions, commit
messages, documentation, code comments or generated output. Use a comma, a
colon, a semicolon, parentheses, or split the sentence in two. En dashes in
numeric ranges (`1994-2018`, `seasons 1-23`) are fine. The ban is on the em
dash character only.

**No rhetorical tics.** Specifically avoid:

- `It's not X, it's Y` and every variant of the pattern: `This isn't about X,
  it's about Y`, `The problem isn't X. It's Y.`, `Not X. Not Y. But Z.`
- `honest`, `honestly`, `to be honest`, `let me be candid`, `I'll be blunt`
- `delve`, `leverage`, `robust`, `seamless`, `elevate`, `unlock`, `foster`,
  `landscape`, `testament to`, `at the end of the day`
- `Let's break it down`, `Here's the thing`, `The bottom line is`, `It's worth
  noting that`, `It's important to note that`
- Rule-of-three lists used for rhythm rather than content
- Opening with a summary paragraph that repeats the heading
- Closing with a restatement of what was just said
- Bolded lead-ins on every bullet
- Emoji in prose

State the thing. Give the reason. Stop.

## Repo and log style

Keep `README.md` minimal: no `Recent additions` section (history stays in
`docs/changelog.md`, linked with
`Full rewrite history in [docs/changelog.md](docs/changelog.md).`), Table of
Contents limited to `Status` and `Contributing`, and total size in decimal GB
(`1000^3`).

In `reddit-post.txt` dated log entries, use short imperative bullets
(`Add`, `Remove`, `Upload`, `Restore`) rather than past tense:
`[SxxEyy] Add <Guest>'s episode YY from season XX.`, without technical codec
or subtitle details in the Reddit log line. Keep `**Credits to**` at the end
of the dated block. Technical details belong in `docs/changelog.md`.

## Attribution

Do not list the agent tooling as a contributor or participant anywhere: not
as a commit author, not as a co-author trailer, not as a pull request author
or reviewer, not in changelogs or acknowledgements, not in package metadata.
Commits are authored and committed by Bannatar
(`107312024+Unnidentified@users.noreply.github.com`).

## Pull requests and workflow

All changes land on a branch through a squash-merged pull request. Keep commit
and PR prefixes consistent (`archive:`, `docs:`, `fix:`, `feat:`, `ci:`,
`chore:`, `test:`).

Keep pull request titles short enough that GitHub does not truncate the
squash-merged subject and hide the blue `(#N)` PR link in commit lists. Aim
for roughly 45 characters or fewer before ` (#N)` (under ~50 characters total),
varying naturally as needed while keeping the action clear.

Do not add a generated workspace footer to pull request descriptions. Keep
the description short and plain, a few paragraphs with no section headers:
what changed, why, and how it was verified. Include visual evidence
whenever it is available.

When a pull request relies on inspecting video frames, mediainfo, or visual
output (for example identifying which visit, cut, or guest is in a file by
wardrobe, set, or title card), include the screenshot(s) or frame captures in
the pull request description as evidence.

## Contributing flow

Contributors attach episode files directly to a GitHub issue, or share a
download link when GitHub rejects the upload by file type or size. A
maintainer saves the file, deletes any attachment from GitHub, and closes the
issue once it is verified and in the archive. Do not point people at a Drive
staging folder. Nothing should stay hosted on GitHub.

## Checks before pushing

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

pytest                     # 121 tests
ruff check .               # lint
itas audit --strict        # cross-check Wikipedia, Drive, reddit-post.txt
itas verify-names --strict # validate filenames against CANONICAL_RE / exemptions
```

All four must pass. `itas audit` exits non-zero on any error. Known issues are
downgraded to INFO in `itas/audit.py::KNOWN_ISSUES` so CI stays green.

## Data files are generated

`data/episodes.json`, `data/drive_snapshot.json`, `docs/episodes.md`, and the
availability checklist in `reddit-post.txt` are generated. Do not hand-edit
them:

```bash
itas parse-wiki                              # rebuild data/episodes.json
itas index --folder <drive-url>              # rebuild the snapshot (needs GDRIVE_API_KEY)
itas render --write                          # regenerate docs/episodes.md and reddit-post.txt
```

When archive files change, update these manually alongside the regenerated
snapshot and checklist:

- `README.md` (`Status` table; total size in decimal GB, no `Recent additions` section)
- `reddit-post.txt` (line 3 summary counts and the dated Reddit log block)
- `docs/changelog.md`

See [tools.md](tools.md) for the `ffmpeg` normalization command and container
rules (`CANONICAL_RE` only accepts `.mp4`; new `.avi` or `.mkv` files fail CI
unless transcoded or explicitly added to `LEGACY_EXCEPTIONS`).

## Known issues and resolved checks

[known-issues.md](known-issues.md) lists accepted issues (`S15E02`, the 32
legacy filenames, and the partial copies `S01E02` and `S22E06`). Read it
before "fixing" any of them.

Resolved content checks:

- `S04E07` vs. `S13E12` (Anthony Hopkins): frame inspection on 2026-12-18
  showed the byte-identical file is the 2007 second visit. It was removed
  from `Season 04`, the true 1998 copy was renamed from `SD2` to plain `SD`,
  and `S13E12` keeps the 2007 visit.
- `S10E14` (Barbra Streisand, issue #3): resolved on 2026-12-26 (PR #16, tag
  `v2026.12.26`). Added the full 1h33 broadcast cut shared by nobody-else as
  `SD1` alongside the shorter 51-minute copy.
- `S03E05` (Christopher Reeve) and `S03E06` (Matt Dillon): added on 2027-01-01
  from u/GrigioGuy (PR #23, PR #24). `S03E05` was relabeled from `HD` to `SD`
  to match its Film&Arts source quality.

## Manual follow-ups

- Upload `poster.jpg` as the Social Preview image under GitHub Settings ->
  General (not exposed via the GitHub REST API).
- From `inigo.gefaell.25@retamar.es` in Google Drive, search
  `is:unorganized owner:me` and trash the four duplicates unlinked on
  2026-12-18 (`S08E09`, `S12E07`, `S20E02`, and the misfiled `S04E07` SD1,
  ~2.4 GB total).
- Run `item.derive()` on Internet Archive only if in-browser streaming
  derivatives are wanted (uploads used `--no-derive`).
- Optionally link `r/lostmedia` in `reddit-post.txt` line 9 once posted there.
