from pathlib import Path
import matplotlib.pyplot as plt

# Palette — update ACCENT if your Substack button hex differs
BG = "#042f2e"          # Exact Substack Welcome background
ACCENT = "#f97316"      # Approximate Substack orange
FG = "#e8edea"          # Soft chalk off-white (labels & primary curves)
MUTED = "#6f928e"       # Muted sage-teal (supporting curves & ticks)
SUBTLE = "#1a4d4a"      # Faint gridlines & axis spines


def apply_style(use_grid: bool = True) -> None:
    """Apply the Of Order and Chaos dark-card Matplotlib theme."""
    plt.rcParams.update({
        "font.family": "serif",
        "mathtext.fontset": "dejavuserif",
        "figure.facecolor": BG,
        "axes.facecolor": BG,
        "savefig.facecolor": BG,
        "axes.edgecolor": SUBTLE,
        "axes.linewidth": 1.0,
        "axes.labelcolor": FG,
        "axes.titlecolor": FG,
        "axes.titlesize": 13,
        "axes.titlepad": 12,
        "axes.labelsize": 10.5,
        "axes.labelpad": 8,
        "axes.grid": use_grid,
        "grid.color": SUBTLE,
        "grid.linewidth": 0.7,
        "grid.alpha": 0.8,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "legend.facecolor": BG,
        "legend.edgecolor": SUBTLE,
        "legend.labelcolor": FG,
        "legend.fontsize": 9,
        "text.color": FG,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 140,
        "savefig.dpi": 240,
    })


def save_card(fig, path: str | Path, transparent: bool = False) -> Path:
    """Save a chart as a solid dark card (email/LinkedIn) or transparent PNG (web)."""
    out = Path(path)
    out.parent.mkdir(parents=True, exist_ok=True)
    if transparent:
        fig.patch.set_alpha(0.0)
        for ax in fig.axes:
            ax.patch.set_alpha(0.0)
    fig.savefig(
        out,
        facecolor="none" if transparent else BG,
        transparent=transparent,
        bbox_inches="tight",
        pad_inches=0.22,
    )
    plt.close(fig)
    return out