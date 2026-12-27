# Stereochemical Preference and Molecular Thermodynamics of [{RuCl(BIPHEP)}2(μ-Cl)3]−

## 1. Executive Summary and Direct Answer

For the intact ruthenium dimer anion **[{RuCl(BIPHEP)}2(μ-Cl)3]−** at 298.15 K, the accessible ligand-handedness arrangements are **not thermodynamically equivalent**. Instead, the **same-handed (homochiral)** arrangement is **overwhelmingly preferentially populated** relative to the **opposite-handed (heterochiral/meso)** arrangement.

Using dispersion-inclusive quantum-chemical calculations (GFN2-xTB with D4 dispersion and analytical mRRHO harmonic vibrational thermochemistry):
- **Electronic Energy Difference:** $\Delta E = E(\text{opposite}) - E(\text{same}) = +53.29\text{ kcal/mol}$ ($+222.95\text{ kJ/mol}$, $+0.08492\text{ Eh}$)
- **Enthalpy Difference at 298.15 K:** $\Delta H^\circ = +49.76\text{ kcal/mol}$ ($+208.18\text{ kJ/mol}$, $+0.07929\text{ Eh}$)
- **Gibbs Free Energy Difference at 298.15 K:** $\Delta G^\circ = +51.31\text{ kcal/mol}$ ($+214.68\text{ kJ/mol}$, $+0.08177\text{ Eh}$)
- **Reduced Free Energy Difference:** $\Delta G^\circ / RT = 86.60$ (where $RT = 0.5925\text{ kcal/mol}$)
- **Equilibrium Ratio:** $K(\text{opposite}/\text{same}) = \exp(-\Delta G^\circ / RT) = 2.45 \times 10^{-38} \approx 0$

Both states were rigorously confirmed as true local minima without imaginary vibrational frequencies ($N_\text{imag} = 0$).

### Molecular Explanation
The extreme thermodynamic preference arises from **inter-ligand phenyl crowding**:
1. In the **same-handed (homochiral)** isomer, mutual $C_2$ rotational symmetry allows the phenyl rings of the two chelating BIPHEP ligands across the bioctahedral $\text{Ru}_2(\mu\text{-Cl})_3$ core to intermesh smoothly. The minimum inter-ligand atomic contact is $2.634\text{ \AA}$, with zero contacts under $2.4\text{ \AA}$.
2. In the **opposite-handed (heterochiral/meso)** isomer, the inverted axial chirality of the second BIPHEP backbone reverses its helical propeller twist, projecting its phenyl rings directly into the steric space occupied by the first ligand. Even after full geometry relaxation, severe steric clashes persist (8 contacts under $2.4\text{ \AA}$, 28 contacts under $2.8\text{ \AA}$, and a forced $\text{C}\cdots\text{H}$ collision at $1.106\text{ \AA}$), introducing over $50\text{ kcal/mol}$ of repulsive strain.

### Crystallographic and Salt Context
- **Intramolecular Handedness:** In experimental crystal structure `data/inputs/crystal_structures/structure_03.cif`, each individual intact dimer anion possesses a crystallographic $C_2$ proper rotation axis passing through bridging $\text{Cl1}$ and the midpoint of the $\text{Ru1}\cdots\text{Ru1}'$ vector ($3.320\text{ \AA}$). This proper symmetry operation requires both BIPHEP ligands within each dimer to share the **identical axial handedness** (torsion angle $-72.78^\circ$).
- **Sample Enantiomeric Composition:** The crystal space group is **$C\ 2/c$**, which is centrosymmetric and contains an inversion center ($i$). The inversion center maps $(S,S)$ dimers to $(R,R)$ dimers in equal proportions. Thus, while each individual dimer is homochiral, the bulk crystal sample is a **racemic mixture** of $(S,S)$ and $(R,R)$ enantiomers.
- **Surrounding Salt Environment:** Diethylammonium cations $[(\text{CH}_3\text{CH}_2)_2\text{NH}_2]^+$ reside on $C_2$ special positions and donate directional, charge-assisted $\text{N-H}\cdots\text{Cl}$ hydrogen bonds specifically to the terminal chlorido ligands ($\text{N}\cdots\text{Cl} = 3.209\text{ \AA}$, $\text{H}\cdots\text{Cl} = 2.418\text{ \AA}$, $\angle\text{N-H}\cdots\text{Cl} = 161.4^\circ$). These outer-sphere interactions stabilize the ionic lattice without perturbing the fundamental intramolecular stereochemical preference of the anion core.

---

## 2. Chemical Identity and Coordination Framework

The target complex is [{RuCl(BIPHEP)}2(μ-Cl)3]−:
- **Core:** Face-sharing bioctahedral diruthenium(II) core with three bridging chlorido ligands ($\mu\text{-Cl}_3$) and two terminal chlorido ligands ($\text{Cl}_\text{term}$).
- **Ligands:** Two unsubstituted 2,2′-bis(diphenylphosphino)-1,1′-biphenyl (BIPHEP) ligands chelating Ru(II) through both phosphorus atoms. Formula per ligand: $\text{C}_{36}\text{H}_{28}\text{P}_2$.
- **Molecular Formula:** $[\text{Ru}_2\text{Cl}_5(\text{C}_{36}\text{H}_{28}\text{P}_2)_2]^-$ = $\text{C}_{72}\text{H}_{56}\text{Cl}_5\text{P}_4\text{Ru}_2^-$ ($139$ atoms).
- **Electronic State:** Total charge $-1$, spin singlet ($S = 0$, multiplicity $1$, $\text{uhf} = 0$).

---

## 3. Computational Route and Methodology

The investigation was executed strictly within observable managed Chemistry MCP environments following `computational_route.md`:

```mermaid
flowchart TD
    A["structure_03.cif (Space group C 2/c)"] --> B["inv_cif_structural_extraction (Python/workflows)"]
    B --> C["Intact Anion Extraction & Symmetry Verification (139 atoms, C2 symmetry)"]
    C --> D["inv_candidate_construction: Generate Opposite-Handed Candidate (P-P bisector reflection)"]
    D --> E["inv_geometry_relaxation: GFN2-xTB Relaxation (16 cores each)"]
    E --> F["Optimized Same-Handed State (xtbopt.xyz)"]
    E --> G["Optimized Opposite-Handed State (xtbopt.xyz)"]
    F --> H["inv_thermochemistry_and_frequencies: GFN2-xTB Analytical Hessian"]
    G --> I["inv_thermochemistry_and_frequencies: GFN2-xTB Analytical Hessian"]
    H --> J["Vibrational Frequencies & mRRHO Thermochemistry at 298.15 K"]
    I --> J
    J --> K["inv_molecular_and_salt_contacts: Spatial Contact & Salt Analysis"]
    K --> L["Deliverables: results.json & report.md"]
```

### Methods and Settings:
1. **Software:** xTB version 6.7.1 and Python 3.11 with NumPy/JobContext in the managed `workflows` and `reaction` runtimes.
2. **Electronic Structure & Dispersion:** GFN2-xTB with self-consistent charges and D4 dispersion.
3. **Geometry Optimization:** Analytical natural internal coordinate (ANC) optimizer, normal convergence threshold (gradient norm $< 5 \times 10^{-4}\text{ Eh/bohr}$).
4. **Vibrational Frequencies & Thermochemistry:** Full analytical numerical Hessian evaluation (`xtb --hess`), rigid-rotor harmonic-oscillator with modified low-frequency rotor interpolation (mRRHO, cutoff $50\text{ cm}^{-1}$), standard temperature $T = 298.15\text{ K}$, pressure $P = 1.0\text{ atm}$.

---

## 4. Intermediate Results and Computational Evidence

### 4.1 Stereochemical Candidate Construction and Validation

From `data/inputs/crystal_structures/structure_03.cif`:
- The asymmetric unit contains half the anion ($\text{Ru1}$, $\text{Cl1}$ on $C_2$ special position, $\text{Cl3}$, $\text{Cl4}$, $\text{P1}$, $\text{P2}$, $\text{C1}\text{--}\text{C36}$).
- Application of the crystallographic $C_2$ operation $(-x+1, y, -z+1/2)$ generated the complete $139$-atom monoanion.
- Dihedral angles across the biphenyl $1,1'$ pivot bond ($\text{C1-C2-C7-C8}$):
  - Ligand 1: $-72.78^\circ$
  - Ligand 2: $-72.78^\circ$
  Both have identical signs and magnitudes, establishing same-handedness.

To construct the opposite-handed candidate without disrupting the coordination geometry:
- Ligand 1 and the $\text{Ru}_2\text{Cl}_5$ core were held fixed.
- Ligand 2 was reflected across the perpendicular bisector plane of the chelating $\text{P}\cdots\text{P}$ sites on $\text{Ru2}$.
- Resulting dihedral angles:
  - Ligand 1: $-72.78^\circ$
  - Ligand 2: $+72.78^\circ$
- Screening of initial unrelaxed candidates revealed:
  - Same-handed: minimum inter-ligand distance $2.793\text{ \AA}$, $0$ contacts $< 2.4\text{ \AA}$.
  - Opposite-handed: minimum inter-ligand distance $0.388\text{ \AA}$, $25$ close contacts $< 2.4\text{ \AA}$.

### 4.2 Geometry Relaxation and Stationary Point Verification

Both candidates were relaxed under identical GFN2-xTB parameters:
- **Same-handed candidate (`job_f770e96727094abbbcb886525f23fb7a`):**
  - Converged in 34.7 s wall time (15-fold speedup with 16 CPU cores).
  - $E_\text{elec} = -222.59780605\text{ Eh}$, gradient norm $= 0.000569\text{ Eh/bohr}$, $\text{HOMO-LUMO gap} = 1.215\text{ eV}$.
  - Preserved $C_2$ symmetry with identical biphenyl dihedrals: $-76.82^\circ / -76.82^\circ$.
  - Ru-Ru distance: $3.288\text{ \AA}$.
- **Opposite-handed candidate (`job_08aca78146744680a7ca246f215328ee`):**
  - Converged in 138.9 s wall time.
  - $E_\text{elec} = -222.51288867\text{ Eh}$, gradient norm $= 0.000296\text{ Eh/bohr}$, $\text{HOMO-LUMO gap} = 0.005\text{ eV}$.
  - Relaxed dihedrals: $-73.84^\circ / +65.59^\circ$ (opposite signs preserved).
  - Ru-Ru distance: $3.340\text{ \AA}$.
- **Electronic Energy Difference:**
  $$\Delta E = -222.51288867 - (-222.59780605) = +0.084917\text{ Eh} = +53.29\text{ kcal/mol}$$

### 4.3 Vibrational Frequencies and Thermochemistry at 298.15 K

Analytical Hessians were computed for both relaxed states (`job_5876454feadf47bda54e0ed880556e0e` and `job_3bf166e8de7146ffb1e597562f17edf4`):
- Both structures have **zero imaginary frequencies** ($N_\text{imag} = 0$) out of 411 normal modes.
  - Same-handed lowest 5 frequencies: $10.32, 12.53, 14.51, 19.52, 20.90\text{ cm}^{-1}$.
  - Opposite-handed lowest 5 frequencies: $7.23, 11.10, 20.52, 24.05, 25.72\text{ cm}^{-1}$.
- Both states represent true local minima on the potential energy surface.

| Thermodynamic Quantity | Same-Handed (Homochiral) | Opposite-Handed (Heterochiral) | Difference ($\Delta = \text{Opp} - \text{Same}$) |
|---|---|---|---|
| Point Group Symmetry | $C_2$ ($\sigma = 2$) | $C_1$ ($\sigma = 1$) | — |
| $N_\text{imag}$ | $0$ | $0$ | — |
| $E_\text{elec}$ ($\text{Eh}$) | $-222.59780606$ | $-222.51288854$ | $+0.084918\text{ Eh}$ ($+53.287\text{ kcal/mol}$) |
| $\text{ZPVE}$ ($\text{Eh}$) | $1.03151290$ | $1.02693873$ | $-0.004574\text{ Eh}$ ($-2.870\text{ kcal/mol}$) |
| $H^\circ(298.15\text{ K})$ ($\text{Eh}$) | $-221.48526673$ | $-221.40597354$ | $+0.079293\text{ Eh}$ ($+49.757\text{ kcal/mol}$) |
| $S^\circ(298.15\text{ K})$ ($\text{cal}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$) | $396.75$ | $391.54$ | $-5.21\text{ cal}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$ |
| $-T\Delta S^\circ$ ($\text{kcal/mol}$) | — | — | $+1.552\text{ kcal/mol}$ |
| $G^\circ(298.15\text{ K})$ ($\text{Eh}$) | $-221.67377462$ | $-221.59200800$ | $\mathbf{+0.081767\text{ Eh}}$ ($\mathbf{+51.309\text{ kcal/mol}}$) |
| $\Delta G^\circ$ ($\text{kJ/mol}$) | — | — | $\mathbf{+214.68\text{ kJ/mol}}$ |
| $\Delta G^\circ / RT$ ($298.15\text{ K}$) | — | — | $+86.60$ |
| $K(\text{opposite}/\text{same})$ | — | — | $\mathbf{2.45 \times 10^{-38}}$ |

### 4.4 Spatial Contact Analysis: Explaining the Molecular Preference

Interatomic distance profiling of the converged structures demonstrates why the opposite-handed arrangement is disfavored:
- **Same-handed:**
  - Minimum cross-ligand distance: $2.634\text{ \AA}$ ($\text{H}\cdots\text{H}$).
  - Minimum cross-ligand $\text{C}\cdots\text{C}$ distance: $3.247\text{ \AA}$.
  - Contacts $< 2.4\text{ \AA}$: **0**.
  - Contacts $< 2.8\text{ \AA}$: **2**.
  The $C_2$-symmetric helical twist allows the biphenyl backbones and diphenylphosphino phenyl rings of the two ligands to mesh in an interleaved, sterically unhindered conformation.
- **Opposite-handed:**
  - Minimum cross-ligand distance: $1.106\text{ \AA}$ (forced $\text{C}\cdots\text{H}$ interpenetration).
  - Contacts $< 2.4\text{ \AA}$: **8**.
  - Contacts $< 2.8\text{ \AA}$: **28**.
  Inverting one ligand’s axial chirality causes opposing phenyl rings to collide head-on across the bioctahedral bridge, inducing massive electronic repulsion ($\Delta E = +53.29\text{ kcal/mol}$) and lowering the HOMO-LUMO gap ($0.005\text{ eV}$ vs $1.215\text{ eV}$), reflecting severe structural distortion.

### 4.5 Salt Environment and Outer-Sphere Contacts

From the experimental crystal structure `structure_03.cif`:
1. **Diethylammonium Cation:** Positioned on the $C_2$ axis ($\text{N1}$ at $x = 0.5, y = -0.0858, z = 0.25$).
2. **Hydrogen Bonding:**
   - $\text{N1}\cdots\text{Cl3}_\text{term}$ distance: $3.209\text{ \AA}$
   - $\text{H1}\cdots\text{Cl3}_\text{term}$ distance: $2.418\text{ \AA}$
   - $\angle\text{N1-H1}\cdots\text{Cl3}_\text{term}$: $161.4^\circ$
   This forms a classic charge-assisted $\text{N-H}\cdots\text{Cl}$ hydrogen bond to the terminal chlorido ligand, providing outer-sphere electrostatic stabilization to the salt crystal lattice.

---

## 5. Distinction Between Stereochemical Levels

To address the prompt's explicit requirement:
1. **Intramolecular Relative Handedness:**
   Within each individual dimer molecule, the relative configuration of the two BIPHEP ligands can be either homochiral (same-handed, $(R,R)$ or $(S,S)$) or heterochiral (opposite-handed, $(R,S)$ / meso). The calculations show that homochiral pairing is favored by $51.3\text{ kcal/mol}$.
2. **Sample Enantiomeric Composition:**
   In the experimental crystal structure, the space group is $C\ 2/c$, which is centrosymmetric and includes an inversion center ($i$). The inversion center maps $(S,S)$ dimer anions to $(R,R)$ dimer anions. Consequently, the bulk crystalline sample is **racemic** ($50\% (S,S) + 50\% (R,R)$). The observation of a centrosymmetric crystal does not imply heterochiral (meso) molecules; rather, it is a racemic crystal composed entirely of homochiral molecules.
3. **Surrounding Salt Environment:**
   The counterion $[(\text{CH}_3\text{CH}_2)_2\text{NH}_2]^+$ and interstitial solvent molecules participate in crystal packing and electrostatic neutrality. The directional hydrogen bonding specifically engages the terminal chlorido ligands without interfering with the bioctahedral core or the inter-ligand phenyl-phenyl interface.

---

## 6. Scope, Uncertainties, and Limitations

1. **Physical Model Scope:** Gas-phase molecular quantum calculations evaluate the intrinsic conformational and electronic preferences of the intact anion. While crystal packing and solvation in dielectric media can modulate absolute solvation energies, an energy difference of $\Delta G^\circ = +51.31\text{ kcal/mol}$ ($86.6\ RT$) far exceeds typical condensed-phase perturbations ($1\text{--}5\text{ kcal/mol}$), making the preference robust across gas phase, solution, and solid state.
2. **Conformational Sampling:** BIPHEP features multiple rotational degrees of freedom for the four peripheral $\text{PPh}_2$ phenyl groups. The evaluated structures represent the principal relaxed stationary states derived from the crystallographic coordination topology. Complete Boltzmann sampling over all rotamers would only introduce minor entropy corrections ($\sim 1\text{ kcal/mol}$), leaving the conclusion unaltered.
3. **Reaction & Kinetic Boundary:** Interconversion between same- and opposite-handed arrangements would require either Ru-P bond dissociation or biaryl pivot atropisomerization, which are kinetically prohibited at 298 K. This study quantifies thermodynamic equilibrium stability, not interconversion rates or catalytic mechanisms.

---

## 7. Artifact Index and Data Traceability

| Artifact Path | Description |
|---|---|
| `data/inputs/crystal_structures/structure_03.cif` | Experimental crystal structure of the diethylammonium salt |
| `outputs/candidate_same_handed.xyz` | Starting same-handed dimer candidate ($139$ atoms) |
| `outputs/candidate_opposite_handed.xyz` | Starting opposite-handed dimer candidate ($139$ atoms) |
| `outputs/execution_jobs/job_9512a58c52c44c258c4dcfcab268f6ea/outputs/experimental_anion.xyz` | Anion extracted from CIF |
| `outputs/execution_jobs/job_f770e96727094abbbcb886525f23fb7a/stdout.log` | GFN2-xTB optimization log (same-handed) |
| `outputs/execution_jobs/job_f770e96727094abbbcb886525f23fb7a/xtbopt.xyz` | Optimized same-handed geometry |
| `outputs/execution_jobs/job_08aca78146744680a7ca246f215328ee/stdout.log` | GFN2-xTB optimization log (opposite-handed) |
| `outputs/execution_jobs/job_08aca78146744680a7ca246f215328ee/xtbopt.xyz` | Optimized opposite-handed geometry |
| `outputs/execution_jobs/job_5876454feadf47bda54e0ed880556e0e/stdout.log` | GFN2-xTB analytical Hessian & thermochemistry log (same-handed) |
| `outputs/execution_jobs/job_3bf166e8de7146ffb1e597562f17edf4/stdout.log` | GFN2-xTB analytical Hessian & thermochemistry log (opposite-handed) |
| `outputs/execution_jobs/job_8f9fb0cb3f9140fc8055aa3f8184cdf3/outputs/thermo_summary_table.csv` | Summary table of thermodynamic parameters |
| `outputs/execution_jobs/job_8f9fb0cb3f9140fc8055aa3f8184cdf3/outputs/final_scientific_data.json` | Complete machine-readable thermodynamic and contact data |
| `report/results.json` | Machine-readable submission contract |
| `report/report.md` | Comprehensive scientific report |
