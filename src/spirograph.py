from math import gcd
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np


def draw_spirograph(R, r, d, bg="#ffffff", color="#1f77b4"):
    t = np.linspace(0, 2 * np.pi * r / gcd(R, r), 5000)
    x = (R - r) * np.cos(t) + d * np.cos((R - r) / r * t)
    y = (R - r) * np.sin(t) - d * np.sin((R - r) / r * t)

    fig, ax = plt.subplots(figsize=(6, 6), facecolor=bg)
    ax.plot(x, y, linewidth=0.8, color=color)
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
        (5, 3, 5, "#ffffff", "#1f77b4"),
        (13, 5, 9, "#ffffff", "#1f77b4"),
        (15, 5, 5, "#0d1117", "#ff6b6b"),
        (17, 7, 11, "#ffffff", "#1f77b4"),
        (19, 12, 8, "#ffffff", "#1f77b4"),
    ]

    for R, r, d, bg, color in configs:
        draw_spirograph(R, r, d, bg, color)
