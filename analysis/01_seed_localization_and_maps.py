"""
Step 1 - Find the atlas parcel for each stimulation site and draw its
connectivity map (Figure 3).

For every MNI coordinate in STIM_SITES we pick the closest Brainnetome parcel
(Euclidean distance to the parcel centroid), take that parcel's group-average
connectivity with all other parcels in the same hemisphere, and paint those
values onto the brain.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nibabel as nib
import numpy as np
import pandas as pd
import scipy.io as sio
from nilearn import plotting
from scipy.spatial.distance import cdist

from utils import (ATLAS_PATH, CENTROIDS_XLSX_PATH, FC_MAT_PATH, N_PARCELS,
                   STIM_SITES, save_fig)

# connectivity: subjects x 7503 edges for each hemisphere
mat = sio.loadmat(FC_MAT_PATH)
FC = {"L": mat["Left"], "R": mat["Right"]}
iu, ju = np.triu_indices(N_PARCELS, k=1)   # edge number -> (parcel i, parcel j)

# parcel centroids (MNI) from the Brainnetome spreadsheet
df = pd.read_excel(CENTROIDS_XLSX_PATH)


def read_centroids(xyz_col, id_col, hemi):
    xyz = df[xyz_col].str.split(",", expand=True).astype(float)
    xyz.columns = ["x", "y", "z"]
    return xyz.assign(parcel_id=df[id_col], hemi=hemi).dropna()


centroids = pd.concat([read_centroids("lh.MNI(X,Y,Z)", "Label ID.L", "L"),
                       read_centroids("rh.MNI(X,Y,Z)", "Label ID.R", "R")])
centroids["parcel_id"] = centroids["parcel_id"].astype(int)

atlas = nib.load(ATLAS_PATH)
atlas_data = atlas.get_fdata().astype(int)

for label, xyz in STIM_SITES.items():
    hemi = label[0]                                     # 'L' or 'R'
    c = centroids[centroids.hemi == hemi]
    dist = cdist([xyz], c[["x", "y", "z"]].values)[0]
    pid = int(c.parcel_id.iloc[dist.argmin()])          # nearest parcel (atlas ID)

    # Brainnetome IDs alternate: left = 1, 3, 5 ... right = 2, 4, 6 ...
    seed = (pid - 1) // 2                               # 0-based index in hemisphere matrix

    # mean connectivity between the seed and every other parcel
    edges = (iu == seed) | (ju == seed)
    others = np.where(iu[edges] == seed, ju[edges], iu[edges])
    mean_fc = FC[hemi][:, edges].mean(axis=0)

    # paint the values into the atlas volume
    other_ids = 2 * others + (1 if hemi == "L" else 2)
    lut = np.zeros(247)
    lut[other_ids] = mean_fc
    img = nib.Nifti1Image(lut[atlas_data], atlas.affine)

    print(f"{label}: atlas parcel {pid} ({dist.min():.1f} mm from the coordinate), "
          f"matrix index {seed}, FC range {mean_fc.min():.3f} to {mean_fc.max():.3f}")
    plotting.plot_glass_brain(img, display_mode="lyrz", colorbar=True,
                              title=f"{label} FC (normative GSP)", plot_abs=False)
    save_fig(plt, f"fig3_seed_map_{label}.png", dpi=200)
