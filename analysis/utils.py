"""
Shared helpers used by every analysis script.

Everything that is "a setting" (file locations, stimulation targets, parcel
indices, effect sizes) lives in this one file so it is easy to find and check.
"""
import os
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io as sio

# ----------------------------------------------------------------------------
# 1. File locations
# ----------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = Path(os.environ.get("NEUROMOD_DATA_DIR", ROOT / "data"))
RESULTS_DIR = ROOT / "results"
RESULTS_DIR.mkdir(exist_ok=True)

FC_MAT_PATH = DATA_DIR / "gsp_BNA_intra_half_brain_Fisherz.mat"   # connectivity (GSP)
ATLAS_PATH = DATA_DIR / "BN_Atlas_246_2mm.nii.gz"                 # Brainnetome atlas
CENTROIDS_XLSX_PATH = DATA_DIR / "BNA_subregions.xlsx"            # atlas parcel centroids

# ----------------------------------------------------------------------------
# 2. Stimulation targets
# ----------------------------------------------------------------------------
N_PARCELS = 123  # Brainnetome parcels per hemisphere (246 in total)

# MNI coordinates (x, y, z) taken from the published TMS / DBS studies.
# Used only by 01_seed_localization_and_maps.py to find the nearest parcel.
STIM_SITES = {
    "R_DLPFC": (36, 44, 26),
    "L_DLPFC": (-50, 30, 36),
    "L_MFG": (-18, 46, -14),
    "R_NAcc": (10, 8, -8),
}

# Seed parcels used in the analysis scripts 03-09:
#   (hemisphere, 0-based row index inside that hemisphere's 123 x 123 matrix)
# See "Known issues" in the README: these indices are fixed values and should be
# double-checked against the output of 01_seed_localization_and_maps.py.
TARGETS = {
    "L_DLPFC": ("L", 45),
    "R_DLPFC": ("R", 45),
    "L_MFG": ("L", 41),
    "NAcc": ("L", 110),
}
# VC/VS is not a single parcel (it sits in white matter), so its fingerprint is
# the average of these three neighbouring left-hemisphere parcels.
VCVS_HEMI, VCVS_PARCELS = "L", [108, 109, 110]

TARGET_NAMES = ["L_DLPFC", "R_DLPFC", "L_MFG", "NAcc", "VCVS"]
TMS_TARGETS = ["L_DLPFC", "R_DLPFC", "L_MFG"]   # cortical, TMS
DBS_TARGETS = ["NAcc", "VCVS"]                  # subcortical, DBS

# Yeo 7 networks (the order matches the values 1..7 in the Yeo atlas)
NETWORKS = ["Visual", "Somatomotor", "Dorsal Attention", "Ventral Attention",
            "Limbic", "Frontoparietal (FPN)", "Default Mode (DMN)"]

# Which network is used for each symptom dimension (thesis, Methods)
SYMPTOM_TO_NETWORK = {
    "Anhedonia / reward": "Limbic",
    "Rumination / self-focus": "Default Mode (DMN)",
    "Cognitive control": "Frontoparietal (FPN)",
    "Salience / emotional reactivity": "Ventral Attention",
    "Attention / vigilance": "Dorsal Attention",
    "Sensorimotor": "Somatomotor",
    "Visual processing": "Visual",
}

# Effect sizes used as *proxies* for clinical response (same order as TARGET_NAMES).
# 0.39 = TMS (applied to all three cortical targets), 1.30 = NAcc, 1.64 = VC/VS.
# Taken from meta-analytic literature, see the thesis (Figure 8).
EFFECT_SIZES = [0.39, 0.39, 0.39, 1.30, 1.64]

# If False, reproduces the thesis: left parcels = atlas IDs 1..123 and
# right parcels = 124..246 when looking up each parcel's Yeo network.
# If True, uses Brainnetome's documented layout (left = odd IDs, right = even).
# Read "Known issues" in the README before changing this.
CORRECT_PARCEL_IDS = False


# ----------------------------------------------------------------------------
# 3. Loading connectivity and building the target "fingerprints"
# ----------------------------------------------------------------------------
def vector_to_matrix(vec, n=N_PARCELS):
    """Turn a vector of the upper-triangle edges (7503 values) into an n x n matrix."""
    m = np.zeros((n, n))
    iu = np.triu_indices(n, k=1)
    m[iu] = vec
    m[(iu[1], iu[0])] = vec
    return m


def load_group_matrices():
    """Group-average connectivity matrix (123 x 123) for each hemisphere."""
    mat = sio.loadmat(FC_MAT_PATH)
    return {"L": vector_to_matrix(mat["Left"].mean(axis=0)),
            "R": vector_to_matrix(mat["Right"].mean(axis=0))}


def load_fingerprints():
    """
    Connectivity 'fingerprint' of each target: a vector of 123 values, i.e. the
    group-mean functional connectivity between the target and every parcel in
    the same hemisphere. Returns {target name: vector}.
    """
    full = load_group_matrices()
    fps = {name: full[h][i] for name, (h, i) in TARGETS.items()}
    fps["VCVS"] = full[VCVS_HEMI][VCVS_PARCELS].mean(axis=0)
    return {name: fps[name] for name in TARGET_NAMES}


def similarity_matrix(fps):
    """Pearson correlation between the fingerprints of all targets (5 x 5)."""
    return np.corrcoef(np.array([fps[n] for n in TARGET_NAMES]))


# ----------------------------------------------------------------------------
# 4. Mapping parcels to Yeo networks and summarising per network
# ----------------------------------------------------------------------------
def parcel_to_network():
    """
    For each of the 246 Brainnetome parcels, find the Yeo-7 network that
    covers most of its voxels (majority vote). Returns an int array of length
    247 (index = parcel ID, value 1..7 = network, 0 = no network).
    """
    import nibabel as nib
    from nilearn import datasets, image

    bna = nib.load(ATLAS_PATH)
    bna_data = bna.get_fdata().astype(int)
    yeo_img = nib.load(datasets.fetch_atlas_yeo_2011()["maps"])
    yeo_data = (image.resample_to_img(yeo_img, bna, interpolation="nearest")
                .get_fdata().astype(int).squeeze())

    net_of = np.zeros(247, dtype=int)
    for pid in range(1, 247):
        vals = yeo_data[bna_data == pid]
        vals = vals[vals > 0]
        net_of[pid] = np.bincount(vals).argmax() if len(vals) else 0
    return net_of


def network_engagement(fps):
    """
    Mean connectivity of each target with each Yeo network.
    Returns a DataFrame: rows = 7 networks, columns = targets.
    """
    net_of = parcel_to_network()
    if CORRECT_PARCEL_IDS:
        ids = {"L": np.arange(1, 247, 2), "R": np.arange(2, 247, 2)}
    else:
        ids = {"L": np.arange(1, 124), "R": np.arange(124, 247)}

    hemi_of = {name: h for name, (h, _) in TARGETS.items()}
    hemi_of["VCVS"] = VCVS_HEMI

    cols = {}
    for name, fp in fps.items():
        nets = net_of[ids[hemi_of[name]]]
        cols[name] = [fp[nets == k].mean() for k in range(1, 8)]
    out = pd.DataFrame(cols, index=NETWORKS)
    out.index.name = "network_name"
    return out


def save_fig(plt, name, dpi=300):
    """Save the current figure into results/ and close it."""
    path = RESULTS_DIR / name
    plt.savefig(path, dpi=dpi, bbox_inches="tight")
    plt.close()
    print(f"Saved {path}")
