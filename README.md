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

## Repository layout

```
analysis/     the analysis scripts (one per thesis figure) and shared settings
data/         put the input files here (see data/README.md)
results/      figures and tables are written here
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

## Citation

If you use this code, please cite the thesis. Connectivity data: Brain Genomics Superstruct Project intrahemispheric FC, Zenodo, https://doi.org/10.5281/zenodo.10050234. Atlases: Brainnetome (Fan et al., 2016) and Yeo 7 networks (Yeo et al., 2011).

## License

MIT (see `LICENSE`). The data files have their own licenses.
