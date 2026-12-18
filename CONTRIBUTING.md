# Contributing

Two ways to help: report something, or fix something.

## Reporting a missing or better copy

Open an issue with:

* the season and episode number (`S06E10`)
* the guest name as it appears on the
  [Wikipedia episode list](https://en.wikipedia.org/wiki/List_of_Inside_the_Actors_Studio_episodes)
* where the copy came from: broadcast, DVD, streaming rip, private collection
* runtime, and resolution if you know it

If you have the file, attach it to the issue. If GitHub rejects the upload by
file type or size, share a download link in the issue instead. A maintainer
saves it immediately, deletes any attachment from GitHub, and closes the issue
once the file is verified and in the archive. Nothing stays hosted on GitHub.

## Adding an episode to the archive

1. Save the file from the issue attachment or shared link.
2. Name it following the convention below.
3. Run `itas index` to refresh `data/drive_snapshot.json`, then `itas audit`
   to confirm the file is picked up and matches Wikipedia.
4. Run `itas render --write` to regenerate the checklist in
   `available-global.txt`.
5. Add an entry to `docs/changelog.md` under today's date.
6. Delete any attachment from the issue and close it.

Note on Drive permissions: removing a file you do not own from a shared
folder unlinks it instead of trashing it. Any deletion meant to reclaim storage
must be run from the folder owner's account.

## Filename convention

```text
S{SS}E{EE}.{GuestNamePascalCase}-{YYYY.MM.DD}.ITAS.{SD|HD}[cut].mp4
```

`itas verify-names` enforces this pattern. See
[docs/tools.md](docs/tools.md#filename-convention) for the full field table,
legacy exception rules, and the `ffmpeg` normalization command for new
captures.

## Working on the tooling

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

make test     # pytest
make lint     # ruff
make audit    # full cross-check
```

| Module | Responsibility |
| --- | --- |
| `model.py` | `Episode`, `ArchiveEntry`, `EpisodeCode`, file loading |
| `wiki.py` | MediaWiki table parser |
| `drive.py` | Drive API v3 client, recursive folder walk |
| `naming.py` | Filename convention, legacy exception list |
| `audit.py` | Cross-checks and the `Finding` model |
| `render.py` | Generates the availability checklist |
| `export.py` | JSON, CSV and TXT exports |
| `cli.py` | The `itas` command |

Keep the audit checks pure. They take data in and return `Finding` objects,
with no printing or file access. The CLI does the I/O. That split keeps the
test suite fast enough to run on every push.

### Adding a check

1. Write `check_something(episodes, entries) -> list[Finding]` in `audit.py`.
2. Call it from `run_audit`.
3. Add tests to `tests/test_audit.py` for the clean case and the dirty case.

### Refreshing the data

Both data files are committed so the repository is auditable offline:

```bash
itas parse-wiki                      # rebuild data/episodes.json from wikitext
itas index --folder <drive-url>      # refresh data/drive_snapshot.json (also exports .csv/.txt)
```

`itas index` needs `GDRIVE_API_KEY` set to a key with the Drive API enabled.
It writes `drive_snapshot.json` along with `.csv` and `_files.txt` exports;
only `drive_snapshot.json` is tracked in `data/`. Commit the refreshed JSON
together with the changelog entry that explains it.

## Commits and pull requests

Every change lands through a branch and a pull request, squash merged. The
pull request title becomes the commit subject on `main`, so give it a prefix
and keep it short (roughly 45 characters or fewer before ` (#N)`, ~50 total)
so GitHub shows the blue `(#N)` PR link at the end of the subject instead of
truncating it:

```text
archive: add S06E10 Philip Seymour Hoffman
docs: refresh repository presentation
fix: stop the audit flagging alternate cuts as duplicates
ci: pin the Python matrix to 3.12
chore: refresh the Drive snapshot
```

Prefixes in use: `archive:` for episodes added to or removed from the
archive, `docs:`, `fix:`, `feat:`, `ci:`, `chore:` and `test:` for everything
else.

The pull request description carries the detail the subject leaves out. Keep
it short and plain, a few paragraphs with no section headers: what changed,
why, and how it was verified. Include visual evidence whenever it is
available. For an archive addition, say where the
copy came from and how it compares with what was there before, for example the
runtime against the syndicated cut. When a change relies on inspecting video
frames, mediainfo, or visual output (for example resolving a misfiled copy by
frame details), attach screenshots or frame captures in the pull request
description as evidence.

Before opening the pull request, run the checks:

```bash
pytest
ruff check .
itas audit --strict
itas verify-names --strict
```
