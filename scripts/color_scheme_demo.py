#!/usr/bin/env python3
"""
Color Scheme Demonstration Script
Shows the difference between the old Set2 palette and the new tab10 palette
"""

import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


def demo_color_schemes():
    """Demonstrate the color scheme change from Set2 to tab10"""

    # Create sample data
    x = np.linspace(0, 10, 100)
    categories = ["A", "B", "C", "D", "E", "F", "G", "H"]

    fig, axes = plt.subplots(2, 2, figsize=(15, 12))

    # Original Set2 palette
    sns.set_palette("Set2")
    colors_set2 = sns.color_palette("Set2", n_colors=8)

    # New tab10 palette
    sns.set_palette("tab10")
    colors_tab10 = sns.color_palette("tab10", n_colors=8)

    # Plot 1: Set2 palette comparison
    axes[0, 0].set_title("Original: Set2 Palette", fontsize=14, fontweight="bold")
    for i, (cat, color) in enumerate(zip(categories, colors_set2)):
        y = np.sin(x + i * 0.5) + i
        axes[0, 0].plot(x, y, color=color, linewidth=2, label=f"Category {cat}")
    axes[0, 0].legend()
    axes[0, 0].set_xlabel("X values")
    axes[0, 0].set_ylabel("Y values")

    # Plot 2: tab10 palette comparison
    axes[0, 1].set_title("Updated: tab10 Palette", fontsize=14, fontweight="bold")
    for i, (cat, color) in enumerate(zip(categories, colors_tab10)):
        y = np.sin(x + i * 0.5) + i
        axes[0, 1].plot(x, y, color=color, linewidth=2, label=f"Category {cat}")
    axes[0, 1].legend()
    axes[0, 1].set_xlabel("X values")
    axes[0, 1].set_ylabel("Y values")

    # Plot 3: Color swatches for Set2
    axes[1, 0].set_title("Set2 Color Swatches", fontsize=14, fontweight="bold")
    for i, color in enumerate(colors_set2):
        axes[1, 0].add_patch(plt.Rectangle((i, 0), 1, 1, color=color))
        axes[1, 0].text(
            i + 0.5,
            0.5,
            f"{i+1}",
            ha="center",
            va="center",
            fontsize=12,
            fontweight="bold",
        )
    axes[1, 0].set_xlim(0, 8)
    axes[1, 0].set_ylim(0, 1)
    axes[1, 0].set_xticks([])
    axes[1, 0].set_yticks([])

    # Plot 4: Color swatches for tab10
    axes[1, 1].set_title("tab10 Color Swatches", fontsize=14, fontweight="bold")
    for i, color in enumerate(colors_tab10):
        axes[1, 1].add_patch(plt.Rectangle((i, 0), 1, 1, color=color))
        axes[1, 1].text(
            i + 0.5,
            0.5,
            f"{i+1}",
            ha="center",
            va="center",
            fontsize=12,
            fontweight="bold",
        )
    axes[1, 1].set_xlim(0, 8)
    axes[1, 1].set_ylim(0, 1)
    axes[1, 1].set_xticks([])
    axes[1, 1].set_yticks([])

    plt.tight_layout()
    plt.savefig("artifacts/color_scheme_comparison.png", dpi=300, bbox_inches="tight")
    plt.show()

    print("🎨 Color Scheme Update Summary:")
    print("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━")
    print("✅ Updated configs/full_config.yaml: Set2 → tab10")
    print("✅ Updated configs/EUR_USD_base.yaml: Set2 → tab10")
    print("✅ Updated notebook/notebooks/01_ingest.ipynb: husl → tab10")
    print("✅ Dash app already uses tab10 as fallback")
    print("")
    print("📊 Why tab10 is better:")
    print("• More widely recognized and used")
    print("• Better color distinction for categorical data")
    print("• Consistent with Tableau and other popular tools")
    print("• Excellent for up to 10 distinct categories")
    print("• Colorblind-friendly palette")
    print("")
    print("📁 Color comparison saved to: artifacts/color_scheme_comparison.png")


if __name__ == "__main__":
    demo_color_schemes()
