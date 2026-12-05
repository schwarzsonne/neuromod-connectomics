"""
Step 6 - Exploratory: is stronger network engagement linked to a larger
clinical effect? (Figure 8)

Effect sizes are literature-based proxies (see utils.EFFECT_SIZES), so this is
a rough, exploratory look with only 5 data points and no multiple-comparison
correction.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import pearsonr, spearmanr

from utils import EFFECT_SIZES, load_fingerprints, network_engagement, save_fig

engagement = network_engagement(load_fingerprints())


def correlate(test, label):
    rows = []
    for network, values in engagement.iterrows():
        r, p = test(values, EFFECT_SIZES)
        rows.append({"Network": network, label: r, "p": p})
    table = pd.DataFrame(rows).sort_values("p")
    print(table.round(3).to_string(index=False), "\n")
    return table


correlate(pearsonr, "r")
spearman = correlate(spearmanr, "rho")

plot_data = spearman.sort_values("rho")
colors = plt.cm.RdBu_r((plot_data["rho"] + 1) / 2)
plt.figure(figsize=(8, 5))
plt.barh(plot_data["Network"], plot_data["rho"], color=colors)
plt.axvline(0, color="black", linewidth=0.8)
plt.xlim(-1, 1)
plt.title("Spearman Correlation: Network Engagement vs Effect Size")
plt.xlabel("Spearman rho")
plt.ylabel("Network")
plt.tight_layout()
save_fig(plt, "fig8_spearman_correlation.png")
