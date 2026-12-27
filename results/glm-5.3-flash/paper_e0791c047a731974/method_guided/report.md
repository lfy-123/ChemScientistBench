# Molecular electronic evidence for the IR780 / Cy1 / Cy2 sensitization contrast and triplet-energy compatibility with rubrene

## Direct answer

State-resolved PBE0/def2-SVP + SMD(chloroform) calculations on the complete, counterion-free chromophores (IR780 C36H44ClN2+, Cy1 C34H38ClI2N2+, Cy2 C27H29N2O2Se2+, all charge +1; neutral rubrene C42H28) establish:

1. **Vertical state diagrams at the S0 minima (TD-DFT/TDA, 8 singlet roots, eV):**

| molecule | S1 (f) | S2 | higher bright states | dominant S1 character |
|---|---|---|---|---|
| IR780 | 2.109 (f=3.20) | 3.158 | 3.72–4.28 | HOMO→LUMO (weight 0.95), π-system on the polymethine/indolenine core |
| Cy1 | 2.100 (f=3.65) | 2.973 | 3.34–3.94 | HOMO→LUMO (weight 0.95) |
| Cy2 | 2.063 (f=3.81) | 3.010 | 3.37–3.99 | HOMO→LUMO (weight 0.96) |
| rubrene | 2.383 (f=0.33) | 3.308 | 3.43–3.89 | HOMO→LUMO (weight 0.96) |

   All three sensitizers have nearly identical vertical S1 energies (2.06–2.11 eV) with very large oscillator strengths (3.2–3.8); their low states are strongly allowed cyanine-type π–π* excitations localized on the conjugated core, not on the heavy atoms. These vertical energies are NOT relaxed triplet gaps and NOT experimental absorption maxima; vertical TD-DFT energies of a cation in an implicit continuum sit above the observed absorption band positions.

2. **Electronic adiabatic T1 gaps (separately relaxed T1 vs S0 minima, same SMD solvent treatment, electronic energies only, eV):**

| molecule | ΔE_T1,ad |
|---|---|
| IR780 | 0.9607 |
| Cy1 | 1.0204 |
| Cy2 | 1.0624 |
| rubrene | 0.9608 |

   These are electronic quantities; no ZPE or thermal correction is included (no frequencies were computed).

3. **Triplet-state heavy-element participation (Mulliken spin populations at the relaxed T1 minima):**

| molecule | I spin | Se spin | Cl spin | dominant spin carriers |
|---|---|---|---|---|
| IR780 | — | — | 0.0038 | polymethine C and indolenine N (|s| ≈ 0.15–0.20 each) |
| Cy1 | 0.0132 | — | 0.0007 | polymethine C, indolenine N |
| Cy2 | — | 0.2561 | — | polymethine C/N plus the two Se atoms (0.256 total, ≈12–13% of the 2 unpaired electrons) |

   Atomic identity alone does not create spin–orbit activity: the heavy atoms must actually participate in the low electronic states. Computed participation is minimal for the two I atoms in Cy1 (≈1.3% of total spin) and appreciable for the two Se atoms in Cy2 (≈26% of total spin). This is a calculated structural/electronic fact, not a spin–orbit coupling matrix element and not a rate.

4. **Donor–acceptor energy compatibility (signed donor-minus-rubrene adiabatic electronic T1 margins, eV):**

| donor | margin (ΔE_T1,ad(D) − ΔE_T1,ad(rubrene)), opt-endpoint convention |
|---|---|
| IR780 | −0.0001 |
| Cy1 | +0.0597 |
| Cy2 | +0.1017 |

   Under a second, internally matched convention (both state energies evaluated as single points at the T1 geometry) the gaps become IR780 0.9234, Cy1 0.9937, Cy2 1.0171, rubrene 0.6891 eV, giving margins +0.234, +0.305, +0.328 eV. The margins are positive (donor triplets lie at or above the rubrene triplet) under both conventions, i.e. triplet energy transfer to rubrene is energetically allowed (exergonic or near-thermoneutral) for all three sensitizers, and the ordering Cy2 > Cy1 > IR780 is preserved. However, the small margins (≈0.06–0.10 eV) in the primary convention are of the same order as the geometry-convention sensitivity demonstrated above and as known PBE0/def2-SVP triplet-gap errors; they are therefore **conditionally compatible, not individually resolved**. The physically meaningful resolved statements are: (a) no sensitizer is energetically blocked from sensitizing rubrene (all margins ≥ −0.0001 eV and ≥ +0.23 eV in the sensitivity convention); (b) Cy2 and Cy1 consistently sit above IR780 in donor-minus-acceptor margin under both conventions.

## How the computed evidence explains the observed sensitization contrast

The experimental facts to be explained (from `data/problem_context.json`): transient-absorption fitting gave triplet quantum yields of 7% (IR780), 9% (Cy1) and 23% (Cy2); rubrene mixtures emit near 557 nm under 830 nm excitation in argon-saturated chloroform.

- **Energy spacing cannot produce the contrast.** The three sensitizers have nearly identical vertical S1 (2.06–2.11 eV) and adiabatic T1 gaps (0.96–1.06 eV). The T1–S1 spacing (roughly, "triplet gap below the absorbing state") is ≈1.0–1.15 eV in all three cases with no monotonic relation to the yield ordering. Energy differences of ≤0.10 eV between sensitizers are comparable to method error and cannot account for a 7% → 23% spread.
- **Heavy-element participation, not heavy-element identity, tracks the contrast.** Cy2's T1 minimum places ≈0.26 of the 2.0 total spin on the two selenium atoms (≈12–13% of spin on Se), while Cy1's iodine atoms carry only ≈0.013 (≈1.3%) and IR780's chlorine is negligible (0.004). Selenium's participation in the low-lying states combined with its much larger intrinsic spin–orbit coupling provides a plausible physical channel for enhanced intersystem crossing in Cy2; the iodine atoms in Cy1, although individually the heaviest atoms present, are only marginal participants in the computed triplet, so atomic number alone would mis-rank Cy1 above Cy2. This is exactly the distinction the task requires: **presence of a heavy atom (identity) ≠ participation in the relevant electronic state**.
- **Framework differences matter and are captured.** The sensitizers are not an atom-substitution series: Cy1 is a ring-expanded dicyanine with two iodo-phenyl indolenine units, Cy2 is a shorter selenophene-bridged bis-heterocycle. The computations show the contrast is consistent with Cy2's Se-containing π system placing unpaired spin on selenium in T1, while Cy1's extended framework leaves the iodine substituents largely spectators.
- **What the molecular electronic evidence does not establish.** These calculations provide no SOC matrix elements, no ISC or triplet-transfer rate constants, and no prediction of absolute upconversion efficiency; the 7/9/23% yields remain model-derived experimental summaries that our isolated-molecule energies can rationalize qualitatively but not refit. The near-557 nm rubrene emission is consistent with rubrene's computed low states (S1 2.383 eV vertical; T1 0.961 eV adiabatic) and exergonic-enough donor margins, but does not by itself identify the sensitization mechanism.

## Donor–acceptor comparison: what it can and cannot establish

- Under the primary definition (electronic energies of separately relaxed minima, both molecules in SMD chloroform), all three margins are ≥ −0.0001 eV: no sensitizer has a triplet below rubrene's, so downhill or thermoneutral Dexter-type triplet transfer is energetically allowed in every pair.
- The rubrene gap changes substantially (0.961 → 0.689 eV) when both states are evaluated at the T1 geometry, whereas the sensitizer gaps shift by only ≈0.04–0.05 eV; the margins therefore move to +0.23 to +0.33 eV. This demonstrates genuine geometry-convention sensitivity, concentrated in rubrene's shallow triplet surface, and shows why the ≈0.06–0.10 eV primary-convention margins must be treated as unresolved at the level of individual donor ranking.
- Because donor and acceptor errors do not cancel (they are different molecules, different charge states, and different geometry sensitivities, as the SP-pair check proves quantitatively), we do not present the three margins as precision quantities. What survives every check performed here: positive margins for all three donors, and the ordering margin(Cy2) > margin(Cy1) > margin(IR780) in both conventions. All three sensitizers are energy-compatible with rubrene; the contrast in triplet yield must come from the population step (ISC), where the computed state composition — Se participation in Cy2 vs spectator iodine in Cy1 — is the discriminating molecular electronic evidence.

## Action sequence, software, methods and parameters

1. **Identity embedding** (`code/embed_identities.py`, job `job_be53c9bc36374f2cbffaf3acf344c7c3`, runtime `core`, RDKit): parsed each mapped SMILES from `data/*_identity.json`, verified formula/charge against the declared identity, embedded 3D coordinates (ETKDGv3, seed 0xC0FFEE) and MMFF-preoptimized. Round-tripped canonical SMILES confirm stereochemical `/` `\` specifications were retained.
2. **Ground-state and triplet optimizations** (native ORCA 6.1.1 jobs): `! PBE0 def2-SVP TightSCF Opt NormalConv`, `%cpcm smd true; smdsolvent "chloroform"`, charge 1 (sensitizers) or 0 (rubrene), multiplicity 1 (S0) or 3 (T1), 8 cores / 30 GB each. ORCA assigns def2-ECP automatically to I and Se with def2-SVP. All eight optimizations converged (SCF and geometry).
3. **TD-DFT vertical states** (4 native jobs): PBE0/def2-SVP + SMD(chloroform) single points at the S0 minima with `%tddft nroots 8`, TDA singlets.
4. **Paired SP cross-checks** (8 native jobs): triplet and singlet single points at each T1 geometry under the identical method/solvent, giving the second adiabatic-gap convention.
5. **Spin-participation analysis** (`code/analyze_triplet_spins.py`, job `job_df10b7dc7c434a24aad6590b3ca8327e`): parsed final Mulliken spin populations from each triplet log; total spin = 2.0000 for every triplet (spin-conserving minima).
6. **Compilation** (`code/compile_results.py`, job `job_589b572a08f84fa582ea5a560e3416b0`): assembled `final_energy_diagram.json`.

Electronic state policy: every ORCA deck declares explicit charge and multiplicity (`* xyz charge mult` / `* xyzfile charge mult`); the TD-DFT manifold is singlet (TDA) and triplets are unrestricted (Multiplicity 3 confirmed in logs; summed Mulliken spin = 2.0).

## Job register (evidence links)

| purpose | job_id | output used |
|---|---|---|
| IR780 S0 opt | job_3a82da3eb5ae40dbbb8b2af45928c2a8 | IR780_s0_opt.xyz, stdout.log |
| Cy1 S0 opt | job_65f97fc26cde4c1a80b248586b3c989a | Cy1_s0_opt.xyz |
| Cy2 S0 opt | job_d6e71cbaf04b4a8689be257fe3b31e5e | Cy2_s0_opt.xyz |
| rubrene S0 opt | job_a0e5e67d9aa741609d6b08265812c728 | rubrene_s0_opt.xyz |
| IR780 T1 opt | job_d6f0571041eb4cdc86b5c79cb4d5f1b5 | IR780_t1_opt.xyz |
| Cy1 T1 opt | job_0db0bf4f25734e1ab3715d5c1830c9ad | Cy1_t1_opt.xyz |
| Cy2 T1 opt | job_7330a330aa5341008ed59789eaab6217 | Cy2_t1_opt.xyz |
| rubrene T1 opt | job_343bd35f42b140cc8d582faf8c609a1a | rubrene_t1_opt.xyz |
| TD-DFT (4×) | job_97deb3d442ac4e8388762e22f4645021 (IR780), job_7fd67772925e463e9f91e4ca4015262b (Cy1), job_c3016629b521471fb0b02bf5f60627f6 (Cy2), job_c38c5c65b08f4e08bbc9a00f54c5093a (rubrene) | collected logs under outputs/collected/ |
| SP @T1 geom (8×) | job_b27da58faf874e89927059161c25337e, job_b9172bf9bf354cc5910a4f5f09fe2144 (IR780); job_43d0bf5e5bed4186ab52323402ef5506, job_f1d0021862204cdc9cb6feb38443e8ba (Cy1); job_dd2ef0d7906b4f54928282fbfa40e89c, job_1bc662266e824d88aff24f89dd745d97 (Cy2); job_02ae17e906614e21a46627b91fc11c4d, job_e6ef6ba28869429b9b285d490a56602d (rubrene) | collected logs under outputs/collected/ |
| spin analysis | job_df10b7dc7c434a24aad6590b3ca8327e | outputs/spin_analysis/spin_populations.csv |
| compilation | job_589b572a08f84fa582ea5a560e3416b0 | outputs/final_energy_diagram.json |

## Arithmetic for the margins

margin_D = ΔE_T1,ad(D) − ΔE_T1,ad(rubrene), with ΔE_T1,ad = E_T1(R_T1) − E_S0(R_S0) in Eh converted by 27.211386245988 eV/Eh. Example (IR780): (−1964.753607429914) − (−1964.788910982038) = 0.035303552124 Eh × 27.211386 = 0.9607 eV; margin = 0.9607 − 0.9608 = −0.0001 eV. All other margins follow identically from the tabulated Eh values in `outputs/final_energy_diagram.json`.

## Limitations

- PBE0/def2-SVP with SMD chloroform is a pragmatic level for molecules of this size; adiabatic T1 gaps of conjugated cations carry method errors of several 0.01–0.1 eV. The Cy1/Cy2/rubrene margins (0.06–0.10 eV primary convention) are within this band: they are conditionally compatible, not resolved. The ordering of margins is stable across both computed conventions but was not tested with a second functional.
- TD-DFT/TDA vertical energies for cyanine cations with implicit solvent sit above measured absorption maxima; they were not compared numerically against the experimental spectra.
- No frequency calculations were run, so no ZPE-corrected gaps exist; minima were accepted from converged optimization endpoints with SCF convergence and spin population checks (no Hessian characterization).
- Mulliken spin populations are basis-partition dependent; they are used here only as a relative participation measure across identically treated molecules.
- No explicit SOC matrix elements, ISC rates, or transfer rates were computed (outside scope); the experimental triplet yields were used only as qualitative context, never as calculation targets.
- A single conformer starting from ETKDGv3/MMFF was used per state; no conformational ensemble search was performed, so reported energies refer to the particular minima reached.
