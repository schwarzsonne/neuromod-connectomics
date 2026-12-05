"""
Step 7 - Radar plots of each target's network profile (Figures 9-12).

  fig9  : one radar, five targets overlaid
  fig10-12 : one small radar per network (I grouped them into figures)
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from utils import TARGET_NAMES, load_fingerprints, network_engagement, save_fig

eng = network_engagement(load_fingerprints())


def close(values):
    """Repeat the first value so the radar outline closes."""
    return np.append(values, values[0])


# --- Figure 9: all targets on one radar (axes = networks) -------------------
angles = close(np.linspace(0, 2 * np.pi, len(eng.index), endpoint=False))
plt.figure(figsize=(8, 8))
ax = plt.subplot(111, polar=True)
for target in TARGET_NAMES:
    vals = close(eng[target].values)
    ax.plot(angles, vals, label=target)
    ax.fill(angles, vals, alpha=0.1)
ax.set_xticks(angles[:-1])
ax.set_xticklabels(eng.index)
plt.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1))
save_fig(plt, "fig9_fingerprints_combined.png")

# --- Figures 10-12: one radar per network (axes = targets) ------------------
angles = close(np.linspace(0, 2 * np.pi, len(TARGET_NAMES), endpoint=False))
plt.figure(figsize=(12, 8))
for position, (network, row) in enumerate(eng.iterrows(), start=2):
    ax = plt.subplot(2, 4, position, polar=True)
    vals = close(row[TARGET_NAMES].values)
    ax.plot(angles, vals, linewidth=2)
    ax.fill(angles, vals, alpha=0.25)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(TARGET_NAMES, fontsize=9)
    ax.set_title(network, fontsize=12, pad=20)
    ax.set_ylim(-0.1, 0.25)
    ax.set_yticklabels([])
plt.suptitle("Network Engagement Across Neuromodulation Targets", fontsize=16)
plt.tight_layout()
save_fig(plt, "fig10-12_fingerprints_per_network.png")
