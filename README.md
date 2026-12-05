# Connectomic mapping of TMS and DBS targets in depression


> **Connectomic Mapping of Transcranial Magnetic Stimulation and Deep Brain Stimulation Targets in Major Depressive Disorder: A Network-Level Analysis of Neuromodulation Circuits**
>
> George Mauricio Rivera. Supervisor: Dejan Georgiev.

## What is this about?

Depression is increasingly seen as a problem of brain *networks*, not of one single region. Two treatments work by stimulating the brain at a chosen spot:

- **TMS** (transcranial magnetic stimulation): non-invasive, targets the cortex (e.g. the dorsolateral prefrontal cortex, DLPFC).
- **DBS** (deep brain stimulation): surgically implanted electrodes in deep structures (e.g. the nucleus accumbens, NAcc, and the ventral capsule/ventral striatum, VC/VS).

**Question:** which large-scale brain networks is each stimulation site connected to, and do TMS and DBS targets reach different networks?

## What was done (in plain steps)

1. **Targets.** Five stimulation targets were collected from published studies: left DLPFC, right DLPFC, left middle frontal gyrus (L-MFG) for TMS; NAcc and VC/VS for DBS.
2. **Normative connectivity.** Instead of scanning patients, I used the *Brain Genomics Superstruct Project* (GSP): resting-state fMRI from 1,570 healthy adults, already summarised as connectivity between the 246 regions of the *Brainnetome atlas*.
3. **Fingerprints.** For each target, I took its average connectivity with every other region. This list of numbers is the target's "connectivity fingerprint".
4. **Networks.** Regions were grouped into the 7 *Yeo networks* (Visual, Somatomotor, Dorsal Attention, Ventral Attention, Limbic, Frontoparietal, Default Mode), and each fingerprint was averaged per network.
5. **Comparisons.** Fingerprint similarity between targets, TMS vs DBS network engagement, an exploratory link to clinical effect size, and a mapping from networks to symptom dimensions (anhedonia, rumination, cognitive control, ...).

## Main findings 

- Left and right DLPFC have almost identical fingerprints (r = 0.95); NAcc and VC/VS are also similar to each other (r = 0.73); cortical and subcortical targets are negatively correlated.
- TMS (cortical) targets lean towards frontoparietal and attention networks (cognitive control).
- DBS (subcortical) targets lean towards visual, limbic and default mode networks (reward and affect).
- The links to clinical effect size are exploratory (only 5 targets, proxy effect sizes).

Please read the **Known issues** section below before reusing the numbers.

## Repository layout

```
analysis/
  utils.py                          settings (paths, targets, effect sizes) + shared functions
  01_seed_localization_and_maps.py  nearest atlas parcel per MNI coordinate + connectivity maps   (Fig 3)
  02_nacc_on_yeo_networks.py        NAcc coordinate on the Yeo networks                           (Fig 4)
  03_network_similarity.py          similarity between target fingerprints                        (Fig 5)
  04_permutation_test.py            do same-modality targets cluster together?                    (Fig 6)
  05_network_engagement.py          target x network connectivity table                           (Fig 7)
  06_effect_size_correlation.py     engagement vs clinical effect size (exploratory)              (Fig 8)
  07_connectivity_fingerprints.py   radar plots                                                   (Figs 9-12)
  08_tms_vs_dbs.py                  TMS vs DBS network engagement                                 (Fig 13)
  09_symptom_dimensions.py          networks mapped to symptom dimensions                         (Fig 14)
  run_all.py                        runs 01-09 in order
data/                               put the three input files here (see data/README.md)
results/                            figures and CSV tables are written here
results/thesis_figures/             figures exactly as produced by the original notebook run
```

## How to run

```bash
git clone https://github.com/schwarzsonne/neuromod-connectomics.git
cd neuromod-connectomics
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
# download the 3 data files into data/  (see data/README.md)
python analysis/run_all.py
```

## Data

Not included in this repository. See [`data/README.md`](data/README.md) for where to get each file.

## Known issues (please read)

While preparing this repository I found some things in the original analysis code. I kept the code **as it was used for the thesis** so that the results can be reproduced, and documented the issues here rather than silently changing results.

1. **Permutation test (Fig 6).** The original code shuffles the pair similarities twice, independently (once for the "within" mean and once for the "between" mean). This is not a standard permutation test and gives a p-value that is too small. Using the similarity matrix from the thesis:
   - original code: p ~ 0.013-0.015 (what the thesis reports)
   - one shuffle of the pair similarities: p ~ 0.09
   - shuffling the modality labels of the 5 targets (exact; only 10 distinct splits exist): p = 0.20

   `04_permutation_test.py` prints the original and the exact version side by side. With only 5 targets, this test has very little power.
2. **Parcel numbering.** Brainnetome IDs alternate between hemispheres (left = 1, 3, 5, ..., right = 2, 4, 6, ...). Script 01 uses this layout. Scripts 03-09 look up each parcel's Yeo network assuming left = IDs 1-123 and right = 124-246 instead. This affects how parcels are assigned to networks. `CORRECT_PARCEL_IDS` in `analysis/utils.py` switches between the two (default `False` = thesis). It should be checked, and the network results re-run with `True`.
3. **Seed indices.** Scripts 03-09 use fixed matrix indices (`TARGETS` in `analysis/utils.py`), while script 01 finds the parcel from the coordinate. The parcels printed in the original notebook for script 01 (atlas parcels 17, 22, 45 and 224) do not obviously correspond to the fixed indices (45, 45, 41, 110). Please confirm which parcels the thesis targets really are.
4. **NAcc hemisphere.** Script 01 maps a *right* NAcc coordinate; the analysis uses the *left* NAcc parcel.
5. **Diagonal.** The thesis says self-connections were excluded, but in the code the seed's own entry (0) is still part of the fingerprint, so it enters the correlations and network averages.
6. **Effect sizes (Fig 8).** TMS uses one proxy value (0.39) for all three cortical targets, and there are only 5 data points with no correction for multiple comparisons. Treat as exploratory.

## Citation

If you use this code, please cite the thesis. Connectivity data: Brain Genomics Superstruct Project intrahemispheric FC, Zenodo, https://doi.org/10.5281/zenodo.10050234. Atlases: Brainnetome (Fan et al., 2016) and Yeo 7 networks (Yeo et al., 2011).

## License

MIT (see `LICENSE`). The data files have their own licenses.
