"""Charts of approximate success rates for 20 autoimmune medicines, by drug class."""
import csv
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Patch

DATA_FILE = Path(__file__).resolve().parent / "medicines.csv"
OUT_FILE = Path(__file__).resolve().parent / "medicine_visualization.png"

# One colour per drug class, the same in every panel.
CLASS_COLORS = {
    "Biologics": "#257de0",
    "JAK Inhibitors": "#6a4ce2",
    "DMARDs": "#f47230",
    "Corticosteroids": "#00b894",
    "Immunosuppressants": "#5b6470",
    "Antimalarials": "#d6336c",
}
OTHER_COLOR = "#b4bcc6"  # for a class added to medicines.csv but not listed above


def load_medicines(path=DATA_FILE):
    """Read the medicines table: one dict per row with name, success_rate (%) and category."""
    with open(path, newline="") as f:
        return [{"name": r["name"], "success_rate": int(r["success_rate"]), "category": r["category"]}
                for r in csv.DictReader(f)]


def class_color(category):
    return CLASS_COLORS.get(category, OTHER_COLOR)


def category_summary(medicines):
    """Per drug class: how many medicines, and the lowest, average and highest success rate."""
    groups = defaultdict(list)
    for med in medicines:
        groups[med["category"]].append(med["success_rate"])
    return {
        category: {"count": len(rates), "min": min(rates), "mean": sum(rates) / len(rates), "max": max(rates)}
        for category, rates in groups.items()
    }


def main():
    medicines = sorted(load_medicines(), key=lambda med: med["success_rate"])
    summary = category_summary(medicines)
    classes = sorted(summary, key=lambda c: summary[c]["mean"])
    class_colors = [class_color(c) for c in classes]
    rates_by_class = [[m["success_rate"] for m in medicines if m["category"] == c] for c in classes]

    fig, axes = plt.subplot_mosaic([["medicines", "count"], ["medicines", "average"], ["medicines", "spread"]],
                                   figsize=(14, 10), width_ratios=[1.3, 1])

    # 1. Every medicine, sorted. Bars start at 0 so their lengths can be compared.
    ax = axes["medicines"]
    rates = [m["success_rate"] for m in medicines]
    bars = ax.barh([m["name"] for m in medicines], rates, color=[class_color(m["category"]) for m in medicines])
    ax.bar_label(bars, fmt="%d%%", padding=3, fontsize=9)
    ax.set_title("Success rate of each medicine, sorted", loc="left", fontweight="bold")
    ax.legend(handles=[Patch(color=class_color(c), label=c) for c in reversed(classes)],
              loc="lower center", bbox_to_anchor=(0.4, -0.13), ncols=3, frameon=False)

    # 2. How many medicines are in each class
    ax = axes["count"]
    bars = ax.barh(classes, [summary[c]["count"] for c in classes], color=class_colors)
    ax.bar_label(bars, padding=3, fontsize=9)
    ax.set_title("Medicines per class", loc="left", fontweight="bold")

    # 3. Average per class
    ax = axes["average"]
    bars = ax.barh(classes, [summary[c]["mean"] for c in classes], color=class_colors)
    ax.bar_label(bars, fmt="%.0f%%", padding=3, fontsize=9)
    ax.set_title("Average success rate per class", loc="left", fontweight="bold")

    # 4. The medicines behind each average. Two classes have only one, too few for a box plot.
    ax = axes["spread"]
    for y, (values, color) in enumerate(zip(rates_by_class, class_colors)):
        ax.plot([min(values), max(values)], [y, y], color="#b4bcc6", lw=2, zorder=1)
        ax.scatter(values, [y] * len(values), color=color, s=45, edgecolor="white", zorder=2)
    ax.set_yticks(range(len(classes)), classes)
    ax.set_ylim(-0.6, len(classes) - 0.4)
    ax.set_xlabel("Success rate (%)")
    ax.set_title("Each medicine within its class", loc="left", fontweight="bold")

    axes["medicines"].set_xlim(0, 100)
    axes["average"].set_xlim(0, 100)
    axes["medicines"].set_xlabel("Success rate (%)")
    for ax in axes.values():
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(length=0)
    fig.suptitle("JAK inhibitors and biologics have the highest rates in this practice dataset",
                 x=0.01, ha="left", fontsize=15, fontweight="bold")
    fig.text(0.01, 0.01, "Approximate figures from mixed conditions and trial definitions. Not for medical use.",
             fontsize=9, color="#5b6470")
    fig.tight_layout(rect=(0, 0.03, 1, 0.98))
    fig.savefig(OUT_FILE, dpi=130)

    for category in reversed(classes):
        stats = summary[category]
        print(f"{category:20s} n={stats['count']:2d}  mean {stats['mean']:.1f}%  range {stats['min']}-{stats['max']}%")
    plt.show()


if __name__ == "__main__":
    main()
