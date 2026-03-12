import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

def iqr_clip(series: pd.Series, k: float = 1.5) -> pd.Series:
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    low = q1 - k * iqr
    high = q3 + k * iqr
    return series.clip(lower=low, upper=high)

def main():
    root = Path(__file__).resolve().parents[1]
    data_path = root / "data" / "sample.csv"
    fig_dir = root / "figures"
    fig_dir.mkdir(exist_ok=True)

    df = pd.read_csv(data_path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df = df.sort_values("timestamp").set_index("timestamp")

    s_raw = df["wind_generation_mw"].astype(float)

    # Cleaning: time interpolation + edge fill
    s_clean = s_raw.interpolate(method="time").ffill().bfill()
    # Outlier handling: IQR clipping
    s_clean = iqr_clip(s_clean)

    # Save cleaned sample
    cleaned_path = root / "data" / "sample_clean.csv"
    pd.DataFrame({"timestamp": s_clean.index, "wind_generation_mw": s_clean.values}).to_csv(
        cleaned_path, index=False
    )

    # Validation plot: before vs after
    plt.figure()
    s_raw.plot(label="raw", alpha=0.5)
    s_clean.plot(label="cleaned", linewidth=2)
    plt.title("Cleaning Validation: Raw vs Cleaned")
    plt.xlabel("Time")
    plt.ylabel("MW")
    plt.legend()
    plt.tight_layout()
    plt.savefig(fig_dir / "cleaning_before_after.png", dpi=160)
    plt.close()

    # Time series plot (clean)
    plt.figure()
    s_clean.plot()
    plt.title("Wind Power Generation Time Series (MW) - Cleaned")
    plt.xlabel("Time")
    plt.ylabel("MW")
    plt.tight_layout()
    plt.savefig(fig_dir / "time_series.png", dpi=160)
    plt.close()

    # Rolling windows
    roll_24 = s_clean.rolling(24).mean()
    roll_168 = s_clean.rolling(24 * 7).mean()

    plt.figure()
    s_clean.plot(alpha=0.35, label="cleaned")
    roll_24.plot(label="rolling mean (24h)")
    roll_168.plot(label="rolling mean (7d)")
    plt.title("Rolling Means (Cleaned)")
    plt.xlabel("Time")
    plt.ylabel("MW")
    plt.legend()
    plt.tight_layout()
    plt.savefig(fig_dir / "rolling_windows.png", dpi=160)
    plt.close()

    # Distribution
    x = s_clean.dropna().values
    plt.figure()
    plt.hist(x, bins=25)
    plt.title("Distribution of Wind Generation (MW) - Cleaned")
    plt.xlabel("MW")
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(fig_dir / "distribution.png", dpi=160)
    plt.close()

    # Stats file
    stats = {
        "n_rows": int(len(s_clean)),
        "n_missing_raw": int(s_raw.isna().sum()),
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

    print("Saved:", cleaned_path.as_posix())
    print("Saved: figures/cleaning_before_after.png")
    print("Saved figures in figures/")
    print("Saved stats in:", stats_path.as_posix())

if __name__ == "__main__":
    main()