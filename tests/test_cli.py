"""Tests for the CLI checklist replacement helper."""

from __future__ import annotations

from itas.cli import _replace_checklist


def test_replace_checklist_preserves_trailing_separator(tmp_path):
    doc = tmp_path / "README.md"
    doc.write_text(
        "# Title\n\n## Availability checklist\n\nold content\n\n---\n\n## Contributing\n\ntext\n",
        encoding="utf-8",
    )

    _replace_checklist(doc, "* S01E01 - Paul Newman\n")
    expected = (
        "# Title\n\n## Availability checklist\n\n* S01E01 - Paul Newman\n\n---\n\n## Contributing\n\ntext\n"
    )
    assert doc.read_text(encoding="utf-8") == expected

    # Idempotent on repeated render runs.
    _replace_checklist(doc, "* S01E01 - Paul Newman\n")
    assert doc.read_text(encoding="utf-8") == expected


def test_replace_checklist_without_separator(tmp_path):
    doc = tmp_path / "README.md"
    doc.write_text(
        "# Title\n\n## Availability checklist\n\nold content\n\n## Contributing\n\ntext\n",
        encoding="utf-8",
    )

    _replace_checklist(doc, "* S01E01 - Paul Newman\n")
    assert doc.read_text(encoding="utf-8") == (
        "# Title\n\n## Availability checklist\n\n* S01E01 - Paul Newman\n\n## Contributing\n\ntext\n"
    )
