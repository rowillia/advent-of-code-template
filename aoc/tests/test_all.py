from typing import Any

import pytest

from aoc.utils.finder import Day, Example, get_days


def pytest_generate_tests(metafunc: Any) -> None:
    days = get_days()
    cases = [(day, example) for day in days for example in day.examples]
    metafunc.parametrize(
        ("day", "example"), cases, ids=[f"{day} {example}" for day, example in cases]
    )


def test_example(day: Day, example: Example) -> None:
    actual = getattr(day.module, f"part{example.part}")(example.input)
    if actual is None:
        pytest.skip(f"part{example.part} returned None (not implemented yet)")
    assert str(actual) == example.answer
