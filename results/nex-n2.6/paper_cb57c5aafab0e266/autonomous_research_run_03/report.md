# Probe P: molecular and electronic origins of its distinct responses to bisulfite, hydrogen peroxide and viscosity

## 1. Direct answer

Probe P is a hemicyanine: a xanthene-type donor block (diene C10=C9–C8=C11 bridged by O7, carrying a diphenylamine donor) linked through an E-vinyl group (C34=C35) to an N-benzyl-quinolinium acceptor, with a para-boronate-ester (B(pin)) on the benzyl pendant and Br⁻ as counterion. All three experimental responses are controlled by the **same donor→acceptor intramolecular charge-transfer (ICT) excited state** of this chromophore, but through **three different molecular changes**:

1. **Bisulfite (green channel) — a connectivity change.** HSO₃⁻ adds covalently across the linker C34=C35 (both β and α regioisomers were characterized). The sp³ adduct (C34–C35 = 1.53–1.55 Å vs 1.38 Å in P) decouples the quinolinium from the donor: the bright visible ICT absorption band (579.0 nm, f = 1.39) disappears from the 400–750 nm window, the frontier gap widens by 1.5 eV, and the lowest bright state becomes a donor-localized (xanthene/NPh₂) excitation at 375–376 nm. Emission therefore switches from the red ICT band to a green donor-localized band.

2. **Hydrogen peroxide (orange channel) — a redox change at the pendant, not in the chromophore.** Oxidation of the arylboronate ester to the phenol (P → P_OH) leaves the conjugated core electronically untouched: the main absorption moves only 579.0 → 576.4 nm, the S1 emission 710.1 → 708.6 nm, and the S1 hole/electron distributions are identical. The response must therefore be a **chemoselective intensity (turn-on) effect** — consistent with removal of the C–B σ-bond photoinduced-electron-transfer quencher upon oxidation, the standard arylboronate probe mechanism — not a spectral shift of the chromophore.

3. **Viscosity (red channel) — no chemistry, only conformational dynamics.** The red-emitting species is the unmodified parent P. Its emissive S1 is the ICT state, whose relaxed minimum involves large-amplitude torsional relaxation (quinolinium twist τ₂ = 7° → 50°, bond-length equalization to ~1.40 Å, 0.39 eV Stokes shift). A conformer scan shows the S1 potential is flat and **bright (f = 0.8–1.2) over the whole τ₂ range** (−173° to +45°), i.e. there is no dark twisted state; what viscosity suppresses is the **large-amplitude torsional relaxation that opens non-radiative decay**, so increasing glycerol enhances the red emission (restriction of intramolecular rotation). The static calculations establish the flat, bright ICT surface and the soft torsional coordinates; the intensity change itself is viscosity-dependent kinetics (out of the required scope).

**How far does the common explanation apply?** Only in a limited sense: all three channels report on the same ICT excited state of one chromophore, but the molecular events are distinct — covalent destruction of conjugation (bisulfite, spectral shift), redox gating by the pendant (H₂O₂, turn-on), and conformational dynamics (viscosity, intensity enhancement). A single "common molecular explanation" does **not** cover the three responses mechanistically; the shared ICT chromophore is the common stage, not the common mechanism.

## 2. Species and methods

### 2.1 Species (charge states declared for every calculation)

| label | content | net charge / multiplicity |
|---|---|---|
| P | parent cation (mapped SMILES in `data/system.json`), E-linker, B(pin) pendant; Br⁻ counterion omitted (continuum solvation) | +1 / 1 |
| P_SO3_beta | bisulfite added at C34 (β to quinolinium), C34(sp³)–SO₃⁻, zwitterionic | 0 / 1 |
| P_SO3_alpha | bisulfite added at C35 (α), C35(sp³)–SO₃⁻, zwitterionic | 0 / 1 |
| P_OH | oxidation product, aryl-OH replacing B(pin) | +1 / 1 |

The bisulfite adducts were treated as the closed-shell sulfonate (SO₃⁻) products of Michael addition; the two regioisomers bracket the addition site. Solvent = water (CPCM) for all electronic-structure steps; the experimental media (PBS/DMSO, PBS/glycerol) are approximated by a single continuous dielectric, and ion pairing with Br⁻/buffer is neglected (justified by the electronic isolation of the pendant, Section 3.3).

### 2.2 Computational protocol (ORCA 6.1.1)

- **S0 geometries:** B3LYP-D3BJ/def2-SVP, CPCM(water), tight SCF. Starting geometries from an RDKit ETKDGv3/MMFF(UFF) 300-conformer ensemble; representative conformers re-optimized at xTB level for the torsional scan.
- **Excited states (absorption):** TDDFT CAM-B3LYP/def2-TZVP, CPCM(water), 30 singlet roots, vertical at the S0 minima. All 30 states retained for every species.
- **Emission:** TDDFT S1 geometry optimizations (CAM-B3LYP/def2-SVP, CPCM(water), 5 roots, `iroot 1 followiroot true`, TDA off), with the vertical S1→S0 energy at the S1 minimum taken as the emission energy.
- **State character:** orca_2json export (MO coefficients, overlap matrix, orbital labels) of the TDDFT wavefunctions; Mulliken-type fragment populations per MO, propagated to hole/electron fractions of every state with the printed transition weights; AO→atom mapping taken from the orbital labels (verified by row-sum checks = 1.000).
- **Visible-band definition (identical for all species):** Gaussian broadening of all computed states with FWHM = 0.35 eV; the principal visible band is the **maximum of the broadened envelope inside 400–750 nm (1.6537–3.1000 eV)**; grid 1.20–5.20 eV (800 points). No state is discarded, and the state set extends to 5.6–5.9 eV, well beyond the 400 nm boundary.

## 3. Results

### 3.1 Parent P: a planar, strongly coupled donor–acceptor chromophore

Optimized P (B3LYP-D3BJ/def2-SVP/CPCM water) is planar along the whole conjugation path: τ₁(C8–C11–C34–C35) = −177.6°, τ₂(C34–C35–C36–N39) = 7.2°, with bond-length alternation BLA = 0.045 Å along the donor→acceptor path (C34=C35 = 1.383 Å).

TDDFT (CAM-B3LYP/def2-TZVP): the S1 state at 579.4 nm (2.140 eV, f = 1.386) is by far the strongest state and defines the visible band (envelope maximum 579.0 nm). Its character is unambiguously ICT: the hole sits on the donor side (xanthene 0.395 + NPh₂ 0.399), the excited electron on the acceptor side (quinolinium 0.474 + vinyl 0.166). HOMO (−6.33 eV) is donor-based (XAN 0.44/NPH2 0.35), LUMO (−2.22 eV) acceptor-based (QUIN 0.48); gap 4.11 eV. The pendant contributes <1% to all frontier orbitals — it is electronically isolated from the chromophore by the benzylic CH₂.

S1 optimization: emission at 710.1 nm (1.746 eV, f = 1.53). The S1 minimum shows classic ICT relaxation: τ₂ opens to 50°, and the path bonds equalize (C34=C35 1.400, C11–C34 1.401, C35–C36 1.412 Å) — a quinoid, charge-separated excited state. Stokes shift 0.39 eV.

### 3.2 Bisulfite: covalent addition kills the ICT band (green channel)

Both regioisomers optimize to sp³ adducts: C34–C35 stretches 1.383 → 1.528 (β) / 1.548 (α) Å, with C–S = 1.90/1.86 Å. Conjugation is broken: BLA rises to 0.060/0.063 Å and the quinolinium twists away (τ₂ = 124°/58°). At the ORCA level the α isomer lies 6.8 kcal/mol below β (xTB reverses this, ranking β lower by ~21 kcal/mol — the regiochemistry is method-dependent, but both adducts are chemically reasonable and **optically equivalent**, see below).

Absorption (CAM-B3LYP/def2-TZVP): the visible ICT band is **gone**. The bright transition becomes the donor-localized band at 376.4 nm (f = 0.778) for the β isomer and 375.0 nm (f = 0.889) for the α isomer. In the 400–750 nm window the β adduct has **zero** states; the α isomer retains only a weak, essentially dark donor→quinolinium CT state at 498.4 nm (f = 0.024). The envelope maximum inside the visible window collapses to the 400 nm edge (intensity 0.33 vs 1.39 for P).

State character confirms the decoupling: in the β adduct both frontier orbitals live on the donor fragment (HOMO: NPH₂ 0.58 + XAN 0.40; LUMO: XAN 0.73 + NPH₂ 0.23; quinolinium ≤0.004), the gap widens 4.11 → 5.62 eV, and the bright S1 is a donor-localized (LE) excitation (hole NPH₂ 0.544/XAN 0.436; electron XAN 0.717) instead of the parent's donor→quinolinium ICT. The quinolinium LUMO is displaced upward (the pendant aryl π* becomes LUMO+1, 82% pendant) — the acceptor is electronically amputated from the chromophore.

**Consequence:** after bisulfite addition the molecule can no longer emit from the red ICT state; its lowest bright state is a xanthene-donor LE state (absorption 375–376 nm). The S1 optimization of the β adduct gives an emission at **482.0 nm** (2.573 eV, f = 1.15) from this donor-localized state — green, versus 710 nm red for the parent P. This is the molecular origin of the green channel.

### 3.3 Hydrogen peroxide: same chromophore, gated intensity (orange channel)

Oxidation B(pin) → OH changes the chemistry of the pendant only. The chromophore is preserved: C34=C35 = 1.384 Å, BLA = 0.049, τ₁ = −0.6° (planar rotamer; the twisted rotamer lies 1.54 kcal/mol higher and was not used). Computed spectra are essentially identical to the parent: main band 576.4 nm (vs 579.0), S1 f = 1.363 (vs 1.386), S1 emission 708.6 nm (vs 710.1 nm), S1 hole/electron distributions identical (hole XAN 0.39/NPH₂ 0.39; electron QUIN 0.45/XAN 0.33). The pendant remains electronically isolated (≤3% of any frontier orbital).

The only computed difference in the low-lying state manifold: P_OH possesses a phenol→core charge-transfer state (4.07 eV; hole 0.70 on the pendant) that the boronate parent lacks within the first 12 states — the oxidized pendant is the better electron donor.

**Interpretation.** Since the chromophore's absorption and emission energies shift by <3 nm, the orange response cannot be a spectral shift of the ICT transition. It is a **chemoselective turn-on**: the arylboronate C–B σ bond is the known PET quencher of the excited dye, and its removal upon H₂O2 oxidation restores the bright ICT emission of the same chromophore. The orange-vs-red channel discrimination between the H₂O2 and viscosity responses is therefore an intensity-gating phenomenon on one and the same emission band, not a molecular color change (see Limitations).

### 3.4 Viscosity: conformational relaxation of the ICT state (red channel)

No chemical change occurs; the red-emitting species is P itself. The static structural/electronic evidence:

- The conjugation path is geometrically stiff: in the entire 12-conformer xTB ensemble the diene–vinyl dihedral τ₁ stays planar (0°/180°), while τ₂ (quinolinium–vinyl) is soft, spanning −173° to +45°, and the NPh₂ propeller spans ±150°.
- TDDFT on five representative conformers (CAM-B3LYP/def2-SVP, τ₂ from −172.7° to +45.3°) shows the S1 remains **bright at every τ₂ twist** (f = 0.79–1.24) and nearly isoenergetic (2.54–2.63 eV, 472–489 nm): twisting the quinolinium about the terminal single bond does **not** create a dark state.
- Breaking the conjugation itself does: rotating τ₁(C8–C11–C34–C35) to 90° collapses the S1 oscillator strength from ~1.2 to **0.001** (S1 becomes a dark 447 nm state; the bright transition is pushed up to S2, 3.60 eV, f = 0.56). Planarity of the central conjugation path is therefore the structural requirement for the bright red ICT emission.
- The emissive S1 minimum of P requires large-amplitude relaxation from the planar S0 geometry (τ₂ 7° → 50°, bond equalization, 0.39 eV Stokes shift): the excited-state surface is flat and the radiative state is reached only after substantial torsion.

**Static account:** the red emitter is the ICT S1 of P; its brightness depends on the planarity of the conjugation path, while its accessible conformational space is broad and soft. **Kinetic account (viscosity-dependent, not modeled per scope):** in fluid solution the soft torsional coordinates carry the excited state into non-radiative decay regions (large-amplitude motion, conical-intersection access); a glycerol-rich medium suppresses these motions, so the red emission is enhanced — restriction of intramolecular rotation. The static calculations show *which* motions matter (linker torsions, NPh₂ propeller) and that the emissive state survives them; the intensity change itself is a kinetic effect of the medium.

### 3.5 How far the common explanation goes

| | bisulfite | H₂O2 | viscosity |
|---|---|---|---|
| chemical change | covalent addition, C34=C35 saturated | B(pin) → OH at pendant | none |
| chromophore conjugation | destroyed (gap +1.5 eV) | unchanged | unchanged |
| main visible band | 579.0 nm → none (376 nm) | 579.0 → 576.4 nm | unchanged |
| emissive state | donor-LE (green) | same ICT (red-orange band) | same ICT (red band) |
| observable changed | spectral position (color) | intensity (turn-on) | intensity (RIR) |

All three responses read out the same ICT chromophore, but through different molecular variables (connectivity / pendant redox / conformational dynamics). A common molecular mechanism does not exist beyond this shared stage; what is common is *which state* is being reported on.

## 4. Assumptions and limitations

- **Regiochemistry of addition:** α/β ordering is method-dependent (ORCA: α by 6.8 kcal/mol; xTB: β by ~21 kcal/mol). The optical conclusion (ICT band destroyed) is identical for both, so the channel assignment does not depend on it.
- **Counterion and ionic strength:** Br⁻ and buffer ions were omitted; all species were computed as bare ions in CPCM water. Specific ion pairing is not captured.
- **pH/speciation:** bisulfite was modeled as the sulfonate product in a zwitterionic adduct (the actual nucleophile is HSO₃⁻/SO₃²⁻ depending on pH); the phenol of P_OH was kept neutral (pKa ≈ 10 >> 7.4).
- **PET turn-on mechanism:** the H₂O2 turn-on is inferred from (i) the computed invariance of the chromophore spectra and (ii) the standard arylboronate PET literature; the PET rate itself was not computed (it requires excited-state dynamics beyond the static scope).
- **Viscosity:** static conformer/TDDFT evidence only; no nonradiative rates, no excited-state torsional surfaces, no trajectories (excluded by scope). The red-channel enhancement is assigned to suppression of torsional non-radiative decay — a kinetic statement.
- **Method limits:** vertical TDDFT at S0 minima (no vibronic structure); emission at CAM-B3LYP/def2-SVP (absolute wavelengths carry ~0.1–0.3 eV uncertainty; relative trends are the result); conformer TDDFT performed at xTB S0 geometries (relative trends, not absolute energies).
- **Orange vs red channel discrimination** between the H₂O2 and viscosity responses is not reproduced as a computed emission-energy difference (1.5 nm); within this static treatment both species emit the same ICT band, and the experimental channel separation must involve filter windows/intensity weighting rather than a molecular color change.

## 5. Resource use

All quantum chemistry ran through the managed native-job layer (ORCA 6.1.1) and the managed analysis layer (Python/RDKit/NumPy programs). Peak concurrent use: 48 CPU cores / ~200 GB memory, within the task budget (48 cores, 204800 MB, 0 GPU). Largest single jobs: 3 S1 optimizations (8 cores, 64 GB, 3.7–40.8 h each), 4 TDDFT absorption jobs (30 roots, def2-TZVP, 16 cores), 6 conformer TDDFT single points (8 cores, ~25–29 min each).

## 6. Reproducibility and artifacts

Software: ORCA 6.1.1 (B3LYP-D3BJ, CAM-B3LYP, def2-SVP/def2-TZVP, CPCM, TDDFT, orca_2json); RDKit (structure generation); xTB (conformer ensemble); Python 3 (NumPy analysis programs, staged through the managed analysis layer).

Key artifacts (workspace-relative):
- `data/system.json` — probe definition, stimuli, observation statement (read-only input)
- `outputs/execution_jobs/job_39dceb18ebbe481b83c1df22837cf903/outputs/structures/` — built species XYZ and P conformer ensemble
- `outputs/execution_jobs/job_96d5dd96b952466abf41f29612721592/outputs/geometry_analysis.json` — bond lengths, BLA, torsions of the four optimized species
- `outputs/execution_jobs/job_ef7067172d7d493fa1132ea251d94274/outputs/absorption_analysis.json` and `outputs/execution_jobs/job_ef7067172d7d493fa1132ea251d94274/outputs/absorption_spectra.csv` — envelope-defined visible bands, all 30 states per species
- `outputs/execution_jobs/job_6c30bc2171a543f7995c2f4441b6b272/outputs/state_character.json` — frontier and per-state hole/electron fragment analysis
- `outputs/execution_jobs/job_d57815294d4141a4ba99e1eb6ff4e117/stdout.log` — P S1 optimization (emission 710.1 nm)
- `outputs/execution_jobs/job_5c2a5c5999ff4bab9de1fe4658e881c9/stdout.log` — P_OH S1 optimization (emission 708.6 nm)
- `outputs/execution_jobs/job_975ea8f3568e44e6bf97512a573b3638/stdout.log` — P_SO3_beta S1 optimization
- `outputs/execution_jobs/job_9216f34a7cdd47f888de1df3bda75d74/stdout.log`, `outputs/execution_jobs/job_4766acb515b7479c9797f2e3561fb445/stdout.log`, `outputs/execution_jobs/job_a43b47b74df146ccab855085659211d5/stdout.log`, `outputs/execution_jobs/job_2093d68f621640d98666229d40c7607c/stdout.log`, `outputs/execution_jobs/job_4f5171a4e6164a49a522207973538630/stdout.log` — conformer TDDFT series (τ₂ scan)
- `outputs/execution_jobs/job_23880a5167fb47cb841eb0d59e2340c0/stdout.log` and `code/P_conf09_tau1_90.xyz` — τ₁-twisted conformer TDDFT (dark S1, f = 0.001)
- `code/build_structures.py`, `code/analyze_geometries.py`, `code/analyze_absorption.py`, `code/analyze_character.py`, `code/build_P_OH_planar.py`, `code/s1opt_P.inp`, `code/s1opt_P_SO3_beta.inp`, `code/s1opt_P_OH.inp`, `code/tdconformer_00.inp`–`code/tdconformer_09.inp`, `code/tdconformer_tau1tw.inp` — programs and input decks
