# Dye 2a acid–base optical and NMR switch: net proton inventory vs internal rearrangement

## Direct answer

The combined observations are explained by net proton-inventory changes, not internal rearrangement: (i) Base (pH14, 440 nm; NMR 6.10 ppm) is net deprotonation of the phenols, dominantly the bis-phenolate C30H18N6O4(2-): B3LYP/def2-TZVP CPCM(water) dominant band 437.9 nm (f=2.36, residual -2.1 nm vs 440) and symmetric upfield shifts of all four mapped protons (H45 -0.72, H46 -0.90, H55 -0.72, H56 -0.90 ppm; mean -0.81 vs observed -0.70), with ~-0.27 e added per phenol ring and ~-0.50 e per O arm strengthening the push-pull donor. (ii) Acid (NMR 6.95 ppm) is net protonation (C30H21N6O4+) at an azo nitrogen: exothermic vs H3O+ (-19.6/-21.1 kcal/mol) with a small downfield group shift (+0.05/+0.10 ppm vs observed +0.15); N34 vs N35 site unresolved. (iii) The discriminating computation against same-inventory rearrangement: both azo->hydrazone tautomers (H20, q0) were fully computed and lie +10.5/+11.3 kcal/mol above neutral, shift the focus protons UPFIELD (-0.43/-0.74 ppm, wrong sign for acid), and red-shift the dominant band (398.0/421.2 nm vs neutral 391.0 nm, wB97X-D3) instead of blue-shifting to 350 nm; no same-inventory species jointly matches the acid or base optics+NMR, so net proton exchange is required. Retained mismatch: no acid candidate's dominant band reproduces 350 nm (computed 430.8-471.3 nm wB97X-D3; weak roots at 347.9/349.8 nm, f~0.4, exist but are not dominant); the acid optical assignment is therefore unresolved in position while the inventory change and NMR direction are supported. Solvent/geometry relaxation was explicitly excluded as an explanation (DMSO re-optimization: 0.000 ppm shift change; DMSO-vs-water TD <= ~4 nm).

**Assessment: partial** — the inventory-change mechanism and the base assignment are supported; the acid protonation site and the 350 nm acid band position remain unresolved and are retained as mismatches.

## Observations (supplied)

- Water UV: pH2 max 350 nm; pH14 max 440 nm; no neutral maximum reported (`data/observations.json`).
- DMSO NMR, TMS reference, aromatic-H signal group adjacent to phenolic groups (parent map ids 45,46,55,56 — one reported group value, not four resolved identical lines): acid 6.95, neutral 6.80, base 6.10 ppm.

## Methods and conventions

- **Models**: mapped-graph edits of the neutral C30H20N6O4 parent (`data/parent_identity.json`); C30N6O4 skeleton preserved in all 10 microspecies; all dye species 274 electrons, closed-shell singlet. ETKDGv3 (seed 20261206) + MMFF94 initial geometries (`code/build_models.py`, `code/build_extra_models.py`).
- **Optimization**: ORCA 6.1.1, RKS B3LYP-D3BJ/def2-SVP, RIJCOSX/def2/J, TightSCF, CPCM(water) (DMSO for the neutral solvent check and TMS). No frequencies/ZPE.
- **Optics**: TDA TD-DFT/def2-TZVP, CPCM(water), NRoots 12 (B3LYP-D3BJ) and 10 (wB97X-D3); DMSO-context checks for neutral, base_di, acid_azo_distal. Band maximum = strongest-f root in 300–800 nm (vertical, no vibronic broadening).
- **NMR**: GIAO B3LYP-D3BJ/def2-TZVP, CPCM(DMSO), all H; shift = σ_TMS − σ with **σ_TMS = 31.648 ppm** computed at the same level (TMS def2-SVP opt + def2-TZVP NMR). Static single-geometry shieldings; the four focus protons are tracked individually by map id; the unweighted group mean is used only as the comparison convention for the reported unresolved signal group. Absolute offsets (~+0.4–0.5 ppm) retained.
- **Thermodynamics**: balanced proton reference D + H3O+ → DH+ + H2O (and D + n H2O → Dⁿ⁻ + n H3O+), all at the same B3LYP-D3BJ/def2-SVP CPCM(water) level; electronic energies only; 1 Eh = 627.5094740631 kcal/mol. No bare-proton energy is used.
- Water optics and DMSO NMR are compared under separate stated conventions and need not share one dominant microspecies.

## Microspecies and balanced energetics

| Reaction (balanced) | ΔE (kcal/mol) |
|---|---|
| neutral+H3O+->acid_azo+H2O | -19.60 |
| neutral+H3O+->acid_azo_distal+H2O | -21.06 |
| neutral+H3O+->acid_hydz+H2O | +4.80 |
| neutral+H3O+->acid_oketo+H2O | -10.77 |
| neutral+1H2O->base_mono+1H3O+ | +38.40 |
| neutral+2H2O->base_di+2H3O+ | +77.31 |
| neutral+1H2O->base_keto+1H3O+ | +52.82 |
| base_mono+H2O->base_di+H3O+ | +38.90 |
| neutral->taut_keto | +11.33 |
| neutral->taut_mono | +10.48 |
| acid_oketo_vs_acid_azo_distal | +10.29 |

Stoichiometric arithmetic example (double deprotonation): ΔE = [E(base_di) + 2·E(H3O+) − E(neutral) − 2·E(H2O)]·627.5095 = [−1781.514871853 + 2·(−76.747759899) − (−1782.471264061) − 2·(−76.331162183)]·627.5095 = +77.31 kcal/mol. Proton count is balanced on both sides (H20 + 2 H2O = H18 + 2 H3O+), so no bare-proton solvation term enters.

## Optics: dominant transitions (CPCM water unless noted)

| species\|functional | λmax (nm) | E (eV) | f | root | dominant amplitudes (occ→virt, weight) |
|---|---|---|---|---|---|
| neutral|wb97xd3 | 391.0 | 3.171 | 3.261 | S4 | 136->137 (0.69), 135->138 (0.18) |
| taut_keto|wb97xd3 | 421.2 | 2.943 | 1.832 | S1 | 136->137 (0.65), 133->139 (0.09) |
| taut_mono|wb97xd3 | 398.0 | 3.115 | 1.493 | S3 | 136->137 (0.30), 135->137 (0.24) |
| acid_azo|wb97xd3 | 471.3 | 2.631 | 2.647 | S1 | 135->137 (0.75), 136->137 (0.14) |
| acid_azo_distal|wb97xd3 | 436.9 | 2.838 | 2.495 | S2 | 135->137 (0.72), 136->137 (0.11) |
| acid_hydz|wb97xd3 | 457.1 | 2.712 | 2.045 | S1 | 135->137 (0.61), 136->137 (0.21) |
| acid_oketo|wb97xd3 | 430.8 | 2.878 | 2.032 | S1 | 136->138 (0.44), 135->137 (0.23) |
| base_mono|wb97xd3 | 457.4 | 2.711 | 2.173 | S1 | 136->137 (0.50), 136->138 (0.18) |
| base_di|wb97xd3 | 465.8 | 2.662 | 3.845 | S1 | 136->137 (0.58), 135->138 (0.22) |
| base_keto|wb97xd3 | 416.0 | 2.981 | 2.562 | S2 | 135->137 (0.52), 136->138 (0.19) |
| neutral|b3lyp | 511.5 | 2.424 | 2.116 | S1 | 136->137 (0.98) |
| taut_keto|b3lyp | 541.1 | 2.291 | 1.510 | S1 | 136->137 (0.90), 136->138 (0.05) |
| acid_azo|b3lyp | 532.6 | 2.328 | 2.361 | S2 | 135->137 (0.70), 134->137 (0.15) |
| acid_azo_distal|b3lyp | 531.0 | 2.335 | 2.391 | S2 | 135->137 (0.89), 136->138 (0.07) |
| acid_hydz|b3lyp | 614.4 | 2.018 | 1.613 | S2 | 135->137 (0.87), 132->137 (0.05) |
| base_mono|b3lyp | 446.8 | 2.775 | 1.071 | S6 | 133->137 (0.63), 136->139 (0.29) |
| base_di|b3lyp | 437.9 | 2.831 | 2.363 | S7 | 136->139 (0.50), 131->137 (0.27) |
| base_keto|b3lyp | 527.5 | 2.351 | 1.053 | S3 | 135->137 (0.61), 135->138 (0.20) |
| neutral|wb97xd3_dmso | 392.9 | 3.156 | 3.260 | S4 | 136->137 (0.69), 135->138 (0.17) |
| base_di|wb97xd3_dmso | 469.9 | 2.638 | 3.851 | S1 | 136->137 (0.58), 135->138 (0.23) |
| acid_azo_distal|wb97xd3_dmso | 441.0 | 2.812 | 1.886 | S1 | 135->137 (0.54), 133->139 (0.14) |

**UV residuals vs observation** (computed dominant band − observed): pH2 (350 nm): acid_azo +121.3, distal +86.9, acid_hydz +107.1, acid_oketo +80.8, taut_keto +71.2, taut_mono +48.0 nm (wB97X-D3) — **no acid candidate reproduces 350 nm as its dominant band (retained mismatch)**. Weaker acid roots near 350 nm exist: acid_azo S4 347.9 nm (f=0.454), distal S4 349.8 nm (f=0.399), ~5–6× weaker than the dominant bands. pH14 (440 nm): base_di B3LYP −2.1 nm (437.9, f=2.36), base_di w +25.8, base_mono w +17.4, base_keto w −24.0, taut_keto w −18.8 nm.

**Functional cross-check / spatial character**: B3LYP places spurious low-lying CT roots in the anionic/azonium species (base_di S1 697.1 nm f=1.88; base_mono S1 724.0 nm f=0.86; acid_azo S1 707.8 nm f=0.34) that vanish at wB97X-D3 — treated as functional artifacts, not physical bands. The physical visible bands are delocalized π→π* along the azo–phenol arms (HOMO→LUMO dominated: neutral 136→137 w=0.69; base_di 136→137 w=0.58). Fragment Mulliken deltas (`outputs/fragment_charges.json`): base_di −0.27 e per phenol ring, −0.50 e per O arm, −0.12 e azo, −0.09 e core (symmetric donor strengthening → red shift); acid_azo_distal +0.14 e azo, +0.29 e phenol ring A (acceptor strengthening); base_keto −0.77 e localized on the barbiturate core (not the chromophore arms).

## NMR: per-proton shifts and deltas (ppm vs computed TMS, CPCM DMSO)

Convention: δ = σ_TMS − σ, σ_TMS = 31.648 ppm; each mapped nucleus tracked individually; group mean = unweighted average of H45,H46,H55,H56 (comparison convention for the reported signal group). Geometries are the CPCM(water) optima except neutral_dmso_geom (DMSO re-optimized).

| species | H45 | H46 | H55 | H56 | mean | Δmean vs neutral | residual vs observed condition |
|---|---|---|---|---|---|---|---|
| neutral | 7.211 | 7.409 | 7.211 | 7.409 | 7.310 | 0.000 (ref) | +0.510 (vs neutral 6.80) |
| taut_keto | 6.605 | 6.235 | 6.774 | 6.682 | 6.574 | -0.736 | -0.226 (vs neutral 6.80) |
| taut_mono | 6.276 | 6.618 | 7.198 | 7.408 | 6.875 | -0.435 | +0.075 (vs neutral 6.80) |
| acid_azo | 7.208 | 7.414 | 7.320 | 7.515 | 7.364 | +0.054 | +0.414 (vs acid 6.95) |
| acid_azo_distal | 7.418 | 7.209 | 7.426 | 7.576 | 7.407 | +0.097 | +0.457 (vs acid 6.95) |
| acid_hydz | 6.607 | 6.234 | 6.944 | 7.102 | 6.722 | -0.588 | -0.228 (vs acid 6.95) |
| acid_oketo | 7.379 | 7.063 | 6.685 | 6.779 | 6.977 | -0.333 | +0.027 (vs acid 6.95) |
| base_mono | 7.316 | 7.298 | 6.494 | 6.518 | 6.907 | -0.403 | +0.807 (vs base 6.10) |
| base_di | 6.492 | 6.511 | 6.490 | 6.510 | 6.501 | -0.809 | +0.401 (vs base 6.10) |
| base_keto | 6.745 | 6.647 | 6.199 | 6.568 | 6.540 | -0.770 | +0.440 (vs base 6.10) |
| neutral_dmso_geom | 7.211 | 7.409 | 7.211 | 7.409 | 7.310 | +0.000 | +0.510 (vs neutral 6.80) |

**Acid vs neutral (observed +0.15 ppm)**: acid_azo per-proton Δ = −0.003/+0.005/+0.109/+0.106 (mean +0.054); acid_azo_distal +0.207/−0.200/+0.215/+0.167 (mean +0.097). Both azonium sites give the correct small downfield direction; hydz (−0.588) and oketo (−0.333) give the wrong sign. **Base vs neutral (observed −0.70 ppm)**: base_di −0.719/−0.898/−0.721/−0.899 (mean −0.809, symmetric across both arms); base_mono −0.403 mean but asymmetric (arm B H45/H46 ≈ +0.11/−0.11 unchanged, arm A −0.72/−0.89) — inconsistent with one averaged group signal unless fast exchange; base_keto −0.770 mean but asymmetric and core-localized. **Same-inventory tautomers**: taut_keto −0.736 (base-like magnitude, wrong for acid), taut_mono −0.435 (arm-B-only). DMSO re-optimization of neutral changes every focus shift by 0.000 ppm (energy +0.26 kcal/mol) — geometry/solvent relaxation excluded as the explanation.

## Discriminating computation: inventory vs rearrangement

The same-inventory hypothesis was tested by fully computing both azo→hydrazone tautomers (not by drawing resonance forms): (1) energetics — neutral→taut_keto +11.33 and neutral→taut_mono +10.48 kcal/mol (no population driving force at either pH extreme without proton exchange, while azo protonation is −19.6/−21.1 and phenol deprotonation +38.4/+77.3 kcal/mol balanced against H3O+/H2O, i.e. accessible at pH2/pH14 respectively); (2) NMR sign — tautomers shift the focus protons upfield, opposite to the acid observation; (3) optics — tautomer dominant bands (398.0/421.2 nm) are red of neutral (391.0 nm), not blue to 350 nm, and taut_keto's 421.2 nm (w) / 541.1 nm (B3LYP) does not match 440 nm under the functional that matches the base (B3LYP). Conclusion bounded to the alternatives actually computed: the two tautomers, three base forms (mono/bis-phenolate, amidate) and four acid forms (two azonium sites, hydrazonium, O-protonated keto). Other H20 isomers were not enumerated.

## Species assignments (optics + NMR jointly)

- **Neutral (DMSO NMR)**: azo-phenol H20 form — retained on energetics (+10.5/+11.3 kcal/mol tautomer penalty); absolute +0.51 ppm offset acknowledged; taut_mono's closer absolute mean (6.875 vs 6.80) noted honestly but rejected as dominant on energetics.
- **Base (pH14 / base NMR)**: bis-phenolate H18 q−2 — supported (437.9 nm B3LYP match + symmetric −0.81 ppm shift + symmetric fragment charges). Mono-phenolate minority not quantified; amidate rejected.
- **Acid (pH2 / acid NMR)**: net azo-N protonation H21 q+1 — inventory change and NMR direction supported; **site (N34 vs N35) unresolved** (1.46 kcal/mol); **350 nm position unresolved** (dominant computed acid bands 430.8–471.3 nm w / 531–614 nm B3LYP; weak 347.9/349.8 nm roots are candidate alternative assignments but not established).

## Retained mismatches and unresolved items

1. Acid 350 nm vs computed dominant acid bands (+80.8 to +121.3 nm residuals, wB97X-D3) — retained, unresolved.
2. Protonation site N34/N35 (ΔE 1.46 kcal/mol) — unresolved.
3. Absolute NMR offset +0.4–0.5 ppm (method systematic) — retained, not scaled away.
4. base_di wB97X-D3 +25.8 nm vs 440 (B3LYP −2.1 nm) — functional spread retained.
5. No pKa/population calculation; pH speciation inferred, not computed.

## Failed work (all superseded)

8 model-build attempts (API bug; quinoid Kekulé 5-valent ipso carbons — fixed by SINGLE ipso ring bonds + SetNoImplicit + reduced sanitization), 2 TMS NMR attempts (ORCA exit 55, %eprnmr before coordinates — fixed by inline xyz first), 1 merge attempt (JSON str/int keys, KeyError 45 — fixed). Diagnostics: `outputs/execution_jobs/<job_id>/stderr.log`; see failure_report in results.json.

## Key files

- Consolidated evidence: `outputs/final_summary_v2.json` (spectra, shifts, deltas, residuals, balanced energies), `outputs/final_summary.json`, `outputs/fragment_charges.json`.
- Models: `outputs/models_summary.json`, `outputs/extra_models_summary.json`, `outputs/models/*.xyz`, `outputs/extra_models/*.xyz`, optimized geometries `outputs/opt_geoms/*.xyz`.
- Decks: `code/orca_opt/`, `code/orca_props/`, `code/orca_ref/`; programs `code/*.py`.
- Native logs: `outputs/execution_jobs/<job_id>/stdout.log` (job ids listed per record in results.json).

## Resources

Managed job records: 65 jobs total (48 native ORCA engine starts incl. 2 failed TMS attempts; 17 programmable analysis jobs incl. 8 failed model-build attempts and 1 failed merge attempt). wall_seconds is the sum of per-job duration_seconds (jobs ran concurrently within the 48-core/200 GiB envelope, so elapsed wall time is smaller); allocated_core_hours = sum(duration x requested cpu_cores)/3600 from status.json records. Totals: 48 native engine starts; cumulative job time 169490 s; 366.2 allocated core-hours (48-core / 200 GiB / 0 GPU envelope).

