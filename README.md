# Inside the Actors Studio (1994-2018): archival index

[![CI](https://github.com/Unnidentified/inside-the-actors-studio-archive/actions/workflows/ci.yml/badge.svg)](https://github.com/Unnidentified/inside-the-actors-studio-archive/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

A preservation index for *Inside the Actors Studio*: the 277 episodes of the
Bravo and Ovation run, plus some specials and DVD extras.

The videos live in a public Google Drive folder and are mirrored on the
Internet Archive. This repository simply holds the index of what is in it, not
the files. It contains the tooling that checks the index, and the checklist
the archive is published against.

Archive: [Google Drive public folder](https://drive.google.com/drive/folders/1_3WhsWhf_AUX4JRDNHlkkrN_6O0XfL1f?usp=drive_link),
[Internet Archive mirror](https://archive.org/details/inside-the-actors-studio-1994-2018)

Discussions: [r/ForgottenTV](https://www.reddit.com/r/ForgottenTV/comments/1wem0ga/inside_the_actors_studio_1994_an_almost_complete/),
[r/DHExchange](https://www.reddit.com/r/DHExchange/comments/1wem2qq/inside_the_actors_studio_1994_an_almost_complete/),
[r/acting](https://www.reddit.com/r/acting/comments/1wenhsn/inside_the_actors_studio_1994_an_almost_complete/)

<img width="3000" height="1686" alt="landscape" src="https://github.com/user-attachments/assets/d58c3b9f-01be-4965-ae13-012df4dbf5de" />

### Table of Contents

- [Status](#status)
- [Repository layout](#repository-layout)
- [Using the tooling](#using-the-tooling)
- [Recent additions](#recent-additions)
- [Availability checklist](#availability-checklist)
- [Contributing](#contributing)
- [Licence](#licence)

---

## Status

| | |
| --- | --- |
| Canonical series episodes | 277 (seasons 1-23) |
| Preserved | 225 (81.2%) |
| Missing | 52 |
| Specials and extras | 13 |
| Video files | 284 across 238 distinct episodes |
| Total size | 163.6 GB |

Episode numbering, air dates and season placement follow the
[Wikipedia episode list](https://en.wikipedia.org/wiki/List_of_Inside_the_Actors_Studio_episodes).
Other episode guides disagree with each other; where they disagree with
Wikipedia, Wikipedia wins.

`itas audit` produces these numbers. It compares the Wikipedia listing, a
snapshot of the Drive folder and the checklist in
[docs/episodes.md](docs/episodes.md), and fails if the three disagree.

---

## Repository layout

```text
.
├── README.md              # this file
├── CONTRIBUTING.md        # reporting an episode, working on the code
├── SECURITY.md            # reporting a problem with the tooling
├── itas/                  # the audit tooling
├── data/
│   ├── episodes.json         # canonical episode list, parsed from the wikitext
│   ├── wikipedia_itas.wikitext
│   └── drive_snapshot.json   # every file and folder in the Drive archive
├── tests/                 # pytest suite, including checks against real data
├── docs/
│   ├── episodes.md           # clean episode availability checklist (generated)
│   ├── tools.md              # CLI reference and conventions
│   ├── changelog.md          # archive additions, newest first
│   ├── agents.md             # working notes for coding agents
│   ├── handoff.md            # current state and maintainer runbook
│   └── known-issues.md       # understood problems that are not yet fixed
├── .github/               # workflows, issue templates, PR template
└── available-global.txt   # personal master post draft, with generated checklist
```

The episode list and Drive snapshot are committed, so the repository can be
audited without network access or credentials.

---

## Using the tooling

```bash
pip install -e ".[dev]"

itas audit                        # cross-check Wikipedia, Drive and the checklist
itas verify-names                 # check filenames against the convention
itas render                       # print the checklist; --write updates docs/episodes.md and available-global.txt
itas index --folder <drive-url>   # refresh the snapshot (needs GDRIVE_API_KEY)
itas parse-wiki                   # rebuild data/episodes.json from the wikitext
```

`itas audit` exits non-zero when something is inconsistent, so it can run in
CI unchanged. Command reference, filename convention and data model are in
[docs/tools.md](docs/tools.md).

---

## Recent additions

Full history in [docs/changelog.md](docs/changelog.md).

* 12/26/2026: added the full 1h33 broadcast cut of S10E14 Barbra Streisand, shared by nobody-else
* 12/18/2026: removed the misfiled 2007 Anthony Hopkins copy from S04E07, renamed the true 1998 copy without the cut suffix
* 12/18/2026: removed duplicate S08E09, S12E07, and S20E02 files; relabeled S20E02 as HD
* 09/28/2026: Philip Seymour Hoffman (recovered lost episode), Edward Norton broadcast master
* 09/12/2026: mirror threads restored across Reddit
* 09/06/2026: Anthony Quinn, Queen Latifah
* 08/27/2026: Sydney Pollack, Jack Lemmon, Jennifer Jason Leigh, and 10 more
* 05/23/2026: Bernadette Peters, Dave Chappelle, Bryan Cranston, alternate cuts
* 03/01/2026: Sally Field, Dennis Hopper, Neil Simon, Christopher Walken, Martin Landau, Anjelica Huston
* 01/07/2026: Lee Grant, Tommy Lee Jones, Edward Norton, Brad Pitt
* 12/23/2025: Julia Roberts (lost media), Kristen Wiig
* 12/17/2025: initial release, 195 series episodes and 13 specials

---

## Availability checklist

The full episode-by-episode list (277 series episodes and 13 specials) lives in
[docs/episodes.md](docs/episodes.md), regenerated by `itas render --write`
and verified against Wikipedia and the Drive snapshot in CI.

---

## Contributing

Missing an episode, or have a better copy? See [CONTRIBUTING.md](CONTRIBUTING.md).
Documented issues are in
[docs/known-issues.md](docs/known-issues.md).

---

## Licence

The tooling is MIT licensed. The episodes are not distributed here and remain
the property of their respective rights holders.
