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

## Known issues

This repository contains the code **as it was used for the thesis**. Two issues were found afterwards that affect the results.

**1. Seed parcels in scripts 03-09.** `TARGETS` in `analysis/utils.py` uses fixed matrix indices (45, 45, 41, 110). They do not correspond to the parcels that the stimulation coordinates map to when checked against the Brainnetome atlas (the parcels script 01 finds):

| Target | Coordinate (MNI) | Brainnetome parcel | Matrix index* | Index used in scripts 03-09 |
|---|---|---|---|---|
| R_DLPFC | 36, 44, 26 | ID 22, right A9/46v | 10 | 45 |
| L_DLPFC | -50, 30, 36 | ID 17, left IFJ | 8 | 45 |
| L_MFG | -18, 46, -14 | ID 45, left A11l (orbital gyrus) | 22 | 41 |
| NAcc | 10, 8, -8 | ID 224, right NAC | 111 | 110 (left) |

\*Assuming each hemisphere's rows follow the atlas ID order (left = odd IDs, right = even IDs), so index = (ID - 1) // 2. The fixed indices point to other regions (for example inferior and middle temporal gyrus and globus pallidus), so the network results in Figures 5-14 describe those parcels rather than the intended targets. In addition, scripts 03-09 look up each parcel's Yeo network assuming left = IDs 1-123 and right = IDs 124-246, while the atlas alternates left and right. The Figure 3 maps (script 01) use the correct parcels.

**2. Permutation test (Figure 6).** The original code shuffles the pair similarities twice, independently, which is not a standard permutation test and makes the p-value too small. With the similarity matrix from the thesis the original code gives p of about 0.015, a single shuffle gives about 0.09, and an exact permutation of the modality labels (only 10 distinct splits with 5 targets) gives 0.20. `analysis/04_permutation_test.py` prints the original and the exact version side by side.

Smaller notes: the effect-size analysis (Figure 8) is exploratory (5 targets, literature-based proxy values, no multiple-comparison correction), and the seed's own zero entry stays in each fingerprint although the thesis describes excluding self-connections.

## Citation

If you use this code, please cite the thesis. Connectivity data: Brain Genomics Superstruct Project intrahemispheric FC, Zenodo, https://doi.org/10.5281/zenodo.10050234. Atlases: Brainnetome (Fan et al., 2016) and Yeo 7 networks (Yeo et al., 2011).

## License

MIT (see `LICENSE`). The data files have their own licenses.
