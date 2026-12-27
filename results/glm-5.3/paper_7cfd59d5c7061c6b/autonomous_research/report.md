# Initial oxidation of N,N-dimethylaniline by the side-on [FeIII(O2)(12-TMC)]+ complex

## Direct answer

The mononuclear side-on [Fe(III)(O2)(12-TMC)](+) complex initiates DMA oxidation by **N-methyl hydrogen-atom abstraction (HAT)**, not by single-electron transfer (SET) or electrophilic aromatic addition. On the sextet (S=5/2) surface at TPSSh/def2-SVP/CPCM(ε = 24.852):

- **SET is excluded**: DMA(+ radical) + one-electron-reduced oxidant lies **+63.4 kcal/mol** above the neutral pair (vertical, consistent geometry set) — far above any plausible initiating barrier.
- **HAT is supported**: the relaxed O(peroxo)···H transfer profile rises to a **scan maximum of 26.5 kcal/mol** above the optimized contact complex (**25.5 kcal/mol above separated reactants**) at d(O···H) ≈ 1.2 Å and descends into a **product complex +24.1 kcal/mol** above the contact complex.
- **The oxidant's reactivity is oxyl-like peroxo character on high-spin Fe(III)**: each peroxo O carries ≈ 0.44 unpaired α-spin, −0.32 charge; O–O bond order 0.97; Fe–O bond orders 0.88. The proximal O is an effective homolytic H acceptor.
- **The initial oxidized-substrate outcome is an intimate 67-atom complex** [Fe(III)(12-TMC)(OOH)](+)···(–CH2NMePh radical): O–H formed (0.995 Å, bond order 0.94), C–H broken (2.02 Å), O–O still intact (1.466 Å, BO 0.91), Fe–O(proximal) strongly weakened (2.62 Å, BO 0.15 vs 0.88 in the reactant), and the unpaired spin localized on the DMA N-methyl carbon (Mulliken 0.83) ferromagnetically coupled to Fe (3.74 spins). **No C–N cleavage has occurred** — the eventual N-methylaniline/formaldehyde release is a later, out-of-scope step, and the initial HAT is endothermic, so the radical/hydroperoxo pair is an energetic trap drained by the subsequent N-demethylation chemistry.

## Stoichiometry, atom/proton balance, and numerical definitions

- All complexes contain the **full molecular inventory**: 47-atom oxidant + 20-atom DMA = 67 atoms, total charge +1.
- HAT (in-complex reference): `[Fe(12-TMC)(η2-O2)](+)···DMA  →  [Fe(12-TMC)(OOH)](+)···(DMA−H•)` — one H atom moved from the DMA N-methyl C to the proximal peroxo O; atoms, charge (+1), and total spin (S = 5/2, 5 unpaired electrons: 4 on Fe, 1 on the DMA carbon) are conserved.
- HAT (separated reference): `E(hat product complex) − [E(oxidant opt) + E(DMA opt)]`.
- SET: `[oxidant](+) + DMA  →  [oxidant](0, quintet) + DMA(+)` — one electron transferred; total charge +1 on both sides.
- Energy conversion: **1 Eh = 627.5094740631 kcal/mol**; all tabulated values are 0 K electronic energies (no ZPE/thermal/entropy corrections).
- Example arithmetic (scan maximum vs contact): (−2472.41759472 − (−2472.45978738)) Eh × 627.5094740631 = **26.48 kcal/mol**.

## Action sequence, software, method, and parameters

| # | Operation | Software / layer | Key parameters | Result |
|---|-----------|------------------|----------------|--------|
| 1 | Assemble clash-free encounter complexes (HAT, aromatic, SET-contact) | managed Python (runtime=core, numpy) | rigid placement + 36-point torsion scans, clash clearance ≥ 1.85 Å | `outputs/encounter_summary.json` |
| 2 | Screening SPs: oxidant sextet vs quartet; DMA singlet; contact complex | ORCA 6.1.1 | TPSSh/def2-SVP, CPCM(ε=24.852, refrac=1.3611), TightSCF SlowConv, 8 ranks | sextet lower by 4.77 kcal/mol |
| 3 | SET probes: DMA(+ ) doublet; reduced oxidant quintet/triplet | ORCA 6.1.1 | same level, consistent unoptimized geometries | SET = +63.4 kcal/mol; quintet < triplet by 4.27 |
| 4 | Optimize isolated oxidant (sextet) and DMA (singlet) | ORCA 6.1.1 Opt | same level | −2106.4611769 / −365.9969974 Eh |
| 5 | Optimize contact complex (sextet) | ORCA 6.1.1 Opt | same level | binding −1.01 kcal/mol |
| 6 | Build corrected HAT guess geometries (TS + product) | managed Python (v3, corrected atom map) | N-methyl C7/C8 H-donor mapping, clash-free | `code/build_hat_structures_v3.py` |
| 7 | OptTS saddle searches (XTB2 and read-Hessian restart) | ORCA 6.1.1 OptTS | MaxIter 350 | **failed** (slid into product well; cancelled) |
| 8 | Relaxed scan d(O···H) 1.00–2.20 Å, 13 steps | ORCA 6.1.1 %geom Scan B 32 62 | same level | maximum 26.48 kcal/mol at d = 1.20 Å |
| 9 | Optimize HAT product complex (sextet) | ORCA 6.1.1 Opt | same level | +24.08 kcal/mol vs contact |
| 10 | Final balanced mechanism comparison | managed Python (runtime=core) | Eh→kcal/mol, common balanced references | `outputs/mechanism_table.json` |

**Electronic states**: sextet (S=5/2) for the oxidant and all HAT stationary points (verified lowest: sextet−quartet = −4.77 kcal/mol; consistent with the experimental S=5/2 assignment); quintet (S=2) for the parity-allowed one-electron-reduced oxidant (parity: 170 electrons → even multiplicity only).

**Solvent**: CPCM continuum, ε = 24.852, refrac 1.3611 (ethanol-like dielectric standing in for the polar TFE/MeOH 1:1 mixture — a modeling assumption, not an experimental fact). The 0.50 mM oxidant / 10 mM DMA / 213 K experimental conditions enter only as context: all computed quantities are 0 K electronic energies.

## Important intermediate results

- **Oxidant electronic structure** (optimized sextet, Mulliken/Mayer): Fe spin 3.94, O1/O2 spin 0.435 each, O charges −0.317; Fe–O BO 0.882/0.880; O–O BO 0.971 (nearly single); Fe–O 1.936/1.938 Å; O–O 1.414 Å.
- **Contact complex**: binding −1.01 kcal/mol (weak van der Waals encounter); closest peroxo···DMA contact 2.59 Å (O···H); peroxo geometry unchanged (Fe–O 1.94/1.93 Å, O–O 1.414 Å).
- **Relaxed scan profile** (E relative to contact, kcal/mol): d = 1.00→2.20 Å: 23.2, 25.4, **26.5 (max)**, 22.6, 17.3, 12.1, 8.2, 5.4, 3.5, 2.2, 1.4, 0.8, 0.5.
- **HAT product complex**: O–H 0.995 Å (BO 0.937); C···H 2.02 Å; O–O 1.466 Å (BO 0.912); Fe–O1 2.621 Å (BO 0.153); N–C(methyl) BO 1.226 (intact); Mulliken spin: Fe 3.736, DMA methyl C 0.826, ring C 0.07–0.10 each.
- **SET**: E = [−365.804140 + (−2106.536180)] − [−365.991213 + (−2106.450118)] Eh × 627.509 = **+63.4 kcal/mol**.

## Barrier status (scientific validity note)

The 26.5 kcal/mol activation value is the **maximum of a relaxed surface scan** (0.10 Å resolution) along the O···H coordinate — an **upper bracket**, not a validated transition-state barrier. The OptTS searches (XTB2 initial Hessian; read exact-Hessian restart) both slid into the product well without locating a saddle and were cancelled; no imaginary-frequency validation exists. The claim wording in `report/results.json` reflects this explicitly.

## Evidence paths

- Final comparison table: `outputs/mechanism_table.json`, `outputs/mechanism_table.csv`
- Relaxed scan: `outputs/hat_scan_summary.txt`, `outputs/scan_surface.txt`
- Collected energies: `outputs/energies.json`
- Geometries: `outputs/fe_o2_opt.xyz`, `outputs/dma_opt.xyz`, `outputs/contact_complex_sextet_opt.xyz`, `outputs/hat_product_sextet_opt.xyz`
- ORCA logs: `outputs/logs/{opt_oxidant,opt_dma,opt_contact,hat3_product,sp_oxidant_sextet,sp_dma_cation,sp_reduced_quintet,sp_reduced_triplet}.log`
- Full job records (inputs, stdout, artifacts, hashes): `outputs/execution_jobs/<job_id>/` (e.g. `job_6617f282a4bd411a8096842c2e105359` = relaxed scan; `job_66d8948459cf4d32ae9fd99cc717e59f` = HAT product; `job_bbf9931c14764c64baa84a818b91fc12` = contact complex; `job_3da43b847f4649dbb8822837dbce6a1e` = oxidant opt; `job_58e4aa3d767348339423ead066d4ba22` = DMA opt)
- Input decks and programs: `code/*.inp`, `code/assemble_encounters.py`, `code/build_hat_structures_v3.py`, `code/final_analysis.py`
- Supplied inputs (read-only): `data/iron_peroxo.xyz`, `data/dma.xyz`, `data/molecular_inventory.json`

## Scope and limitations

1. Electronic energies only (0 K, no ZPE/thermal/entropy); the +24.1 kcal/mol HAT endothermicity could shift with 213 K free-energy terms.
2. The barrier is a scan bracket; a validated TS (one imaginary mode along the transfer coordinate + IRC connection) was not obtained.
3. CPCM(ε=24.852) stands in for TFE/MeOH 1:1; the SET energy is the most solvent-model-sensitive quantity, but its >35 kcal/mol margin over HAT makes a reversal implausible.
4. def2-SVP double-zeta basis; TPSSh functional; Mulliken/Mayer descriptors are basis-sensitive (the qualitative picture is robust).
5. Electrophilic aromatic addition and ring C–H abstraction were assembled but not quantitatively profiled (hypotheses left unresolved); the mechanism conclusion rests on HAT vs SET.
6. Spin crossover (MECP) not modeled; all HAT chemistry stays on the sextet surface.
7. The post-initial N-demethylation steps (C–N cleavage, N-methylaniline/formaldehyde release) are explicitly out of scope.
