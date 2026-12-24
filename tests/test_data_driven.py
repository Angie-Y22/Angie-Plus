import csv
from pathlib import Path

import pytest

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "sample_cases.csv"


def load_cases():
    with DATA_FILE.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


@pytest.mark.parametrize(
    "text, expected",
    [(case["text"], case["expected"]) for case in load_cases()],
)

def test_text_upper(text, expected):
    assert text.upper() == expected
