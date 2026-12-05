"""
Step 8 - Which networks are most engaged by TMS targets vs DBS targets?
(Figure 13)

TMS = average of L_DLPFC, R_DLPFC, L_MFG.   DBS = average of NAcc, VCVS.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from utils import DBS_TARGETS, TMS_TARGETS, load_fingerprints, network_engagement, save_fig

eng = network_engagement(load_fingerprints())
modality = pd.DataFrame({"TMS": eng[TMS_TARGETS].mean(axis=1),
                         "DBS": eng[DBS_TARGETS].mean(axis=1)})
print(modality.round(3))

modality.plot(kind="bar", figsize=(8, 5), color=["royalblue", "darkorange"])
plt.axhline(0, color="black", linewidth=1)
plt.title("Dominant Networks by Neuromodulation Modality")
plt.ylabel("Mean Network Engagement")
plt.xlabel("Network")
plt.xticks(rotation=45, ha="right")
plt.legend(frameon=False)
plt.tight_layout()
save_fig(plt, "fig13_network_dominance_by_modality.png")
