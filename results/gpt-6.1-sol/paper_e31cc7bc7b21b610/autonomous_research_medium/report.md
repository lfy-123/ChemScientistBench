# Short Ir–Ir contact in neutral singlet Ir₂(Hap)₄

The complete gas-phase Hap model supports an appreciable **net covalent Ir–Ir interaction**, with a strong occupied axial σ contribution and an empty σ* counterpart. Metal–ligand-mixed π bonding is partly opposed by occupied π antibonding contributions; filled transverse d combinations do not justify assigning an additional full δ bond. The calculated short contact therefore cannot be explained by counting one attractive-looking orbital or by assigning a formal metal oxidation state. The orthogonal arrangement of the two N₂O₂ coordination units permits the shortest contact and lowest electronic energy among the finite arrangements tested, but rotation also changes ligand mixing, local distortion and interunit interactions.

The supported local minimum has **Ir–Ir = 2.48375 Å** at PBE0-D4/def2-TZVP. It is a neutral restricted singlet with 258 explicitly treated electrons. Its 156 vibrational frequencies are positive (lowest **8.71 cm⁻¹**), and its restricted wavefunction is stable against the tested RKS→UKS perturbations. These are local structural and electronic checks, not a global-minimum proof or a comparison with other spin states.

## Model, method and research sequence

The model is exactly **C₂₄H₂₀Ir₂N₄O₄, 54 atoms**, as defined by `data/Hap_core_identity.json`. Atom rows retain that file's atom IDs minus one as zero-based ORCA indices. Four complete O,N-chelating Hap ligands, including all four N–H groups, are present. Each Ir has two O and two N donors from two ligands. No bridging ligand or imposed Ir–Ir bond order was introduced. The experimental object is instead neutral **C₈₈H₁₀₄Ir₂N₄O₁₂**, containing two strapped Egan ligands (`data/dimer_identity.json`, `data/Egan_identity.json`). These are different molecular models.

All numerical chemistry and analysis ran through managed native ORCA or programmable analysis jobs. ORCA **6.1.1** used PBE0, D4 dispersion, RIJCOSX and def2/J. The default Ir def2 effective core potential replaces 60 electrons per Ir, incorporating scalar relativistic core effects; no explicit SOC was included. Final geometry, energy, stability, orbital and Hessian comparisons use **def2-TZVP, DEFGRID3 and VeryTightSCF**. Geometry refinement used TightOpt with RMS/max gradient thresholds of 10⁻⁵/3×10⁻⁵ Eh bohr⁻¹. Original native inputs and stdout files are retained under the job directories below.

The dependency-ordered workflow was:

1. Build identity-preserving 0°, 45° and 90° trial arrangements, then independently screen with PBE0-D4/def2-SVP. These were constructed seeds, not experimental coordinates.
2. Refine the 90° seed and the saved geometry from the 0° screening attempt at TZVP. Both gave essentially the same ±90° arrangement. Reuse these outputs for Hessians and electronic analyses.
3. Validate the refined structures using full analytic Hessians and restricted-to-unrestricted SCF stability analysis. The earlier SVP tiny imaginary mode (−1.78 cm⁻¹) disappeared on TZVP refinement; both TZVP structures have positive vibrational spectra (lowest 8.71 and 9.34 cm⁻¹).
4. Rotate one complete coordination unit from the TZVP minimum and independently optimize under a single O–Ir–Ir–O dihedral constraint at 0° or 45°. Reuse these geometries for matched TZVP electronic analyses, cubes and stability checks. Check full gradients to distinguish constrained from free stationarity.
5. Export the actual ORCA wavefunctions and overlap matrices with `orca_2json`; analyze all occupied and virtual MOs, generate spatial sections from native cube files, and consolidate the evidence in a final managed analysis.

These are electronic energies including the D4 correction. **No thermal energy, entropy, free energy, equilibrium constant or conformer population is reported.** Thus no molecular standard-state correction is applied. Frequency outputs' default thermochemistry is not used; any future thermal comparison would require 298.15 K and an explicitly declared molecular standard state.

## Structure and local environment

At the orthogonal local minimum, the projected O3–Ir1–Ir2–O27 twist is 89.9993°. Ir–O distances are **1.99407–1.99408 Å** and Ir–N distances **1.92067–1.92067 Å**. Each four-donor set is nearly planar (donor-plane RMS deviation **0.0383 Å**), while Ir lies **0.1869 Å** toward the other metal from that plane. The Ir–Ir axis is essentially perpendicular to both donor planes. The chelate bite angle is approximately **79.99°**; the trans O–Ir–O and N–Ir–N angles are approximately **171.45°** and **166.53°**. This is a distorted square-planar N₂O₂ environment with the partner metal in the axial direction, or square-pyramidal-like when the metal contact is counted as a fifth coordination contact.

The coordination units are planes stacked along Ir–Ir; “orthogonal” here describes their **in-plane donor/ligand orientation**, not perpendicular donor planes. This distinction matters for orbital overlap. The ligand geometry also participates: for one representative Hap ligand C–O is **1.3065 Å**, C–N **1.3527 Å**, and ring C–C bonds span **1.3748–1.4174 Å**. Together with the electronic mixing below, these intermediate bond lengths favor a delocalized metal/iminoxolene description; they do not select a unique localized ligand charge or metal d count.

The two TZVP starts give Ir–Ir distances of 2.48375 and 2.48370 Å and differ by only **0.0175 kJ mol⁻¹** in electronic energy. They are duplicate realizations of the same orientation basin, not two thermally distinct conformers. The finite seed search does not establish a global minimum.

## Electronic account: attraction, opposition and ligand participation

The reproducible analysis in `code/analyze_wave.py` uses native AO overlap S, MO coefficients C and occupations n. It checks CᵀSC = I (maximum error **4.24×10⁻¹²** at the orthogonal minimum), forms symmetric Löwdin coefficients S½C for atomic/angular weights, and computes each orbital's Ir–Ir overlap contribution as 2 Cᵢ,Ir1ᵀ S₁₂ Cᵢ,Ir2 per electron. The density is P = C n Cᵀ and the Mayer index is Σ(PS)μν(PS)νμ across the two Ir AO blocks. The complete MO tables, not only selected orbitals, are retained. Orbital indices below are **zero-based**; σ/π/δ labels describe dominant spatial character, not exact molecular symmetries or an energy decomposition.

| Orthogonal-structure MO(s) | Occupation | Ir1 / Ir2 / ligand Löwdin weights | Evidence and role |
|---|---:|---|---|
| 105 | 2 | 0.410 / 0.410 / 0.179 | Strong axial d(z²)/s σ component; continuous internuclear lobe; Ir–Ir overlap +0.1931 per electron. Supports bonding. |
| 117, 118 | 2 each | about 0.167 / 0.193 / 0.640, interchanged | d(xz)/d(yz) and ligand π mixtures; bonding-phase intermetal overlap, +0.0512 per electron each. Supports bonding but is not a pair of pure metal π bonds. |
| 119, 120 | 2 each | about 0.342 / 0.342 / 0.317 and 0.360 / 0.360 / 0.279 | Transverse d, δ-like combinations; little central-axis density and small negative overlap (−0.00210, −0.02201 per electron). Filled combinations do not supply a full extra δ bond. |
| 125, 126 | 2 each | about 0.056 / 0.327 / 0.616, interchanged | Occupied π antibonding mixtures, −0.0173 per electron each. Oppose the lower occupied π bonding contributions. |
| 127 | 2 | 0.124 / 0.124 / 0.752 | Ligand-rich axial mixture, with negative Ir–Ir overlap (−0.0368 per electron). Additional occupied opposition. |
| 128, HOMO | 2 | 0.023 / 0.023 / 0.955 | Mainly ligand; frontier electrons cannot be counted as localized metal d electrons. |
| 129, 130, LUMO pair | 0 | about 0.078 / 0.252 / 0.670, interchanged | Further π antibonding metal/ligand mixtures (overlap −0.0771 per electron if occupied). Their emptiness avoids additional antibonding occupation. |
| 131 | 0 | 0.295 / 0.295 / 0.411 | Axial d(z²)-rich σ* with an internuclear node; negative overlap −0.1053 per electron if occupied. Its emptiness preserves the occupied σ advantage. |

Unoccupied orbitals do not contribute occupied density or an occupied bond index. They identify the antibonding counterparts and show why a closed-shell occupied σ component can give net bonding. The occupied σ-like and π-like negative contributions also show why a naive σ²π⁴ count overstates the result. Ligand admixture is substantial even in the virtual σ* orbital, and dominates the π and frontier manifolds. A localized oxidation drawing is therefore a bookkeeping choice, not an independently determined electronic partition.

The occupied Ir–Ir overlap sum at TZVP is **+0.40477**, consisting of **+0.92040 positive** and **−0.51563 negative** contributions. The Mayer index is **0.93028**. These corroborate appreciable net bonding within this representation, but neither is a unique bond order. The caution is calculated, not generic: the SVP representation gave a Mayer index of **0.79345** and a total overlap population of **−0.32946**, despite the same recognizable σ/π spatial account and short geometry. The overlap population's sign is strongly basis-dependent. The TZVP Kohn–Sham gap is **2.5716 eV**; it is not an optical excitation energy or proof against multireference effects.

Spatial evidence comes from native **70×70×70** MO cubes. Signed sections at y = 0.45 bohr show a continuous central σ lobe for MO105 and a central node for σ* MO131. MO117 shows bonding π continuity; occupied MO125 and virtual MO129 show antibonding character. In a common cylinder centered at the Ir–Ir midpoint (radius and axial half-length each 1 bohr), the one-electron probabilities are **0.1738** for MO105, **0.01271** for MO117, **0.00790** for MO125 and **0.00200** for transverse MO119. These spatial probabilities are not bond orders and a single section does not show every three-dimensional lobe. Native cubes allow inspection beyond the displayed section.

![Orthogonal structure: signed orbital sections](../outputs/execution_jobs/job_94bedadcfbc24574855b20c8ffe866fe/outputs/spatial90/orbital_sections.png)

## Finite orientation test

The test asks whether the axial bond persists while the lateral metal/ligand contributions and preferred contact change with relative unit orientation. A complete upper Ir(Hap)₂ unit was rotated about Ir–Ir; then all coordinates except the single dihedral **D 2 0 1 26** were relaxed. The constraint targets were 0° and 45°. This is a finite relaxed comparison with the 90° free minimum, not a complete torsional surface or an isolated metal–metal energy decomposition.

| Arrangement | Ir–Ir / Å | Electronic energy / Eh | ΔE from 90° / kJ mol⁻¹ | Mayer Ir–Ir | Total occupied Ir–Ir overlap |
|---|---:|---:|---:|---:|---:|
| Free minimum, 89.9993° | 2.483753 | −1654.344665839 | 0 | 0.9303 | +0.4048 |
| Relaxed constraint, 45.0000° | 2.526396 | −1654.341145698 | +9.242 | 0.8770 | +0.4379 |
| Relaxed constraint, approximately 0° | 2.643776 | −1654.331850131 | +33.648 | 0.7404 | +0.2784 |

The arithmetic is ΔEθ = [Eθ − E90] × **2625.499639 kJ mol⁻¹ Eh⁻¹**. No zero-point or thermal term is included. The same composition, charge, multiplicity, functional, basis, ECP, grid and convergence settings apply to these entries.

The constrained optimizations converged in their free coordinate subspaces. Final reported RMS/max optimization gradients were **1.76×10⁻⁶/8.90×10⁻⁶ Eh bohr⁻¹** at 45° and **2.62×10⁻⁶/1.14×10⁻⁵ Eh bohr⁻¹** at 0°. The *full Cartesian* RMS gradients from the native `.engrad` files are **4.75×10⁻⁴** and **2.60×10⁻⁵ Eh bohr⁻¹**, respectively (maxima 0.00312 and 0.000141). Thus these are **constrained structures, not stable free conformers**. A full Hessian at 45° has positive vibrational curvatures (lowest 7.97 cm⁻¹), but this does not override its nonzero gradient. No saddle order or unconstrained minimum is assigned to either constrained structure; no Hessian was required to claim only constrained convergence at 0°.

Local coordination remains O₂N₂ but changes measurably. At 45°, Ir–O spans **1.9986–2.0071 Å**, Ir–N **1.9134–1.9211 Å**, and the donor-plane normals stay within 0.30° of the metal axis. At 0°, Ir–O spans **1.9855–2.0136 Å**, Ir–N **1.9083–1.9331 Å**, and both units tilt approximately **15.9°** relative to Ir–Ir. Thus the 0° response includes bending and donor inequivalence; its energy cannot be identified as a pure loss of a particular metal d–d overlap.

Matched analyses show occupied bonding σ and π lobes and empty antibonding counterparts at all three arrangements. At 45°, the occupied axial contribution is redistributed among MOs105,106,108,113; MO108 has a continuous internuclear lobe but only about **36% combined Ir weight**, compared with **82%** for MO105 at 90°. Its selected central-cylinder probability is **0.06091**; this is not a conserved single-orbital quantity across rotations. At 0°, the principal occupied σ-like MO114 has **53.5% combined Ir weight**, **46.5% ligand weight**, positive per-electron overlap **+0.1374**, and cylinder probability **0.1103**. Empty σ* changes from MO131 at 90°/45° to MO130 at 0°. Occupied π antibonding contributions remain; for example, at 0° MO124 has per-electron overlap **−0.0500**, while the HOMO128 becomes a metal-rich π antibonding mixture (**55.1% combined Ir**, overlap **−0.0721**). The KS gap decreases to 2.3361 eV at 45° and 2.1122 eV at 0°.

![45° constraint: signed orbital sections](../outputs/execution_jobs/job_25f97a4f4e184085a1210942bde5506b/outputs/spatial45/orbital_sections.png)

![0° constraint: signed orbital sections](../outputs/execution_jobs/job_b8bf1e14521942ce80a93ab4df1a11fa/outputs/spatial0/orbital_sections.png)

These results retain the hypothesis that relative unit orientation modulates the net interaction through a coupled metal–ligand orbital manifold. They reject a rigid explanation in which rotation simply switches off the axial σ bond. They also prevent a scalar-only causal explanation: the 45° overlap population increases slightly even as its energy rises, distance lengthens and Mayer index falls. The common σ/σ* topology plus changing π occupation character, ligand mixing and local distortion gives a more consistent account. The finite data do not uniquely partition orbital, electrostatic, Pauli, dispersion and deformation energies.

## Relation to the experimental observation

The experimental **2.5584(4) Å** contact and reported solution diamagnetism are supplied observations, not values calculated or fitted here. The unstrapped Hap model independently supports a stable singlet structure with a short unsupported contact and appreciable covalent metal–metal bonding. Its calculated distance is **0.07465 Å shorter** than the experimental Egan distance. This supports the qualitative inference that the experimental short contact can have a covalent component embedded in a delocalized metal/iminoxolene system, rather than requiring straps alone to hold two nonbonded metals together.

The calculation does not establish that the full Egan dimer adopts this exact orientation or has this exact orbital partition. Egan's straps, substituents, molecular stereochemistry, medium and crystal environment are absent. The supplied A,C experimental label is not assigned to the constructed Hap minimum. No other spin states were calculated, so agreement of a closed-shell model with diamagnetism is consistency, not proof of singlet ground-state ordering. Scalar-ECP PBE0-D4 and basis-sensitive density partitions cannot determine a unique experimental Ir–Ir bond order, localized oxidation states, or a dissociation energy. No full-Egan, SOC, optical, other-spin or complete orientational-surface claim is made.

## Evidence files and reproducibility

The machine-readable [results.json](results.json) registers SHA256 hashes, object/method/claim references and the following principal artifacts. Every original job directory also retains `request.json`, native input, staged XYZ, stdout/stderr and `collection.json`, preserving stable submission keys and receipts.

| Result | Native or managed evidence path |
|---|---|
| Main minimum | `outputs/execution_jobs/job_ee04379c221241dcb6381a6975064fb1/refine.xyz`, `stdout.log`, `refine.gbw` |
| Independent start, same basin | `outputs/execution_jobs/job_a4e8f8b54e994b21af75a18189ec79d7/refine.xyz`, `stdout.log` |
| Positive Hessians | `outputs/execution_jobs/job_ccd5b9e3a6f24a50bfcd79b5ded2f301/tzfreq.hess`, `stdout.log`; `outputs/execution_jobs/job_1ec7213dd1f54a82aba8c1192b3d93db/tzfreq8.hess`, `stdout.log` |
| Main stability and cubes | `outputs/execution_jobs/job_dbabe6e2fadc41819b4e56abf031e8d2/`; extra σ cube in `job_3636a7811c28470f8780c3578412b01a/` |
| 45° constraint | `outputs/execution_jobs/job_3e070f44ecae421e9abd8ac8e9525c09/constr45.xyz`, `constr45.engrad`, `stdout.log` |
| 0° constraint | `outputs/execution_jobs/job_1ea188b7f3ac4c32bcc9a223cf5837e1/constr0.xyz`, `constr0.engrad`, `stdout.log` |
| Matched stability/cubes | 45° `job_e2e06f41c6bc48699723f18b47611b4a/`; 0° `job_173b80502f4d445a92d8623e636128c9/` under `outputs/execution_jobs/` |
| 45° Hessian, nonstationary | `outputs/execution_jobs/job_fbdb41db5da64243bca406a9326fabd2/tzfreq.hess`, `stdout.log` |
| Complete native S/C/n exports | `wave.json` in export jobs `job_06e36f33699d48d6bf88634d61466e1c` (90°), `job_becbe28e93d54df58448ed377d31e7ca` (45°), `job_6f5cdef231374ac1a3b6b3ca568657b8` (0°) |
| Complete electronic analyses | `outputs/execution_jobs/job_1b044716b2b344a7946d7cde61fc4ff9/outputs/tz90_*`; `job_b4a0b429560b4349bd6d1b4eb8f45a51/outputs/tz45_*`; `job_65039df958964f879fd5c3b0c9093388/outputs/tzc0_*` |
| Consolidated evidence | [final_evidence.json](../outputs/execution_jobs/job_5f9b1f8fe8ce410a81cac4272f1b0c2b/outputs/final_evidence.json), [orientation_overview.csv](../outputs/execution_jobs/job_5f9b1f8fe8ce410a81cac4272f1b0c2b/outputs/orientation_overview.csv) |
| Reproducible programs | `code/build_seeds.py`, `make_twist_seeds.py`, `analyze_wave.py`, `spatial.py`, `compare_orientation.py`, `gradient_check.py`, `final_evidence.py`; native decks under `code/` |

Exploratory failures were retained: the initial SVP optimization/frequency combined job exceeded its memory limit during the frequency stage; a separate lower-memory frequency job completed. The 0° SVP screening process returned exit code zero but contained an ORCA GUESS error and was not treated as a converged result. Its saved geometry served only as a later TZVP starting point. One twist-seed analysis failed because an output helper name did not match its declaration; the corrected program completed with a new submission key. These failures supply no final numerical evidence. Resumed sessions reconciled existing job records and did not duplicate calculations to recover interrupted communication.

References: supplied identity/context files for composition and experiment; ORCA 6.1 local manual (geometry constraints, analytic frequencies, wavefunction stability and cube output); native ORCA `.bibtex` files for the exact method citations. Standard method references include Adamo and Barone, *J. Chem. Phys.* **110**, 6158 (1999), PBE0; Weigend and Ahlrichs, *Phys. Chem. Chem. Phys.* **7**, 3297 (2005), def2 bases; Weigend, *Phys. Chem. Chem. Phys.* **8**, 1057 (2006), def2/J; Caldeweyher et al., *J. Chem. Phys.* **150**, 154122 (2019), D4. Experimental bibliographic metadata beyond the supplied context was not independently retrieved.
