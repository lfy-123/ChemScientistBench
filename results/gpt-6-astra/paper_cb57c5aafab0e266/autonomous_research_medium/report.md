# Probe P: distinct chemistry, state-specific electronic coupling

Bisulfite, peroxide and viscosity can be understood within a common **electronic-coupling framework**, but they do not share one demonstrated PET/ICT “off switch.” Bisulfite addition interrupts the conjugated linker. Peroxide can oxidize the para-boronate trigger and release the N-benzyl group, changing a quinolinium acceptor into neutral quinoline. Increased viscosity acts on the intact molecule: restricted rotation can limit access to electronically decoupled conformations. The calculations support these endpoint and static photophysical accounts, while showing that local/polarized chromophore excitations and charge-transfer states coexist.

With one fixed definition of the main absorption band—maximum of an energy-broadened Gaussian envelope, FWHM **0.20 eV**, restricted to **400–750 nm**—full CAM-B3LYP gives **569.5 nm for P**, **466.1 nm for the dealkylated quinoline Q**, and **453.5 nm for the bisulfite adduct B**. B has a much stronger **370.5 nm** transition outside this window. These are calculated **absorption** properties, not the supplied red/orange/green fluorescence wavelengths. Absolute band positions, especially product separation and charge-transfer-state ordering, are method-sensitive.

## Chemical species and conditions

The supplied atom maps were retained. The starting graph has the specified tricyclic core, triphenylamine-containing substituent, **E C34=C35 linker**, N39-benzyl quinolinium, and para-B(pin) trigger. The original salt contains Br−; the calculated dye is P+, not a neutralized quinolinium graph. All molecular calculations used singlet states.

| Model | Chemical change relative to P | Calculated molecular charge | Formula, without spectator ions |
|---|---|---:|---|
| P | Intact graph | +1 | C55H50BN2O3+ |
| B | C34–S bond to SO3−; C34=C35 becomes single; C35 gains H | 0, zwitterionic | C55H51BN2O6S |
| Phenol intermediate | C44–B(pin) replaced by C44–OH; N39 remains benzylated | +1 | C49H39N2O2+ |
| Q | N39–C40 cleaved; para-hydroxybenzyl unit removed; quinoline N neutral | 0 | C42H32N2O |
| P90 | Intact P with the A4–C15 donor bond constrained to an orthogonal conformation | +1 | Same as P |

Bisulfite is represented by net addition across the electrophilic styryl linker: **P+ + HSO3− → B**. The selected C34 sulfur-attachment site is the beta carbon relative to the quinolinium acceptor. At pH 7.4 the attached sulfonic acid group is represented as sulfonate; the quaternary N remains +1. The addition consumes the E double bond; it is not an accidental E/Z isomerization. All unreacted conjugated linkers remain E.

For peroxide, the chemically motivated account is arylboronate oxidation followed by para-hydroxybenzyl self-immolation. A balanced chemical bookkeeping expression for the oxidation is **Ar–B(pin) + H2O2 + 2 H2O → Ar–OH + B(OH)3 + pinacol**. Subsequent release can be written **phenol cation → Q + para-quinone methide + H+**. These expressions specify the proposed chemistry; no reaction energies or kinetic pathways were calculated. The phenol intermediate was explicitly tested rather than assumed to be the optical endpoint. Neutral Q is a reasonable weak-heteroaromatic-base model at pH 7.4, but its mixed-solvent pKa and protonated fraction were not determined. No combined bisulfite/peroxide reaction was investigated.

The observations concern 50 μmol/L probe in pH 7.4 PBS/50% DMSO for analytes, and pH 7.4 PBS/glycerol for viscosity. **CPCM water** was used consistently as a polar reference for all comparisons. It does not reproduce those mixtures quantitatively. Bromide was omitted from the quantum region as a dissociated spectator in dilute polar solution; this avoids an arbitrary contact ion pair and counterion-to-dye excitations. Specific ion pairing, hydrogen bonding, buffer ions, external-heavy-atom quenching and aggregation remain outside the model. Temperature was not supplied experimentally; none is assigned to these vertical electronic calculations.

Mapped product graphs and charge/formula checks are in [species metadata](../outputs/execution_jobs/job_ab225eba1fca499cab868bdcc4e68328/outputs/species.json).

## Calculations and structural evidence

The dependency-ordered [research plan](research_plan.md) separated graph/conformer screening, geometry refinement, electronic validation and final analysis. Scientific work used the Chemistry MCP managed programmable and native layers throughout.

1. RDKit 2025.09.5 generated eight ETKDGv3 conformers per species, seed 81289, followed by UFF relaxation up to 1500 iterations. The lowest UFF-energy candidate supplied a starting geometry; this is not a thermodynamic ensemble.
2. ORCA 6.1.1 optimized P, B, phenol and Q with **r2SCAN-3c, TightSCF, CPCM(water)**. A separate constrained optimization fixed the mapped 3–4–15–16 torsion at 90°. All five optimizations converged. No frequency calculation was requested, so these are converged geometries rather than Hessian-certified minima; P90 is constrained, not a located transition state.
3. Matched **CAM-B3LYP/def2-SVP/def2-J RIJCOSX TDA** calculations retained 30 singlet excitations for each structure. Full TD-DFT controls used **B3LYP**, 30 states, for P/B/Q/P90 and **CAM-B3LYP**, 15 states for P and 20 for B/Q. Response tolerances were 10−7 Eh in energy and 10−6 in residual, with up to 150 iterations. Every final excitation job terminated normally. The complete native decks and output logs remain in their managed job directories.
4. Native natural transition orbitals (NTOs) and paired weights were exported using `orca_2json`; managed NumPy analysis checked orbital normalization and calculated symmetric Löwdin atom/fragment populations. Nineteen states were characterized across the TDA and B3LYP sets. Managed analysis also generated the common envelopes, coverage checks, tables and figure.

The [structural audit](../outputs/execution_jobs/job_04610a39239f49ddbe385a1f0dadd10d/outputs/structure_audit.json) checked atom identities/counts, charge, mapped bond distances, torsions and optimization termination. No anomalous existing bond lengths were flagged.

| Structural quantity | P | B | Phenol | Q | P90 |
|---|---:|---:|---:|---:|---:|
| C34–C35, Å | 1.3800 | 1.5565 | 1.3799 | 1.3647 | 1.3783 |
| C11–C34, Å | 1.4075 | 1.4957 | 1.4078 | 1.4257 | 1.4092 |
| C35–C36, Å | 1.4202 | 1.4958 | 1.4204 | 1.4464 | 1.4220 |
| A4–C15, Å | 1.4693 | 1.4739 | 1.4709 | 1.4718 | 1.4867 |

B forms a **1.8860 Å C34–S bond**. Its saturated linker and adjacent single-bond lengths support loss of the parent’s extended conjugation. Q retains an E linker but shows more localized bond alternation, consistent with reduced acceptor strength. Phenol retains almost exactly the parent linker geometry, indicating that remote trigger oxidation alone does not reconstruct the chromophore.

P’s core–donor torsion is −148.66°, about 31° from coplanarity. P90 reaches 90.0000° while retaining a trans linker (−178.18° versus −177.74° in P). Its A4–C15 bond lengthens. The isostoichiometric electronic-energy comparison is:

**[−2485.457024974902 − (−2485.464050521353)] Eh × 627.509474 kcal mol−1 Eh−1 = +4.4086 kcal/mol.**

This is the constrained conformation’s energy penalty, not a torsional barrier, free energy, viscosity-dependent population or rate. Absolute energies of differently composed chemical products were not subtracted to invent reaction energetics.

## Absorption bands, weak states and model sensitivity

For every spectrum, the envelope is

**A(E) = Σᵢ fᵢ exp[−(E−Eᵢ)²/(2σ²)] / (σ√(2π)), with σ = 0.20/[2√(2 ln 2)] eV.**

The maximum is found only for energies corresponding to 400–750 nm, then converted using λ = 1239.841984/E. Oscillator strengths are the length-gauge electric-dipole values. All calculated states contribute, including tails from outside the visible window; there is no wavelength-density Jacobian. Widths 0.10 and 0.30 eV test the definition’s sensitivity. The plotted ultraviolet region contains the computed states, not an assertion of a complete ultraviolet spectrum.

| Species | Full CAM-B3LYP main band, nm | Full B3LYP main band, nm | CAM-B3LYP/TDA main band, nm |
|---|---:|---:|---:|
| P | **569.5** | **560.2** | 536.6 |
| Q, peroxide endpoint | **466.1** | **542.6** | 443.6 |
| B, bisulfite endpoint | **453.5** | **433.5** | 451.4 |
| Phenol intermediate | — | — | 535.1 |
| P90 | — | 575.9 | 512.0 |

The full-response calculations agree on **B < Q < P in wavelength** at the specified width. P’s longest main absorption is the most robust ordering result. The product separation is substantially less secure: TDA reverses B/Q by about 8 nm, and their relative intensities differ strongly. This is computational method sensitivity, not a calibrated error bar.

Important individual states must be retained separately:

| Calculation/species | State | Energy, eV | Wavelength, nm | f | Role |
|---|---:|---:|---:|---:|---|
| Full CAM / P | S1 | 2.176945 | 569.5 | 1.44753 | Main visible transition |
| Full CAM / Q | S1 | 2.659937 | 466.1 | 1.24193 | Main visible transition |
| Full CAM / B | S1 | 2.734199 | 453.5 | 0.05917 | Weak visible transition |
| Full CAM / B | S2 | 3.346748 | 370.5 | 0.87527 | Stronger, outside visible window |
| Full B3LYP / P | S1 | 1.807474 | 686.0 | 0.60915 | Lower state, not main band |
| Full B3LYP / P | S2 | 2.213161 | 560.2 | 0.85068 | Main-band contributor |
| Full B3LYP / B | S1 | 1.689089 | 734.0 | 0.04060 | Weak low-energy state |
| Full B3LYP / B | S2 | 2.180214 | 568.7 | 0.00755 | Additional weak state |
| Full B3LYP / B | S3 | 2.859728 | 433.6 | 0.75704 | Main-band contributor |

For full CAM/B, broadening to 0.30 eV makes the **visible maximum lie at the 400 nm boundary**, from the tail of the stronger ultraviolet band. It is then a window-edge maximum, not a new 400 nm excitation. No such boundary effect occurs at the specified 0.20 eV width. The highest calculated energies are 4.917, 5.186 and 5.630 eV for full CAM P/B/Q, and 4.424, 4.268 and 4.718 eV for B3LYP P/B/Q. Thus all sets cover the 3.100 eV short-wavelength boundary with ample margin. Complete weak and strong states are retained in the [spectral analysis](../outputs/execution_jobs/job_a5721293cd5a4fabb820c5e613761b72/outputs/spectra_summary.json) and its CSV files.

![Identically broadened calculated absorption envelopes](../outputs/execution_jobs/job_a5721293cd5a4fabb820c5e613761b72/outputs/spectra/spectra.png)

## Spatial electronic character and the scope of a common explanation

The fragment definitions use maps 15–33 for the triphenylamine-containing donor, 1–14 for the fused core, 34–35 for the linker, 36–39 and 56–61 for quinoline/quinolinium, with separate benzyl-trigger and sulfonate fragments. Hydrogen populations follow their nearest heavy atom. The table reports normalized NTO-pair-weighted populations and atom-population centroid separation, **not transferred charge per excitation or a PET rate**.

| Model/state | Donor hole fraction | Core hole fraction | Quinoline electron fraction | Centroid separation, Å | Interpretation |
|---|---:|---:|---:|---:|---|
| CAM-TDA P S1, bright | 0.079 | 0.566 | 0.408 | 1.24 | Polarized core–linker–acceptor excitation |
| CAM-TDA P S2, UV | 0.784 | 0.144 | 0.365 | 7.14 | Donor-to-chromophore transfer |
| CAM-TDA Q S1, bright | 0.072 | 0.641 | 0.282 | 0.75 | More local chromophore excitation |
| CAM-TDA B S1, weak visible | 0.036 | 0.876 | 0.927 | 4.34 | Core-to-quinolinium transfer survives saturation |
| CAM-TDA B S2, strong UV | 0.198 | 0.749 | 0.021 | 0.65 | Core-dominated local excitation |
| B3LYP P S1 | 0.676 | 0.220 | 0.425 | 6.75 | Lower donor-transfer state |
| B3LYP P S2, main | 0.284 | 0.431 | 0.452 | 3.02 | Mixed polarized/transfer character |
| B3LYP Q S1, main | 0.269 | 0.508 | 0.321 | 2.31 | Mixed chromophore state, less donor-separated |
| B3LYP B S1, weak | 0.146 | 0.784 | 0.923 | 5.12 | Core-to-quinolinium transfer |
| B3LYP B S2, weak | 0.804 | 0.177 | 0.924 | 10.23 | Long-range donor-to-quinolinium transfer |
| B3LYP B S3, main | 0.306 | 0.632 | 0.120 | 1.10 | Mainly core-local bright state |
| B3LYP P90 S1, weak | 0.989 | 0.011 | 0.453 | 10.16 | Strongly separated donor-transfer state |
| B3LYP P90 S2, bright | 0.008 | 0.611 | 0.481 | 1.43 | Separate bright chromophore state |

The [full character table](../outputs/execution_jobs/job_d15c5d5998d746559d1489a7eae9ae37/outputs/characters.csv) includes the other analyzed states and populations. CAM-TDA retained printed-pair weights are about 0.988–1.000; all analyzed orbitals passed overlap-metric normalization checks. Full-response ORCA pseudo-density weights can sum above one and were normalized over printed pairs before spatial comparison. They must not be interpreted as retained probability percentages. Native paired weights were used rather than the inconsistent occupation sequence in exported NTO JSON; original logs, NTO files, coefficients and overlap matrices remain auditable through the job manifests. These descriptors depend on orbital population partitioning and are not real-space density integrals.

Three conclusions follow.

**Bisulfite changes the chromophore rather than simply removing all charge transfer.** Saturation suppresses the extended bright parent transition and leaves a shorter, core-centered bright excitation. That is consistent with a higher-energy green channel relative to the parent’s red channel. Nevertheless, weak core-to-quinolinium and donor-transfer states remain. In B3LYP they even lie below the bright local state. Consequently, a green emission assignment cannot be proved by calling the bright absorption state S1, or by asserting that PET is universally blocked. Relaxation/state reordering and the identity of the emitting state were not calculated.

**Peroxide requires more than remote trigger oxidation in this account.** Phenol has nearly identical linker lengths, a 535.1 nm TDA band versus P’s 536.6 nm, and essentially the same S1 fragment populations. Q is different because N-dealkylation removes permanent quaternization and reduces acceptor strength without saturating the linker. This explains why its optical response can differ from both P and B and is compatible with the observed orange channel. The data support the endpoint interpretation; they neither prove the self-immolation trajectory nor predict its rate or efficiency.

**Viscosity can restrict electronically consequential motion without changing chemical identity.** Orthogonalizing the donor bond reduces its electronic coupling: CAM-TDA donor-transfer f changes from 0.45779 in P S2 to 0.000221 in P90 S2, and the donor-hole fraction rises from 0.784 to 0.986. With B3LYP, P90 S1 has f = 0.000287 at 654.6 nm while a bright S2 remains at 575.9 nm. Both models establish sensitivity to donor rotation, although they disagree on CT-state ordering and the direction of the main-band shift. These static results support restriction-of-intramolecular-motion as a plausible explanation for enhanced red fluorescence. They do not establish an excited-state twisting pathway, nonradiative decay rate, viscosity law, or a specific high-glycerol conformation. Glycerol also changes dielectric response, hydrogen bonding and possible aggregation.

## Strength, limitations and reproducibility

The strongest evidence is the coherent combination of mapped chemistry, converged structures, consistent spectral definitions and state-resolved spatial character. The three responses share sensitivity to conjugation and electronic coupling. Their immediate mechanisms differ: **chemical interruption**, **acceptor dequaternization**, and **conformational restriction**. A single universal donor-to-acceptor PET/ICT suppression account does not survive comparison across states and species.

The supplied fluorescence channels are observations to interpret, not computed results. Vertical absorption does not establish emission wavelengths or intensity enhancements; oscillator strength is not fluorescence quantum yield. No biological outcomes, quantitative yields, electron-transfer rates, reaction kinetics, excited-state surfaces or trajectories are inferred. Additional uncertainties are protonation, counterion/solvent effects, incomplete conformer sampling, double-zeta basis limitations and the substantial functional dependence of charge-transfer states. No spectrum was fitted to the supplied colors.

All five geometry optimizations and twelve final spectral calculations succeeded. Two earlier spectral attempts exceeded a 40000 MB reservation and were retained as failures; increasing the reservation to 64000 MB allowed the same scientific decks to finish. Most native calculations used 12 CPU cores, with 40000–64000 MB reservations; simultaneous reservations never exceeded the 48-core/204800-MB envelope. No GPUs were used. Representative measured wall times were 9724.7 s for P optimization, 11244.4 s for B optimization, 13119.3 s for phenol optimization, 3519.5 s for Q optimization, and 2946.9 s for constrained P90 optimization. P CAM-TDA required 1869.0 s and the full-CAM P/B/Q controls required 1527.9/2096.4/1065.0 s. Managed analyses used 1–4 cores. Native execution receipts retain measured CPU and memory use; summed process RSS can double-count shared MPI memory and should not be confused with the enforced memory measure.

Key artifact entry points:

- [Machine-readable results](results.json), including investigation/evidence links and the artifact index.
- [Species graphs and conformer screening](../outputs/execution_jobs/job_ab225eba1fca499cab868bdcc4e68328/outputs/species.json).
- [Geometry validation and torsion energy arithmetic](../outputs/execution_jobs/job_04610a39239f49ddbe385a1f0dadd10d/outputs/structure_audit.json).
- [Complete absorption states, band maxima and width controls](../outputs/execution_jobs/job_a5721293cd5a4fabb820c5e613761b72/outputs/spectra_summary.json).
- [NTO spatial comparisons](../outputs/execution_jobs/job_d15c5d5998d746559d1489a7eae9ae37/outputs/characters.json).
- [Native-job and analysis manifest](../code/evidence_manifest.json); each original `outputs/execution_jobs/<job_id>/` retains its native input, output, collection manifest and relevant wavefunction/transition artifacts.

The public submission contract checks format only. Scientific conclusions above are limited to the explicitly computed endpoint, absorption and static-conformation evidence.
