# Electron acceptance by PAl12 upon attachment of one and two B(C6F5)3 ligands

**Paper:** paper_c7217910ecbee1d9
**Question:** How does attaching one or two B(C6F5)3 ligands change electron acceptance by isolated gas-phase PAl12, and what electronic effects account for the changes across n = 0, 1 and 2?

## 1. Summary of the answer

The zero-point-corrected adiabatic electron affinity (AEA) of gas-phase PAl12 rises from **1.88 eV** for the bare cluster to **5.96 eV** with one B(C6F5)3 ligand and **6.90 eV** with two ligands (PBE0-D4, def2-SVP geometries, def2-TZVP single points; electronic-only values 1.87 / 5.87 / 6.88 eV). The increments are strongly non-additive: **+4.08 eV for the first ligand, +0.94 eV for the second** (electronic: +4.01 / +1.00 eV).

Two effects account for the change:

1. **Acceptor-orbital hybridization.** The bare cluster's acceptor orbital is a pure aluminium-shell LUMO (100% Al character, −2.65 eV). The Lewis-acidic boron centres of B(C6F5)3 mix into it: the ligand fraction of the neutral LUMO grows 0 → 5% → 32% along n = 0, 1, 2 and the eigenvalue drops to −3.65 eV. Even so, the anion frontier orbitals remain core-dominated (86–100% PAl12), i.e. the attached electron occupies mainly Al-shell orbitals.
2. **Anion-selective structural reconstruction (dominant).** The true endpoints are not intact Al←B Lewis adducts but **F-transfer-reconstructed adducts**: one (two) aryl-F atom(s) migrate from B(C6F5)3 to aluminium in the n1 neutral (anion), and two (three) in n2 (Al–F 1.67–1.69 Å, Mayer BO ≈ 1.1), while B stays bound to the cluster (Al–B 2.2–2.5 Å). Reconstruction stabilizes the anion by 4.73 eV (n1) and 7.67 eV (n2) versus 2.12 eV (n1) and 4.78 eV (n2) for the neutral — a differential stabilization of ≈ 2.6–2.9 eV that is the main driver of the AEA increase. Intact adducts remain as metastable minima (Al–B BO 0.66–0.80) with intact-motif AEAs of only 3.20 eV (n1) and 3.96 eV (n2) at SVP.

The bare 42-electron anion is a **triplet** (0.69 eV below the singlet), with the added spin delocalized over four Al atoms — superatom-**like** shell orbitals. A complete-shell (magic-number) assignment is *not* established: gaps are modest (1.6–2.3 eV), the anion is not closed-shell, and the frameworks distort on ligation.

## 2. Systems and conventions

| n | formula | atoms | neutral e | anion e | neutral state | anion state |
|---|---------|-------|-----------|---------|---------------|-------------|
| 0 | PAl12 | 13 | 171 | 172 | doublet (quartet +1.51 eV) | **triplet** (singlet +0.69 eV) |
| 1 | PAl12BC18F15 | 47 | 419 | 420 | doublet | singlet |
| 2 | PAl12B2C36F30 | 81 | 667 | 668 | doublet | singlet |

Atom mapping: XYZ row *i* (0-based) = map *i+1*; P = map 1; Al = maps 2–13; ligand A = maps 14–47 (B 14, C 15–31, F 32–47); ligand B = maps 48–81. Electron count N = 171 + 248n − charge. Spin parity: neutral → even multiplicity, anion → odd.

## 3. Methods

* **Structure construction.** All attachment motifs (vertex, bridge, antipodal, adjacent, mixed) built deterministically from the supplied P-centred Al12 icosahedron template (P–Al 2.6 Å) and idealized B(C6F5)3 propeller; deterministic ±0.08 Å perturbations for DFT starts.
* **GFN2-xTB screening** (`xtb 6.7.1`, `--gfn 2 --etemp 8000 --maxiterations 500`): Fermi smearing was required because the bare neutral has a near-zero SCF gap. Vertex starts dissociate; bridge/antipodal starts reconstruct by F transfer; the adjacent bis-ligand motif is sterically impossible (0.6 Å contacts; all SCF attempts failed).
* **DFT optimization** (ORCA 6.1.1, `PBE0-D4 D4 def2-SVP def2/J RIJCOSX Opt TightSCF`): 12 optimizations covering both structural families (intact vs reconstructed) for every (n, charge) plus the n0 quartet/triplet spin checks. All converged.
* **Single points** (`PBE0-D4 D4 def2-TZVP def2/J RIJCOSX TightSCF`) on the SVP geometries for the final energies.
* **ZPE** from GFN2-xTB Hessians at the DFT geometries (0 imaginary modes in all six ground-state Hessians).
* **Wavefunction analysis:** `orca_2json` (MO coefficients, basis, overlap) + fragment-resolved Mulliken gross populations of the frontier orbitals.

AEA(n) = (E + ZPE)neutral − (E + ZPE)anion, each species at its own relaxed minimum, free electron as zero.

## 4. Results

### 4.1 Adiabatic electron affinities

| n | endpoints (neutral / anion) | AEA electronic (TZVP//SVP) | **AEA ZPE-corrected** | AEA electronic (SVP) |
|---|---|---|---|---|
| 0 | n0_d / **n0_t (triplet)** | 1.867 eV | **1.879 eV** | 1.977 eV |
| 1 | n1_rec_d / n1_rec_s | 5.874 eV | **5.963 eV** | 5.809 eV |
| 2 | n2_rec_d / n2_rec_s | 6.878 eV | **6.903 eV** | 6.849 eV |

Increments: **AEA(1) − AEA(0) = +4.08 eV**; **AEA(2) − AEA(1) = +0.94 eV** (ZPE-corrected; electronic +4.01 / +1.00 eV). Basis sensitivity is small: the SVP→TZVP shift per AEA is ≤ 0.11 eV.

### 4.2 Structural endpoints

| state | family | key geometry | ΔE vs intact (SVP) |
|---|---|---|---|
| n1 neutral | reconstructed (1 F→Al, 1.685 Å) | B still bound (2.235 Å) | −2.12 eV |
| n1 anion | reconstructed (2 F→Al, 1.697 Å) | B bound (2.230 Å) | −4.73 eV |
| n2 neutral | reconstructed (2 F→Al, 1.673 Å) | both B bound; P–Al 2.44–3.53 Å | −4.78 eV |
| n2 anion | reconstructed (3 F→Al, 1.692 Å) | both B bound (BO 0.50–0.53) | −7.67 eV |
| n1/n2 intact | intact Al←B adducts | Al–B BO 0.66–0.80; all C–F intact | metastable |

### 4.3 Where the electron goes

* Neutral LUMO composition (TZVP): 100% Al shell (n0, −2.65 eV) → 95% core (n1, −3.15 eV) → 68% core / 32% ligand (n2, −3.65 eV, 10% on the B atoms).
* Anion frontier orbitals: SOMO of the n0 triplet and HOMOs of the n1/n2 anions are 86–100% on PAl12.
* Clean same-motif Mulliken response (intact family): added electron 64% core / 36% ligand (n1); 32% core / 34%+34% ligands (n2). The large ligand charges in the reconstructed anions (up to −1.96 e) come from the polar Al–F bonds created by F transfer, not from the attached electron itself. P keeps ≈ −1 e in every bare-cluster state.

## 5. Interpretation

The first ligand does two things at once: it hybridizes the cluster's Al-shell acceptor orbital with the borane's acceptor character (lowering it), and — decisively — it opens the F-transfer reconstruction channel, which is far more stabilizing for the anion than for the neutral. That differential stabilization, not the ligand's isolated electron affinity, produces the large first increment (+4.08 eV). After one ligand the cluster already possesses the reconstructed bonding pattern, so the second ligand adds a much smaller increment (+0.94 eV); the additive-increment model is rejected by the data.

The bare cluster behaves superatom-**like** (delocalized Al-shell orbitals; the 42-electron anion obeys Hund's rule with two electrons in near-degenerate shell orbitals), but the evidence does **not** establish a complete-shell (magic-number) electronic structure: gaps stay at 1.6–2.3 eV, the anion is a triplet rather than closed-shell, and ligation distorts the framework.

## 6. Uncertainty and scope limits

* One functional/basis family (PBE0-D4); SVP→TZVP shifts bound each AEA to ≈ ±0.15 eV; functional error not quantified.
* Vertical EAs not computed; the adiabatic values include the large F-transfer relaxation.
* ZPE from GFN2-xTB Hessians at DFT geometries (differences ≤ 0.09 eV; xtb notes the geometries are not xtb stationary points).
* Reconstruction search not exhaustive; intact endpoints lack DFT-level Hessian confirmation.
* Mulliken populations are partition-dependent.

## 7. Artifact trail

All numbers are taken from `outputs/analysis/aea_summary.json` (hash-verified). Optimized geometries: `outputs/dft_products/<endpoint>_opt.xyz`. Analysis tables: `outputs/analysis/dft_summary_final.json`, `outputs/analysis/mo_composition_final.json`, `outputs/analysis/dft_geom_report_r1.json`, `outputs/analysis/dft_geom_report_n2rec.json`, `outputs/analysis/atom_mapping.json`, `outputs/analysis/method_parameters.json`, `outputs/analysis/artifact_hashes.json`. Raw ORCA/xtb logs and decks remain at their original paths under `outputs/execution_jobs/<job_id>/`.
