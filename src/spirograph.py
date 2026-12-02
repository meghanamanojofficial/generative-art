from math import gcd
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
import numpy as np


def draw_spirograph(R, r, d, bg="#0d1117", cmap="viridis"):
    t = np.linspace(0, 2 * np.pi * r / gcd(R, r), 5000)
    x = (R - r) * np.cos(t) + d * np.cos((R - r) / r * t)
    y = (R - r) * np.sin(t) - d * np.sin((R - r) / r * t)

    fig, ax = plt.subplots(figsize=(6, 6), facecolor=bg)
    points = np.column_stack([x, y]).reshape(-1, 1, 2)
    segments = np.concatenate([points[:-1], points[1:]], axis=1)
    cm = plt.get_cmap(cmap)
    colors = cm(np.linspace(0.3, 1.0, len(segments)))   # skip the darkest 30%
    lc = LineCollection(segments, colors=colors, linewidth=1.2)     # colour depends on position along the curve
    ax.add_collection(lc)
    ax.autoscale()
    ax.set_aspect("equal")
    ax.axis("off")
    out = Path(__file__).resolve().parent.parent / "outputs"
    out.mkdir(exist_ok=True)
    fig.savefig(
        out / f"spiro_{R}_{r}_{d}.png",
        dpi=300,
        bbox_inches="tight",
        facecolor=bg,
    )
    plt.close(fig)  # frees memory when generating batches!


if __name__ == "__main__":
    configs = [
        (5, 3, 5, "#0d1117", "plasma"),
        (13, 5, 9, "#93B4E7", "magma"),
        (15, 5, 5, "#0d1117", "autumn"),
        (17, 7, 11, "#000000", "twilight"),
        (19, 12, 8, "#0d1117", "cool"),
    ]

    for R, r, d, bg, cmap in configs:
        draw_spirograph(R, r, d, bg, cmap)
