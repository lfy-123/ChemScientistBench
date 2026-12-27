# Molecular electronic evidence for the IR780 / Cy1 / Cy2 sensitization contrast and triplet-energy compatibility with rubrene

paper_id: `paper_e0791c047a731974`

## 1. Direct answer

All energies below are electronic (no ZPE or thermal correction), from B3LYP-D3BJ/def2-SVP with SMD(chloroform), charge +1 for the three sensitizer cations and 0 for rubrene, at the stated optimized geometries.

**Adiabatic electronic T1 gaps** (E_el(T1 minimum, UKS) − E_el(S0 minimum, closed-shell)):

| Molecule | Formula | Adiabatic T1 gap (eV) |
|---|---|---|
| IR780 | C36H44ClN2+ | **1.0556 eV** |
| Cy1 | C34H38ClI2N2+ | **1.0485 eV** |
| Cy2 | C27H29N2O2Se2+ | **1.0757 eV** |
| rubrene | C42H28 | **1.0130 eV** |

**Signed donor-minus-rubrene adiabatic triplet margins** (donor adiabatic T1 gap − rubrene adiabatic T1 gap; positive = donor T1 above rubrene T1): IR780 **+0.0427 eV** (+4.12 kJ/mol; 1.66 kT at 298.15 K), Cy1 **+0.0355 eV** (+3.43 kJ/mol; 1.38 kT), Cy2 **+0.0628 eV** (+6.06 kJ/mol; 2.44 kT).

**What the calculations establish:**

1. **Triplet-energy compatibility is only conditional for all three sensitizers.** Under the matched adiabatic electronic definition every sensitizer T1 lies 0.036–0.063 eV above rubrene T1, i.e. all three are near-resonant (within ~1.4–2.4 kT) and very slightly endothermic for triplet transfer to rubrene. The spread among the three sensitizers is only 0.027 eV (~1 kT) and its ordering (Cy2 > IR780 > Cy1) does not follow the observed transient-absorption triplet quantum yields (7%, 9%, 23% for IR780, Cy1, Cy2). The sign and size of the margins are convention-dependent: vertical TD-DFT T1 energies at the S0 minimum give +0.029 to +0.088 eV, while vertical UKS ΔSCF T1 energies at the S0 minimum give −0.159 to −0.200 eV (rubrene's T1 relaxes by 0.259 eV vs 0.023–0.038 eV for the sensitizers). These margins are therefore **not resolved above the method/convention uncertainty**; they establish near-resonance/conditional compatibility, not an exothermic driving force, not a rate, and they do **not** explain the sensitization contrast.
2. **The molecular electronic evidence that tracks the contrast is the heavy-atom participation in the frontier states and the S1–T1 separation.** The vertical S1–T1 separation is smallest for Cy2 (0.848 eV) and increases through Cy1 (0.921 eV) to IR780 (0.963 eV), the same ordering as the yields (Cy2 23% > Cy1 9% > IR780 7%). In the T1 state (HOMO→LUMO, >97% weight in all three) the selenium atoms of Cy2 — ring heteroatoms of the fused selenolium heterocycle — carry 19.4% of the hole (HOMO) density and 13.4% of the electron (LUMO) density, and 0.242 e of the relaxed T1 Mulliken spin density (12% of the two unpaired electrons). In Cy1 the two iodine substituents carry only 5.5% of the T1 hole and 0.7% of the T1 electron density and 0.016 e of T1 spin density; in IR780 the chlorine on the polymethine chain carries 0.08% of the T1 hole and 1.9% of the T1 electron density and 0.002 e of spin density. Thus heavy-atom **identity** (I, Z = 53; Se, Z = 34; Cl, Z = 17) is not the discriminator; the heavy atom's **participation in the relevant electronic states** is. This is a state-level electronic-structure correlation, not a calculated kinetic rate: spin–orbit coupling, ISC rates and triplet-transfer rates were not computed (out of scope).

## 2. Scientific question and supplied observations

Question: *What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?*

Supplied facts (`data/problem_context.json`): transient-absorption fitting gave triplet quantum yields of 7%, 9% and 23% for IR780, Cy1 and Cy2 (model-derived experimental summaries, not computed-state targets); the sensitizers differ in more than heavy-atom identity and Cy1/Cy2 are not isostructural I/Se substitutions; rubrene mixtures emitted around 557 nm under 830 nm excitation (this does not establish a unique mechanism). The solution context (chloroform, argon-saturated, 10 μM sensitizer, 1.5 mM rubrene) is kept distinct from the isolated-molecule calculations, which use a continuum solvent model only.

Molecules (complete ions, counterions excluded; atom order = identity atom_id):

- IR780: C36H44ClN2+, 83 atoms, q = +1; heptamethine cyanine with one Cl on the polymethine bridge (atom 7) and three specified E double bonds (9–51, 5–8, 10–11).
- Cy1: C34H38ClI2N2+, 77 atoms, q = +1; cyanine with two benzo-ring iodine substituents (atoms 59, 60), one Cl (atom 10) and three specified E double bonds (11–12, 5–15, 16–26).
- Cy2: C27H29N2O2Se2+, 62 atoms, q = +1; two Se atoms are integral ring heteroatoms of the fused selenolium heterocycle (atoms 34, 35; formally positive Se in the aromatic ring), with two methoxy O atoms; specified stereo 2–3 E, 8–9 E, 1–4 E, 5–28 Z.
- rubrene: C42H28, 70 atoms, q = 0; no specified double-bond stereo.

## 3. Methods: action sequence, software backend, chemistry model, parameters

**Software backends.** Gaussian 16 C.01 (`g16`, native jobs via `submit_native_job`, software_id `gaussian`) for DFT/TD-DFT; Gaussian `formchk` for S0 checkpoint → formatted checkpoint (MO coefficients); GFN2-xTB 6.7.1 (`xtb`, native job) for a Cy2 pre-optimization; RDKit (Python `core` runtime via `submit_analysis_program`) for geometry construction and identity/stereo checks; Python (`core` runtime, numpy) for parsing Gaussian outputs and comparison analyses.

**Chemistry model.** B3LYP with Grimme D3(BJ) empirical dispersion (`B3LYP EmpiricalDispersion=GD3BJ`), def2-SVP basis (def2 ECP on I; all-electron C, H, N, O, Cl, Se), SMD continuum solvent with Solvent=Chloroform, Gaussian default temperature (298.15 K) used only in the program's printout; **all reported energies are electronic energies without ZPE or thermal corrections**. SCF `XQC, MaxCycle=300`; S0 optimizations `Opt=(MaxCycles=200)` (tight convergence by Gaussian defaults; `CalcFC,MaxStep=10,MaxCycles=150` for the Cy1 restart); analytical frequencies were **not** computed (stationary points verified, not harmonic minima).

**Chained protocol per molecule** (one Gaussian job with two Link1 steps, three segments):

1. Segment 1: closed-shell S0 geometry optimization (charge/multiplicity 1 1 for sensitizers, 0 1 for rubrene).
2. Segment 2: `TD=(50-50,NStates=8)` (8 singlet + 8 triplet states) at the S0 minimum with `Geom=Check Guess=Read Pop=Full IOp(9/40=3)`, giving vertical S1, T1, T2 excitation energies relative to the electronic S0 energy at that same geometry.
3. Segment 3: unrestricted (`U`)B3LYP T1 geometry optimization (multiplicity 3) started from the S0 checkpoint (`Geom=Check Guess=Read`), giving E_el(T1 minimum) and the adiabatic T1 gap = E_el(T1 minimum) − E_el(S0 minimum).

**Derived definitions.**

- Vertical TD-DFT S1/T1/T2: linear-response TD-DFT excitation energies at the S0 minimum (not relaxed gaps, not experimental absorption maxima).
- Vertical UKS ΔSCF T1: E_UKS(T1, S0 geometry) − E_S0(S0 geometry) from the first unrestricted SCF in segment 3.
- T1 relaxation energy: vertical UKS ΔSCF T1 − adiabatic T1 gap.
- Adiabatic T1 gap: E_el(T1 minimum, UKS) − E_el(S0 minimum, closed-shell), same method/solvent for all four molecules.
- Signed margin: adiabatic T1 gap(sensitizer) − adiabatic T1 gap(rubrene) (matched definitions); positive means the donor T1 is above rubrene T1.
- Element-resolved hole/electron participation of S1, T1, T2: closed-shell S0 MO populations (from the S0 `.fchk`: squared MO coefficients summed over basis functions of each atom, normalized per MO) weighted by squared TD transition amplitudes (SCPA-like), summed by element.
- Element-resolved relaxed-T1 spin density: Mulliken spin densities of the unrestricted T1 minimum summed by element.

**Action sequence (execution identifiers).**

1. Geometry build from mapped SMILES (RDKit ETKDGv3 40 conformers + UFF, lowest-UFF stereo-consistent conformer, XYZ in atom_id order): `job_ac056a15e91f43e5b184c5b1e2b62013` (key `geom_build_v1`) — success; all formula/charge/bond-table/element checks true. UFF lacked parameters for Se+2 in Cy2 (`Unrecognized atom type: Se2+2`).
2. Gaussian chain jobs: rubrene `job_a0346370a4c54276a93bbfd43bcfb14b` (key `g16_rubrene_chain_v1`, 12 cores) — success; Cy2 v1 `job_46643c8f3ad447ada2840a82a07c3062` — failed at l202 ("Small interatomic distances ... Atoms too close", UFF-collapsed Se34–C13); Cy2 rebuild without UFF (`job_4feac3509bd64488ab1371d1fe0678f8`, ETKDGv3 only), GFN2-xTB/ALPB(chloroform) pre-optimization (`job_45f1ac2445604a498271ff2d2e4b5d80`, 103 iterations, final energy −92.626768807256 Eh, HOMO–LUMO gap 1.0151 eV), geometry identity/stereo check (`job_d4ac5d73aecc4f5b9f9b288540af66e4`) — all success; Cy2 v2 `job_d3cc7517633f4e92b447ec67aa755f96` — success. IR780 v1 `job_eca9e03defcf47e8946b9948250a71a0` cancelled at an infrastructure recovery boundary; IR780 v2 restart from the saved `IR780_S0.chk` `job_d98a1c6a51964ad1ab3235d5881aca3f` (24 cores) — success. Cy1 v1 `job_93bce74d8da5455a932db1cb37d9d78e` cancelled at the same boundary; Cy1 v2 `job_bebe3649bd734af3b90468787adb9dd7` failed at optimization step 200 (oscillation, E ≈ −2482.7161/−2482.7174 Eh, max force 0.0097, segfault after max cycles); Cy1 v3 restart from its checkpoint with `Opt=(CalcFC,MaxStep=10,MaxCycles=150)` `job_148ec7f03a2f4cd5b3324f66a3544312` (24 cores) — success.
3. `formchk` on the four S0 checkpoints: `job_bc88d2b7fb40403895526bba9488732a` (Cy2), `job_920ca39281be4905b72466cb12ddbe13` (rubrene), `job_e5e17c5b33274cb6ba0135f1d84a0b31` (IR780), `job_0a9f5dd9258d45fda27ca81b39a04dff` (Cy1) — all success.
4. Parsing and state analysis (`code/parse_g16_states.py`): `job_a762659ae0d746e69cbac907e1dc6685` (Cy2, rubrene; key `parse_states_Cy2_rubrene_v1`), `job_32d2fc9e018a4698ad4737d86b10c853` (IR780, Cy1; key `parse_states_IR780_Cy1_v1`) — success.
5. Geometry identity/stereo validation of all 8 final minima (`code/check_geometry_identity.py`): `job_dd0134d8e52f4e549a8cedead9694d1f` (key `geomcheck_minima_v1`) — success.
6. Comparison, margins, sensitivity (`code/compare_sensitizers.py`): `job_78cdc4bde3e843238a20d4cf712a2a2a` (key `compare_sensitizers_v1`) — success.

**Convergence and quality checks.** All four final Gaussian chains ended with `Normal termination` in all three segments; `Stationary point found` in both S0 and T1 optimizations; UKS T1 `<S**2>` before annihilation 2.0060–2.0281, after annihilation 2.0000–2.0004 (negligible spin contamination); all 8 final minima preserved the identity graph (no stretched bonds, no spurious short contacts) and all specified E/Z labels (IR780 9–51 E, 5–8 E, 10–11 E; Cy1 11–12 E, 5–15 E, 16–26 E; Cy2 2–3 E, 8–9 E, 1–4 E, 5–28 Z).

## 4. Results

### 4.1 State-resolved vertical energy diagram at each S0 minimum (TD-DFT, B3LYP-D3BJ/def2-SVP, SMD chloroform)

Energies in eV relative to the electronic S0 energy at the same S0-minimum geometry (8 singlet + 8 triplet states computed; λ in nm, oscillator strength f for singlets).

| Molecule | S1 (eV) | λ_S1 (nm) | f(S1) | S1 character | T1 (eV) | λ_T1 (nm) | T1 character | T2 (eV) | λ_T2 (nm) | T2 character | ΔE(S1−T1) (eV) | ΔE(T2−S1) (eV) | triplets below S1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IR780 | 1.9542 | 634.4 | 2.442 | HOMO→LUMO 98.0% | 0.9910 | 1251.1 | HOMO→LUMO 98.1% | 2.1585 | 574.4 | HOMO−1→LUMO 91.9% | 0.9632 | 0.2043 | 1 |
| Cy1 | 1.9026 | 651.6 | 2.558 | HOMO→LUMO 97.7% | 0.9818 | 1262.8 | HOMO→LUMO 97.3% | 2.0860 | 594.4 | HOMO−1→LUMO 84.6% | 0.9208 | 0.1834 | 1 |
| Cy2 | 1.8894 | 656.2 | 2.758 | HOMO→LUMO 98.0% | 1.0415 | 1190.4 | HOMO→LUMO 97.7% | 2.1432 | 578.5 | HOMO−1→LUMO 84.4% | 0.8479 | 0.2538 | 1 |
| rubrene | 2.1450 | 578.0 | 0.208 | HOMO→LUMO 98.4% | 0.9531 | 1300.9 | HOMO→LUMO 91.9% | 2.3337 | 531.3 | mixed (HOMO−2→LUMO 36.9%, HOMO→LUMO+2 30.2%, HOMO−3→LUMO 21.2%) | 1.1919 | 0.1887 | 1 |

Next vertical states: IR780 S2 2.9801 eV (f 0.0034), S3 3.5309; Cy1 S2 2.7609 eV (f 0.0326), S3 3.1149; Cy2 S2 2.7614 eV (f 0.0541), S3 3.0686; rubrene S2 3.1977 eV (f 0.0053). HOMO/LUMO energies: IR780 −5.429/−3.371 eV (gap 2.058 eV); Cy1 −5.478/−3.449 eV (gap 2.030 eV); Cy2 −5.239/−3.224 eV (gap 2.016 eV); rubrene −4.941/−2.421 eV (gap 2.520 eV).

**These vertical TD-DFT values are not relaxed triplet gaps and not experimental absorption maxima.** They are vertical excitation energies at the S0 minimum, and in particular the vertical T1 values (0.982–1.042 eV) differ from the adiabatic T1 gaps (1.049–1.076 eV) and from the vertical UKS ΔSCF T1 values (1.072–1.113 eV) below. The computed vertical S1 wavelengths (634–656 nm for the sensitizers) are TD-DFT B3LYP/def2-SVP values and are not compared with measured absorption maxima here (no experimental absorption data were supplied).

### 4.2 Electronic adiabatic T1 gaps (B3LYP-D3BJ/def2-SVP, SMD chloroform, electronic only)

| Molecule | E_el(S0 min) (Eh) | E_T1(UKS, S0 geom) (Eh) | E_T1(T1 min) (Eh) | Adiabatic T1 gap (eV) | Vertical UKS ΔSCF T1 (eV) | T1 relaxation (eV) | <S²> before/after annihilation |
|---|---|---|---|---|---|---|---|
| IR780 | −1966.91877143 | −1966.87902891 | −1966.87997841 | **1.05561** | 1.08145 | 0.02584 | 2.0089 / 2.0001 |
| Cy1 | −2482.71786797 | −2482.67848531 | −2482.67933702 | **1.04848** | 1.07166 | 0.02318 | 2.0090 / 2.0001 |
| Cy2 | −6107.91079870 | −6107.86987956 | −6107.87126605 | **1.07574** | 1.11347 | 0.03773 | 2.0060 / 2.0000 |
| rubrene | −1616.436275 | −1616.38952463 | −1616.39904975 | **1.01295** | 1.27214 | 0.25919 | 2.0281 / 2.0004 |

No ZPE or thermal correction is included in any of these numbers (frequencies were not computed).

### 4.3 Signed donor-minus-rubrene triplet-energy margins and convention sensitivity

Matched-definition margin = (same quantity for sensitizer) − (same quantity for rubrene).

| Sensitizer | Adiabatic T1 gap − rubrene (eV) | kJ/mol | margin/kT (298.15 K) | Vertical TD-DFT T1 − rubrene (eV) | Vertical UKS ΔSCF T1 − rubrene (eV) |
|---|---|---|---|---|---|
| IR780 | **+0.0427** | +4.12 | +1.66 | +0.0379 | −0.1907 |
| Cy1 | **+0.0355** | +3.43 | +1.38 | +0.0287 | −0.2005 |
| Cy2 | **+0.0628** | +6.06 | +2.44 | +0.0884 | −0.1587 |

Pairwise sensitizer differences (adiabatic T1 gap): Cy2 − IR780 = +0.0201 eV; Cy2 − Cy1 = +0.0273 eV; Cy1 − IR780 = −0.0071 eV. Vertical TD-DFT T1 differences: Cy2 − IR780 = +0.0505 eV; Cy2 − Cy1 = +0.0597 eV; Cy1 − IR780 = −0.0092 eV. Vertical UKS ΔSCF T1 differences: Cy2 − IR780 = +0.0320 eV; Cy2 − Cy1 = +0.0418 eV; Cy1 − IR780 = −0.0098 eV.

Interpretation of the sensitivity:

- Under the matched **adiabatic** convention all three sensitizers lie 0.036–0.063 eV above rubrene T1 (1.4–2.4 kT at 298.15 K; 3.4–6.1 kJ/mol): near-resonant and slightly endothermic for T1 → rubrene T1 transfer. The ordering of the margins is Cy2 > IR780 > Cy1, which is not the yield ordering (Cy2 > Cy1 > IR780).
- The **vertical TD-DFT T1 at S0 minimum** convention gives the same sign (all positive, +0.029 to +0.088 eV) and the same ordering (Cy2 largest).
- The **vertical UKS ΔSCF T1 at S0 minimum** convention gives negative margins (−0.159 to −0.200 eV) for all three, because rubrene's T1 relaxation energy is 0.259 eV (vs 0.023–0.038 eV for the sensitizers): at the S0 geometry rubrene's vertical T1 is 1.272 eV while the sensitizers' are 1.072–1.113 eV. This convention compares triplet energies at S0 geometries and is not the thermodynamic energy difference between relaxed triplets.
- The spread across these conventions (e.g. for Cy2, +0.0628 to −0.1587 eV, ~0.22 eV) is a **sensitivity range, not an error bound**. Additional unquantified method limitations (def2-SVP basis, B3LYP triplet errors, absent ZPE/thermal corrections, SMD continuum, donor/acceptor error non-cancellation because rubrene is a different chromophore class) are not included in that range. Therefore each margin is **not resolved** above method uncertainty; the defensible statement is that all three sensitizers are *conditionally compatible* with rubrene T1 — near-resonant within ~0.06 eV (adiabatic electronic convention) — and neither an exothermic driving force nor a transfer rate is established. No assumption of donor/acceptor error cancellation is made.

### 4.4 Element-resolved participation in the relevant states and relaxed T1 spin density

Hole (HOMO-side) and electron (LUMO-side) participation fractions from closed-shell S0 MO populations weighted by squared TD amplitudes; relaxed-T1 spin density from Mulliken spin populations of the unrestricted T1 minimum.

| Molecule | Heavy atom (count, atom_id) | Z | S1 hole / electron | T1(vertical) hole / electron | T2(vertical) hole / electron | Relaxed T1 spin density (e) | Fraction of 2 e |
|---|---|---|---|---|---|---|---|
| IR780 | Cl (1, atom 7, polymethine chain) | 17 | 0.09% / 1.93% | 0.08% / 1.94% | 5.46% / 1.88% | 0.0021 | 0.10% |
| Cy1 | I (2, atoms 59, 60, benzo ring) | 53 | 5.04% / 0.74% | 5.47% / 0.71% | 35.91% / 0.72% | 0.0157 (0.0079 + 0.0078) | 0.78% |
| Cy1 | Cl (1, atom 10) | 17 | 0.07% / 1.96% | 0.04% / 1.97% | 2.61% / 1.91% | 0.0022 | 0.11% |
| Cy2 | Se (2, atoms 34, 35, ring heteroatoms) | 34 | 19.46% / 13.38% | 19.42% / 13.41% | 21.22% / 13.21% | 0.2422 (0.1362 + 0.1060) | 12.11% |

Full element breakdown of the relaxed T1 Mulliken spin density (sum = 2.000 e in every case): IR780 C 1.6212, N 0.3735, H 0.0032, Cl 0.0021; Cy1 C 1.6108, N 0.3630, I 0.0157, H 0.0083, Cl 0.0022; Cy2 C 1.5463, N 0.2566, Se 0.2422, O 0.0054, H −0.0505; rubrene C 2.0382, H −0.0382.

Hole/electron composition by element for the T1 vertical state (HOMO→LUMO dominated):

| Molecule | Hole: C / N / other | Electron: C / N / other |
|---|---|---|
| IR780 | 75.3% / 20.2% / H 4.4%, Cl 0.08% | 82.8% / 12.9% / H 2.4%, Cl 1.9% |
| Cy1 | 70.9% / 19.4% / I 5.5%, H 4.2%, Cl 0.04% | 82.3% / 12.5% / H 2.5%, Cl 2.0%, I 0.7% |
| Cy2 | 66.1% / 11.3% / Se 19.4%, H 1.2%, O 1.9% | 73.7% / 11.5% / Se 13.4%, H 1.2%, O 0.15% |

S1 and T1 have essentially the same composition in each molecule (S1 and T1 are both HOMO→LUMO, >97% weight). T2 (HOMO−1→LUMO) has qualitatively different hole composition: Cy1 35.9% I, IR780 5.5% Cl, Cy2 21.2% Se + 14.2% O; T2 lies 0.183–0.254 eV **above** S1 in all three, so the only triplet below S1 is T1 in every case.

### 4.5 Geometry and identity validation

All eight final minima (S0 and T1 for IR780, Cy1, Cy2, rubrene) passed: elements match identity tables; no identity bond exceeds 1.30× the sum of covalent radii; no spurious non-bonded contact; CIP E/Z labels assigned from the 3D coordinates match the mapped SMILES for every specified double bond (IR780 9–51 E, 5–8 E, 10–11 E; Cy1 11–12 E, 5–15 E, 16–26 E; Cy2 2–3 E, 8–9 E, 1–4 E, 5–28 Z). The Cy2 T1 optimization therefore did not isomerize the Z double bond (5–28) or change the selenolium connectivity.

## 5. Interpretation: what explains the sensitization contrast, and what is established about triplet compatibility

**Electronic structure common to all three sensitizers.** Each sensitizer is a cyanine-type cation whose S1 and T1 are both dominated by HOMO→LUMO (>97% weight) with one triplet (T1) below S1 and T2 (HOMO−1→LUMO) 0.18–0.25 eV above S1. The vertical S1 energies are nearly the same (1.889–1.954 eV), as are the HOMO–LUMO gaps (2.016–2.058 eV) and the vertical T1 energies (0.982–1.042 eV). The adiabatic T1 gaps span only 0.027 eV (1.049–1.076 eV). Therefore the qualitative state ordering and the triplet-energy position relative to rubrene do not differentiate the three sensitizers.

**What differs and tracks the observed yields (Cy2 23% > Cy1 9% > IR780 7%).**

1. **Heavy-atom participation in the frontier electronic states.** In Cy2 the Se atoms are part of the conjugated selenolium heterocycle and participate strongly in both frontier orbitals (HOMO 19.5%, LUMO 13.4% per S1/T1 hole/electron decomposition; relaxed T1 spin 0.242 e). In Cy1 the I atoms are benzo-ring substituents and participate weakly in the frontier pair (HOMO 5.5%, LUMO 0.7%; T1 spin 0.016 e). In IR780 the Cl is on the polymethine chain and participates almost not at all in the T1 hole and only ~2% in the LUMO (T1 spin 0.002 e). The order of heavy-atom participation in the T1 state (Se 0.242 e > I 0.016 e > Cl 0.002 e) matches the yield order (Cy2 > Cy1 > IR780), whereas heavy-atom identity by atomic number (I Z = 53 > Se Z = 34 > Cl Z = 17) would predict the opposite order for Cy1 vs Cy2. The calculations therefore support the statement that **participation of the heavy atom in the relevant electronic states, not its atomic identity, is the molecular electronic feature that distinguishes the sensitizers**; this is consistent with the supplied warning that the sensitizers differ in more than heavy-atom identity and that Cy1/Cy2 are not isostructural I/Se substitutions.
2. **S1–T1 separation.** ΔE(S1−T1) is 0.848 eV (Cy2) < 0.921 eV (Cy1) < 0.963 eV (IR780), again in the yield order. Cy2 combines the lowest S1 (1.889 eV) with the highest vertical T1 (1.042 eV), giving the smallest S1–T1 gap. A smaller S1–T1 gap is a state-level electronic property that can accompany more efficient intersystem crossing, but by itself it is not a rate: the spin–orbit coupling matrix element between the states was not computed here.
3. **The relaxed T1 spin distribution.** In all three the T1 spin is mostly on C and N (Cy2: C 1.55, N 0.26, Se 0.24; Cy1: C 1.61, N 0.36, I 0.016; IR780: C 1.62, N 0.37, Cl 0.002). The heavy-atom share of the triplet spin is 12% for Cy2, 0.8% for Cy1 and 0.1% for IR780.

**What the evidence does not establish.** These are state-level electronic-structure descriptors (energies, orbital/spin participation). No spin–orbit coupling, ISC rate, triplet-transfer rate, diffusion or upconversion efficiency was calculated, so the data support an electronic-structure consistency argument for the contrast, not a kinetic mechanism or rate prediction. The observation of rubrene emission near 557 nm under 830 nm excitation is consistent with rubrene S1 emission following sensitized triplet formation, but as supplied it does not identify a unique mechanism; our computed rubrene vertical S1 (2.145 eV, 578 nm, oscillator strength 0.208) is in the same visible region but is a vertical TD-DFT value at the S0 minimum, not a computed emission wavelength (the S1 minimum was not optimized).

**Triplet-energy compatibility with rubrene.** Under the matched adiabatic electronic definition the three sensitizers are all within +0.036 to +0.063 eV of rubrene T1 (slightly endothermic; 1.4–2.4 kT at 298.15 K). This is near-resonance/conditional compatibility: the margins are not resolved above the convention and method uncertainties, they do not order with the yields, and they do not establish exothermic triplet transfer or a rate. Under the alternative vertical conventions the margins range from +0.088 to −0.200 eV (sign change with the vertical UKS ΔSCF convention), which underlines that a single computed margin near a few kT cannot be treated as a resolved thermodynamic driving force.

## 6. Limitations

- Electronic energies only: no ZPE, no thermal enthalpies/entropy, no harmonic frequencies (stationary points were found but not verified as minima by absence of imaginary frequencies).
- Single functional/basis: B3LYP-D3BJ/def2-SVP (def2 ECP on I), SMD continuum chloroform, no explicit solvent, no counterions; absolute triplet energies carry typical DFT errors of tenths of an eV, and donor (cyanine) and acceptor (rubrene, a different chromophore class) errors need not cancel.
- Vertical TD-DFT energies are linear-response excitation energies at the S0 minimum; T1 was treated by unrestricted ΔSCF, not by TD-DFT relaxation; no state-specific solvent correction or spin–orbit coupling.
- Mulliken spin populations and SCPA MO-population decompositions are basis-dependent population analyses, not observables; they are used for relative comparison across molecules computed with the same protocol.
- The triplet quantum yields (7%, 9%, 23%) are supplied model-derived experimental summaries without uncertainties or raw spectra; no kinetic fit was attempted.
- Solution context (10 μM sensitizer, 1.5 mM rubrene, argon-saturated chloroform) is not modeled as a full solution system; the calculations refer to isolated complete cations/neutral molecule in a continuum solvent.
- Out of scope and not computed: explicit SOC, ISC kinetics, triplet-transfer rates, new substitution controls, films, full upconversion mechanism, upconversion-efficiency prediction, Cy3.

## 7. Failed attempts and revisions (retained in the record)

- Cy2 v1 (`job_46643c8f3ad447ada2840a82a07c3062`, key `g16_Cy2_chain_v1`): failed in Gaussian l202, "Small interatomic distances encountered: 34 13 4.54D-01 / Atoms too close", caused by RDKit UFF lacking Se⁺ parameters and collapsing Se34–C13 in the starting geometry. Fixed by an ETKDGv3-only rebuild (`code/build_cy2_geometry.py`), GFN2-xTB/ALPB pre-optimization, identity/stereo check, and Gaussian v2 (`job_d3cc7517633f4e92b447ec67aa755f96`).
- Cy1 v2 (`job_bebe3649bd734af3b90468787adb9dd7`, key `g16_Cy1_chain_v2_resub`): failed after 200 S0 optimization cycles with energy oscillation between about −2482.7161 and −2482.7174 Eh (max force 0.0097). Fixed by restarting from the last checkpoint with `Opt=(CalcFC,MaxStep=10,MaxCycles=150)` (`job_148ec7f03a2f4cd5b3324f66a3544312`), which converged in 24 steps.
- IR780 v1 (`job_eca9e03defcf47e8946b9948250a71a0`) and Cy1 v1 (`job_93bce74d8da5455a932db1cb37d9d78e`) were cancelled at an infrastructure recovery boundary; IR780 was restarted from its saved S0 checkpoint (`job_d98a1c6a51964ad1ab3235d5881aca3f`), Cy1 was resubmitted and then restarted as above. No calculation was resubmitted without first querying the saved job state.

## 8. Output files (workspace-relative paths)

- `report/results.json`, `report/report.md` — this submission.
- `data/problem_context.json`, `data/{IR780,Cy1,Cy2,rubrene}_identity.json` — supplied inputs.
- `code/build_geometries.py`, `code/build_cy2_geometry.py`, `code/check_geometry_identity.py`, `code/parse_g16_states.py`, `code/compare_sensitizers.py` — analysis code.
- `code/g16/IR780_chain_v2.com`, `code/g16/Cy1_chain_v3.com`, `code/g16/Cy2_chain_v2.com`, `code/g16/rubrene_chain.com` — Gaussian input decks (3 Link1 segments each).
- `outputs/execution_jobs/job_ac056a15e91f43e5b184c5b1e2b62013/outputs/geom/geometry_summary.json` and `*_start.xyz` — RDKit starting geometries and checks.
- `outputs/execution_jobs/job_4feac3509bd64488ab1371d1fe0678f8/outputs/geom/Cy2_start_v2.xyz`, `Cy2_geom_summary_v2.json`; `outputs/execution_jobs/job_45f1ac2445604a498271ff2d2e4b5d80/xtbopt.xyz` — Cy2 rebuilt start and xTB pre-optimized geometry.
- `outputs/execution_jobs/job_d98a1c6a51964ad1ab3235d5881aca3f/stdout.log` (IR780 v2), `outputs/execution_jobs/job_148ec7f03a2f4cd5b3324f66a3544312/stdout.log` (Cy1 v3), `outputs/execution_jobs/job_d3cc7517633f4e92b447ec67aa755f96/stdout.log` (Cy2 v2), `outputs/execution_jobs/job_a0346370a4c54276a93bbfd43bcfb14b/stdout.log` (rubrene) — full Gaussian outputs.
- `outputs/execution_jobs/job_46643c8f3ad447ada2840a82a07c3062/stdout.log`, `outputs/execution_jobs/job_bebe3649bd734af3b90468787adb9dd7/stdout.log` — failed-attempt logs.
- `outputs/execution_jobs/job_32d2fc9e018a4698ad4737d86b10c853/outputs/analysis/states_IR780_Cy1.json`; `outputs/execution_jobs/job_a762659ae0d746e69cbac907e1dc6685/outputs/analysis/states_Cy2_rubrene.json` — parsed state analyses.
- `outputs/execution_jobs/job_32d2fc9e018a4698ad4737d86b10c853/outputs/analysis/{IR780,Cy1}_{S0,T1}_min.xyz`; `outputs/execution_jobs/job_a762659ae0d746e69cbac907e1dc6685/outputs/analysis/{Cy2,rubrene}_{S0,T1}_min.xyz` — final optimized geometries.
- `outputs/execution_jobs/job_78cdc4bde3e843238a20d4cf712a2a2a/outputs/analysis/sensitizer_comparison.json` — comparison tables, margins and sensitivity.
- `outputs/execution_jobs/job_dd0134d8e52f4e549a8cedead9694d1f/outputs/analysis/geometry_check_minima.json` — identity/stereo validation of all 8 minima.
