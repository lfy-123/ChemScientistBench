# What the BDD → 3T-CN substitution does to a PM6 backbone segment

## 1. Direct answer

Replacing one BDD residue by 3T-CN at the matched terminal junction of a four-residue
PM6 segment does **not** change the donor electronic structure of that segment in any way
that this model can resolve. It changes the **polarity** of the segment by a factor of
about seven.

| Quantity (four-unit chains) | chain A: BDT-F–BDD–BDT-F–BDD | chain B: BDT-F–BDD–BDT-F–3T-CN | B − A |
|---|---|---|---|
| Vertical ionization potential (eV) | 5.501 | 5.544 | **+0.043** |
| HOMO (eV) | −4.628 | −4.671 | **−0.043** |
| LUMO (eV) | −3.255 | −3.275 | −0.020 |
| HOMO–LUMO gap (eV) | 1.373 | 1.396 | **+0.024** |
| Total dipole moment (D) | 0.822 | 6.243 | **+5.42** |
| Junction dihedral (deg) | 179.99 | −178.99 | 2.0 |
| Junction Mayer bond order | 0.506 | 0.494 | −0.012 |
| Junction C–C length (Å) | 1.4215 | 1.4240 | +0.0025 |

Every electronic-structure shift at chain level is ≤ 0.043 eV, i.e. at or below the
accuracy of the composite functional; the dipole shift is 5.4 D, i.e. two orders of
magnitude larger than the method error. The residue-level explanation is that 3T-CN and
BDD are near-degenerate in frontier energetics (vertical IP 6.926 vs 6.890 eV; gap 2.303
vs 2.244 eV) but differ by 5.15 D in permanent dipole (5.811 vs 0.665 D). The nitrile-bearing
terthiophene is polar, not a stronger donor.

Two further points belong to the answer:

* The constituent units **cannot** be used to predict the backbone. The HOMO difference
  between the 3T-CN and BDD species *changes sign* on incorporation: +0.061 eV for the
  isolated units, +0.023 eV for the BDT-F dimers, −0.043 eV for the four-unit chains. The
  gap difference collapses from +0.060 to +0.019 and +0.024 eV. What survives is the
  dipole difference (+5.15 → +4.46 → +5.42 D).
* The junction itself — the bond the substitution actually modifies — is unchanged in
  twist, length and bond order, so the substitution is electronically almost invisible
  *at the link* and expresses itself through the residue's own dipole.

The molecular contribution to aggregation that this model supports is therefore
electrostatic: the substituted segment carries a ~6 D dipole oriented 88° to the backbone
propagation axis, against a sub-1 D, 69° dipole in the reference segment. Whether that
raises inter-chain attraction is a **proposed bulk implication**, not a computed result —
see §5.

## 2. What was calculated, in what order, with what

The route followed the five stages of `computational_route.md`.

1. **Model construction** (`code/build_molecules.py`, job `job_44a9ae0203874efd99b98c1a3daf9f65`).
   Explicit-atom molecular graphs were built from the labelled residue definitions in
   `data/inputs/system.json` — BDD from the atom-by-atom B/U/V + SU/SV graph, 3T-CN with
   the nitrile on the central 3′ carbon, BDT-F with F at thiophene position 4. Every long
   alkyl was replaced by methyl; the two free backbone valences were capped with H. This
   gave seven systems: BDT-F (C20H12F2S4), BDD (C20H12O2S4), 3T-CN (C15H11NS3), the two
   BDT-F–X dimers (C40H22F2O2S8, C35H21F2NS7) and the two chains
   A = C80H42F4O4S16, B = C75H41F4NO2S15. In chain B the third BDT-F α-carbon is bonded to
   the 3T-CN 5″ carbon, with the unprimed 5 position capped by H, as the task specifies.
   Formulas were verified against ring/π electron counts (DBE 14, 15, 11, 29, 25, 58, 54 —
   all integer and consistent).
2. **Conformers and geometries** (`code/build_molecules.py` + xTB 6.7.1, GFN2-xTB, tight).
   24 ETKDGv3 starts per molecule, UFF pre-relaxation, then GFN2 optimisation of the three
   lowest; the two lowest distinct minima per system were retained for the electronic
   comparison.
3. **Electronic structure** (ORCA 6.1.1, r2SCAN-3c = r2SCAN/def2-mTZVPP + D4 + gCP,
   `DefGrid3 NoSym TightSCF`, `%maxcore 2400–2500`, `%pal 6–10`), single points at the
   GFN2 geometries: HOMO/LUMO/gap, total dipole, Mulliken, Loewdin, Hirshfeld and Mayer
   populations, Mayer bond orders and per-MO Loewdin atomic populations.
4. **Donor strength** — unrestricted doublet cation single points at the neutral
   geometries (charge +1, multiplicity 2) for all seven systems, giving vertical
   ionization potentials; these were used instead of relying on Kohn–Sham orbital energies,
   which are not ionization energies.
5. **Junction shape** — relaxed 1D dihedral scans at GFN2-xTB with pysisyphus
   (rfo/lbfgs optimisers, baker/gau_loose convergence) on the BDT-F–BDD and BDT-F–3T-CN
   dimer junctions and on the third-BDT-to-fourth-unit junctions of both chains.
6. **Analysis** (`code/analyze_orca.py`, `code/final_comparison.py`): parsing, exact dipole
   partition μ = Σᵢqᵢrᵢ into neutralised intra-residue dipoles plus net-charge × centroid
   (charge-transfer) terms, frontier-orbital composition by residue, participation ratios,
   and the unit → dimer → chain transfer arithmetic.

Conditions throughout: gas phase, 0 K electronic energies, no solvent, no counterions, no
thermal or entropic contributions, no periodic boundary conditions, methyl side chains.

## 3. Key intermediate results

### 3.1 Constituent units — near-equal donors, very unequal dipoles

| unit | HOMO (eV) | LUMO (eV) | gap (eV) | vertical IP (eV) | dipole (D) |
|---|---|---|---|---|---|
| BDT-F | −4.887 | −2.370 | 2.517 | 6.555 | 0.001 |
| BDD | −5.192 | −2.949 | 2.244 | 6.890 | 0.665 |
| 3T-CN | −5.132 | −2.828 | 2.303 | 6.926 | 5.811 |

BDD is the better donor of the two substituents by 0.036 eV in vertical IP, and the better
one by 0.061 eV in HOMO energy — but the two measures disagree in size, and both are small.
The dipole difference is 5.15 D. The nitrile is what makes 3T-CN polar; it is not what makes
it a good donor.

### 3.2 Transfer to dimer and chain — the HOMO ordering inverts

| difference (3T-CN species − BDD species) | units | BDT-F dimers | four-unit chains |
|---|---|---|---|
| vertical IP (eV) | +0.036 | +0.016 | +0.043 |
| gap (eV) | +0.060 | +0.019 | +0.024 |
| HOMO (eV) | +0.061 | +0.023 | **−0.043** |
| dipole (D) | +5.15 | +4.46 | **+5.42** |

The gap and IP differences keep their sign but shrink and then partially recover; the HOMO
difference reverses. This is the central "representation" result of the study: an ordering
read off isolated building blocks does not carry over to the assembled segment, and a
single number quoted for a fragment cannot be used to predict a backbone trend. The
physically defensible reading is *no resolvable change*: all four frontier differences at
chain level are ≤ 0.05 eV.

### 3.3 Junction comparison

Both chains keep the third-BDT-to-fourth-unit bond **trans-planar**: 179.99° in chain A,
−178.99° in chain B. The inter-unit Mayer bond order is 0.506 vs 0.494 and the bond length
1.4215 vs 1.4240 Å — differences of 0.012 and 0.0025 Å. The next bond inward behaves the
same way (0.496 vs 0.488). The HOMO remains predominantly on the third BDT-F unit in both
chains (46.7 % vs 42.6 %), and the LUMO is predominantly on the first BDD (49.7 % vs
58.2 %).

Relaxed torsion profiles (energies relative to the trans minimum, GFN2-xTB):

| junction | trans minimum | barrier | cis − trans |
|---|---|---|---|
| BDT-F–BDD (dimer) | 180° | 6.56 kcal/mol at 90° | +1.60 |
| BDT-F–3T-CN (dimer) | 180° | 5.46 kcal/mol at 80° | +1.99 |
| chain A third→fourth | 180° | 8.07 kcal/mol at 77° | +6.03 |
| chain B third→fourth | 180° | **not determined** (5/8 points, 180–120°; +4.22 at 120°) | — |

The dimer-level comparison is complete and shows that the substitution lowers the junction
rotation barrier by 1.1 kcal/mol while keeping the trans preference. The chain-B scan is
incomplete (see §6).

### 3.4 What the backbone does to both chains

Conjugating four residues closes the gap by 1.14 eV (chain A) and 1.12 eV (chain B)
relative to isolated BDT-F, and spreads the HOMO over 41.8 and 43.6 atoms respectively,
against 13–15 atoms in the isolated units. This is the largest electronic effect in the
whole study and it is **common to both chains** — it is the effect of being a backbone, not
of the substitution. It also means the four-unit segment is not a polymer: the closure is a
finite-size effect and would not saturate at 1.1 eV in a long chain.

### 3.5 Where the chain dipole comes from

The exact dipole partition shows the chain A → chain B dipole increase is **not** charge
transfer. Net residue Loewdin charges stay below 0.031 e in both chains (Hirshfeld below
0.028 e), and the charge-transfer term is 0.500 D in chain A and 0.498 D in chain B —
unchanged. The contrast is carried by the intrinsic intra-residue dipole of 3T-CN
(2.91 D on the 3T-CN fragment in chain B) and by its orientation: the molecular dipole makes
69.1° with the backbone axis in chain A and 88.5° in chain B, i.e. essentially perpendicular
to the conjugation path in the substituted segment.

**Caveat that must travel with this result:** the Loewdin point-charge reconstruction does
not reproduce the ORCA total (3.63 vs 0.82 D for chain A; 3.24 vs 6.24 D for chain B),
because in the BDD-containing systems several large unit-local contributions cancel. The
absolute magnitudes of the partition are therefore not meaningful, and it is used here only
to exclude charge transfer as the origin of the contrast between A and B.

## 4. Conformer sensitivity

Second GFN2 minima give r2SCAN-3c single points for all four multi-residue systems. The gap
changes by at most 0.025 eV and the junction stays trans (177.4°–179.8°) with bond-order
changes ≤ 0.03, so the frontier and geometric conclusions are robust. The dipoles are less
stable: chain A goes from 0.822 to 2.736 D (a near-cancellation of larger residue vectors),
chain B from 6.243 to 5.180 D. The A-vs-B *contrast* survives in both conformers
(2.74 vs 5.18 D), but the fold-change should not be quoted as a precise number.

## 5. Computed relationships versus proposed bulk implications

**Computed (this work, gas-phase finite segments):** the substitution leaves vertical IP,
gap, HOMO/LUMO ordering and junction geometry essentially unchanged; it multiplies the
segment dipole by roughly seven and rotates it towards perpendicular to the backbone.

**Proposed, not computed:** that a larger, backbone-perpendicular permanent dipole increases
inter-chain electrostatic attraction and therefore favours aggregation in the bulk material.
Supporting this would require inter-chain binding energies or free energies, dielectric
screening, side-chain packing and morphology — all explicitly out of scope and none of them
calculated here. The model also cannot separate dipole–dipole from dispersion/π-stacking
contributions, cannot represent random-sequence statistics (a single 3T-CN in four residues
is not 5–20 % random replacement in a high polymer), and says nothing about device
performance, voltage or optimum composition.

## 6. Failures and incomplete work (reported as they happened)

* **Cation decks v1/v2 failed immediately.** `%scf SlowConv` (and `SlowConv true`) is not a
  valid identifier in ORCA 6.1; the whole `%scf` block was removed and all seven cation
  runs repeated successfully. The failed attempts are retained in the job logs.
* **BDT-F–3T-CN junction scan, first attempt:** `partial_success`, 1/9 points
  ("number of cycles exceeded"). Re-run with `baker` convergence, 300 cycles, rfo and
  `hessian_init=xtb` gave all 10 points.
* **Chain-B junction scan:** two attempts aborted with `RebuiltInternalsException`; the
  third ran with reversed atom indices, lbfgs and `hessian_init=unit`, produced 5 of 8
  points (180–120°) and was cancelled at the resource limit
  (`job_2bcaa16b9f1248eeae33b6e9e6def702` / `job_01dbb8016c98462780aa8076712a85c3`
  status records). **The chain-B torsion barrier is therefore unknown**; only the
  dimer-level junction comparison is complete.
* **Builder formula check:** `outputs/build_summary.json` reports `formula_ok = false` for
  chain A and chain B. This is a stale expected-string in the builder (`C80H46`,
  `C75H45`), not a chemistry error: the built formulas C80H42 and C75H41 are the ones
  consistent with the ring and π counts. The same file records the true built formulas.
* **UFF instead of MMFF:** MMFF94 could not type the quinoid BDD ring, so UFF was used
  unconditionally for pre-relaxation (the pre-optimiser only seeds the GFN2 optimisation).

## 7. Limitations in one place

Geometry optimisation is GFN2-xTB, not r2SCAN-3c: no DFT minima, no frequencies, no
thermal corrections. Two conformers per system only. Methyl side chains replace
2-ethylhexyl/n-octyl, removing side-chain steric and packing effects. Vertical (not
adiabatic) IPs from UKS doublets with mild spin contamination (<S²> 0.754–0.761). The
dipole partition is qualitative. The chain-B torsion profile is incomplete. Kohn–Sham
orbital energies are not ionization energies and are reported only alongside the explicit
ΔSCF values, precisely because the two disagree for BDD vs 3T-CN.

## 8. Evidence map

| file | contents |
|---|---|
| `outputs/analysis_results.json` | per-system parsed ORCA quantities, dipole partition, junction descriptors, scans, second conformers |
| `outputs/final_comparison.json` | unit → dimer → chain transfer arithmetic, size dependence, scan comparison and completeness |
| `outputs/build_summary.json`, `outputs/molecules/build_report.json` | formulas, atom labels by residue/role, connection-site indices, conformer lists |
| `outputs/molecules/*.xyz`, `outputs/xtb_opt/*.xyz` | constructed and GFN2-optimised geometries |
| `outputs/orca_sp/*_r2scan3c_sp.out` | r2SCAN-3c neutral and cation single-point outputs |
| `outputs/execution_jobs/<job_id>/…` | native job logs, pysisyphus scan data, failure records |
| `code/build_molecules.py`, `code/analyze_orca.py`, `code/final_comparison.py` | construction, parsing and comparison code |

Regenerating: run the three scripts in that order inside the managed runtime (`core`),
followed by the ORCA and xTB native jobs whose input decks are in `code/orca/` and whose
job ids are listed in `report/results.json` → `reproducibility.artifact_index`.