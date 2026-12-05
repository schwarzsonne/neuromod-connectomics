"""
Step 5 - How strongly is each target connected to each of the 7 Yeo networks?
(Figure 7). Also saves the table as CSV.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from utils import RESULTS_DIR, load_fingerprints, network_engagement, save_fig

engagement = network_engagement(load_fingerprints())
print(engagement.round(3))
engagement.to_csv(RESULTS_DIR / "network_engagement.csv")

plt.figure(figsize=(8, 5))
sns.heatmap(engagement, annot=True, cmap="RdBu_r", center=0)
plt.title("Network Engagement by Target (Yeo 7)")
plt.ylabel("Network")
plt.xlabel("Target")
plt.tight_layout()
save_fig(plt, "fig7_network_engagement.png")
