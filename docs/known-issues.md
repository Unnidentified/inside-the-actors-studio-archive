# Known issues

Problems that are understood but not resolved. Each entry says what is wrong,
what the evidence is, and what would close it.

## S15E02 is named for James Lipton, not Dave Chappelle

Status: accepted, tracked in `itas/audit.py` under `KNOWN_ISSUES`.

Wikipedia lists season 15, episode 2 as *Dave Chappelle*, aired 10 November
2008. The archive holds:

```text
Season 15/S15E02.JamesLipton-2008.11.10.ITAS.SD.mp4   (703 MB)
```

Frame inspection on 2026-12-18 settled what this file is: the 200th episode,
with Dave Chappelle at the host desk interviewing James Lipton in the guest
chair. The file is in the right slot and S15E02 is not missing. Wikipedia puts
Chappelle in the guest column because he hosted that night; the filename names
Lipton, the actual guest, and stays as it is.

The audit reports the guest mismatch as `INFO` rather than `ERROR` so CI stays
green. `tests/test_repository.py::test_only_the_known_s15e02_mismatch_remains`
pins it, so a second mismatch cannot slip in unnoticed.

## Partial episodes

Status: accepted, noted inline via `itas/render.py::EPISODE_NOTES`.

These episodes are counted as preserved because a playable copy is in the
archive, but the copy is incomplete:

| Episode | File | Note |
| --- | --- | --- |
| S01E02 (Alec Baldwin) | `S01E02.AlecBaldwin-1994.06.18.ITAS.SD-incomplete.mp4` | Partial capture, listed in `LEGACY_EXCEPTIONS` |
| S22E06 (Kristen Wiig) | `S22E06.KristenWiig-2017.12.21.ITAS.SD.mp4` | Partial copy, flagged by u/GrigioGuy |

`itas render` appends `(partial)` after the guest name in `docs/episodes.md`
and `reddit-post.txt`, and `itas audit` strips that exact suffix before
comparing against Wikipedia. Replace the note (and remove the entry from
`EPISODE_NOTES`) once a complete copy is archived.

## Legacy filenames that predate the naming convention

Status: accepted, documented in `itas/naming.py` under `LEGACY_EXCEPTIONS`.

32 video files do not follow `S{SS}E{EE}.{Guest}-{YYYY.MM.DD}.ITAS.{SD|HD}.mp4`:

| Kind | Count | Example |
| --- | --- | --- |
| AVI/MKV originals | 14 | `S08E01.BenStiller-2001.09.30.ITAS.SD.avi` |
| Season 0 extras | 11 | `S00E04.RobertDeNiro.DeletedScenes#1.ITAS.SD.mp4` |
| Doubled extension | 2 | `S11E02.JamesGandolfini-2004.10.17.ITAS.SD.mp4.mp4` |
| Markers in the wrong place | 5 | `S12E03.QueenLatifah(RussianDub)-2006.01.08.ITAS.SD.mp4` |

Renaming them would break every existing Drive share link, so they are
exempted by name with a documented reason. `itas verify-names` fails if a file
is not canonical and not exempt, and reports any exemption that no longer
matches a real file, so the list cannot rot.

To close: re-encode the AVI and MKV files to MP4, rename them in Drive during
a release, and delete the matching entries from `LEGACY_EXCEPTIONS`.
