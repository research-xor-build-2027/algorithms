# Copyright (c) 2026 Kuan Wei (Greg) Soh. All rights reserved.

"""Load sample cases from data.csv for parametrized tests."""

import csv
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data.csv"


def cases(label: str) -> list[tuple[str, str]]:
  """Return the (input, output) rows in data.csv for label, raising if there are none.

  Raises:
        ValueError: If `data` is not available.
  """
  with DATA.open(newline="") as f:
    rows = [(r["input"], r["output"]) for r in csv.DictReader(f) if r["function"] == label]
  if not rows:
    msg = f"no rows in data.csv for {label!r}"
    raise ValueError(msg)
  return rows
