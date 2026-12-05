"""
Step 4 - Do targets of the same modality (TMS or DBS) have more similar
fingerprints than targets of different modalities? (Figure 6)

Test statistic = mean similarity of same-modality pairs
               - mean similarity of different-modality pairs.

Two versions are run and printed side by side:

  "thesis" : the code exactly as used for the thesis (p ~ 0.015).
             NOTE: it shuffles the pair similarities twice, independently, once
             for the "within" mean and once for the "between" mean. That is not a
             standard permutation test and makes the p-value too small.
  "exact"  : shuffles the modality labels of the 5 targets (what the thesis text
             describes). With 5 targets there are only 10 distinct splits, so
             the exact p-value is computed by listing all of them.

See "Known issues" in the README.
"""
import itertools

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from utils import load_fingerprints, save_fig, similarity_matrix

N_PERM = 5000
SEED = 0
rng = np.random.default_rng(SEED)

sim = similarity_matrix(load_fingerprints())
group = [0, 0, 0, 1, 1]                       # 0 = TMS (3 targets), 1 = DBS (2 targets)
pairs = list(itertools.combinations(range(5), 2))
S = np.array([sim[i, j] for i, j in pairs])   # similarity of each pair of targets


def statistic(labels):
    """within-modality minus between-modality mean similarity for a labelling."""
    same = np.array([labels[i] == labels[j] for i, j in pairs])
    return S[same].mean() - S[~same].mean()


obs = statistic(group)

# --- "thesis" version (as originally coded) ---------------------------------
same = np.array([group[i] == group[j] for i, j in pairs])
perm = [S[rng.permutation(len(S))][same].mean() - S[rng.permutation(len(S))][~same].mean()
        for _ in range(N_PERM)]
p_thesis = (np.sum(np.abs(perm) >= abs(obs)) + 1) / (len(perm) + 1)

# --- "exact" version (permute the modality labels of the targets) -----------
null = np.array([statistic(lab) for lab in set(itertools.permutations(group))])
p_exact = np.mean(np.abs(null) >= abs(obs) - 1e-12)

print(f"Observed difference (within - between): {obs:.3f}")
print(f"p, thesis code ({N_PERM} shuffles, seed {SEED}): {p_thesis:.3f}")
print(f"p, exact label permutation ({len(null)} distinct splits): {p_exact:.3f}")

# Figure 6 (thesis version): ECDF of the null distribution
x = np.sort(perm)
plt.plot(x, np.arange(1, len(x) + 1) / len(x), color="steelblue", linewidth=2)
plt.axvline(obs, color="red", linewidth=2, label=f"Observed = {obs:.3f}")
plt.axvline(-obs, color="red", linestyle="--", linewidth=1)
plt.title("Permutation Test ECDF")
plt.xlabel("Mean within - between similarity")
plt.ylabel("Cumulative probability")
plt.legend(frameon=False)
plt.tight_layout()
save_fig(plt, "fig6_permutation_test.png")
