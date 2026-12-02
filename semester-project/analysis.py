"""Reproduce the semester project's zone-level comparison from its aggregate inputs."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import pearsonr, spearmanr

ROOT = Path(__file__).resolve().parent


def main():
    zones = pd.read_csv(ROOT / "zone_summary.csv")
    if (
        len(zones) != 23
        or not zones["zone_name_en"].is_unique
        or zones.isna().any().any()
        or (zones[["total_population", "elderly_65plus", "area_km2"]] <= 0).any().any()
        or (zones["elderly_65plus"] > zones["total_population"]).any()
        or (zones["four_categories_count"] < 0).any()
    ):
        raise ValueError("Expected 23 complete, unique land zones with valid counts and area.")

    share = 100 * zones["elderly_65plus"] / zones["total_population"]
    comparisons = [
        ("area_density", zones["four_categories_count"] / zones["area_km2"],
         "Facilities per km²", "#146c73"),
        ("supply_per_1000", 1000 * zones["four_categories_count"] / zones["elderly_65plus"],
         "Facilities per 1,000 residents aged 65+", "#a3542a"),
    ]

    output = ROOT / "figures"
    output.mkdir(exist_ok=True)
    summary = []
    for name, values, label, color in comparisons:
        pearson = pearsonr(share, values)
        spearman = spearmanr(share, values)
        summary.append({
            "measure": name, "zones": len(zones), "pearson_r": pearson.statistic,
            "pearson_p": pearson.pvalue, "spearman_rho": spearman.statistic,
            "spearman_p": spearman.pvalue,
        })

        figure, axes = plt.subplots(figsize=(7.8, 4.8), layout="constrained")
        axes.scatter(share, values, s=52, color=color, alpha=0.85,
                     edgecolor="white", linewidth=0.65, zorder=3)
        axes.set(
            title=f"{label} across Macao statistical zones",
            xlabel="Share of residents aged 65+ (%)",
            ylabel=label,
            xlim=(0, 20),
            ylim=(0, None),
        )
        axes.grid(axis="y", color="#dce5e7")
        axes.spines[["right", "top"]].set_visible(False)
        axes.text(0.03, 0.97, f"23 zones · Pearson r = {pearson.statistic:.3f}",
                  transform=axes.transAxes, va="top")
        figure.savefig(output / f"{name}.png", dpi=170)
        plt.close(figure)

    result = pd.DataFrame(summary)
    result.to_csv(ROOT / "results.csv", index=False, float_format="%.8f")
    print(result.to_string(index=False))


if __name__ == "__main__":
    main()
