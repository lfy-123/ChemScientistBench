# Dye 2a acid-base response: proton inventory vs internal rearrangement

## Question

Which molecular changes explain the combined observations - water UV-Vis maxima of 350 nm (pH 2) and 440 nm (pH 14) (no neutral maximum supplied), and DMSO 1H NMR of the phenol-ortho aromatic H (one averaged signal at 6.95 / 6.80 / 6.10 ppm for acid / neutral / base) - and what evidence distinguishes net proton exchange from internal proton or bonding rearrangement within the same C30N6O4 inventory?

## Approach

All chemistry is proton bookkeeping on one fixed heavy-atom skeleton (C30N6O4, 40 heavy atoms, parent atom ids 1-60). Fifteen species were built from the mapped parent by adding, removing or relocating protons only (all closed-shell singlets, 274 electrons at q=0): four neutral tautomers (P0 azo-phenol, T1m mono-hydrazone, T1b bis-hydrazone, P0im imidic core), six protonated acid models (A1/A2 azonium, A3 carbonyl-oxonium, A4 dication, A5 phenol-oxonium, A6 T1b-hydrazonium) and five deprotonated base models (B1/B2 phenolates, B3 core-amide anion, B4/B5 T1b hydrazides). Every optimized geometry was validated against the intended proton inventory (each H assigned to its nearest heavy atom) and key bond lengths.

Levels: B3LYP-D3(BJ)/def2-SVP CPCM(water) geometry optimization and frequencies; TDA-TD-DFT B3LYP/def2-TZVP CPCM(water) with 40 roots and NTOs (CAM-B3LYP checks); GIAO B3LYP/def2-TZVP CPCM(DMSO) shieldings referenced to TMS (sigma = 31.56 ppm).

## Results

### 1. Optical response (water)

| species | B3LYP/TDA | CAM-B3LYP | role | charge |
|---|---|---|---|---|
| P0 | 393.2 (f=0.83) | 392.6 (f=1.74) | azo-phenol reference tautomer | q=+0 |
| P0im | 532.3 (f=1.88) | - | core imidic-acid tautomer | q=+0 |
| T1m | 545.8 (f=1.28) | - | mono-hydrazone tautomer | q=+0 |
| T1b | 557.6 (f=2.29) | 450.5 (f=3.70) | bis-hydrazone tautomer | q=+0 |
| A1 | 537.3 (f=1.75) | 470.8 (f=1.43) | +H on core-side azo N34 | q=+1 |
| A2 | 539.7 (f=1.45) | 495.3 (f=2.37) | +H on phenol-side azo N35 | q=+1 |
| A3 | 657.0 (f=0.85) | 419.5 (f=0.73) | +H on core lactam carbonyl O9 | q=+1 |
| A4 | 531.8 (f=1.79) | 473.1 (f=3.68) | +H on both core-side azo N34 and N33 | q=+2 |
| A5 | 470.5 (f=1.34) | 405.0 (f=2.61) | +H on phenol O57 | q=+1 |
| A6 | 620.8 (f=1.91) | 503.9 (f=2.41) | bis-hydrazone T1b +H on imine N35 | q=+1 |
| B1 | 523.0 (f=0.49) | 489.1 (f=0.81) | -H from phenol O57 | q=-1 |
| B2 | 699.1 (f=0.61) | 500.4 (f=0.79) | -H from both phenols O57/O58 | q=-2 |
| B3 | 491.8 (f=2.36) | - | -H from core amide N11 | q=-1 |
| B4 | 518.1 (f=1.16) | 492.4 (f=2.54) | bis-hydrazone T1b -H from hydrazone N34 | q=-1 |
| B5 | 439.4 (f=2.53) | 504.6 (f=3.34) | bis-hydrazone T1b -H from N34 and N33 | q=-2 |

Observed: 350 nm (pH 2), 440 nm (pH 14); no neutral value supplied. Deprotonation red-shifts the bright band (P0 392.6 -> B1 489.1 -> B2 500.4 nm at CAM-B3LYP), matching the direction and roughly the magnitude of the observed acid-to-base switch; the di-phenolate B2 is the closest base model (500.4 nm vs 440 nm observed; 699.1 nm at B3LYP, which over-stabilizes charge-transfer states). The acid endpoint is not reproduced by any protonated model: A1/A2 compute at 470.8/495.3 nm (CAM) and the only model with a ~350 nm band (carbonyl-oxonium A3, 350.6 nm, f=0.70) is thermodynamically excluded at pH 2 (conjugate-acid pKa -6.2).

### 2. 1H NMR of the phenol-ortho H (DMSO vs TMS)

| species | dH45 | dH46 | dH55 | dH56 | mean |
|---|---|---|---|---|---|
| P0 | 6.63 | 7.19 | 7.21 | 7.22 | 7.06 |
| P0im | 7.12 | 7.31 | 7.11 | 7.32 | 7.21 |
| T1m | 6.63 | 7.19 | 6.58 | 6.68 | 6.77 |
| T1b | 6.59 | 6.69 | 6.69 | 6.59 | 6.64 |
| A1 | 6.63 | 7.19 | 7.48 | 7.33 | 7.16 |
| A2 | 7.18 | 6.61 | 7.34 | 7.30 | 7.11 |
| A3 | 7.22 | 7.24 | 7.22 | 6.66 | 7.08 |
| A4 | 7.49 | 7.35 | 7.35 | 7.49 | 7.42 |
| A5 | 7.32 | 7.12 | 8.03 | 8.20 | 7.67 |
| A6 | 6.59 | 6.69 | 7.01 | 6.86 | 6.79 |
| B1 | 7.29 | 6.51 | 6.37 | 5.78 | 6.49 |
| B2 | 5.77 | 6.36 | 5.76 | 6.35 | 6.06 |
| B3 | 7.10 | 7.29 | 7.08 | 7.27 | 7.19 |
| B4 | 6.59 | 6.68 | 6.43 | 6.40 | 6.53 |
| B5 | 6.43 | 6.40 | 6.40 | 6.42 | 6.41 |

Observed: 6.95 (acid), 6.80 (neutral), 6.10 (base) ppm, one averaged signal over parent atoms 45/46/55/56. The base endpoint is matched almost exactly by the di-phenolate B2 (6.06 ppm, residual -0.04); the mono-phenolate B1 (6.49) and the T1b-derived hydrazides B4 (6.53)/B5 (6.41) undershoot, and the amide anion B3 (7.19) moves the wrong way. The acid shift (+0.15 ppm observed) is matched best by the azonium A1 (7.16, +0.10 vs P0) or, on the T1b baseline, the hydrazonium A6 (6.79); oxonium A3 undershoots (+0.02).

One unresolved detail: the T1b-derived bis-hydrazide B5 is computed 25.7 kcal/mol more stable than B2 and optically almost identical (CAM 504.6 vs 500.4 nm), but its NMR (6.41 ppm) does not match the observed base value; the phenolate-vs-hydrazide deprotonation site is retained as unresolved (both are net two-proton-loss species, so the net-inventory conclusion is unaffected).

### 3. Internal rearrangement (same inventory) vs net proton exchange

Neutral tautomer free energies (same C30H20N6O4 inventory): T1b -9.36, P0 0.00, T1m +1.22, P0im +7.53 kcal/mol - the bis-hydrazone T1b is the computed global minimum. Tautomerism alone moves the brightest CAM band from 392.6 (P0) to 450.5 nm (T1b) and the mean 1H shift from 7.06 to 6.64 ppm. That is a substantial internal-rearrangement signature, but it cannot reach either observed endpoint: no neutral tautomer absorbs at 350 nm and none reaches the base NMR at 6.10 ppm. The principal switch therefore requires net proton exchange (loss of two phenolic protons at high pH; protonation at low pH), with tautomerism providing a comparable-magnitude baseline redistribution.

### 4. Excitation character (NTO fragment populations, state S1)

- P0 (S1 543 nm, f=0.71): hole on core 48.7%, ring2 26.0%, azo2 20.4%; particle on core 78.9%, azo1 9.9%, ring1 6.3%.
- T1b (S1 558 nm, f=2.29): hole on core 54.6%, ring2 16.1%, ring1 16.1%; particle on core 50.2%, ring1 16.9%, ring2 16.9%.
- A1 (S1 713 nm, f=0.16): hole on core 46.4%, ring2 29.7%, azo2 23.6%; particle on azo1 40.0%, ring1 34.2%, core 25.5%.
- B2 (S1 699 nm, f=0.61): hole on ring1 29.6%, ring2 25.0%, core 23.3%; particle on core 91.6%, ring1 2.3%, ring2 2.3%.

Interpretation: P0 is a ring2/azo2 donor -> bis-lactam-core acceptor excitation; B2 is a phenolate-to-core charge-transfer state (particle 91.6% on the core), consistent with the strong red shift on deprotonation; T1b is delocalized over the whole bis-hydrazone; A1 localizes the acceptor on the protonated azo1/ring1 side.

## Conclusion

The combined observations are explained by net proton exchange, not by internal rearrangement alone. Base (pH 14): loss of both phenolic protons gives the di-phenolate B2, which reproduces the base 1H shift (6.06 ppm computed vs 6.10 ppm observed) and the red-shifted absorption (CAM-B3LYP 500.4 nm, direction and approximate magnitude of the 350 -> 440 nm switch); no neutral tautomer (computed range 6.64-7.21 ppm) reaches the base endpoint, so deprotonation is required (an alternative net-deprotonation species, the bis-hydrazide B5, is computed more stable but does not match the base NMR; the phenolate-vs-hydrazide site is retained as unresolved). Acid (pH 2): protonation at an azo nitrogen (azonium A1/A2) matches the small downfield 1H shift (+0.10 computed vs +0.15 observed) and is thermodynamically expected, but the computed acid bands (470.8/495.3 nm CAM) do not reproduce the observed 350 nm maximum - the acid optical signature is unresolved. Internal proton rearrangement within the unchanged inventory is real and large (T1b bis-hydrazone is the computed global minimum at -9.36 kcal/mol; it alone shifts the band by +58 nm and the 1H shift by -0.42 ppm) but bounded: it cannot bridge the observed 350 <-> 440 nm / 6.95 <-> 6.10 ppm switch without net proton exchange.

Assessment: partial - the base endpoint and the tautomerism bound are quantitatively supported; the acid optical endpoint remains unresolved.

## Limitations

- Absorption intensities/positions from TDA-TD-DFT; CAM-B3LYP blue-shifts charge-transfer bands by ~0.3-0.6 eV relative to B3LYP, so absolute lambda-max values carry a functional systematic of tens of nm (e.g. B2: 699.1 nm B3LYP vs 500.4 nm CAM vs 440 nm observed).
- Protonation/deprotonation pKa estimates from CPCM(water) Gibbs energies with G(H+,aq) = -263.5 kcal/mol carry a large (~15 pKa unit) systematic error; only site-to-site orderings are used.
- Relative thermochemistry favors deprotonation of the T1b tautomer (bis-hydrazide B5, 25.7 kcal/mol below the di-phenolate B2 at the computed level), in tension with the NMR assignment of B2; the phenolate-vs-hydrazide deprotonation site is retained as unresolved (both are net two-proton-loss species, so the net-inventory conclusion is unaffected).
- NMR shieldings are single-geometry (no conformational averaging) and the experimental signal is one averaged resonance of four magnetically distinct protons; computed means are compared to the observed average.
- Tautomer free energies at B3LYP-D3BJ/def2-SVP (double-zeta basis); the T1b stabilization (-9.36 kcal/mol) is not cross-validated at a larger basis.
- The acid optical endpoint (350 nm) is not reproduced by any protonated model; reported as unresolved rather than force-fit.
- CREST sampling failed/cancelled for P0im and B3; those species started from MMFF geometries (conformer coverage may be incomplete).
- Intramolecular proton-transfer kinetics (relevant to whether the T1b tautomer equilibrates during the optical measurement) was not computed.

## Resources

121 managed jobs; total wall 325488.8 s; 721.7 allocated core-hours (sum of wall x cores over all native and analysis jobs).

## Key artifacts

- Species structures: outputs/species_v7/<id>.xyz; manifest: outputs/staging/species_manifest.json
- Derived quantities: outputs/analysis/quantities_summary.json, lambda_table.csv, nmr_table.csv, thermo_table.csv, thermo_derived.json
- NTO populations: outputs/analysis_nto/nto_fragments.json
- Per-job ORCA outputs: outputs/execution_jobs/<job_id>/stdout.log (linked per record in results.json)
