# Maintainer and agent handoff

Operational guide for taking over this repository. Read this together with
[agents.md](agents.md), [tools.md](tools.md), and
[known-issues.md](known-issues.md) before making changes.

## What this repository is

The video archive lives in a public Google Drive folder. This repository holds:

- the canonical Wikipedia episode list (`data/episodes.json` and
  `data/wikipedia_itas.wikitext`)
- a full snapshot of the Drive folder (`data/drive_snapshot.json`)
- the clean episode checklist (`docs/episodes.md`) and master post (`reddit-post.txt`)
- the stdlib-only `itas` package and pytest suite that cross-check all three

Wikipedia wins whenever external episode guides disagree on numbering, air
dates, or season placement.

## Current state (2026-12-18)

`main` is the only active branch, squash-merged with short prefixed subjects so
PR numbers stay visible in GitHub commit lists.

| Metric | Value |
| --- | --- |
| Canonical series episodes | 277 (seasons 1-23) |
| Preserved | 225 (81.2%) |
| Missing | 52 |
| Specials and extras | 13 (Season 00) |
| Video files | 283 across 238 distinct episodes |
| Total video size | 163.1 GB |
| Drive snapshot entries | 315 (25 folders, 290 files) |
| Legacy filename exceptions | 32 in `itas/naming.py::LEGACY_EXCEPTIONS` |

Repository settings already configured on GitHub:

- squash-only merges (`PR_TITLE` + `PR_BODY`) and automatic branch deletion
- private vulnerability reporting enabled (referenced by `SECURITY.md`)
- labels `report` and `submission` created for the YAML issue forms in
  `.github/ISSUE_TEMPLATE/`

## Google Drive setup and permissions

Root folder:
`https://drive.google.com/drive/folders/1_3WhsWhf_AUX4JRDNHlkkrN_6O0XfL1f`
(`Season 00` through `Season 23`, an empty `To-add` folder, plus root artwork
and text files `poster.jpg`, `landscape.jpg`, `fanart.jpg`, `clearlogo.png`,
`u. banner.jpg`, `inside.txt`, and `before.txt`).

Internet Archive mirror:
`https://archive.org/details/inside-the-actors-studio-1994-2018`
(mirrors all 284 `Season 00` through `Season 23` video files plus `poster.jpg`
as `Item Image`, `clearlogo.png`, `fanart.jpg`, `landscape.jpg`, and
`u. banner.jpg`).

Folder ownership and writer access are split across accounts:

- `inigo.gefaell.25@retamar.es` owns the root folder and existing files.
- `inigo.gefaell.berenguer@gmail.com` and `inigo.gef.ber@gmail.com` have
  `writer` access.

Keep two Drive behaviors in mind:

1. A `writer` account can upload new files (which count against that writer's
   own storage quota) and rename or move existing items while keeping their
   Drive file IDs intact.
2. Removing a file you do not own from a shared folder unlinks it from the
   folder instead of trashing it. The unlinked file stays in the owner's Drive
   under `is:unorganized owner:me` until the owner trashes it.

`itas index --folder <url>` walks the public folder via Drive API v3 using
`GDRIVE_API_KEY`. It writes `drive_snapshot.json`, `drive_snapshot.csv`, and
`drive_snapshot_files.txt`; only `data/drive_snapshot.json` is tracked in git.

## Standard workflow and checks

All changes land on a branch through a squash-merged pull request, authored by
`Bannatar <107312024+Unnidentified@users.noreply.github.com>`. Keep commit and
PR prefixes consistent (`archive:`, `docs:`, `fix:`, `feat:`, `ci:`, `chore:`,
`test:`), and keep PR titles short (roughly 45 characters or fewer before
` (#N)`) so GitHub does not clip the blue `(#N)` link in commit lists. When a
change depends on inspecting video frames or visual output, embed screenshots
or frame captures in the PR description as evidence.

Before pushing any change:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

pytest                     # 120 tests
ruff check .               # lint
itas audit --strict        # cross-check Wikipedia, Drive, reddit-post.txt
itas verify-names --strict # validate filenames against CANONICAL_RE / exemptions
```

Never hand-edit `data/episodes.json`, `data/drive_snapshot.json`,
`docs/episodes.md`, or the generated checklist section inside
`reddit-post.txt`. When archive files change, update these manually
alongside the regenerated snapshot and checklist:

- `README.md` (`Status` table; total size in decimal GB, no `Recent additions` section)
- `reddit-post.txt` (line 3 summary counts and the dated Reddit log block, using short imperative bullets like `Add`, `Remove`, `Upload`, `Restore`)
- `docs/changelog.md`

See [tools.md](tools.md) for the `ffmpeg` normalization command and container
rules (`CANONICAL_RE` only accepts `.mp4`; new `.avi` or `.mkv` files fail CI
unless transcoded or explicitly added to `LEGACY_EXCEPTIONS`), and
[agents.md](agents.md) for prose and attribution rules.

## Open work and pending items

### Issue #3: S10E14 Barbra Streisand

Issue #3 is the only open issue, waiting on `nobody-else` to share a download
link for a 700 MiB AVI XviD (`512x368`, 1h33) Bravo broadcast copy. The
current archive holds `S10E14.BarbraStreisand-2004.03.21.ITAS.SD.mp4`
(`400,629,344` bytes, ~51 min, `512x384`). Note that the issue title spells the
guest `Barbara`, while Wikipedia and the archive use `BarbraStreisand`.

When the link arrives:

1. Download and verify the file against the attached mediainfo text.
2. Decide whether to replace the 51-minute copy or keep both as numbered cuts.
3. Transcode to `.mp4` with the command in [tools.md](tools.md) (or add an
   explicit `LEGACY_EXCEPTIONS` entry if keeping the original `.avi` as-is).
4. Upload to `Season 10` in Drive, refresh `data/drive_snapshot.json`, run
   `itas render --write`, update `README.md`, `reddit-post.txt`, and
   `docs/changelog.md`, merge via PR, close #3, and ask the contributor to
   delete their temporary upload.

### Resolved content checks

- `S04E07` vs. `S13E12` (Anthony Hopkins): frame inspection on 2026-12-18
  showed the byte-identical file is the 2007 second visit. It was removed
  from `Season 04`, the true 1998 copy was renamed from `SD2` to plain `SD`,
  and `S13E12` keeps the 2007 visit.
- `S15E02` (`JamesLipton-2008.11.10.ITAS.SD.mp4`): frame inspection showed
  the 200th episode, Dave Chappelle hosting and interviewing James Lipton.
  The file is in the right slot and the filename stays; the guest mismatch
  against Wikipedia is documented in [known-issues.md](known-issues.md) and
  downgraded to `INFO` in `itas/audit.py::KNOWN_ISSUES`.

### Manual GitHub and Drive cleanup

- Upload `poster.jpg` as the Social Preview image under GitHub Settings ->
  General (not exposed via the GitHub REST API).
- From `inigo.gefaell.25@retamar.es` in Google Drive, search
  `is:unorganized owner:me` and trash the four duplicates unlinked on
  2026-12-18 (`S08E09`, `S12E07`, `S20E02`, and the misfiled `S04E07` SD1,
  ~2.4 GB total).
- Optionally cut release tag `v2026.12.18` on GitHub Releases for the
  2026-12-18 archive cleanup (existing tags use `vYYYY.MM.DD`).
