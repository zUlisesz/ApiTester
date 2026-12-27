from dataclasses import replace

from core.models import KeyValue
from core.rows import count_active, edit_row, remove_row

ROWS = (KeyValue("a", "1"), KeyValue("b", "2"))


def test_edits_one_row_and_keeps_the_rest() -> None:
    edited = edit_row(ROWS, 0, lambda row: replace(row, value="9"))

    assert edited == (KeyValue("a", "9"), KeyValue("b", "2"))


def test_editing_past_the_end_adds_a_row() -> None:
    edited = edit_row(ROWS, len(ROWS), lambda row: replace(row, key="c"))

    assert edited == (*ROWS, KeyValue("c"))


def test_removes_a_row() -> None:
    assert remove_row(ROWS, 0) == (KeyValue("b", "2"),)


def test_counts_only_the_rows_that_will_be_sent() -> None:
    rows = (KeyValue("a"), KeyValue("b", enabled=False), KeyValue("  ", "x"))

    assert count_active(rows) == 1
