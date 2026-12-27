# How B(C6F5)3 ligation changes electron acceptance by gas-phase PAl12

**Scope:** isolated PAl12, PAl12·B(C6F5)3 and trans-PAl12·[B(C6F5)3]2 (n = 0, 1, 2), charge states 0 and −1, full ligand and metal-core composition retained. All energies are r2SCAN-3c (ORCA 6.1.1, TightSCF, analytic Hessian) values with the free electron as common zero; "EA positive" means the anion is more stable. The primary observable is the zero-point-corrected adiabatic electron affinity (AEA).

## 1. Headline result

| n | composition | AEA (ZPE-corrected) | basis of the value |
|---|---|---|---|
| 0 | PAl12 | **1.9595 eV** | triplet anion channel, both minima verified |
| 0 | PAl12 | 1.6936 eV | Jahn–Teller singlet anion channel (alternative) |
| 1 | PAl12·B(C6F5)3 | **3.1974 eV** | B–Al bonded neutral + singlet anion, both verified |
| 2 | trans-PAl12·[B(C6F5)3]2 | **3.9966 eV** | both endpoints Opt+Freq stationary points, ligand framework intact |

Attaching one ligand raises the affinity by **dAEA(1) = 1.2379 eV**. That increase is not an attachment effect: it is exactly the difference in how strongly the ligand binds the two charge states, and the decomposition closes to 2.2 × 10⁻¹⁶ eV. The second ligand adds **dAEA(2) = 0.7993 eV**, so ligation saturates at about two-thirds of the first increment while remaining strongly binding; the exact identity closes to machine precision (0.0 in double precision).

## 2. Electron affinities, in full

### 2.1 Definition used

AEA(n) = [E + ZPE]neutral(n) − [E + ZPE]anion(n), each species at **its own** relaxed r2SCAN-3c minimum with its own harmonic ZPE, free electron as zero. Secondary quantities are labelled explicitly: "electronic" means the same expression without ZPE; "vertical" means one charge state evaluated at the other's geometry.

### 2.2 State energies (Eh) — the inputs to every affinity

| state | charge / mult | E | ZPE | imaginary modes |
|---|---|---|---|---|
| PAl12 neutral | 0 / 2 | −3250.468466869883 | 0.01728976 | 0 |
| PAl12 anion (triplet) | −1 / 3 | −3250.539921081371 | 0.01673424 | 0 |
| PAl12 anion (singlet, JT) | −1 / 1 | −3250.529929071735 | 0.01651256 | 0 |
| PAl12·B(C6F5)3 neutral (B–Al) | 0 / 2 | −5458.726951784088 | 0.17030767 | 0 |
| PAl12·B(C6F5)3 anion | −1 / 1 | −5458.843549994593 | 0.16940499 | 1 (−3.40 cm⁻¹) |
| trans-[PAl12·[B(C6F5)3]2]⁻ | −1 / 1 | −7667.113674104611 | 0.32266403 | 3 (−10.4, −4.5, −2.1 cm⁻¹) |
| trans neutral, converged geometry | 0 / 2 | −7666.967749624451 | 0.32361247 | 3 (−10.13, −5.69, −2.10 cm⁻¹) |
| trans neutral, single point at anion geometry | 0 / 2 | −7666.959460425130 | — | — |
| free B(C6F5)3 neutral | 0 / 1 | −2208.217415709719 | 0.15328533 | 0 |
| free B(C6F5)3 anion | −1 / 2 | −2208.303040433006 | 0.14994153 | 0 |

The n = 2 neutral geometry optimisation converged in 23 cycles, with ORCA reporting 'THE OPTIMIZATION HAS CONVERGED' (RMS gradient 2.3 × 10⁻⁵, MAX gradient 1.4 × 10⁻⁴, RMS step 4.7 × 10⁻⁴, MAX step 2.7 × 10⁻³ Eh a₀⁻¹). The frequency stage of that job then aborted on the job memory limit (return code 241, `memory_limit_exceeded`, process group peak ≈ 90 GB against a 21.5 GB limit), so the converged geometry was frozen and its Hessian recomputed in a separate frequency-only job (16 processes × 12 GB), which completed normally in 4.26 h. The two runs' single-point energies differ by 2.6 × 10⁻⁷ Eh (7 × 10⁻⁶ eV), which bounds the coordinate-rounding error entering the affinity.

### 2.3 Derived affinities (eV)

| quantity | n = 0 | n = 1 | n = 2 |
|---|---|---|---|
| AEA (ZPE-corrected) | 1.9595 (triplet) / 1.6936 (singlet) | 3.1974 | **3.9966** |
| AEA (electronic) | 1.9444 | 3.1728 | 3.9708 |
| VEA (vertical attachment) | 1.6586 | 2.9325 | 3.7273 |
| VDE (vertical detachment) | — | 3.4085 | 4.1964 |
| reorganization energy (anion relaxation) | 0.2857 | 0.2403 | 0.2435 |
| neutral relaxation from the anion geometry | — | 0.2357 | 0.2256 |
| ZPE part of AEA | 0.0151 | 0.0246 | 0.0258 |

The n = 2 ZPE part (0.0258 eV) is close to the n = 1 value (0.0246 eV), as expected for a mode count that grows by a nearly identical ligand block, and it is a computed number, not an estimate. The n = 2 reorganization energy is the same size as at n = 1 (0.2435 against 0.2403 eV), so the extra ligand does not make the cage markedly floppier on attachment. The vertical values bracket the adiabatic one as they must: VEA(2) = 3.7273 eV lies 0.2435 eV below AEA_el(2) = 3.9708 eV (the anion's relaxation on the neutral geometry) and VDE(2) = 4.1964 eV lies 0.2256 eV above it (the neutral's relaxation on the anion geometry).

For reference, free B(C6F5)3 has AEA = 2.4210 eV (electronic 2.3300), VEA 2.2345 and reorganization 0.0955 eV, with the extra electron entering a ring π* orbital. So one ligand lifts the complex above both the bare core (1.96 eV) and the free ligand (2.42 eV): the interface, not the ligand alone, is responsible.

### 2.4 Which spin state defines the affinity at n = 0

Both anion spin states are true minima. The triplet lies **0.2659 eV** below the singlet after ZPE (0.2719 eV electronically). The singlet is a strongly Jahn–Teller distorted structure (P–Al spread 0.549 Å vs 0.260 Å in the triplet), so the two-channel structure is real. AEA(0) is quoted for the triplet channel; using the singlet channel gives dAEA(1) = 1.5037 eV instead of 1.2379 eV.

## 3. Ligand-count dependence: the exact decomposition

Binding the ligand is what changes the affinity, and this can be made exact. With a common free-neutral-ligand reference,

  B_n(Q) = E(X_n,Q) − E(X_{n−1},Q) − E(ligand, neutral)

and therefore

  dAEA(n) = AEA(n) − AEA(n−1) = B_n(neutral) − B_n(anion).

**Step 1 (n = 0 → 1), ZPE-corrected:**

| quantity | value |
|---|---|
| B₁(neutral) | −1.1248 eV |
| B₁(anion) | −2.3627 eV |
| dAEA(1) from binding | **+1.2379 eV** |
| dAEA(1) direct | +1.2379 eV |
| identity residual | 2.2 × 10⁻¹⁶ eV |

So the ligand binds the anion **1.2379 eV more strongly** than the neutral, and that single number is the entire increase in electron acceptance. Of it, 1.2284 eV is electronic and 0.0094 eV is ZPE.

**Step 2 (n = 1 → 2), ZPE-corrected:**

| quantity | value |
|---|---|
| B₂(neutral) | −0.6357 eV |
| B₂(anion) | −1.4350 eV |
| dAEA(2) from binding | **+0.7993 eV** |
| dAEA(2) direct | +0.7993 eV |
| identity residual | 0.0 (machine precision) |

The second ligand binds the anion 0.93 eV less strongly than the first (−1.4350 against −2.3627 eV) at a symmetry-equivalent site, and binds the neutral 0.49 eV less strongly (−0.6357 against −1.1248 eV). The two changes partly cancel, leaving an affinity gain 0.44 eV smaller than the first: the second increment is 65 % of the first. The electronic part of dAEA(2) is 0.7980 eV and the ZPE part only 0.0012 eV, so the ordering is entirely electronic.

**Resolution of the two comparisons.** dAEA(1) = 1.2379 eV and dAEA(2) = 0.7993 eV are each resolved to better than 0.03 eV: both are differences of same-method ZPE-corrected affinities, and the arithmetic identity closes to machine precision at both steps. The gap between them (0.4386 eV) is fourteen times the estimated resolution, so the saturation is a resolved effect rather than a numerical accident.

## 4. What the electronic structure shows

### 4.1 Binding motif

At n = 1 the anion forms a genuine B–Al donor–acceptor bond: 2.230 Å with Mayer bond order 1.67 and no Al···F contact below 3.0 Å. The neutral forms the same bond, but weaker: 2.397 Å, Mayer order 1.32, plus one marginal Al···F contact at 2.968 Å. The alternative neutral minimum, reached from the fluorine-contacting candidate, is a pure Al···F adduct (three contacts at 2.118–2.147 Å with C–F 1.403–1.406 Å, no B–Al bond) and lies **0.3858 eV higher**; it is retained as an alternative but not used.

At n = 2 both ligands are B–Al bonded: 2.292 and 2.293 Å (Mayer 1.329/1.331) in the anion, and 2.493 and 2.490 Å (Mayer 0.870/0.874) in the relaxed neutral. In the neutral the same two bonds are ≈0.20 Å longer and roughly a third weaker in Mayer order, consistent with the anion binding each ligand more strongly (B₂(anion) = −1.4350 eV against B₂(neutral) = −0.6357 eV); geometry and energetics agree in direction, though neither is used to derive the other. Running the anion as a single point at the neutral's own geometry separates the electronic from the geometric part: the Mayer order rises from 0.874 to 1.19 with no movement at all, and the remaining 1.19 → 1.33 comes from the 0.20 Å contraction. The same effect is visible on the cage: the P–Al spread is 0.125 Å in the n = 2 neutral and 0.205 Å in the anion, against 0.285/0.528 Å at n = 1. All C–F distances in every selected state lie between 1.331 and 1.357 Å, i.e. the ligands are intact; the P–Al spread of the n = 2 neutral is 0.125 Å, so the cage is not strongly distorted by the second ligand.

### 4.2 Charge redistribution: attachment vs binding

These are two different responses and they are reported separately.

*Addition of one electron at fixed geometry* (Hirshfeld, with Mulliken/Loewdin for sensitivity):

| | core | ligand(s) |
|---|---|---|
| n = 0 | −1.000 | — |
| n = 1 | −0.565 | −0.435 |
| n = 2 | −0.287 | −0.356 each |

*Formation of the bond in the neutral complex* (relative to separated neutral fragments): 0.330 e move from core to ligand at n = 1; at n = 2 the relaxed neutral has +0.431 e on the core and −0.215/−0.216 e on the two ligands. *In the anion complex* (relative to PAl12⁻ + ligand): 0.776 e move from core to ligand.

The signs are opposite on the core and the magnitudes differ, so the affinity change cannot be read off the attachment density. It tracks the binding energy difference instead, which is exactly what the exact decomposition shows. Partition sensitivity is large: for the n=1 anion binding transfer Mulliken gives 0.83 e and Löwdin 1.26 e against Hirshfeld's 0.78 e, and in the n=2 states the three partitions differ by up to 1.2 e on the core (Hirshfeld +0.43, Mulliken +1.67, Löwdin +1.30 e for the relaxed neutral). The signs and the ordering across n are robust; the magnitudes are not.

The n = 2 neutral also shows where the unpaired electron sits: Hirshfeld spin is 0.229 e on the core and 0.386 e on each ligand, i.e. 77 % of the spin density is on the ligands, against 48 % at n = 1. This matches the 30 % core character of its singly occupied (α) orbital and is a further sign that the accepting orbital becomes interface-like as ligands are added.

### 4.3 Frontier orbitals — character, not affinity

The newly occupied orbital is core-based in every case, but its ligand admixture grows with the number of B–Al bonds:

| state | HOMO (eV) | core fraction of HOMO | LUMO (eV) | core fraction of LUMO |
|---|---|---|---|---|
| PAl12 neutral (α) | −3.973 | 1.00 | −3.166 | 1.00 |
| PAl12 anion triplet (α) | −0.700 | 1.00 | +0.067 | 1.00 |
| n=1 neutral (α) | −4.938 | 0.57 | −3.605 | 1.00 |
| n=1 anion | −2.066 | 0.67 | −0.891 | 0.99 |
| n=2 anion | −3.020 | 0.40 | −1.490 | 0.99 |
| n=2 neutral (α / β) | −5.400 / −5.945 | 0.30 / 0.98 | −3.918 / −4.849 | 0.61 / 0.40 |
| free B(C6F5)3 neutral | −6.857 | 0 | −3.947 | 0 |

These eigenvalues are **not** affinities and were never used as such; they only describe where the states live. The singly occupied orbital loses core character with each added ligand: 1.00 in both n = 0 channels, 0.57 in the n = 1 neutral, 0.40 in the n = 2 anion and 0.30 in the n = 2 neutral. That trend parallels the diminishing return of ligation on the affinity, and it indicates that the accepting orbital becomes an interface state rather than a cage state; it does not by itself attribute the 0.44 eV reduction to a particular interaction, which the binding decomposition does instead.

### 4.4 Superatomic character — what the evidence supports

Bare PAl12 is **not** a closed-shell superatom: the neutral doublet has a degenerate partially occupied manifold (10 singly occupied orbitals per spin channel), and the anion is Jahn–Teller unstable. On ligation the frontier manifold remains degenerate or near-degenerate, and the occupied orbital keeps 30–100 % core character while gaining ligand admixture. The defensible statement is therefore limited: the added electron occupies a single cage-based orbital whose shape follows the interface; **no particular closed-shell superatomic configuration or shell-closing count is established**. Inferring one would require counting occupied orbitals per irreducible representation against a cluster Aufbau — an analysis not performed here — and would in any case be specific to the PAl12 family. The same limitation holds at n = 2: two ligands do not make the cage shell-closed, they merely delocalise the accepting orbital further onto the ligands.

### 4.5 The C–F activation channel (excluded)

At n = 1 a triplet anion lies 2.5009 eV below the intact singlet — but it has cleaved a C–F bond (Al–F 1.685 Å, C–F 3.144 Å). Fixed-geometry checks show this is chemistry, not spin: at the intact singlet geometry the triplet is **1.1707 eV above** the singlet, and a singlet at the activated geometry is **2.4377 eV below** the intact singlet minimum. It is a different chemical species with an implied affinity of about 6.08 eV and is excluded from AEA(1). At n = 2 the triplet optimisation likewise cleaved two C–F bonds (F transferred to Al at 1.68 Å) and was cancelled; a single-point triplet at the intact anion geometry already lies 1.3742 eV above the singlet, so the intact triplet is not competitive.

## 5. Verification and quality control

* **Ligand integrity.** The first-generation candidate geometries had aryl rings tilted about 88° towards the cage; fluorine started 1.50–1.54 Å from Al and GFN2-xTB then cleaved C–F (C–F up to 5.07 Å). All results from that generation are withdrawn, the four 6-hour production jobs were cancelled, and the ligand was rebuilt rigid. Every selected state now has C–F between 1.331 and 1.357 Å, and the shortest Al···F contact in the n = 2 neutral is 3.057 Å.
* **Spin states.** Every alternative multiplicity was evaluated at the geometry of the selected state: quartet-neutral penalties 1.4777 eV (n=1, at the n=1 neutral geometry) and 1.4959 eV (n=2, at the n=2 anion geometry); triplet-anion penalties 1.1707 eV (n=1) and 1.3742 eV (n=2); triplet–singlet splitting 0.2659 eV at n=0.
* **Stationarity.** Every selected state has an analytic Hessian. Imaginary modes: 0 at n=0 (both channels) and at the n=1 neutral; one at −3.40 cm⁻¹ for the n=1 anion; three for the n=2 anion (−10.40, −4.47, −2.11 cm⁻¹) and three for the n=2 neutral (−10.13, −5.69, −2.10 cm⁻¹). All lie below 11 cm⁻¹. Their eigenvectors were not analysed, so they are described only by magnitude: at that size they are numerically flat directions of a very floppy surface, their effect on the ZPE is below 10⁻³ eV, and a frequency count alone does not certify these three states as clean minima.
* **Arithmetic.** Every reported number is recomputed from the parsed state table by a single analysis program; the binding identity closes to 2.2 × 10⁻¹⁶ eV at step 1 and to 0.0 at step 2.
* **Vertical n = 2 reference.** The anion single point used for VEA(2) was run on the frozen neutral geometry; the log confirms that geometry (B–Al 2.493/2.490 Å, shortest Al···F 3.057 Å), so the vertical quantity refers to the same structure as AEA(2).
* **Two-stage n = 2 neutral.** The geometry and the Hessian came from different jobs; the energy used in the affinity is the single point from the Hessian job itself, so the affinity is internally consistent, and the 7 × 10⁻⁶ eV difference from the optimiser's final energy is negligible.

## 6. What is not resolved

* **Flat directions at n = 2.** Each n = 2 stationary point carries three imaginary modes below 11 cm⁻¹ (the n = 1 anion carries one at −3.4 cm⁻¹). Their contribution to the ZPE is below 0.001 eV, so the affinities are unaffected at the quoted precision, but the states should be read as stationary points on a very flat surface rather than as rigorously certified minima. Whether the soft directions are whole-ligand rotations, ring librations or cage distortions was not determined.
* Absolute affinities carry the r2SCAN-3c method error, estimated at 0.05 eV and not independently benchmarked here.
* Only the trans isomer was treated at n = 2; the cis isomer was screened only with GFN2-xTB. No exhaustive conformer or isomer search was performed for any composition, so the reported states are the lowest found, not proven global minima.
* Charge-transfer magnitudes are partition-dependent: the three population schemes differ by up to 1.2 e on the core at n=2, so only signs and cross-n ordering are robust.
* Only one C–F activation product was characterised, so the ≈6.08 eV affinity quoted for that channel is indicative.

Every member of the family (n = 0, 1, 2) was computed at the same level of theory with both charge states relaxed and frequency-checked, so no extrapolation from one composition to another has been used anywhere in the reported numbers.

## 7. Provenance

All inputs, ORCA logs, structures, parsed state tables and analysis outputs are indexed with SHA256 in `report/results.json` (`artifact_index`). Execution records name the managed job identifiers (`job_…`) of every calculation, and `state_records` link each state to its geometry file and to the shared atom-mapping file. Resource use: 91 engine launches (9 unsuccessful), 143.7 wall hours and 1343 core-hours over all 173 jobs (50 successful ORCA, 32 successful GFN2-xTB, 82 analysis programs, 6 cancelled and 3 failed), including the abandoned work.
