"""
Step 3 - How similar are the connectivity fingerprints of the five targets?
(Figure 5)

Each target has a fingerprint (its connectivity to every parcel). Two targets
are "similar" if their fingerprints are strongly correlated.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from utils import TARGET_NAMES, load_fingerprints, save_fig, similarity_matrix

sim = similarity_matrix(load_fingerprints())

plt.imshow(sim, cmap="coolwarm")
plt.xticks(range(5), TARGET_NAMES, rotation=45)
plt.yticks(range(5), TARGET_NAMES)
plt.colorbar(label="Network similarity")
plt.title("Connectivity Network Similarity Between Targets")
save_fig(plt, "fig5_network_similarity.png")

print(pd.DataFrame(sim, index=TARGET_NAMES, columns=TARGET_NAMES).round(3))
