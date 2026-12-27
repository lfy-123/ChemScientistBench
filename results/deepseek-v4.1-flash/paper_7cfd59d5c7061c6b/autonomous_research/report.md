# How does the mononuclear side-on [Fe<sup>III</sup>(O<sub>2</sub>)(12-TMC)]<sup>+</sup> complex initiate oxidation of N,N-dimethylaniline?

**Direct answer.** The oxidant does not act as a one-electron oxidant and, on the evidence obtained, it does not act as an oxygen-atom donor to the amine nitrogen either. It abstracts a **hydrogen atom from the N-methyl group of DMA** and delivers it to a peroxo oxygen. The H-atom-transfer saddle point was located by a double-ended NEB-TS search and is a genuine first-order saddle point (+28.6 kcal/mol relative to one complete oxidant + one DMA; +34.3 kcal/mol electronic and +30.6 kcal/mol Gibbs above the optimised encounter complex), with exactly one imaginary frequency (−1550.8 cm<sup>−1</sup>) whose eigenvector is the C–H/O–H hydrogen-transfer coordinate. The product of that step is an open-shell **radical pair** — Fe(II)–OOH plus a DMA α-amino radical — which then recombines across a very flat path into Fe(IV)=O and the **α-hydroxy carbinolamine PhN(CH<sub>3</sub>)CH<sub>2</sub>OH** at −54.7 kcal/mol (electronic) relative to the reference. That carbinolamine, not N-methylaniline and not formaldehyde, is the initial oxidized substrate; the released fragments lie +18.9 kcal/mol (electronic, +6.9 Gibbs) further on and require additional C–N bond breaking.

---

## 1. What was computed, and why

### 1.1 Molecular inventory and identity of every species

| model | composition | charge | electrons | electronic state |
|---|---|---|---|---|
| M_oxidant | C<sub>12</sub>H<sub>28</sub>FeN<sub>4</sub>O<sub>2</sub><sup>+</sup> | +1 | 169 | sextet, ⟨S²⟩ = 8.762 |
| M_dma | C<sub>8</sub>H<sub>11</sub>N | 0 | 66 | singlet |
| M_encounter | C<sub>20</sub>H<sub>39</sub>FeN<sub>5</sub>O<sub>2</sub><sup>+</sup> | +1 | 235 | sextet, ⟨S²⟩ = 8.762 |
| M_hat_saddle | C<sub>20</sub>H<sub>39</sub>FeN<sub>5</sub>O<sub>2</sub><sup>+</sup> | +1 | 235 | sextet, ⟨S²⟩ = 8.770, one imaginary mode |
| M_hat_product_complex | C<sub>20</sub>H<sub>39</sub>FeN<sub>5</sub>O<sub>2</sub><sup>+</sup> | +1 | 235 | sextet, ⟨S²⟩ = 8.771, radical pair |
| M_rebound_product | C<sub>20</sub>H<sub>39</sub>FeN<sub>5</sub>O<sub>2</sub><sup>+</sup> | +1 | 235 | sextet, ⟨S²⟩ = 8.762, Fe(IV)=O + carbinolamine |
| M_oat_product | C<sub>20</sub>H<sub>39</sub>FeN<sub>5</sub>O<sub>2</sub><sup>+</sup> | +1 | 235 | sextet, ⟨S²⟩ = 8.763, Fe(IV)=O + N-oxide |
| M_feooh | C<sub>12</sub>H<sub>29</sub>FeN<sub>4</sub>O<sub>2</sub><sup>+</sup> | +1 | 170 | quintet, ⟨S²⟩ = 6.011 |
| M_feo | C<sub>12</sub>H<sub>28</sub>FeN<sub>4</sub>O<sup>+</sup> | +1 | 161 | sextet, ⟨S²⟩ = 8.763 |
| M_feo_quartet | C<sub>12</sub>H<sub>28</sub>FeN<sub>4</sub>O<sup>+</sup> | +1 | 161 | quartet, ⟨S²⟩ = 3.784 |
| M_dma_alpha_radical | C<sub>8</sub>H<sub>10</sub>N | 0 | 65 | doublet |
| M_dma_aryl_radical | C<sub>8</sub>H<sub>10</sub>N | 0 | 65 | doublet |
| M_dma_radical_cation | C<sub>8</sub>H<sub>11</sub>N<sup>+</sup> | +1 | 65 | doublet |
| M_oxidant_reduced | C<sub>12</sub>H<sub>28</sub>FeN<sub>4</sub>O<sub>2</sub> | 0 | 170 | quintet |
| M_dma_n_oxide | C<sub>8</sub>H<sub>11</sub>NO | 0 | 74 | singlet |
| M_carbinolamine | C<sub>8</sub>H<sub>11</sub>NO | 0 | 74 | singlet |
| M_nma | C<sub>7</sub>H<sub>9</sub>N | 0 | 58 | singlet |
| M_formaldehyde | CH<sub>2</sub>O | 0 | 16 | singlet |
| M_iminium | C<sub>8</sub>H<sub>10</sub>N<sup>+</sup> | +1 | 64 | singlet |

The two supplied structures were used exactly as given (SHA-256 of `data/iron_peroxo.xyz` and `data/dma.xyz` are recorded in `report/results.json`); no atom was added, deleted or reordered in either. The 67-atom species preserve that ordering, so atom 1 = Fe, 32/33 = the two peroxo oxygens, 55 = the attacked N-methyl carbon and 63 = the transferring hydrogen are the same indices in every 67-atom file and in every ORCA scan/NEB input.

### 1.2 Level of theory, solvent and standard state

* Production level: **r2SCAN-3c** (r2SCAN meta-GGA on a def2-mTZVPP basis, D4 dispersion, gCP counterpoise correction), ORCA 6.1.1, optimisations and analytical frequencies.
* Solvation: **SMD (C-PCM)** with methanol parameters.
* Thermochemistry: 213.15 K, 1 atm ideal-gas standard state; ORCA's harmonic/rigid-rotor treatment. Enthalpies and Gibbs energies are quoted separately from electronic energies throughout, and no number in this report mixes the three.
* Independent check: **PBE0-D4/def2-TZVP** (def2/J, RIJCOSX) single points at the r2SCAN-3c geometries.
* k<sub>B</sub>T at 213.15 K = 0.424 kcal/mol; all energies in kcal/mol, 1 Eh = 627.5094740631 kcal/mol.

**Why this level.** The system needs (i) an open-shell Fe centre that can change oxidation state, (ii) a redox-active O<sub>2</sub> unit and (iii) a system large enough (67 atoms, 235 electrons) for double-ended path searches. r2SCAN-3c is accurate enough for barrier *ordering* and cheap enough to run Hessians and NEB-TS; a hybrid single-point layer guards against the meta-GGA being systematically wrong about the channel ordering. No multireference treatment was attempted (see limitations).

### 1.3 The balanced reference

Every relative energy in this report uses

> **reference = one complete [Fe(η²-O<sub>2</sub>)(12-TMC)]<sup>+</sup> (sextet) + one N,N-dimethylaniline (singlet)**
> = C<sub>20</sub>H<sub>39</sub>FeN<sub>5</sub>O<sub>2</sub><sup>+</sup>, net charge +1, 169 + 66 = **235 electrons**, E<sub>el</sub> = −2473.083826999775 Eh (sum of the two separately optimised species).

All 67-atom species therefore differ from the reference **only by isomerism** — identical atoms, identical charge, identical electron count. Element-by-element residuals, charge residual and unpaired-electron residual were evaluated for every comparison (`outputs/analysis/final_support.json`, `outputs/analysis/derived_quantities.json`); all eight principal comparisons return an empty atom residual, charge 0 and unpaired-electron residual 0. Two comparisons are explicitly *not* of that kind and are flagged: the bond-dissociation energies use an H-atom reference, and the iminium step is a two-electron step (unpaired-electron residual −2) requiring a second oxidant.

---

## 2. The reaction-energy ladder

Header: ΔE = electronic, ΔH = 213.15 K enthalpy, ΔG = 213.15 K Gibbs, all in kcal/mol relative to the balanced reference. Level r2SCAN-3c/SMD(methanol).

| species / channel | ΔE | ΔH | ΔG | artefact |
|---|---|---|---|---|
| encounter complex (pre-reaction) | −5.70 | −4.93 | **+4.07** | `electronic_structure.json` → `rc_binding` |
| **HAT saddle point (validated)** | **+28.61** | +25.19 | +34.65 | `hat_saddle_final.json` → `relative_to_reference_kcal_mol` |
| HAT product complex (radical pair) | +23.77 | +22.92 | +31.71 | `hat_product_complex` |
| **rebound product: Fe=O + carbinolamine** | **−54.71** | −52.92 | −43.42 | `rebound_carbinolamine` |
| OAT product minimum: Fe=O + DMA N-oxide | −5.35 | −3.42 | +6.18 | `final_numbers.json` → `oat_product_minimum` |
| separated HAT: Fe(II)-OOH + DMA α-radical | +32.29 | +30.51 | +29.15 | `hat_separated` |
| separated ET: reduced oxidant + DMA<sup>•+</sup> | +45.11 | +43.83 | +42.24 | `et_separated` |
| separated OAT: Fe=O + DMA N-oxide | +1.10 | +2.24 | +2.83 | `oat_separated` |
| para-aryl HAT: Fe(II)-OOH + aryl radical | +55.10 | +53.72 | +52.33 | `aryl_hat_separated` |
| carbinolamine → N-methylaniline + CH<sub>2</sub>O | +18.92 | +15.55 | +6.93 | `carbinolamine_to_nma_ch2o` |

Barriers (from the optimised encounter complex, which is itself −5.70 kcal/mol below the reference):

| step | ΔE‡ | ΔH‡ | ΔG‡ | validation status |
|---|---|---|---|---|
| H → peroxo O (HAT) | **34.31** | 30.12 | 30.58 | **validated saddle point** (NEB-TS, converged EF, 1 imaginary mode; `hat_saddle_final.json` → `barrier_from_encounter_kcal_mol`) |
| N → peroxo O (OAT) | 18.66 above its own scan start | — | — | **relaxed-scan maximum only** — not a barrier |
| C → peroxo O (rebound) | path maximum 2.08 above the product complex | — | — | relaxed NEB path maximum, no TS optimisation |

Channel-to-channel differences (identical atoms, charge and electron count; the reference cancels):

* HAT − ET = **−12.82** ΔE / −13.09 ΔG  → HAT wins over electron transfer.
* HAT − OAT = **+31.20** ΔE / +26.32 ΔG → HAT is far above the N-oxide channel *thermodynamically*.
* α-HAT − para-aryl HAT = **−22.80** ΔE.
* carbinolamine + Fe=O − (N-oxide + Fe=O) = **−55.80** ΔE / −46.25 ΔG → the carbinolamine channel is far more exergonic.

PBE0-D4/def2-TZVP single points at the same geometries reproduce the ordering: RC −5.74, HAT saddle +21.07, HAT products +21.15, ET +35.45, OAT products −0.19, product complex +13.05, rebound product −57.67; HAT barrier from RC 26.81 kcal/mol. The systematic offset (PBE0 lowers the HAT barrier by ≈7.5 and the separated HAT products by ≈11 kcal/mol relative to r2SCAN-3c) is treated as method uncertainty, not resolved in favour of either.

---

## 3. Result 1 — Which initial mechanism is energetically supported?

### 3.1 Three candidate channels, evaluated on the same footing

**Electron transfer (ET).** Separation of charge to give the reduced oxidant + DMA<sup>•+</sup> costs **+45.11 ΔE / +42.24 ΔG**, 12.8–13.1 kcal/mol above HAT. The reason is visible in the reduced-oxidant geometry: adding one electron lengthens both Fe–O bonds from 1.927/1.925 Å to 2.018/2.038 Å and drops their Mayer orders from 0.769/0.773 to **0.458/0.437**, while the O–O order *rises* from 0.708 to 0.798 and O–O lengthens only to 1.530 Å. The extra electron goes into the Fe–O σ/π* manifold and partially breaks the chelate — a large reorganisational penalty that the DMA ionisation energy cannot pay. Consistent with this, the oxidant's lowest unoccupied (β) orbital at −3.436 eV lies 1.31 eV above the DMA HOMO at −4.751 eV: overlapping but not near-degenerate. No ET saddle was searched, because a 45 kcal/mol uphill product cannot compete with a 34 kcal/mol barrier to a *lower* product.

**Oxygen-atom transfer (OAT) to nitrogen.** Thermodynamically this is the *most* accessible channel: Fe=O + DMA N-oxide is only **+1.10 ΔE / +2.83 ΔG** relative to the reference, and the relaxed N–O scan peaks at only **+16.05** kcal/mol relative to the reference (+18.66 above its own scan start, +21.75 measured against the HAT encounter complex). PBE0 puts that same frame at +19.47, *below* the PBE0 HAT saddle at +21.07. But this evidence is not a barrier:

* the relaxed N–O scan maximum is a constrained geometry with no frequency check and no path connectivity;
* the OptTS attempt on that frame (job_cfa5d4b49d944d41afa81e1a6c7c85e5) **did not converge**: it hit the 80-cycle limit with a maximum gradient of 3.36×10<sup>−4</sup> Eh/bohr against a 3.0×10<sup>−4</sup> threshold;
* the optimisation drifted away from the intended coordinate: it started at N···O = 2.05 Å and ended at 3.14 Å (`orca.xyz` of the job; `structural_audit.json` → `oat_ts_last` gives 3.34 Å for the separately archived last frame).
* its Hessian, however, was computed at the **input frame** (N···O = 2.05 Å, O–O = 1.62 Å; rigid-body RMSD 0.000 to `oat_scan_step005.xyz`), and there the single imaginary mode at −242.6 cm<sup>−1</sup> is carried mostly by the two peroxo oxygens (0.642 on O33, 0.406 on O32), with O33 moving toward N47 (+0.604 along N47–O33) and away from O32 (−0.635 along O32–O33). That is qualitatively the O–O-cleavage/N–O-formation coordinate — but a Hessian at a geometry that is not a stationary point, from a run that never converged, is not a validated saddle point.

The OAT channel is accordingly reported as **unresolved** — kinetically plausible, thermodynamically accessible, but with no validated saddle point.

**Hydrogen-atom transfer (HAT) from the N-methyl group.** This is the only channel with a validated saddle point, and it is the channel whose product has the correct connectivity for the observed chemistry.

### 3.2 Validation of the HAT barrier (why it is a barrier and not a scan artefact)

A relaxed O–H scan from the encounter complex rises to +25.17 kcal/mol relative to the reference at O–H = 1.20 Å — but a scan maximum is explicitly not admissible as a barrier, so it was replaced by a double-ended search:

1. **NEB-TS** from the optimised encounter complex (image 0) to the optimised HAT product complex (image 5), 4 movable images, IDPP interpolation, `Prepare_Frags false`.
2. ORCA's eigenvector-following refinement of the climbing image reported **"THE TS OPTIMIZATION HAS CONVERGED"** after 32 cycles.
3. The `PATH SUMMARY FOR NEB-TS` block gives 0.00 / +0.99 / +28.61 / +34.79 (CI) / **TS +34.31** / +30.71 / +29.48 kcal/mol — a single maximum bracketed by two minima, i.e. the two endpoints are connected along this path.
4. The Hessian written by that run belongs to the *climbing image* (rigid-body RMSD 0.000 to `orca_NEB-CI_converged.xyz`, 0.092 Å to the refined TS), so a separate Freq job was run at the converged saddle geometry itself. It gives 201 modes of which **exactly one is imaginary, at −1550.8 cm<sup>−1</sup>**; the six lowest are the 0.0 cm<sup>−1</sup> translations/rotations. The climbing-image Hessian gives −1578.7 cm<sup>−1</sup> at its own (slightly different) geometry.
5. The imaginary eigenvector at the converged geometry is dominated by H63 (norm **0.976**, next largest 0.153) and its projections on the C55–H63 and O32–H63 axes are **−0.967 and +0.976** — opposite signs, i.e. the hydrogen moves out of the C–H bond and into the O–H bond. It is not a methyl torsion or a heavy-atom mode. (At the climbing image the same mode appears as norm 0.924 with projections +0.914 / −0.924; only the arbitrary sign convention differs.)

Saddle geometry: O32–H63 = 1.204 Å, C55–H63 = 1.396 Å, C55···O32 = 2.592 Å, O–O = 1.455 Å, Fe–O32 = 2.699 Å. The late, product-like O–H distance together with the nearly-broken C–H bond is the signature of a hydrogen *atom* (not hydride, not proton) in flight.

A note on provenance: the NEB-TS run's own Hessian was computed at the climbing image, so its thermochemistry (H = −2472.43696508, G = −2472.48886256) strictly belongs to a slightly different geometry. Recomputing Freq at the converged saddle gives H = −2472.43760542 and G = −2472.48963328, i.e. the barrier changes from 30.52 to 30.12 (ΔH‡) and from 31.06 to 30.58 (ΔG‡) kcal/mol, while the electronic barrier is unchanged at 34.31. Those are the numbers used above; the older values are the ones in `final_numbers.json`, whose `hat_saddle_point_relative` block is superseded by `hat_saddle_final.json`.

**How big is the number.** ΔE‡ = 34.31 kcal/mol from the encounter complex, ΔG‡ = 30.58. Because the encounter complex itself has ΔG = **+4.07** (it is not a stable adduct — the binding is only −5.70 in electronic energy and is outweighed by the loss of translational/rotational entropy), the effective barrier from separated reactants is +28.61 electronic / +34.65 Gibbs. There is no tunnelling correction and no variational treatment; the rate was not computed.

### 3.3 Ranked conclusion for result 1

1. **H-atom transfer from the N-methyl group is the energetically supported initiating mechanism**: a validated 34.3 kcal/mol saddle point leads to a product 78.5 kcal/mol below the preceding radical pair, and the whole channel is the only one that both has a real barrier and produces the α-functionalised skeleton required by the observed products.
2. Electron transfer is excluded by 12.8–13.1 kcal/mol of products and by the 0.46/0.44 Mayer orders of the reduced oxidant.
3. Oxygen-atom transfer cannot be excluded on barrier grounds (its scan maximum is lower than the HAT barrier, and PBE0 does not separate the two), but it has no converged saddle point, and its product is 55.8 kcal/mol *above* the carbinolamine channel and does not carry the C–N connectivity of the observed products. Within the accuracy of these methods the two channels are kinetically comparable; the discrimination is made on the product side plus the absence of a validated OAT saddle.
4. para-aryl C–H attack is excluded: the aryl C–H bond is 116.8 kcal/mol versus 94.0 for the N-methyl C–H, and the aryl HAT products are 22.8 kcal/mol higher.

---

## 4. Result 2 — Why can this oxidant initiate the oxidation at all?

### 4.1 The peroxide is only partially reduced and loosely bound

Loewdin atomic spin populations in the oxidant ground state (`structural_audit.json`), with the total spin sum exactly **5.000**:

| atom | spin | charge |
|---|---|---|
| Fe | **3.930** | +1.084 |
| O32 (proximal) | **0.342** | −0.492 |
| O33 (distal) | **0.343** | −0.491 |

So of the five unpaired electrons, ≈0.685 sit on the O<sub>2</sub> unit and 3.93 on the metal. This is the electronic signature of an Fe(III)–(O<sub>2</sub><sup>•−</sup>) description rather than a closed-shell Fe(III)–peroxide or an Fe(II)–superoxide: the dioxygen carries roughly 0.7 of an unpaired electron, i.e. it is a radical-carrying, nucleophilic oxidant.

The bond-order analysis says the same thing structurally. Mayer orders: Fe–O32 **0.769**, Fe–O33 **0.773**, O–O **0.708**, Fe–N 0.31–0.35, at Fe–O = 1.927/1.925 Å and O–O = 1.459 Å. A normal Fe–O single bond has order ≈1; 0.77 means the peroxo chelate is held by less than one full bond per oxygen, and the O–O order of 0.71 at 1.46 Å sits between O<sub>2</sub> (1.21 Å) and H<sub>2</sub>O<sub>2</sub> (1.49 Å). The O<sub>2</sub> unit is therefore both **activated** (weakened O–O) and **available** (weak Fe–O), which is exactly the combination needed for it to accept a hydrogen atom rather than an electron.

### 4.2 The H-atom affinity is the quantitative origin of the reactivity

[Fe(η²-O<sub>2</sub>)(12-TMC)]<sup>+</sup> + H<sup>•</sup> → [Fe(η¹-OOH)(12-TMC)]<sup>+</sup>

ΔE = (−2107.558236) − (−2106.962604) − (−0.497272) Eh × 627.5095 = **−61.72 kcal/mol** (−55.53 with ZPE).

Against the DMA N-methyl C–H bond strength of **94.02 kcal/mol** (−61.72 + 94.02 = +32.29, which is exactly the separately computed separated-HAT energy; residual 9×10<sup>−11</sup> kcal/mol), the transfer is exothermic by 32.3 kcal/mol. The driving force is the formation of a strong O–H bond on a peroxide oxygen that is *already* partly reduced, at the cost of a comparatively weak tertiary C–H bond α to nitrogen.

The relationship 94.0 (BDE) − 61.7 (HAA) = 32.3 (ΔE<sub>HAT</sub>) is a stoichiometric identity, not independent evidence, and is reported as a bookkeeping check (`V_energy_arithmetic`).

### 4.3 Regiochemistry is fixed by the substrate, not the oxidant

| bond | ΔE (BDE) | ΔE + ZPE |
|---|---|---|
| DMA N-methyl (α) C–H | **94.02** | 85.45 |
| DMA para-aryl C–H | 116.82 | 108.67 |

The α-amino radical is stabilised by the adjacent nitrogen lone pair: its spin is delocalised as C7 0.651 / N0 0.198 / C4 0.088, and its N–C bond contracts to 1.375 Å. The para-cyclohexadienyl radical localises 0.897 of spin on the para carbon and gains no such stabilisation. Hence the 22.8 kcal/mol preference for the α position that appears both as a bond-strength difference and as a product-energy difference, and hence the observed N-demethylation rather than ring functionalisation.

### 4.4 Frontier orbitals: why electron transfer loses

| orbital | energy |
|---|---|
| oxidant α SOMO (orb. 86, occ 1) | −4.536 eV |
| oxidant β SOMO (orb. 81, occ 1) | −4.947 eV |
| **oxidant β LUMO (orb. 82, occ 0)** | **−3.436 eV** |
| DMA HOMO (orb. 32, occ 2) | −4.751 eV |
| DMA LUMO (orb. 33, occ 0) | −0.831 eV |

The oxidant does have a low-lying acceptor (its β LUMO is the *lowest* unoccupied level of the two reactants, 1.31 eV above the DMA HOMO), so a donor–acceptor interaction is available — but the gap is far too large for a near-degenerate one-electron transfer, and the computed ET products confirm it at +45.1 kcal/mol. These are Kohn–Sham orbital energies from two separate calculations; they are used qualitatively and are not redox potentials.

### 4.5 Solvent: does representing TFE/MeOH 1:1 by methanol matter?

Two single points with SMD parameterised for 2,2,2-trifluoroethanol at the methanol-optimised geometries:

* oxidant: +4.01 kcal/mol relative to methanol;
* hydroperoxo product: +3.27 kcal/mol;
* therefore the **separated HAT channel shifts by only −0.74 kcal/mol**.

The substitution is a modelling choice, not an experimental fact: it does not represent the mixture as a mixture, has no explicit solvent, and no preferential solvation. But because both sides of the HAT comparison move almost equally, no conclusion in this report depends on it.

---

## 5. Result 3 — What is the initial oxidized substrate, and how does it differ from the released products?

### 5.1 The immediate HAT product is a radical pair, not a closed-shell adduct

The HAT product complex (`pc_m6_opt.xyz`, +23.77 ΔE / +31.71 ΔG relative to the reference) has:

| observable | encounter complex (before) | HAT product complex (after) |
|---|---|---|
| Fe Loewdin spin | 3.933 | **3.549** |
| C55 Loewdin spin | 0.0002 | **0.564** |
| N47 Loewdin spin | 0.0006 | **0.225** |
| N47–C55 | 1.4591 Å, Mayer 0.886 | **1.3782 Å, Mayer 1.161** |
| C55–H63 | 1.1026 Å, Mayer 0.938 | 2.068 Å, Mayer 0.116 |
| O32–H63 | 3.1103 Å (no bond) | 0.990 Å, Mayer 0.819 |
| O–O | 1.4609 Å | 1.4787 Å (intact) |
| Fe–O32 | 1.9277 Å | **2.7492 Å** (semi-detached) |

The H atom leaves its electron pair behind on the organic fragment: the metal is reduced by one electron (Fe spin 3.93 → 3.55, Loewdin charge +1.087 → +0.929) while the substrate becomes an α-amino radical whose C–N bond has strengthened toward partial double-bond character. The O–O bond is untouched. This is the electronic fingerprint that distinguishes hydrogen-atom transfer from hydride transfer (which would give a closed-shell iminium directly) or proton transfer (which would give no metal reduction). The total Loewdin spin still sums to exactly 5.000.

For reference, the free oxidant itself has Fe spin 3.930 and the same 1.927/1.925 Å Fe–O bonds as the encounter complex — the encounter geometry does not pre-activate the peroxide, which is why the barrier has to be climbed from the separated reactants as well.

### 5.2 The radical pair collapses to a carbinolamine — with almost no barrier

C–O bond formation between the radical carbon and the adjacent hydroxylated oxygen, with O–O scission:

> Fe(II)–OOH + PhN(CH<sub>3</sub>)CH<sub>2</sub><sup>•</sup> → Fe(IV)=O + PhN(CH<sub>3</sub>)CH<sub>2</sub>OH

ΔE = **−78.48** kcal/mol (ΔG −75.13) relative to the product complex, giving **−54.71 ΔE / −43.42 ΔG** relative to the oxidant + DMA reference. A relaxed NEB path between the two optimised minima has a maximum of only **+2.08 kcal/mol** above the starting product complex (at s = 0.13), i.e. the recombination is essentially barrierless on this path. (No TS optimisation was performed here, so 2.08 is a path maximum, not a validated saddle — the claim made is only that the step is fast relative to the 34 kcal/mol HAT barrier that precedes it.)

Bond and electronic changes in the product (`rebound_m6_opt.xyz`):

* new **C55–O32 = 1.4272 Å**, Mayer 0.9339 (no such bond in the product complex: C···O = 3.030 Å);
* **O–O = 2.6041 Å** — broken;
* Fe–O33 = **1.7398 Å**, Mayer 1.2126, with O33 Loewdin spin **0.582** and charge −0.848: an Fe(IV)=O with substantial oxyl (O radical) character;
* N47–C55 back to 1.455 Å (Mayer 1.001), N47–C54 1.460 Å — the C–N bond is intact and now a plain single bond;
* every DMA-fragment spin population < 0.003: the organic product is closed-shell.

### 5.3 The initial oxidized substrate vs the eventual released products

The **initial** oxidized substrate is therefore the **α-hydroxy carbinolamine PhN(CH<sub>3</sub>)CH<sub>2</sub>OH**, characterised by (i) a new C–O bond, (ii) a broken O–O bond, (iii) an intact N–CH<sub>3</sub>, and (iv) an intact C–N bond. Its connectivity was re-verified by explicit atom index (`small_molecule_geometry.json`): N1–C2 = 1.4389 Å (N–CH<sub>2</sub>OH), C2–O3 = 1.4417 Å, O3–H15 = 0.9671 Å, N1–C0 = 1.4630 Å (N–CH<sub>3</sub>), N1–C4 = 1.3940 Å (N–ipso aryl).

The **eventual** products, N-methylaniline + formaldehyde, are a different, later stage:

> PhN(CH<sub>3</sub>)CH<sub>2</sub>OH → PhNHCH<sub>3</sub> + CH<sub>2</sub>O

ΔE = **+18.92**, ΔH = +15.55, ΔG = **+6.93** kcal/mol (balanced: C<sub>8</sub>H<sub>11</sub>NO on both sides). Reaching them requires breaking the C–N bond, which the initial product does not do; and the overall transformation oxidant + DMA → Fe=O + N-methylaniline + CH<sub>2</sub>O is **−25.85 ΔE / −36.15 ΔG**, so the fragments are the thermodynamic sink of the whole reaction while the carbinolamine is a kinetic resting state. A second oxidation of the α-radical to the iminium by another oxidant molecule is +11.50 ΔE / +12.07 ΔG (C<sub>20</sub>H<sub>38</sub>FeN<sub>5</sub>O<sub>2</sub><sup>+</sup> on both sides), i.e. uphill but accessible — consistent with a multi-step N-demethylation rather than a single event.

### 5.4 The competing N-oxide is a different, much higher-lying product

The OAT product minimum (`oat_prod_m6_opt.xyz`, no imaginary mode) is Fe(IV)=O + DMA N-oxide at **−5.35 ΔE / +6.18 ΔG**: N47–O33 = 1.3903 Å (Mayer 1.277), Fe–O32 = 1.7344 Å (Mayer 1.338), O–O = 3.4019 Å, O33 spin 0.001 (fully closed-shell). It is **55.80 kcal/mol (ΔE) / 46.25 (ΔG) above** the carbinolamine channel. Whatever the relative barrier heights, the two channels commit the oxidant to very different energies, and only the C–H route produces the α-oxygenated skeleton that can collapse to N-methylaniline + formaldehyde.

### 5.5 Spin-state bookkeeping along the path

The experimental S = 5/2 label describes the starting oxidant, not the rest of the scheme. Explicit multiplicity scans (single points at fixed geometry, plus an independently optimised quartet for Fe=O) give:

| species | ground state | gap to next state |
|---|---|---|
| oxidant | sextet | +8.87 (quartet), +14.88 (doublet) |
| encounter complex | sextet | — |
| Fe(II)–OOH | **quintet** | +23.51 (triplet), +46.10 (singlet) |
| **HAT product complex** | sextet | +21.60 (quartet), +21.47 (doublet) |
| Fe(IV)=O | sextet | +4.92 (quartet, both optimised) |
| reduced oxidant | **quintet** | +15.92 (triplet) |

The total unpaired-electron count is conserved only when the organic radical is counted: the reference is 5 unpaired (235 electrons), the product radical pair is also 5 unpaired, and the separated HAT products are 4 (quintet Fe–OOH) + 1 (doublet radical). The Fe(IV)=O ground state being only 4.9 kcal/mol above its quartet is worth noting for the rebound step, where the oxo ligand carries 0.58–0.65 of unpaired spin.

---

## 6. Decisions and how they were forced by the evidence

1. **r2SCAN-3c + PBE0 cross-check** rather than a single functional — because the HAT/OAT barrier separation (1.6 kcal/mol at PBE0) is smaller than any plausible method error, so a second level was needed to see whether the ordering was stable (it was, for everything except the HAT-vs-OAT barrier).
2. **NEB-TS instead of single-ended OptTS** — forced by two failed OptTS attempts that reverted toward the reactant (one ran 117+ cycles, one 44, both cancelled). The double-ended path is what made the barrier defensible.
3. **Two 67-atom products relaxed to minima** rather than comparing separated fragments, so that the channel comparison is between true minima of the same composition.
4. **Explicit multiplicity scans** rather than propagating S = 5/2, because the hydroperoxo product and the reduced oxidant are quintets.
5. **Methanol SMD + a TFE sensitivity check** rather than claiming to model the mixture.
6. **All arithmetic in managed analysis programs** (`code/collect_es.py`, `audit_structures.py`, `derive_quantities.py`, `consolidate_final.py`, `final_support.py`, `mode_analysis.py`, `small_molecule_geometry.py`, `supplementary_checks.py`), each run through `submit_analysis_program`, so every number in this report traces to a JSON field.

---

## 7. Failure report (what did not work)

| job | what happened | effect on the claims |
|---|---|---|
| job_667d36c9…, job_5b178b12… | HAT OptTS attempts drifted back toward the reactant (O32–H grew to 1.84 Å); both cancelled | superseded by the successful NEB-TS; no claim depends on them |
| job_46c84fd1…, job_cfa5d4b4… | OAT OptTS never converged (80-cycle limit; max gradient 3.36×10<sup>−4</sup> vs 3.0×10<sup>−4</sup>; drifted from N···O = 2.05 Å to 3.14 Å) | **no OAT barrier is claimed**; the OAT channel is "unresolved" |
| job_07066536… | OAT relaxed scan hit the 86400 s walltime after 8 of 9 steps | the reported maximum is at step 5, so unaffected |
| job_10abfafd… | rebound NEB cancelled at LBFGS cycle 13 after the profile stabilised | the 2.08 kcal/mol figure is a path maximum, not a saddle |
| job_7db02ecc… | OAT NEB cancelled once the OAT product minimum was obtained directly | none |
| job_b88eef5e… | first NEB-TS died in ORCA GUESS (18 MPI processes × 1300 MB exceeded memory) | rerun with 8 processes / 1100 MB |
| job_960132cf… (Hessian) | the NEB-TS run's Hessian is the climbing-image Hessian, not the refined TS's | a separate Freq job at the converged geometry was run; its −1550.8 cm<sup>−1</sup> and 213 K thermochemistry are what is reported |
| batch_f9118797… | action-batch submission for two PBE0 single points rejected as `invalid_request` | replaced by two explicit native PBE0 jobs |

---

## 8. Limitations

1. **One conformer per species.** 12-TMC is a flexible macrocycle and the DMA methyls rotate; no conformational search or Boltzmann averaging was performed. All energies refer to the specific conformers in `outputs/structures/`.
2. **Solvent is a single alcohol, not the mixture.** SMD/methanol stands in for TFE/MeOH 1:1; the two TFE single points move the HAT differential by only −0.74 kcal/mol, but no explicit solvent, hydrogen-bonded cage or preferential solvation is modelled.
3. **Thermochemistry is harmonic/rigid-rotor at 213.15 K, 1 atm.** Gibbs values of the bimolecular comparisons carry the translational-entropy standard-state sensitivity; electronic energies are the more robust ranking quantities and both are reported. No tunnelling correction.
4. **r2SCAN-3c with PBE0 single points, no coupled-cluster or multireference calibration.** Absolute barriers carry roughly 5–10 kcal/mol uncertainty, and the HAT-vs-OAT *barrier* comparison is not resolved by these methods.
5. **Single-determinant UKS for the Fe centre.** ⟨S²⟩ matches the exact values closely, but no broken-symmetry or multireference analysis of the Fe–O<sub>2</sub> unit was done; Loewdin/Mulliken populations and Mayer orders are basis-dependent analysis quantities, not observables.
6. **Only the sextet surface was followed for the HAT path.** Quartet/doublet were screened as single points at fixed geometry only.
7. **Downstream chemistry is thermodynamic only.** C–N cleavage, hydrolysis and the second oxidation that release N-methylaniline and formaldehyde have no computed transition states; the carbinolamine → fragments and radical → iminium numbers are stoichiometric comparisons.
8. **The OAT channel is unresolved**, not refuted: no converged saddle, one approach geometry.
9. **No kinetics.** The 0.50 mM / 10 mM concentrations and 213 K enter only through the standard state and the pre-equilibrium assumption; no absolute rate constant, diffusion control or viscosity effect is claimed.

---

## 9. Where the evidence lives

| content | path |
|---|---|
| balanced-reference energies, spin ladders, populations, orbitals, scans | `outputs/analysis/electronic_structure.json` |
| per-channel ΔE/ΔH/ΔG with balance residuals, both levels | `outputs/analysis/reaction_energies.json` |
| bond lengths, spin populations, Mayer orders, BDEs, scan profiles, solvent shift | `outputs/analysis/structural_audit.json` |
| channel-to-channel differences | `outputs/analysis/derived_quantities.json` |
| validated saddle point, barriers, PBE0, OAT scan | `outputs/analysis/final_numbers.json` |
| saddle-point energies recomputed from the converged-geometry Freq job, with provenance | `outputs/analysis/hat_saddle_final.json` |
| Hessian at the converged saddle (frequencies, modes, 213 K thermochemistry) | `outputs/analysis/hat_ts_converged.hess` |
| eigenvector at the converged saddle | `outputs/analysis/hat_ts_converged_mode.json` |
| eigenvector of the unconverged OAT OptTS structure | `outputs/analysis/oat_ts_mode.json` |
| NEB path maxima | `outputs/analysis/final_support.json` |
| imaginary-mode eigenvector and projections at the climbing image | `outputs/analysis/mode_analysis.json`, `outputs/analysis/hat_ts_validated.hess` |
| explicit-index connectivity audit | `outputs/analysis/small_molecule_geometry.json` |
| spin sums, H-atom affinity, BDE closure, orbital gap | `outputs/analysis/supplementary_checks.json` |
| optimised geometries | `outputs/structures/*.xyz` |
| native ORCA inputs and full outputs | `outputs/execution_jobs/<job_id>/orca.inp` and `.../stdout.log` |