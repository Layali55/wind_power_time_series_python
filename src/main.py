from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_path = root / "data" / "sample.csv"
    fig_dir = root / "figures"
    fig_dir.mkdir(exist_ok=True)

    df = pd.read_csv(data_path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.sort_values("timestamp").set_index("timestamp")

    s = df["wind_generation_mw"].astype(float)

    plt.figure()
    s.plot()
    plt.title("Wind Power Generation Time Series (MW)")
    plt.xlabel("Time")
    plt.ylabel("MW")
    plt.tight_layout()
    plt.savefig(fig_dir / "time_series.png", dpi=160)
    plt.close()

    roll_24 = s.rolling(24).mean()
    roll_168 = s.rolling(24 * 7).mean()

    plt.figure()
    s.plot(alpha=0.35, label="raw")
    roll_24.plot(label="rolling mean (24h)")
    roll_168.plot(label="rolling mean (7d)")
    plt.title("Rolling Means")
    plt.xlabel("Time")
    plt.ylabel("MW")
    plt.legend()
    plt.tight_layout()
    plt.savefig(fig_dir / "rolling_windows.png", dpi=160)
    plt.close()

    x = s.dropna().values
    plt.figure()
    plt.hist(x, bins=25)
    plt.title("Distribution of Wind Generation (MW)")
    plt.xlabel("MW")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(fig_dir / "distribution.png", dpi=160)
    plt.close()

    stats = {
        "n_rows": int(len(s)),
        "n_missing": int(s.isna().sum()),
        "mean_mw": float(np.mean(x)),
        "std_mw": float(np.std(x)),
        "p05_mw": float(np.percentile(x, 5)),
        "p95_mw": float(np.percentile(x, 95)),
        "min_mw": float(np.min(x)),
        "max_mw": float(np.max(x)),
    }

    stats_path = root / "results_stats.txt"
    with open(stats_path, "w", encoding="utf-8") as f:
        for k, v in stats.items():
            f.write(f"{k}: {v}\n")

    print("Saved figures in: figures/")
    print("Saved stats in:", stats_path.as_posix())


if __name__ == "__main__":
    main()
