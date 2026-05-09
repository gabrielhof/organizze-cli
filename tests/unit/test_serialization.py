from __future__ import annotations

from datetime import date

from organizze_cli.utils.serialization import compact_dict, to_jsonable


def test_to_jsonable_serializes_dates_and_drops_nothing_by_default():
    assert to_jsonable({"date": date(2026, 1, 1), "none": None}) == {"date": "2026-01-01", "none": None}


def test_compact_dict_removes_none_values():
    assert compact_dict({"a": 1, "b": None}) == {"a": 1}
