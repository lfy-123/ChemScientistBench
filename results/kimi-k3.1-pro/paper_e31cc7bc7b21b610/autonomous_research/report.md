# Short Ir–Ir contact in the Hap dimer

## Answer in brief

The calculated Hap dimer supports a **net, ligand-assisted, multi-orbital Ir–Ir bond**, not a ligand bridge and not a bond carried by the HOMO alone. The staggered, tightly optimized neutral singlet has an unsupported Ir–Ir distance of **2.5119746 Å**. Its occupied orbitals contain a direct Ir \(d_{z^2}\)-rich σ-type contribution, other metal–metal/metal–ligand combinations, and occupied antibonding or depletion terms. Low-lying unoccupied orbitals include the corresponding metal-axis antibonding/acceptor combinations. The four terminal ligands are electronically involved throughout this description.

The coordination units constrain the contact in two coupled ways. Their chelation fixes the metal orbital energies and donor hybridization, while their relative azimuth determines ligand/donor packing and which metal–metal and metal–ligand phase combinations are accessible. A more-eclipsed optimized structure is longer (2.6397135 Å), 7.64 kcal mol\(^{-1}\) higher in electronic energy, and a higher-order saddle. Rigid rotation at the short distance gives nonstationary, often very high-energy structures rather than alternative stable conformers.

The Hap result is qualitatively consistent with the experimental **2.5584(4) Å** unsupported contact and reported diamagnetism: the model has a short contact, closed-shell occupation, a 2.371 eV Kohn–Sham gap, and a locally stable restricted singlet solution. It is **0.04643 Å shorter than experiment**, so this is mechanistic agreement rather than exact prediction of the strapped Egan molecule. No unique experimental bond order is assigned.

## Model and methods

The calculated object is the complete **54-atom Ir\(_2\)(Hap)\(_4\), C\(_{24}\)H\(_{20}\)Ir\(_2\)N\(_4\)O\(_4\), gas-phase, neutral, multiplicity 1** model. Each Ir has two terminal Hap ligands in an approximately square-planar cis-N\(_2\)O\(_2\) environment. No ligand bridges the metals. Zero-based donor mapping is Ir0–O/N = 2, 3, 14, 15 and Ir1–O/N = 26, 27, 38, 39. The explicit ligand partitions used in the corrected analyses are:

- ligand 1: atoms 2–13 plus H50; ligand 2: 14–25 plus H51;
- ligand 3: 26–37 plus H52; ligand 4: 38–49 plus H53;
- unit 1: Ir0 and ligands 1–2; unit 2: Ir1 and ligands 3–4.

GFN2-xTB screening preceded gas-phase **ORCA 6.1.1 PBE0/def2-SVP/D4** optimizations with TightSCF, RIJCOSX/def2/J and tight geometry convergence. The def2 treatment replaces 60 core electrons per Ir: the wavefunction has 258 explicitly treated electrons, 129 doubly occupied MOs and 612 basis functions. Numerical 162×162 Hessians were used for both principal optimized structures. Frequencies below 10 cm\(^{-1}\) in magnitude were treated as numerical noise; this is a stated tolerance, not an uncertainty estimate.

Native ORCA RHF stability, Mayer and Löwdin analyses were supplemented by managed MO-wise analysis using \(C_L=S^{+1/2}C\). Populations are coefficient-square sums on explicitly assigned atoms. Signed shared terms are off-diagonal coefficient products, reported separately for Ir–Ir and metal–ligand blocks. They diagnose accumulation/depletion and phase, **not bond orders**. Virtual orbitals were analyzed using raw, unweighted composition; occupancy weighting would erase their information. The reconstructed \(2\sum D_L(A,B)D_L(B,A)\) descriptor is kept distinct from native ORCA Mayer output.

The final corrected comparative analysis has maximum \(|CSC^T-I|=2.21\times10^{-13}\), MO norm errors below \(2.1\times10^{-13}\), and a Löwdin-density trace of 258 electrons. Its output is `outputs/execution_jobs/job_e36783cb6acd4d449ef51993859d80ad/outputs/comparative_orbital_analysis_v33.json`; the compact summary is `outputs/execution_jobs/job_3b0b99dc21054e59a1caaa01cd2a1adb/outputs/comparative_summary_v2.json`.

## 1. Stable structure and coordination environment

### Staggered local minimum

The tightly optimized staggered energy is **−1652.755569022416 E\(_h\)**. The structure is preserved in `outputs/hap_pbe0_staggered.xyz` and its native log in `outputs/execution_jobs/job_c8d6d8758b29428fb006203c9918ad03/outputs/optimize_geometry/orca/bf9c5ea4cb5d/job.out`.

Its five reported imaginary modes are 3.5087, 2.9886, 1.3666, 0.7388 and 0.03135 cm\(^{-1}\), all below the 10 cm\(^{-1}\) tolerance. This supports a **local minimum at numerical tolerance**, not a global minimum.

| Structural quantity | Staggered value (Å) |
|---|---:|
| Ir–Ir | 2.5119746 |
| Ir1–O (two) | 2.0006257, 2.0006317 |
| Ir1–N (two) | 1.9362152, 1.9362092 |
| Ir2–O (two) | 2.0062343, 2.0061817 |
| Ir2–N (two) | 1.9312645, 1.9312851 |
| ligand C–O (four) | 1.3022192–1.3037075 |
| ligand C–N (four) | 1.3525788–1.3532166 |

These are two intact, closely matched cis-N\(_2\)O\(_2\) units, not a fragmented or ligand-bridged structure. The C–O and C–N lengths are consistent with delocalized metal–ligand bonding; they do not justify choosing one purely neutral aminophenol or fully quinonoid resonance form and assigning unique ligand oxidation states.

The closest cross-unit donor contacts are N39–O14 = 2.9007397 Å and N27–O2 = 2.9007700 Å, with the complementary O–N contacts at 2.94918/2.94920 Å. The closest Ir-to-other-unit-donor distances are about 3.296 Å, substantially longer than the primary metal–donor bonds. Thus the donor arrays pack around the metal contact without supplying a conventional bridging ligand.

### Other optimized structures

- **Eclipsed:** E = −1652.743393756306 E\(_h\), Ir–Ir = 2.6397135 Å, 7.6398 kcal mol\(^{-1}\) above staggered. Its imaginary modes are 102.8423, 18.2765, 17.7108, 12.4106 and 0.3441 cm\(^{-1}\). Four exceed the tolerance, so it is a **higher-order stationary saddle**, not a stable conformer or a simple one-mode transition state.
- **Intermediate:** E = −1652.755447662124 E\(_h\), only 0.0760 kcal mol\(^{-1}\) above staggered, Ir–Ir = 2.6308625 Å. It converged but has no completed frequency validation. It is therefore **not** called a verified minimum.

## 2. Net Ir–Ir bonding account

### Native population descriptors and closed-shell validation

At the staggered wavefunction, native ORCA reports **Mayer Ir–Ir = 0.7717**. Native Ir–O values are 0.7365/0.7365 and 0.7232/0.7233, while Ir–N values are 0.8831/0.8831 and 0.9100/0.9100. These support strong coordination and a nonzero metal–metal covalent interaction, but a scalar index does not by itself identify its orbital origin.

The lowest RHF stability-matrix eigenvalue is **0.00949431 E\(_h\)** and ORCA states that the wavefunction is stable. The zero-based HOMO128 and LUMO129 energies are −0.2011173666 and −0.1139778241 E\(_h\), giving a **2.3711877 eV Kohn–Sham gap**. Together, closed-shell occupation, local RHF stability and a finite gap are consistent with the diamagnetic singlet model. They do not calculate susceptibility, spin-state ordering or spin–orbit coupling.

The total Löwdin charges on Ir are −0.045940 and −0.042027 e. ORCA's Ir populations include core/semicore basis contributions under the ECP treatment; these numbers are **not evidence for Ir(0)**.

### Occupied bonding and antibonding terms

The clearest direct metal-axis contribution is occupied **MO105**:

| MO105 quantity | Value |
|---|---:|
| raw Ir1–Ir2 shared term | +1.3668111 |
| Ir1/Ir2 coefficient populations | 0.357685 / 0.371055 |
| Ir1/Ir2 \(d_{z^2}\) populations | 0.286868 / 0.298810 |
| Ir1-own-ligand / Ir2-own-ligand shared terms | +0.376178 / +1.443315 |

Its dz2-rich composition on both metals and positive Ir–Ir shared term identify a **direct σ-type bonding contribution**, while the metal–ligand terms show that it is not an isolated two-metal orbital. Its signed cube has a large amplitude at the nearest grid point to the Ir–Ir midpoint (−0.157499), providing spatial support for that assignment.

Other occupied combinations are also important. MO119 has Ir–Ir shared term **+1.8390055**, whereas MO121 has **−2.0508166**. Further occupied terms include MO118 = −0.898472, MO125 = +0.721829 and MO127 = −0.501122. Their compositions include substantial metal–ligand character, including terms involving the other unit's ligands in the delocalized molecular basis. Such cross-unit terms do not imply ligand bridges. Bonding and antibonding/depletion contributions therefore coexist; a net account must include both and must not simply sum the signed descriptors and call the result a bond order.

The **HOMO128 is not the Ir–Ir bond orbital**. Its Ir1/Ir2 coefficient populations are only 0.029029/0.027764, its own-unit ligand populations are 0.505345/0.437862, and its Ir–Ir shared term is only −0.017218. Deeper occupied MOs carry the principal direct metal–metal composition.

### Unoccupied acceptor and antibonding counterparts

Raw, unweighted analysis of the low virtuals gives:

| MO | raw Ir–Ir shared term | interpretation with composition |
|---|---:|---|
| LUMO129 | −0.178639 | metal/ligand π-type acceptor combination |
| MO130 | +0.835654 | positive shared metal/metal–ligand combination |
| MO131 | −1.234765 | dz2-rich metal-axis antibonding counterpart |

MO131 has Ir1/Ir2 \(d_{z^2}\) populations of 0.254335/0.257006. It supplies a clear unoccupied antibonding counterpart to the direct metal-axis interaction. These Kohn–Sham virtuals characterize possible acceptor/antibonding combinations; they are **not excited-state calculations**.

The net picture is consequently **multi-orbital covalent Ir–Ir bonding with a direct σ component, ligand-assisted combinations, occupied antibonding terms and low-lying unoccupied acceptor/antibonding orbitals**. This is stronger evidence than distance, a formal oxidation-state label, the HOMO or one scalar bond index alone.

## 3. Finite relative-orientation test

A rigid series was generated by rotating every atom of the lower coordination unit around the exact Ir–Ir axis with Ir2 as pivot. Ir–Ir and all within-unit internal coordinates were held fixed. Seven PBE0/def2-SVP/D4 single points were completed:

| imposed \(\theta\) (degrees) | electronic energy (E\(_h\)) | status |
|---:|---:|---|
| 0 | −1652.755539948173 | rigid nonstationary-series endpoint |
| 22.5 | −1652.458695877048 | explicitly nonstationary |
| 45 | −1652.354335794196 | rigid nonstationary |
| 67.5 | −1652.528656291450 | rigid nonstationary |
| 90 | −1651.715407615552 | rigid nonstationary |
| 135 | −1635.414490541439 | rigid nonstationary |
| 180 | −1652.755540018061 | C2-equivalent endpoint |

The 0° and 180° energies agree closely, supporting correct generation of the equivalent endpoints. The other large energies are **not conventional torsional barriers**: relaxation is forbidden, and strongly overlapping or poorly packed arrangements can be produced. The series is a finite test, not a complete orientational surface.

At 22.5°, an independent fresh-SCF EnGrad calculation gave total Cartesian gradient **RMS = 0.0143322790, MAX = 0.0769743841 and norm = 0.1824201306 E\(_h\)/bohr**, explicitly establishing nonstationarity. Its energy is 186.29 kcal mol\(^{-1}\) above the optimized staggered energy on the rigid model. This value illustrates the cost of forced packing at fixed metal distance and is not presented as a relaxed barrier.

Projected donor-plane-normal acute angles are 34.0488° for staggered, 4.5009° for optimized eclipsed, 56.5488° for rigid 22.5°, and 10.9512° for rigid 135°. They are plane-normal diagnostics, not the imposed azimuth itself.

The independently reconstructed Löwdin-density Ir–Ir diagnostic is 0.7136901 for staggered, 0.4990565 for the optimized-eclipsed GBW, 0.7259083 for rigid 22.5°, and 0.6350651 for rigid 135°. Even at fixed distance, the descriptor changes with arrangement. This reinforces that **distance alone does not specify the bond**.

The optimized eclipsed GBW also has different leading orbital combinations from staggered. Its occupied MO113 has Ir–Ir shared term +2.485258 and Ir \(d_{z^2}\) populations of about 0.3246 per center, occupied MO122 has −1.749901, virtual MO130 has −0.988870 with \(d_{z^2}\) about 0.2387 per center, and virtual MO131 has +0.748413. Equal MO indices across structures are not assumed to represent the same orbital; assignments are made separately from composition.

### Spatial evidence

Signed 50×50×50 MO and total-density cubes were generated for staggered, optimized eclipsed and rigid 22.5°. All 24 grids parsed with 125,000 values and 54 atoms. MO squared-amplitude grid integrals of about 0.979–1.017 support coarse spatial interpretation. The nearest-grid total-density midpoint values are 0.0821314, 0.0720796 and 0.0822708, respectively, in the ORCA cube convention.

These are descriptive spatial checks tied to the population assignments, not bond orders, Bader basins or normalized integrations. Total-density grid integrals (226.27, 304.42 and 230.51) are unreliable as electron counts because finite grids truncate compact core/semicore regions. `MOREAD NOITER` was used only to regenerate plots from converged GBWs; its dispersion-like energies and gradients were excluded.

### Eclipsed SCF-branch diagnostic

A separate fresh, non-TightSCF bond-order calculation at coordinates identical to the optimized eclipsed structure converged to a **different, higher-energy SCF solution**: −1652.680586428815 E\(_h\) with native Mayer Ir–Ir = 0.9354. The optimized eclipsed GBW has energy −1652.743393756306 E\(_h\) and reconstructed diagnostic 0.4990565. The 0.9354 value is therefore not assigned to the optimized eclipsed wavefunction and is not merged into its orbital series. This branch sensitivity is another reason not to infer a unique experimental bond order from a population index.

## 4. Connection to experiment

The Hap local minimum reproduces the essential qualitative observation: a very short, unsupported Ir–Ir contact in a closed-shell dimer with two terminal coordination units. Its 2.51197 Å distance is close to but 0.04643 Å shorter than the supplied 2.5584(4) Å experimental value. The multi-orbital, ligand-assisted bonding model explains why the contact can be short without a bridge, while the orientation tests explain why a short distance is not universally accessible to every relative arrangement.

The restricted singlet is locally stable and has a finite Kohn–Sham gap, consistent with the reported diamagnetism. This is not a magnetic measurement, a comparison of spin states, or an explicit spin–orbit calculation.

The straps, substituents and crystal environment of the full Egan molecule are absent. Consequently, the calculations do not establish the exact experimental geometry, a global conformational minimum, a unique experimental bond order, or quantitative crystal-phase energetics.

## Corrections, exclusions and reproducibility

The retained report uses only corrected managed analyses and actual native outputs. The following exploratory material is preserved but excluded from final numerical claims:

- orbital analyses v1–v4 used incorrect AO ownership and/or \(S^{-1/2}\) rather than \(S^{+1/2}\), producing impossible populations/shared terms;
- comparative v1 incorrectly applied a bohr conversion to coordinates explicitly declared as Angstrom;
- comparative v1–v2 and intermediate partition attempts used an invalid contiguous ligand split or incorrect boolean diagonal population conventions;
- the initial cube parser counted ORCA's dataset identifier as grid data (125,002 instead of 125,000 values);
- `MOREAD NOITER` EnGrad supplied only dispersion-like energy/gradient terms, not total physical values; fresh-SCF EnGrad replaced it;
- two early low-memory Hessian attempts lacked identity-bound Action results. Later successful high-memory Hessians supplied all frequency evidence; no result was resubmitted merely to repair an index.

The native structures, optimization logs, full Hessians, stability/population output, wavefunction export, rigid single points, fresh gradient, signed cubes, corrected executable analyses and actual SHA256 hashes are listed in `report/results.json`. The structured result and this report make the same distinction among a local minimum, a higher-order stationary saddle, a frequency-unvalidated optimization and rigid nonstationary points.

## Limitations

This work is limited to the neutral singlet gas-phase Hap model at PBE0/def2-SVP/D4 with scalar-relativistic ECP treatment. It does not provide a global-conformation search, a constrained-relaxed orientation path, full-Egan or crystal calculations, other spin-state orderings, explicit spin–orbit coupling, magnetic susceptibility, optical spectra, excited states, thermal free energies, or a unique experimental bond-order assignment. Population and orbital descriptors are basis dependent. All electronic energies are kept separate from experimental uncertainties and thermal quantities.
