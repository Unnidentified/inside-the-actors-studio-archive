# Contributing

There are two ways to help. You can report an episode, or you can change the
code and docs in this repo.

## Report a missing or better episode

Open an issue and include:

- Season and episode number, like `S06E10`.
- Guest name, as listed on the
  [Wikipedia episode list](https://en.wikipedia.org/wiki/List_of_Inside_the_Actors_Studio_episodes).
- Where the copy came from, for example broadcast, DVD, streaming, or a
  private collection.
- Runtime, and resolution if you know it.

If you have the file, attach it to the issue. If GitHub rejects the upload,
post a download link in the issue instead.

A maintainer will save the file, check it, and add it to the archive. Any
attachment on GitHub gets deleted after that. Nothing stays hosted on GitHub.

## Add an episode to the archive

For maintainers, once a copy is verified:

1. Name the file using the convention below.
2. Upload it to the right season folder in Drive.
3. Refresh the snapshot and checklist:

   ```bash
   itas index --folder <drive-url>
   itas render --write
   ```

4. Run `itas audit` and check the episode matches Wikipedia.
5. Add an entry to `docs/changelog.md` under today's date.
6. Delete any attachment from the issue and close it.

One Drive quirk to know: removing a file you do not own from a shared folder
only unlinks it. It does not trash it. To actually free the space, delete it
from the folder owner's account.

## Filename convention

```text
S{SS}E{EE}.{GuestNamePascalCase}-{YYYY.MM.DD}.ITAS.{SD|HD}[cut].mp4
```

Example: `S06E10.PhilipSeymourHoffman-2000.10.01.ITAS.SD.mp4`

`itas verify-names` checks filenames against this pattern. The full rules,
including legacy exceptions and the `ffmpeg` command for new captures, are in
[docs/tools.md](docs/tools.md#filename-convention).

## Change the code

Set up the project:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Run the checks:

```bash
make test     # pytest
make lint     # ruff
make audit    # full cross-check
```

The code lives in `itas/`. Each module does one thing:

| Module | What it does |
| --- | --- |
| `model.py` | Episode and archive data types, file loading |
| `wiki.py` | Parses the Wikipedia episode list |
| `drive.py` | Talks to the Drive API, walks the folder |
| `naming.py` | Filename convention and legacy exceptions |
| `audit.py` | Cross-checks and findings |
| `render.py` | Builds the availability checklist |
| `export.py` | JSON, CSV and TXT exports |
| `cli.py` | The `itas` command |

Keep audit checks pure. A check takes data in and returns `Finding` objects.
It does not print and does not touch files. The CLI handles all input and
output. This keeps the tests fast.

To add a check:

1. Write `check_something(episodes, entries) -> list[Finding]` in `audit.py`.
2. Call it from `run_audit`.
3. Add tests in `tests/test_audit.py`, one clean case and one dirty case.

## Refresh the data files

Both data files are committed to the repo, so anyone can audit it offline.
Never edit them by hand. Regenerate them:

```bash
itas parse-wiki                      # rebuild data/episodes.json
itas index --folder <drive-url>      # refresh data/drive_snapshot.json
```

`itas index` needs `GDRIVE_API_KEY` set to a key with the Drive API enabled.
It also writes `.csv` and `_files.txt` exports, but only
`data/drive_snapshot.json` is tracked. Commit the refreshed JSON with the
changelog entry that explains the change.

## Pull requests

Every change goes through a branch and a pull request, squash merged. The PR
title becomes the commit subject on `main`, so keep it short: a prefix plus a
few words, roughly 45 characters or fewer before ` (#N)`. Longer titles get
clipped in GitHub's commit list and hide the blue PR link.

```text
archive: add S06E10 Philip Seymour Hoffman
docs: refresh repository presentation
fix: stop audit flagging alternate cuts
ci: pin the Python matrix to 3.12
chore: refresh the Drive snapshot
```

Prefixes: `archive:` for episodes added or removed, then `docs:`, `fix:`,
`feat:`, `ci:`, `chore:` and `test:` for everything else.

Keep the PR description short and plain. A few paragraphs, no section
headers. Say what changed, why, and how you checked it. Include visual
evidence whenever you have it. For an archive change, say where the copy came
from and how it compares with the old one. If you identified a file by
inspecting frames, attach the screenshots.

Before opening the PR, run all four checks:

```bash
pytest
ruff check .
itas audit --strict
itas verify-names --strict
```
