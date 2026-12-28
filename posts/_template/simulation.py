import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Make the repo root importable when running this script directly
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from assets.style import ACCENT, FG, MUTED, apply_style, save_card

OUT_DIR = Path(__file__).parent / "figures"


def main() -> None:
    apply_style()
    rng = np.random.default_rng(42)

    x = np.linspace(0, 10, 300)
    y_theory = np.exp(-0.25 * x) * np.cos(2 * x)
    y_noisy = y_theory + rng.normal(0, 0.08, size=x.size)

    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ax.plot(x, y_noisy, color=MUTED, lw=1.0, alpha=0.65, label="Simulated")
    ax.plot(x, y_theory, color=ACCENT, lw=2.0, label="Analytical")
    ax.axhline(0, color=FG, lw=0.7, alpha=0.25)

    ax.set_title("Template Figure — Replace With Post Plot", loc="left")
    ax.set_xlabel("t")
    ax.set_ylabel("Value")
    ax.legend(frameon=True)

    out = save_card(fig, OUT_DIR / "01_example.png")
    print(f"Saved {out}")


if __name__ == "__main__":
    main()