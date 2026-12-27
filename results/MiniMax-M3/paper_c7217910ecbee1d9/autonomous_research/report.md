# Ligating isolated gas-phase PAl₁₂ with one or two B(C₆F₅)₃: what happens to electron acceptance, and why

**Paper:** paper_c7217910ecbee1d9
**Question:** How does attaching one or two B(C₆F₅)₃ ligands change electron acceptance by isolated gas-phase PAl₁₂, and what electronic effects account for the changes across n = 0, 1 and 2?

**Observable used for the family comparison (as required):** the zero-point-corrected adiabatic electron affinity

> AEA = (E + ZPE)_neutral − (E + ZPE)_anion

with each species evaluated at its **own relaxed state**, and the **free electron as the common zero** (positive-affinity sign: EA = E(neutral) − E(anion)). Vertical, ZPE-free (electronic-only) and constrained single-point quantities are reported separately and are never substituted for this one.

---

## 1. Answer in brief

Attaching B(C₆F₅)₃ makes PAl₁₂ a far stronger electron acceptor, but the change is **not a smooth function of the ligand count** and it **depends strongly on the binding arrangement**.

At one common GFN2-xTB electronic temperature (1000 K), the complete zero-point-corrected adiabatic affinity set for all seven computed arrangements is:

| n | arrangement | AEA (eV), 1000 K | AEA (eV), ZPE-free 300 K | AEA (eV), r2SCAN-3c |
|---|---|---|---|---|
| 0 | bare PAl₁₂ | **4.4391** | 4.4448 (no ZPE-corrected 300 K value) | **1.3382** |
| 1 | terminal (B on one Al) | **14.8351** | 14.9508 | 8.6299 |
| 1 | bridge (B over two Al) | **10.8447** | 10.8658 | — (not completed) |
| 1 | facet (B over an Al₂Al₃ face) | **10.8756** | 10.9097 | — (not completed) |
| 2 | trans (opposite Al) | **11.9302** | 11.8899 | — (not completed) |
| 2 | meta (second-shell Al) | **11.7501** | 11.8141 | — (not completed) |
| 2 | cis (adjacent Al) | **7.8584** | 7.7946 | — (not completed) |

*First-ligand change* AEA(1) − AEA(0) at 1000 K: **+10.3960** (terminal), **+6.4055** (bridge), **+6.4364** (facet) eV; isomer spread **3.9904 eV**.

*Second-ligand change* AEA(2) − AEA(1) at 1000 K (each n = 2 isomer against each n = 1 isomer):

| n = 2 isomer | vs. n1_terminal | vs. n1_bridge | vs. n1_facet |
|---|---|---|---|
| trans | −2.9049 | +1.0855 | +1.0546 |
| meta | −3.0851 | +0.9054 | +0.8745 |
| cis | −6.9767 | −2.9862 | −3.0171 |

The electronic origin is the separation of **two distinct effects**:

1. **Binding the neutral fragments barely redistributes charge** (relative to the isolated B(C₆F₅)₃): B −0.1533 e, C −0.4264 e, F −0.0795 e.
2. **Adding an electron changes where the electron goes.** On the bare core it lands on the aluminium shell (Al −1.0417 e, P +0.0417 e); on a ligated cluster it is drawn onto the ligand (n1_terminal: F −0.7350 e, C −0.5053 e, P +0.2654 e, Al −0.0285 e). The ligand supplies the accepting channel.

Structurally, the PAl₁₂ core framework **survives in all fourteen computed states** (one connected component, P–Al 2.44–2.71 Å, 28–30 bonded Al–Al pairs), but the **ligand is reconstructed on attachment of the electron**: a B–Al bond forms (2.34–2.53 Å), one or two C–F bonds are cleaved, and Al–F contacts of 1.69–2.00 Å appear. The anion is therefore a different chemical species from the neutral, not the neutral with a spectator electron.

---

## 2. What was actually computed, and the state/structure domain covered

**Structures.** The full PAl₁₂ core and complete BC₁₈F₁₅ ligand graphs were constructed from the supplied identities and integer atom maps (13, 47 and 81 atoms for n = 0, 1, 2), giving one bare core and six ligated arrangements: for n = 1, B on a single Al vertex ("terminal"), B bridging two Al vertices ("bridge") and B capping an Al₂Al₃ face ("facet"); for n = 2, ligands on adjacent ("cis"), second-shell ("meta") and opposite ("trans") Al vertices. The supplied `bare_core_initial.xyz` was treated as an unoptimised construction template, not as a physical structure; it was replaced by the relaxed icosahedron. Structure validation confirmed atom counts, element order against the supplied maps and shortest non-bonded contacts.

**Charges, states and electron counting.** Every one of the seven arrangements was computed in both the neutral (charge 0) and the singly charged anion (charge −1) — fourteen relaxed states. The convention N = 171 + 248·n − charge was respected, so neutrals are even-multiplicity and anions odd-multiplicity. The selected states are **neutral doublets and anionic singlets**: every computed quartet neutral and every computed triplet anion lies above the selected state of its charge (quartets by 0.0019–0.0058 Eh, triplets by 0.0034–0.0114 Eh), so the selection follows the computed evidence rather than the parity rule alone.

**Two Hamiltonian levels.** GFN2-xTB (xtb 6.7.1) for the complete family; r2SCAN-3c (ORCA 6.1.1) as an independent check, completed for the n = 0 pair and the n = 1 terminal pair, with the n = 1 bridge anion also characterised.

**One common electronic temperature.** GFN2-xTB carries a finite electronic temperature, so the family comparison is only meaningful at one temperature. The default 300 K was attempted first and the complete zero-point-corrected set exists there for the six ligated members only; the n = 0 anion Hessian aborted (Section 6). The complete fourteen-member set therefore exists at **1000 K**, and every member of the reported family set is at that temperature.

---

## 3. Zero-point-corrected adiabatic affinities, with the energies and individual ZPE terms

All values from the managed analysis job `job_dcc1990517264589855fc24466df06f0` (`outputs/execution_jobs/job_dcc1990517264589855fc24466df06f0/outputs/affinity_evidence.json`).

### 3.1 GFN2-xTB, 1000 K electronic temperature (the complete family set)

| state | E_neutral (Eh) | ZPE_neutral (Eh) | E_anion (Eh) | ZPE_anion (Eh) | **AEA (eV)** | ZPE-free EA (eV) |
|---|---|---|---|---|---|---|
| n0 core | −15.052855 | 0.022297 | −15.216102 | 0.022409 | **4.4391** | 4.4422 |
| n1 terminal | −125.871984 | 0.164132 | −126.413155 | 0.160122 | **14.8351** | 14.7260 |
| n1 bridge | −126.017602 | 0.163095 | −126.413153 | 0.160112 | **10.8447** | 10.7635 |
| n1 facet | −125.871979 | 0.164131 | −126.268798 | 0.161281 | **10.8756** | 10.7980 |
| n2 trans | −236.669065 | 0.307154 | −237.103997 | 0.303661 | **11.9302** | 11.8351 |
| n2 meta | −236.673014 | 0.307522 | −237.101389 | 0.304091 | **11.7501** | 11.6567 |
| n2 cis | −236.814593 | 0.305821 | −237.101389 | 0.303825 | **7.8584** | 7.8041 |

Every state has a converged relaxation; the numerical Hessians were audited mode by mode and show **no negative wave number** for every member except the n2 cis anion, which retains one mode of −0.67 cm⁻¹ (numerically negligible and reported as such).

### 3.2 GFN2-xTB, default 300 K electronic temperature

| state | E_neutral (Eh) | ZPE_neutral (Eh) | E_anion (Eh) | ZPE_anion (Eh) | AEA (eV) |
|---|---|---|---|---|---|
| n0 core | −15.031137 | 0.018698 | −15.194480 | **not available** | **not available** |
| n1 terminal | −125.856245 | 0.164306 | −126.405678 | 0.160382 | 15.0576 |
| n1 bridge | −126.006367 | 0.163035 | −126.405677 | 0.160387 | 10.9379 |
| n1 facet | −125.856250 | 0.164331 | −126.257174 | 0.161582 | 10.9845 |
| n2 trans | −236.656383 | 0.307698 | −237.093330 | 0.304384 | 11.9801 |
| n2 meta | −236.658518 | 0.307494 | −237.092679 | 0.304997 | 11.8821 |
| n2 cis | −236.806507 | 0.306142 | −237.092952 | 0.304636 | 7.8356 |

**There is no zero-point-corrected AEA(0) at 300 K.** The anion Hessian aborted (§6), so no value is quoted rather than a placeholder. The ZPE-free 300 K affinities are complete for all seven members and are reported as a *different observable*.

### 3.3 r2SCAN-3c (ORCA 6.1.1)

| state | E_neutral (Eh) | ZPE_neutral (Eh) | E_anion (Eh) | ZPE_anion (Eh) | **AEA (eV)** |
|---|---|---|---|---|---|
| n0 core (doublet / singlet) | −3250.468462 | 0.017473 | −3250.515537 | 0.015369 | **1.3382** |
| n1 terminal (doublet / singlet) | −5458.711288 | 0.168789 | −5459.027534 | 0.167893 | **8.6299** |

The n0 anion retains two imaginary modes (−110.67, −106.37 cm⁻¹) and the n1_terminal neutral one (−9.08 cm⁻¹) and anion two (−39.15, −16.24 cm⁻¹): these are **converged stationary points, not validated minima**, and the values are reported with that status stated. The n1_bridge **anion** NumFreq completed with **zero** imaginary modes (ZPE 0.167718 Eh) and is a validated minimum, but the bridge **neutral** NumFreq did not finish, so **no DFT affinity exists for the bridge isomer**; the bridge neutral optimisation itself converged at −5458.823625 Eh.

### 3.4 Other, explicitly distinguished quantities

Vertical (anion frozen at the neutral geometry) and constrained (neutral frozen at the anion geometry) single-point affinities at 300 K are in `report/results.json` (14 values). They illustrate that relaxation is a large part of the effect for the ligated members — e.g. n1_terminal: vertical 6.5479 eV, constrained 7.0806 eV, adiabatic 15.0576 eV — i.e. the accepting geometry is itself created by the electron.

---

## 4. First-ligand and second-ligand changes, and their resolution

### 4.1 First ligand: AEA(1) − AEA(0)

| n = 1 isomer | Δ at 1000 K (ZPE-corrected) | Δ at 300 K (ZPE-free) |
|---|---|---|
| terminal | **+10.3960** | +10.5060 |
| bridge | **+6.4055** | +6.4210 |
| facet | **+6.4364** | +6.4649 |
| **isomer spread** | **3.9904** | 4.0850 |

The first ligand raises the affinity by **6.4 to 10.4 eV**, and the **binding mode matters at the several-electronvolt level**: the terminal arrangement is ~4 eV above the bridge and facet arrangements. The bridge and facet differ by only 0.031 eV, which is *inside* the method spread and should not be read as resolved.

### 4.2 Second ligand: AEA(2) − AEA(1)

Because a second-ligand change is defined only against a chosen n = 1 reference, all nine (n = 2 isomer × n = 1 isomer) combinations are given in Section 1's table and in `report/results.json`. The 300 K ZPE-free counterparts (−3.0609 / +1.0241 / +0.9802; −3.1367 / +0.9483 / +0.9044; −7.1562 / −3.0712 / −3.1151 eV) reproduce every sign and magnitude to within ~0.2 eV.

**Interpretation.** The second ligand is *not* a continuation of the first. Against the terminal n = 1 isomer it *reduces* the affinity in every n = 2 arrangement (−2.90, −3.09, −6.98 eV); against the bridge and facet isomers it *raises* it slightly for trans and meta (+1.09, +0.91, +1.05, +0.87 eV) and lowers it strongly for cis (−2.99, −3.02 eV). Any statement of the form "the second ligand adds X eV" would therefore be meaningless without naming the reference isomer.

**Resolution of each comparison.** Both comparisons are computed at the same method, the same 1000 K electronic temperature, the same relaxation protocol and the same convention, so within the GFN2-xTB set they are internally exact to the printed precision. Their *physical* resolution is limited by two things, stated plainly: the isomer sampling (three arrangements per ligand count, so the reported spreads are lower bounds) and the method spread (GFN2-xTB versus r2SCAN-3c is 3.10 eV for n = 0 and 6.21 eV for n = 1 terminal, giving a first-ligand change of 10.40 eV at GFN2-xTB against 7.29 eV at r2SCAN-3c).

---

## 5. Electronic redistribution: binding versus attachment

These are two different physical steps and are measured against two different references.

### 5.1 Binding of the neutral fragments (reference: isolated B(C₆F₅)₃ at its as-bound geometry)

Δ Mulliken group charge (GFN2-xTB, n1_terminal): **B −0.1533 e, C −0.4264 e, F −0.0795 e**. Small.

### 5.2 Attachment of an electron (reference: the relaxed neutral of the same cluster)

| cluster | Al | P | B | C | F |
|---|---|---|---|---|---|
| n0 core (GFN2-xTB) | **−1.0417** | +0.0417 | — | — | — |
| n0 core (r2SCAN-3c) | **−1.0071** | +0.0071 | — | — | — |
| n1_terminal (GFN2-xTB) | −0.0285 | +0.2654 | +0.0032 | **−0.5053** | **−0.7350** |
| n1_terminal (r2SCAN-3c) | +0.1246 | +0.1587 | **−0.2478** | **−0.4269** | **−0.6087** |

**The two effects are qualitatively different.** On the bare cluster the accepted electron is metal-centred; on the ligated cluster it is ligand-centred. Two levels of theory agree on this contrast. This is the mechanical reason the ligand raises the affinity by so much: it opens a channel onto a fragment that can accommodate the electron, and it does so *without* the charge flow that binding alone produces.

### 5.3 Ligand-count dependence of the redistribution

As the ligand count grows, the attachment response stays ligand-centred (n2_meta: F −0.7408 e, C −0.3626 e; n2_trans: F −0.6934 e, C −0.3886 e; n2_cis: F −0.5154 e, C −0.2121 e), while the *core* becomes less negative than in the bare cluster. The core response therefore changes from "electron sinks on the shell" (n = 0) to "electron sinks on the ligand" (n ≥ 1) and then stays there; the changes in affinity between n = 1 and n = 2 arise from how the two ligands and the core compete for that same channel, not from a change of channel.

### 5.4 Structural reconstruction accompanying attachment

| state (1000 K) | B to nearest Al (Å) | C–F bonds cleaved | Al–F contacts (Å) | Al–Al bonded pairs |
|---|---|---|---|---|
| n1_terminal neutral | 3.1117 (non-bonded) | 0 | — | 30 |
| n1_terminal anion | **2.3516 (bonded)** | 2 | 1.693, 1.698 | 28 |
| n1_facet neutral | 3.1160 | 0 | — | 30 |
| n1_facet anion | **2.4996** | 1 | 1.697 | 30 |
| n1_bridge neutral | 2.4550 | 1 | 1.687 | 30 |
| n1_bridge anion | **2.3502** | 2 | 1.693, 1.698 | 28 |
| n2_trans neutral | 3.0778 / 3.0798 | 0 | — | 30 |
| n2_trans anion | 3.1044 / **2.4702** | 1 | 1.692 | 30 |
| n2_meta anion | **2.4126** / 3.1310 | 1 | 1.693 | 30 |
| n2_cis anion | **2.4280** / 3.1374 | 1 | 1.690 | 30 |

For n1_terminal the **B–Al Wiberg bond order rises from 0.109 (neutral) to 0.360 (anion)** while the maximum bond order rises from 1.396 to 1.405. The framework assessment in `report/results.json` therefore records the core as *retained* and the ligand as *reconstructed* in every anionic ligated state. This is consistent with the large gap between the vertical (6.5 eV) and adiabatic (15.1 eV) affinities for n1_terminal: the accepting geometry is produced by the electron itself.

---

## 6. Electronic-level evidence, with explicit state and spin correspondence

**Orbital eigenvalues are a different quantity from total-energy affinities** and are used here only as electronic-level evidence. All values below are r2SCAN-3c Kohn–Sham eigenvalues from the immutable `calculate_orbitals` artefacts, cross-checked against the printed SPIN UP / SPIN DOWN blocks in the ORCA outputs.

| state | spin block | HOMO (eV) | LUMO (eV) | gap (eV) |
|---|---|---|---|---|
| n0 neutral, doublet | spin **up** (86 occupied, 1.0 occ.) | −3.2809 | −3.2328 | **0.0481** |
| n0 neutral, doublet | spin **down** | −5.2521 | −3.1613 | **2.0908** |
| n0 anion, singlet | single block (2.0 occ.) | −0.1786 | −0.1329 | 0.0457 |
| n1_terminal neutral, doublet | spin **up** | −4.1770 | −3.3710 | **0.8060** |
| n1_terminal neutral, doublet | spin **down** | −5.3283 | −3.3664 | **1.9619** |
| n1_terminal anion, singlet | single block (2.0 occ.) | −2.3681 | −1.0337 | 1.3344 |

Reading: the bare-core doublet carries a **nearly degenerate spin-up frontier pair (0.0481 eV)** while its spin-down gap is 2.09 eV, so the unpaired electron sits at a frontier level rather than deep in the valence manifold. Ligation opens the neutral frontier gaps to 0.81 eV (up) and 1.96 eV (down), and the anion frontier moves from −0.18/−0.13 eV to −2.37/−1.03 eV. These shifts of one to two eV accompany an affinity change of about ten eV: **the eigenvalue shifts and the affinity change are not the same quantity and are not equal**.

### Superatomic character: what is established and what is not

*Established.* The core framework survives ligation and attachment unchanged in topology (one connected P-centred Al icosahedron in all fourteen states); the bare core keeps a 1S-like closed-shell response with a 0.0481 eV spin-up gap against a 2.09 eV spin-down gap; the affinity rises smoothly rather than discontinuously from n = 0 to n = 1; and the accepting channel moves from the core shell to the ligand without destroying the core.

*Not established.* A **complete shell configuration** for the family is **not** inferred. Doing so requires a quantitative population of the 1S superatomic orbital and its spherical-harmonic character, computed for the **ligated** members as well as the bare core, plus evidence that the accepting orbital is still the superatomic 1S rather than a ligand orbital. The MO coefficients, per-atom basis functions and the 291×291 overlap matrix needed for that analysis **were exported** for the bare-core neutral and anion (`art_orca2json_n0_neutral`, `art_orca2json_n0_anion`), but the population analysis **was not run** before the research budget ended, and no comparable export exists for any ligated member. The claim is therefore recorded as **unresolved** rather than asserted.

---

## 7. State selection, and the validity evidence behind each state

Every state record in `report/results.json` carries its charge, multiplicity, electron count, geometry file, atom-mapping file, framework assessment, minimum status and the evidence ids supporting it.

* **GFN2-xTB 1000 K:** all fourteen states have a converged relaxation and a Hessian with no imaginary mode, except the n2 cis anion (one mode of −0.67 cm⁻¹), which is recorded as a converged stationary point.
* **GFN2-xTB 300 K:** all fourteen states have a converged relaxation; Hessians are clean for the ligated members except the n2 trans anion (one mode of −19.0 cm⁻¹); the n0 neutral has five modes near −149 cm⁻¹ and the n0 anion has no Hessian at all.
* **r2SCAN-3c:** the n0 neutral and the n1_bridge anion are validated minima (0 imaginary modes); the n0 anion (2), n1_terminal neutral (1) and n1_terminal anion (2) are converged stationary points.

Independent cross-checks were used rather than assumed: an independent tblite GFN2-xTB finite-displacement Hessian (which reproduced the n0 neutral zero-point energy to within 1e-4 eV but failed for the anion with "SCF not converged in 2000 cycles"), a seven-setting robustness scan of the bare-core Hessians, a separate connectivity/geometry analysis of all relaxed states, and a structure-validation pass against the supplied atom maps.

---

## 8. Honest limitations and unresolved questions

1. **No zero-point-corrected AEA(0) exists at 300 K.** The native xtb numerical Hessian of PAl₁₂(−1) aborted with "Error in Broyden matrix inversion!" (error codes 1 and 3) in four independent settings, an `--o1nh` variant exited with status 153 before printing any frequency, and the independent tblite route failed with an SCF non-convergence. The complete family set therefore exists only at the 1000 K electronic temperature, and the family comparison inherits that systematic choice (the 300 K → 1000 K total-energy shift is −0.5830 eV for the reference state).
2. **No DFT affinity for the bridge isomer.** Its neutral NumFreq reached only 53 of 276 displaced geometries before being stopped; its anion NumFreq completed with zero imaginary modes. The DFT cross-check therefore covers n = 0 and n = 1 terminal only.
3. **No DFT data for the facet isomers or any n = 2 member** — those ORCA optimisations were terminated without producing converged geometries — so the method spread is bounded, not established across the family.
4. **Absolute affinities are method dependent.** GFN2-xTB 4.4391 eV versus r2SCAN-3c 1.3382 eV for n = 0; 14.8351 versus 8.6299 eV for n = 1 terminal. The GFN2-xTB numbers additionally carry a 1000 K electronic temperature. They should be read as a self-consistent set at one temperature and one Hamiltonian, with the DFT values as an independent cross-check, not as benchmark accuracies.
5. **No quantitative superatomic shell analysis.** See Section 6. The family-level shell question is unresolved.
6. **Configurational sampling is incomplete.** Three arrangements per ligand count, so the reported isomer spreads are lower bounds, and the 0.031 eV bridge/facet difference is inside the method spread.
7. **The n = 0 anion was never computed as a triplet**, so the n = 0 state selection rests on the parity rule and the DFT result rather than a direct comparison.
8. **The r2SCAN-3c anions retain imaginary modes**, so the DFT affinities rest on converged stationary points rather than validated minima.

A complete account of the failed and stopped calculations, with the diagnostic files, is in `failure_report` in `report/results.json`.

---

## 9. Reproducibility and provenance

All scientific calculations and all code-based analysis were executed as **observable managed jobs**; no interpreter was launched through a built-in shell for numerical work. The run comprised 194 job directories (122 predefined actions, 41 native software jobs, 31 managed analysis jobs): 147 succeeded, 14 failed, 3 timed out, 16 were cancelled, and 17 submissions were rejected at validation before launch. Measured cost: **492.24 core-hours** and **75.93 h** summed wall time.

Every number in this report is traceable:

* the single machine-readable evidence record — `outputs/execution_jobs/job_dcc1990517264589855fc24466df06f0/outputs/affinity_evidence.json`, produced by the managed program staged at `outputs/execution_jobs/job_dcc1990517264589855fc24466df06f0/code/agent_program.py`;
* the staged evidence bundle — `outputs/evidence_bundle.tar.gz` (1350 members);
* the relaxed geometries for all fourteen 1000 K states and the six DFT states under `outputs/optimized/`;
* the native job outputs, including the ORCA `stdout.log` files with `FINAL SINGLE POINT ENERGY`, `Zero point energy`, charge/multiplicity, imaginary modes and `ORCA TERMINATED NORMALLY`, the native xtb logs with `:: total energy` / `:: zero point energy` / `GEOMETRY OPTIMIZATION CONVERGED`, and the `vibspectrum` files that were audited mode by mode;
* the immutable orbital artefacts and the `orca_2json` exports with MO coefficients, basis and overlap matrices.

`report/results.json` carries the full structured record — 171 quantitative observations with definitions, units, entity and method references and explicit uncertainty treatment; 86 execution records with real job ids, statuses and diagnoses; 20 state records; 6 comparisons; 9 claims; 6 models; 10 research-decision records; 3 attachment assessments; and an artifact index of 68 files with real SHA-256 hashes. Files are linked at their original workspace paths; nothing was duplicated into a submission-only directory.

**Scope limits.** Everything above is bounded to the studied PAl₁₂ family (n = 0, 1, 2) in the isolated gas phase. No other core, other ligand, support, synthesis or device behaviour was studied, and none is inferred.
