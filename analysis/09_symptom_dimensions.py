"""
Step 9 - Link networks to symptom dimensions of depression (Figure 14).

Each symptom dimension is represented by one Yeo network (see
utils.SYMPTOM_TO_NETWORK), so this is the same engagement table as Step 5,
with rows renamed to the symptom each network is associated with.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from utils import (RESULTS_DIR, SYMPTOM_TO_NETWORK, load_fingerprints,
                   network_engagement, save_fig)

eng = network_engagement(load_fingerprints())
symptom_df = eng.loc[list(SYMPTOM_TO_NETWORK.values())]
symptom_df.index = list(SYMPTOM_TO_NETWORK)
print(symptom_df.round(3))
symptom_df.to_csv(RESULTS_DIR / "symptom_dimension_engagement.csv")

plt.figure(figsize=(8, 5))
sns.heatmap(symptom_df, annot=True, cmap="RdBu_r", center=0)
plt.title("Symptom-Dimension Engagement by Target")
plt.ylabel("Symptom Dimension")
plt.xlabel("Target")
save_fig(plt, "fig14_symptom_dimension.png", dpi=600)
