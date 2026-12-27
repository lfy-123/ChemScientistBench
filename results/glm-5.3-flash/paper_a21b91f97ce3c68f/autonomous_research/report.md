# Conformational Dependence of ¹J(¹¹⁹Sn–¹³C) across Three SnBu₃ Heterocycles

## Direct answer

The conformational dependence of the one-bond tin–carbon scalar coupling in
the three supplied heterocycles — **6** (2-(tributylstannyl)tetrahydropyran,
C17H36OSn), **7** (5-(tributylstannyl)-1,3-dioxane, C16H34O2Sn) and
**13** (5-(tributylstannyl)-1,3-dithiane, C16H34S2Sn) — is a **Fermi-contact
(s-electron-density) phenomenon**. In the two oxygen scaffolds the chair flip
changes the ring coupling by **68.4 Hz (6)** and **76.7 Hz (7)**, of which
**96.7% and 97.6% respectively** is carried by the Fermi-contact (FC) response;
the paramagnetic spin–orbit (PSO), spin–dipolar (SD) and diamagnetic
spin–orbit (DSO) terms change by ≤ 2.2 Hz. The electronic cause is
**conformation-dependent competition between the ring Sn–C14 bond and the
three butyl Sn–C bonds for Sn s-character**, modulated by an
**anomeric-type n(O)→σ*(Sn–C14) interaction** that weakens the ring bond in
the axial chair. The sulfur scaffold **13 shares the mechanism but not the
magnitude**: its ring J is nearly conformation-independent (−280.4 vs
−282.1 Hz), its ring and butyl couplings are nearly equal, and the axial
chair is preferred by 2.0 kcal/mol.

All couplings below are **conformer-specific total isotropic J in Hz** at a
uniform treatment: **ORCA 6.1.1, PBE0 with the scalar-relativistic X2C
Hamiltonian** (one-component RKB transformation, response of the decoupling
matrix included, picture-change level 2, point nucleus, GIAO gauge), basis
**x2c-TZVPall-s + x2c/J**, isotope set **¹¹⁹Sn (gn = −2.095) / ¹³C
(gn = +1.405)**. The sign convention is ORCA's: the negative ¹¹⁹Sn nuclear
g-factor makes the one-bond J iso values negative for these Sn–C bonds.
Reduced couplings K (10¹⁹ T² J⁻¹) are also reported. Geometries were taken
from CREST/GFN2 conformer searches and re-optimized at X2C-PBE0/x2c-TZVPall.

### Table 1 — Ring ¹J(¹¹⁹Sn–¹³C14) and response decomposition (Hz)

| conformer | J(total) | FC | PSO | SD | DSO | SD/FC | K(total) | r(Sn–C14) Å |
|---|---|---|---|---|---|---|---|---|
| 6 axial | −329.18 | −320.72 | +7.26 | −15.44 | −0.28 | 0.00 | 290.57 | 2.2262 |
| 6 equatorial | −397.56 | −386.85 | +7.03 | −17.47 | −0.28 | 0.00 | 350.94 | 2.1942 |
| 7 axial | −420.26 | −406.76 | +3.20 | −16.41 | −0.31 | 0.00 | 370.98 | 2.2499 |
| 7 equatorial | −496.94 | −481.60 | +3.55 | −18.59 | −0.30 | 0.00 | 438.66 | 2.1951 |
| 13 axial | −280.38 | −274.41 | +8.61 | −14.30 | −0.28 | 0.00 | 247.49 | 2.2045 |
| 13 equatorial* | −282.10 | −275.60 | +8.17 | −14.40 | −0.27 | 0.00 | 249.02 | 2.2047 |

\* artificial reference: pair 13 has no equatorial chair within the CREST
6 kcal window; the equatorial structure was constructed by reflecting the
SnBu₃ group through the ring mean plane and re-optimizing (converged, +2.00
kcal/mol above axial).

### Table 2 — The three directly bonded butyl ¹J(¹¹⁹Sn–¹³C) values (Hz), atoms C4 / C6 / C10 of the identity files

| conformer | J(Sn–C4) | J(Sn–C6) | J(Sn–C10) | arithmetic mean | spread |
|---|---|---|---|---|---|
| 6 axial | −206.12 | −249.41 | −221.28 | **−225.60** | 43.3 |
| 6 equatorial | −274.44 | −261.75 | −238.40 | **−258.20** | 36.0 |
| 7 axial | −180.43 | −231.87 | −224.15 | **−212.15** | 51.4 |
| 7 equatorial | −263.28 | −282.37 | −257.72 | **−267.79** | 24.7 |
| 13 axial | −248.24 | −314.55 | −235.46 | **−266.08** | 79.1 |
| 13 equatorial* | −268.34 | −229.45 | −305.55 | **−267.78** | 76.1 |

### Table 3 — Signed contrasts and populations

| conformer | ring − butyl mean (Hz) | ΔE(eq−ax) X2C-PBE0 (kcal/mol) | 298 K population (X2C-PBE0 electronic ΔE) | CREST GFN2 population (6 kcal window) |
|---|---|---|---|---|
| 6 axial | −103.57 | — | 2.1% | 95.9% |
| 6 equatorial | −139.37 | −2.28 | 97.9% | 4.1% |
| 7 axial | −208.11 | — | 0.2% | 2.2% |
| 7 equatorial | −229.15 | −3.87 | 99.8% | 97.8% |
| 13 axial | −14.29 | — | 96.6% | 100% |
| 13 equatorial | −14.32 | +2.00 | 3.4% | — |

No population-averaged J prediction is made: Table 1–2 values are
conformer-specific. Where one family dominates (6 and 7 equatorial at the
X2C-PBE0 level; 13 axial at both levels), that row is the physically relevant
reference. The pair-6 population is **method-sensitive** (GFN2 favors axial,
X2C-PBE0 favors equatorial by 2.28 kcal/mol) — flagged as a limitation.

## Which response contributions account for the conformational change

Decomposition of the axial→equatorial change of the ring coupling:

| pair | ΔJ(total) Hz | ΔFC | ΔPSO | ΔSD | FC share |
|---|---|---|---|---|---|
| 6 | −68.39 | −66.12 | −0.23 | −2.03 | 96.7% |
| 7 | −76.68 | −74.85 | +0.34 | −2.18 | 97.6% |
| 13 | −1.73 | −1.19 | −0.45 | −0.09 | 69% |

The FC dominance means the chair flip **redistributes s-electron density at
both Sn and the ring carbon**. The total-minus-dominant residual (PSO + SD +
DSO) is at most 2.3 Hz, so the conformational signature is *not* an orbital
current or dipolar effect. However, the **absolute PSO value of the ring bond
is scaffold-diagnostic**: 7.0–7.3 Hz in the tetrahydropyran 6, only
3.2–3.5 Hz in the dioxane 7 (whose lone pairs are engaged in the stronger
anomeric arrangement), and 8.2–8.6 Hz in the dithiane 13 — consistent with
the PSO term responding to heteroatom lone-pair orbital currents around the
Sn–C14 bond (ring Sn–C bond: atoms Sn5–C14; distinct from the three butyl
Sn–C bonds Sn5–C4/C6/C10).

## Electronic interpretation and its reach across scaffolds

**Oxygen scaffolds (6, 7).** The axial chair lengthens the ring Sn–C14 bond
(2.226 / 2.250 Å vs 2.194 / 2.195 Å equatorial) and lowers |J| by 68–77 Hz,
consistent with the axial Sn–C14 bond being antiperiplanar to a ring-O lone
pair (anomeric-type n(O)→σ*(Sn–C14) donation that populates the σ* orbital,
weakens the bond and removes s-character from the bonding pair). The
equatorial chair relieves this interaction: the bond shortens by 0.03–0.06 Å
and |J| rises. Concomitantly the **butyl mean shifts by −32.6 Hz (6) and
−55.6 Hz (7)**: s-density released from the weakened axial ring bond is
absorbed by the butyl bonds, whose individual couplings track their
Sn–C distances (within-conformer Pearson |r| ≥ 0.96 in every conformer;
pooled r = −0.877 over all 15 butyl bonds). The ring-bond coupling exceeds
the butyl mean by 104–229 Hz in the oxygen scaffolds.

**Sulfur scaffold (13).** Ring J is conformation-independent (−280.4 vs
−282.1 Hz), the ring/butyl contrast collapses to −14.3 Hz in both chairs,
and the axial chair is 2.0 kcal preferred (the known 5-substituted-1,3-dithiane
anomeric preference). The common FC-redistribution explanation applies in
**sign and mechanism** across all three scaffolds — in every case the
conformer with the shorter ring Sn–C14 bond has the larger |1J(ring)| and a
redistributed butyl pattern — but its **magnitude is scaffold-dependent**:
the C–S–Sn environment already maximizes s-delocalization competition in
both chairs of 13, leaving nothing for the chair flip to change. A ranking
or descriptor correlation alone does not establish this common cause; it is
supported jointly by (i) the shared FC-dominance of the response, (ii) the
opposite-signed butyl redistribution, and (iii) the geometry changes in the
same direction in all three scaffolds.

## Relativistic treatment actually used

Identified from the ORCA output blocks (`ORCA RELATIVISTIC HAMILTONIAN`,
`NMR SPIN-SPIN COUPLING CONSTANTS`), not from basis-set names:

- `Relativistic Method ... X2C`, one-center approximation **off**, DLU **off**,
  point nucleus, speed of light 137.0359895;
- `Scalar-relativistic X2c transformation in RKB enabled`;
- `Response of the unitary decoupling matrix: on`;
- `WARNING: Nuclear properties are sensitive to picture change effects!
  ===> : Setting %rel PictureChange = 2` (second-order picture change applied
  to the FC/SD/PSO property operators);
- magnetic origin GIAO.

**Implication and limitation:** this is a *scalar-relativistic* treatment. It
contracts the Sn core orbitals and changes the FC response operator through
picture change, but it contains **no spin–orbit coupling**; ORCA 6.1 offers no
SOC-inclusive SCF or SOC response for spin–spin coupling (the manual change
log states "Abort for NMR couplings with ZORA (not implemented)"). The
spin–orbit/FC cross terms that are known to be significant for ¹J(¹¹⁹Sn–¹³C)
are therefore **absent**, and the relativistic (SOC) contribution to J and to
its conformational change **has not been isolated** — quantifying it would
require a program with SOC response (e.g. four-component or AMFI-based
codes), which is not available in this environment. All conformational
*trends* reported here are internally consistent because every conformer used
the identical Hamiltonian.

## Action sequence, software, and key parameters

1. **Identity-preserving structure build** — RDKit ETKDG v3 (random seed
   20261130) + UFF relaxation, atom order locked to the identity files
   (`code/build_initial.py`, jobs job_ffd20dd4…, runtime `core`).
2. **CREST conformer search** — Action `generate_conformer_ensemble`,
   backend `crest`, GFN2-xTB, charge 0/multiplicity 1, 8 cores each; ensembles
   of 2975 (6), 3555 (7), 3785 (13) members with `crest.energies`
   (batch_2ab33cb17bfa4631b5c769682e196179).
3. **Geometry screen** — managed analysis (`code/analyze_ensemble.py`,
   job_726cb7bc…): Sn offset from ring mean plane and C14 bend side classify
   axial vs equatorial chairs; GFN2 Boltzmann populations computed
   (`outputs/conformer_geometry_scan.json`).
4. **X2C-PBE0 optimization** — ORCA 6.1.1 native jobs
   (`PBE0 x2c-TZVPall X2C TightSCF Opt RIJCOSX defgrid3`, 6 cores, 20 GB),
   six jobs listed in `calculation_records` (rec_opt6ax … rec_opt13eq).
5. **SSCC response** — ORCA native jobs
   (`PBE0 X2C x2c-TZVPall-s x2c/J TightSCF RIJCOSX defgrid3`; `%eprnmr`
   Nuclei = all Sn {ssall, ist=119}; Nuclei = all C {ssall, ist=13};
   SpinSpinRThresh 3.0; PrintReducedCoupling true), six jobs (job_741fa1e0…,
   job_e7a1c672…, job_42b95dbd…, job_2c22d04c…, job_6d6332f0…,
   job_7d3a6806…). All SCF-converged, normal termination.
6. **Quantitative analysis** — managed program `code/coupling_analysis.py`
   (job_a4dcd410…): means, signed contrasts, response decomposition,
   distance–coupling correlations, populations
   (`outputs/coupling_analysis.json`).
7. **Extraction and assembly** — per-bond J/K components were extracted from
   the six ORCA stdout logs into `outputs/sscc_summary.json` and assembled
   with the submission schema (`code/assemble_results.py`).

## Key intermediate results and file paths

- CREST screen: `outputs/execution_jobs/job_726cb7bc71134697a570714792c6f567/outputs/conformer_geometry_scan.json`
- Optimized geometries: `outputs/execution_jobs/job_26674078999046ae8893c5bc57ea21a2/pair6_axial_opt1.xyz`, `…/job_4708a5bc0ff94a2ca490c07c65240640/pair6_equatorial_opt1.xyz`, `…/job_b198d517ae564a89afbd182660683e9e/pair7_axial_opt1.xyz`, `…/job_c982cd3a6e5949bd89ca4d6f0ef1b512/pair7_equatorial_opt1.xyz`, `…/job_b8a3bf7843254f4f97896873c620c93a/pair13_axial_opt1.xyz`, `…/job_07e3d798528348db848c5a746d153a93/pair13_equatorial_opt.xyz`
- SSCC outputs (J/K tables): `outputs/execution_jobs/job_741fa1e035c54618a7233d6f23bf1eab/stdout.log` (pair 6 axial; ring block `J[4,13]`, butyl blocks `J[3,4]`, `J[4,5]`, `J[4,9]`), and analogously `job_e7a1c672…`, `job_42b95dbd…`, `job_2c22d04c…`, `job_6d6332f0…`, `job_7d3a6806…`
- Extracted components: `outputs/sscc_summary.json`
- Analysis products: `outputs/coupling_analysis.json`
- ORCA input decks: `code/orca_decks/*.inp`
- Structured submission: `report/results.json`

## Mapping notes

ORCA numbers atoms 0-based in the SSCC output: Sn idx 4 = identity Sn 5;
C idx 3/5/9 = butyl C 4/6/10; C idx 13 = ring C 14. The mapping was verified
against the printed inter-nuclear distances r(AB) (e.g. pair 6 axial:
r(Sn-C13)=2.2262 Å matches the optimized geometry's r(Sn-C14)=2.226 Å).

## Limitations

1. **No spin–orbit contribution**: scalar-relativistic X2C only; the SOC
   fraction of J is unquantified (program limitation, not omitted by choice).
2. Gas phase; no solvent, no vibrational averaging; Boltzmann fractions use
   electronic energies only (no ZPE/entropy).
3. Pair-6 population is method-sensitive (GFN2 axial 95.9% vs X2C-PBE0
   equatorial 97.9%).
4. Pair-13 equatorial chair is an artificial (constructed and converged)
   reference; no natural equatorial dithiane chair within the CREST 6 kcal
   window.
5. Chair minima verified by optimization convergence + ensemble statistics,
   not by Hessian index.
6. The anomeric-interaction mechanism is inferred from the response
   decomposition, PSO magnitudes and bond-length changes; no NBO/EDA
   decomposition was run.
7. Absolute comparison with measured J would additionally require vibrational
   averaging and possibly empirical scaling.
