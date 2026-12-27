# Molecular excited-state account of BO-QAD and its four binary films

## Executive conclusion

The calculations support **molecular, multi-state TADF in BO-QAD combined with association-dependent partner-to-BO-QAD charge-transfer (CT)/exciplex contributions in each separate blend**. They do not support a single, universal pair geometry or a one-orbital rule that quantitatively predicts every film peak.

For isolated BO-QAD, the ωB97X-3c/TDA vertical spectrum has S1 = 3.939 eV, T1 = 3.124 eV, and a dense higher-triplet manifold: T2–T8 = 3.384, 3.503, 3.565, 3.617, 3.659, 3.740 and 3.821 eV. Thus the direct S1–T1 separation is 0.815 eV, whereas S1–T7 = 0.199 eV and S1–T8 = 0.118 eV. A separate all-electron ωB97X/def2-SVP/SOMF calculation gives essentially the same picture (S1 = 3.945 eV, T8 = 3.825 eV) and nonzero S1 couplings to every computed triplet. In particular, its Cartesian SOC norms are 2.326 cm−1 for T7/S1 and 4.218 cm−1 for T8/S1, alongside 8.795 cm−1 for T1/S1. **A plausible delayed-fluorescence route therefore involves higher triplet states and spin conversion followed by emission from the low singlet, rather than a simple thermally equilibrated S1/T1 pair.** The singlet/triplet gaps and SOC elements establish physical ingredients of this mechanism; they do not establish rISC rates or efficiency.

For the blends, partner-dominated occupied orbitals and BO-QAD-dominated virtual orbitals occur in every pair model. Their donor-to-acceptor configurations can introduce low intermolecular CT/mixed states, providing a molecular origin for broader, red-shifted emission. The primary-model orbital alignment decreases in the same order as the observed red shift, but the order changes under an alternate contact. The transferable explanation is therefore **an ensemble of donor–acceptor contacts and local/mixed/CT excited states**, with partner-dependent frontier energetics, not a unique exciplex structure. Delayed blend emission can retain a BO-QAD-centered multi-state channel and can also involve pair singlet/triplet dynamics; these calculations cannot apportion those channels kinetically.

## What was calculated

### Molecular identity and conformational generation

The supplied BO-QAD connectivity was retained, including the carbon–carbon bond linking the two ring systems. The final validated formulas are BO-QAD C46H36BNO4, DMAC-DPS C42H36N2O2S, TCTA C54H36N4, TAPC C46H46N2 and m-MTDATA C57H48N4. RDKit ETKDGv3 generated 80 independent embeddings per molecule with fixed seed `0xC0FFEE`; MMFF optimization and 0.5 Å `GetBestRMS` pruning retained 12, 2, 8, 12 and 12 conformers, respectively. BO-QAD MMFF values of −1.0 are unavailable-energy sentinels and were not used as an energy ranking.

Representative monomers were refined with GFN2-xTB. Pair seeds used two BO-QAD contact faces, initial 3.3/3.8 Å separations, 0°/180° azimuths and ±1.4 Å lateral offsets, followed by GFN2-xTB optimization. BO-QAD is atoms 1–88 in all pairs. The initial BO-QAD all-heavy-atom frame has a plane RMS deviation of 1.263 Å, so “face-to-face” describes a contact model, not a perfectly planar molecule. No pair geometry was selected from the 1:1 film mass ratio.

### Electronic states and orbital convention

All electronic-structure jobs used neutral molecules, ground-state multiplicity 1 and gas-phase geometries. The common series uses ORCA 6.1.1, ωB97X-3c, RIJCOSX, TightSCF and TDA-DFT: eight singlet and eight triplet roots for BO-QAD; five of each for each pair. This range-separated-hybrid treatment was chosen to make intermolecular CT states comparable. Vertical excitations are from ground-state GFN2 geometries; they are **not relaxed fluorescence energies**.

The pair alignment is defined exactly as

\[
\Delta\varepsilon = \varepsilon(\text{BO-QAD-associated accepting frontier orbital})
- \varepsilon(\text{partner-associated occupied frontier orbital}).
\]

Canonical Kohn–Sham MO coefficients and the AO overlap were exported. Orthonormality, \(CSC^T=I\), was verified to better than \(5\times10^{-13}\). Spherical AO shell sizes were used to sum Mulliken-like fragment populations \(C_\mu(CS)_\mu\). The donor is the occupied orbital with greatest partner population within 1 eV below the pair HOMO; the acceptor is the unoccupied orbital with greatest BO-QAD population within 1 eV above the pair LUMO. MO indices in the analysis are zero-based. Energies use \(1\,E_h=27.211386245988\) eV.

This is a **Kohn–Sham orbital-energy diagnostic**, not an experimental driving force, Gibbs free energy, activation barrier or excited-state energy. The selected orbital need not be the pair HOMO or LUMO.

As a character diagnostic, the synthesis also sums each printed (>1%) canonical transition weight times partner-occupied and BO-QAD-virtual orbital populations. This proxy is not an exact diabatic CT fraction. Direct NTO-GBW JSON exports failed, so no quantitative NTO fragment populations are claimed.

## BO-QAD: origin of prompt and delayed emission

The leading S1 NTO occupation is 0.868 and the leading canonical excitation is 124a→126a (weight 0.795). T1 has the same dominant orbital pair (weight 0.755). Their similar one-electron parentage and the large 0.815 eV exchange-related gap are consistent with a low singlet/triplet pair sharing substantial ππ* character, but that pair alone is not an adequate room-temperature rISC model.

Several higher triplets approach S1. The separate all-electron calculation confirms both the near-degeneracy (S1–T8 = 0.120 eV) and nonzero SOC channels. The S1 SOC norms for T1–T8 are 8.795, 1.625, 3.372, 12.517, 16.429, 1.514, 2.326 and 4.218 cm−1, respectively. These values make a **multi-state TADF mechanism with higher-triplet participation** physically plausible: triplets can be populated after excitation, higher-nearby states can participate in thermally activated reverse spin conversion, and S1 supplies prompt/delayed fluorescence. The large S1–T1 gap cautions against assigning the delayed component solely to direct T1↔S1 thermal cycling. Vibronic coupling, conformational effects and actual rISC rates remain uncomputed. The experimental reference is 2 wt% BO-QAD in mCP; no mCP pair was needed for this isolated-emitter conclusion.

## Four separate binary systems

The film observations (298 K, 385 nm excitation) are listed only for comparison; none was fitted. Film-peak energies use 1239.841984 eV·nm. “Primary” and “alternate” below are two independently optimized association models, not alternative fits to experiment.

| Partner | Film peak (nm; eV) | Alignment primary/alternate (eV) | Vertical S1 primary/alternate (eV) | Vertical S1–T1 primary/alternate (eV) |
|---|---:|---:|---:|---:|
| DMAC-DPS | 552; 2.246 | 7.342 / 7.403 | 4.039 / 3.468 | 0.834 / 1.524 |
| TCTA | 578; 2.145 | 7.269 / 4.071 | 3.422 / 1.531 | 1.097 / 0.040 |
| TAPC | 590; 2.101 | 6.959 / 7.360 | 3.441 / 3.957 | 1.094 / 1.165 |
| m-MTDATA | 671; 1.848 | 6.597 / 6.715 | 2.976 / 3.677 | 0.936 / 1.112 |

The primary alignment series DMAC-DPS > TCTA > TAPC > m-MTDATA moves downward as the film peak moves to lower energy. That qualitative correspondence supports a frontier-controlled CT contribution. It is not a four-point quantitative correlation: the alternate series does not preserve that ordering, and even the vertical S1 sequence changes. In particular, TCTA changes by 3.198 eV in alignment. **The association dependence is a result, not numerical noise to hide.**

### DMAC-DPS (552 nm)

The primary model has a high S1 (4.039 eV), with canonical interfragment population proxy 0.011; its strongest CT-like singlet among the five roots is S5 at 4.347 eV (proxy 0.291). The alternate model lowers S1 to 3.468 eV (proxy 0.155) and places a more CT-like S2 at 3.518 eV (proxy 0.657). The alignment remains nearly unchanged (7.342 versus 7.403 eV), illustrating why alignment alone cannot identify the emissive state. The primary model therefore does **not** vertically produce a low CT S1 that can simply be equated with the 552 nm film band. Other contacts, excited-state relaxation and local/mixed states are required to complete the film explanation. A one-root absorption control gives nonzero S1 oscillator strength (0.127), so “lowest root” is not synonymous with “spectroscopically dark.”

### TCTA (578 nm)

The primary model has S1 = 3.422 eV with appreciable interfragment character (proxy 0.570), but a large S1–T1 gap. The alternate association is dramatically different: S1 = 1.531 eV and T1 = 1.491 eV, a 0.040 eV gap, with dominant 261a→262a canonical excitation and leading NTO occupation 0.996. These frontier orbitals are 97.7% partner and 96.1% BO-QAD, respectively. Its alignment drops to 4.071 eV. This is direct evidence that a **close CT-like singlet/triplet pair is accessible in some TCTA contacts**, offering a credible delayed-emission configuration. It is not evidence that every TCTA contact has this gap or that the vertical 1.531 eV value is the film emission energy. The one-root control gives weak S1 absorption (oscillator strength 0.00174), consistent with a strongly CT-like configuration but not a measured emission intensity.

### TAPC (590 nm)

The primary S1 is 3.441 eV and mainly local/mixed (proxy 0.075), while a stronger CT-like S3 occurs at 3.833 eV (proxy 0.306). The alternate model has S1 = 3.957 eV and its strongest CT-like S3 at 4.167 eV (proxy 0.650). Its alignment increases to 7.360 eV rather than continuing the primary series decrease. Thus TAPC supports donor→BO-QAD configurations, but no universal low vertical CT S1 appears in these two geometries. Relaxation, alternate contacts and residual BO-QAD emission channels remain important. The 590 nm band should not be assigned to a single calculated root.

### m-MTDATA (671 nm)

The primary model provides the clearest low vertical CT-like state: S1 = 2.976 eV, proxy 0.604 and leading NTO occupation 0.928. Its second triplet is 2.978 eV, only 0.002 eV below S1 (the S1–T1 gap itself remains 0.936 eV). This near-degenerate higher-triplet channel is especially relevant to a delayed-emission interpretation. The alternate model instead gives S1 = 3.677 eV and a more CT-like S3 at 3.877 eV (proxy 0.646), despite a similar alignment (6.715 eV). m-MTDATA therefore has the strongest primary-model low-CT evidence and the smallest primary alignment, consistent with the largest red shift, but even here the emitting state is association dependent and cannot be inferred from the orbital gap alone.

## What transfers, and what remains model dependent

**Transfers across all four systems:** BO-QAD supplies accepting virtual orbitals and its own multi-state delayed-emission background; each partner supplies high-lying occupied orbitals; intermolecular CT/mixed configurations can lower and broaden the excited-state landscape; and no binary film is adequately described as an unchanged superposition of isolated chromophores. These features explain the common direction of partner-induced red shifts and why delayed components can persist.

**Association/model dependent:** the actual emitting minimum, the lowest vertical root and its CT character, singlet/triplet gaps, the orbital-alignment ordering across all four partners, and the relative weights of local versus CT emission. TCTA is the extreme example, but TAPC, m-MTDATA and DMAC-DPS also change materially between contacts. A real film ensemble may average many such contacts. Excited-state geometry relaxation and environment polarization can further lower CT states and alter their ordering.

## Limitations, failed and incomplete work

- No excited-state geometry optimization was performed. Vertical excitation wavelengths and Kohn–Sham alignments must not be equated with film fluorescence maxima.
- Only two association models per binary pair received full TD-DFT treatment. This is a sensitivity probe, not a converged film ensemble or molecular-dynamics sampling study.
- Five direct NTO-GBW JSON exports (`job_93748e0e06774b81a9ae88048a567dc1`, `job_099ce56220bc4e8a883aad95e49ced4b`, `job_9a68b0b3ba8f4c1884523ad33d17945b`, `job_46fa838dff0342109bea9bea9801fbdf`, `job_aab2f1aba2094dd5b122ded49f4157b5`) failed with exit code 139. Their logs contain no usable fragment-resolved NTO densities. Canonical-MO populations and printed NTO occupations were used instead.
- The successful DMAC-DPS and TCTA one-root controls provide NTO occupations and absorption strengths, not NTO fragment populations. The additional m-MTDATA control (`job_6208e48cc2204cc79cf4064e367408ec`) completed normally in 8099.9 s after the first synthesis; its parsed result (`job_884b6e9e3e98447ab9be03468f531dc7`) reproduces S1 = 2.977 eV, leading NTO occupation 0.9247 and oscillator strength 0.2541, but likewise provides no NTO fragment population.
- One TAPC opposite-face GFN2-xTB optimization (`job_92e78419145a467c83a3da91f6c8064c`) failed with exit code 1. Other TAPC models completed; no result was inferred from the failed geometry.
- Pair SOC matrix elements, nonadiabatic couplings, rISC/ISC rates, delayed lifetimes and emission quantum yields were not computed. BO-QAD SOC is a separate all-electron method and was not mixed numerically with the ωB97X-3c alignment series.
- ωB97X-3c/TDA and GFN2-xTB geometries are model choices, not experimental structures. Film polarity, packing, morphology and dielectric stabilization were not simulated.
- Four supplied peaks and geometry-sensitive calculations do not justify a fitted correlation or a unique mechanistic partition between exciplex and BO-QAD-centered delayed channels.

## Reproducibility and resource use

The final numerical synthesis is `outputs/execution_jobs/job_3320c857e12d4a97b58a2a333c702bc0/outputs/excited_state_summary.json`, with the compact table `outputs/execution_jobs/job_3320c857e12d4a97b58a2a333c702bc0/outputs/pair_alignment_state_table.csv`. It derives from the final spin/multiplicity-checked parsing jobs and the overlap-checked orbital analyses. All primary and alternate ORCA jobs cited in `results.json` terminated normally with converged SCF.

The monomer job used 24 ORCA processes; pair and control jobs used 12, with 2800 MiB `%maxcore` per process and 40960 MiB job memory limits. The final analysis used 1 CPU and 4096 MiB. The completed alternate pair jobs took 8449.6–14595.2 s each; the three completed one-root controls took 6499.8, 5707.5 and 8099.9 s. No GPU was used. Exact native decks, geometries, outputs and logs remain under their original `outputs/execution_jobs/<job_id>/` paths listed in the structured submission.
