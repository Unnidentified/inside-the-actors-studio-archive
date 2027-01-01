# Working notes for coding agents

Conventions for this repository. Read them before opening a pull request or
touching the audit tooling.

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
`docs/changelog.md`, linked with `Full rewrite history in [docs/changelog.md](docs/changelog.md).`),
Table of Contents limited to `Status` and `Contributing`, and total size in
decimal GB (`1000^3`).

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

## Pull requests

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

Removing a file you do not own from a shared Drive folder unlinks it instead of
trashing it. Deletions meant to reclaim storage must run from the folder
owner's account.

## Checks before pushing

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

pytest                  # 120 tests
ruff check .            # lint
itas audit --strict     # cross-check Wikipedia / Drive / checklist
itas verify-names --strict
```

All four must pass. `itas audit` exits non-zero on any error. Known issues are
downgraded to INFO in `itas/audit.py::KNOWN_ISSUES` so CI stays green.

## Data files are generated

`data/episodes.json`, `data/drive_snapshot.json`, `docs/episodes.md` and the
availability checklist in `reddit-post.txt` are all generated. Do not
hand-edit them:

```bash
itas parse-wiki                              # rebuild data/episodes.json
itas index --folder <drive-url>              # rebuild the snapshot (needs GDRIVE_API_KEY)
itas render --write                          # regenerate docs/episodes.md and reddit-post.txt
```

## Known issues

`known-issues.md` in this folder lists problems that are understood but not
fixed, including `S15E02` and the 32 files that predate the filename
convention. Read it before "fixing" either.
