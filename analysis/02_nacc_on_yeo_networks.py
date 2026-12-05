"""
Step 2 - Show the nucleus accumbens DBS coordinate on the Yeo-7 network atlas
(Figure 4).
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from nilearn import datasets, plotting
from nilearn.image import load_img

from utils import STIM_SITES, save_fig

yeo_img = load_img(datasets.fetch_atlas_yeo_2011()["maps"])

display = plotting.plot_stat_map(yeo_img, display_mode="ortho", title="NAcc", threshold=0)
display.add_markers([list(STIM_SITES["R_NAcc"])], marker_color="cyan", marker_size=80)
save_fig(plt, "fig4_nacc_on_yeo.png", dpi=200)
