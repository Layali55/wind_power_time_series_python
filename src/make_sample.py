from __future__ import annotations

import re
from pathlib import Path
import pandas as pd

from pathlib import Path
OPSD_FILE = str(Path(__file__).resolve().parents[1] / "data" / "time_series_60min_singleindex.csv")

COUNTRY = "DE"

N_ROWS = 500


def _detect_time_col(columns: list[str]) -> str:
    return columns[0]


def _find_wind_column(columns: list[str], country: str) -> str:
    cols = set(columns)

    candidates = [
        f"{country}_wind_generation_actual",
        f"{country}_wind_onshore_generation_actual",
        f"{country}_wind_offshore_generation_actual",
        f"{country}_wind_generation_actual_estimated",
        f"{country}_wind_onshore_generation_actual_estimated",
        f"{country}_wind_offshore_generation_actual_estimated",
    ]
    for c in candidates:
        if c in cols:
            return c

    pattern = re.compile(rf"^{re.escape(country)}_wind_.*generation_.*(actual|estimated)$")
    matches = [c for c in columns if pattern.match(c)]
    if matches:
        return matches[0]

    raise ValueError(
        f"No wind generation column found for country={country}. "
        f"Try another country code or inspect the CSV columns."
    )


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    out_dir = root / "data"
    out_dir.mkdir(exist_ok=True)

    df = pd.read_csv(OPSD_FILE)
    time_col = _detect_time_col(list(df.columns))
    wind_col = _find_wind_column(list(df.columns), COUNTRY)

    sample = df[[time_col, wind_col]].copy()
    sample = sample.dropna().head(N_ROWS)
    sample.columns = ["timestamp", "wind_generation_mw"]

    sample.to_csv(out_dir / "sample.csv", index=False)
    print("Saved: data/sample.csv")
    print("Using columns:", time_col, wind_col)


if __name__ == "__main__":
    main()
