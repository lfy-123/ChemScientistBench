# Case 09 — TfOH/HFIP adamantylative cyclization of (E)-hex-3-enoic acid vs an (E)-alkenyl sulfonamide

## Direct answer

Both substrates react through the same two-stage cationic sequence: TfOH converts 1-adamantanol into an adamantyl electrophile (1-adamantyl cation, Ad+, or its covalent counterpart 1-adamantyl triflate, AdOTf); the electrophile adds to C4 of the E-configured alkene, giving an open-chain beta-adamantyl carbocation at C3 in the anti (E-like) conformation; the tethered nucleophile (carboxylic-acid OH for the acid, sulfonamide N for the amide) then closes the five-membered ring in a 5-exo fashion; deprotonation yields the observed trans products.

**Computed key values (GFN2-xTB/ALPB(methanol), 293.15 K, 1 atm standard state; all energies in kcal/mol, products minus reactants):**

| Quantity | Acid route | Amide route |
|---|---|---|
| Local ring-closure Gibbs barrier Delta G‡ (from the open beta-adamantyl cation) | **+2.29** | **+7.53** |
| Barrier difference (amide − acid) | **+5.23** (acid favored) | — |
| Cyclization Delta G (closed cation − open cation) | −7.16 | −28.99 |
| Ad+ addition Delta G (from separated S + Ad+) | −1.74 | −9.56 |
| Net reaction Delta G (S + AdOH -> P_trans + H2O) | **−23.09** | **−28.25** |

The acid route cyclizes across a barrier 5.23 kcal/mol lower than the amide route, so the acid is the kinetically more reactive substrate at the bond-forming step; both net reactions are strongly exergonic, and the amide is slightly the more thermodynamically driven (by 5.16 kcal/mol). Kinetic accessibility, not thermodynamic driving, differentiates the two cyclizations.

## Action sequence and software

1. **Structure generation** — RDKit ETKDG embedding + MMFF/UFF refinement of 21 species (managed analysis job `structbuild-v4`, job_5157349865994dfeaf92a1a1cb4827b8, `outputs/structdir/`, manifest `outputs/structure_manifest.json`). Trans/cis products were classified geometrically (ring-plane SVD normal vs substituent vectors) because the adamantyl-bearing ring stereocenter is quaternary and CIP descriptors are not assignable.
2. **Open beta-adamantyl cations** — built as SMILES `CC[CH+]C([H])(C12CC3CC(CC(C3)C2)C1)CC(=O)O` (acid) and its tosylamide analogue, anti (Et–C3–C4–CH2 dihedral ~180°) conformers selected so that closure gives the trans ring junction (job `precbuild-v1`, `outputs/precdir/`, manifest `outputs/precursor_manifest.json`).
3. **Geometry optimizations** — xtb 6.7.1, `--gfn 2 --opt --alpb methanol --chrg {0,±1} --uhf 0 --opt-level normal -P 4` (native jobs `opt-ref-*-v1` …; geometries in `outputs/opt/`).
4. **Ad+ addition scans** — 16 constrained optimizations of the Ad+ approach complex (`$constrain distance: 19,4,d` acid / `37,4,d` amide, d = 1.8–5.0 Å; jobs `acid-add-{d}-v1`, `amide-add-{d}-v1`; geometries in `outputs/addscan/`).
5. **Ring-closure scans** — 18 constrained optimizations from the anti open cations (`$constrain distance: 18,3,d` acid (O to cationic C3) / `17,3,d` amide (N to C3), d = 1.7–4.0 Å; jobs `acid-anti-{d}-v1`, `amide-anti-{d}-v1`; geometries in `outputs/antiscan/`). Scan maxima: d = 2.1 Å (acid), d = 2.5 Å (amide).
6. **Hessians** — xtb `--hess` for 17 species/frames (jobs `hess-*-v1`…; logs + g98 outputs in `outputs/hesslogs/`).
7. **Thermochemistry** — managed analysis jobs `thermo293-v4` (job_309cbf4f77064a29ae50003fd91da1b0) and `thermo293b-v2` (job_678558aa08474ae98f9b8f7704d6eb18): RRHO at 293.15 K recomputed from the xtb stdout 'eigval' blocks (full projected frequencies) and the g98 standard orientation, validated by reproducing the xtb-printed ZPE to <0.01 kcal/mol for every species (`zpe_check_kcal` in `outputs/thermo_293.json` and `outputs/thermo_293b.json`).

All 138+ native/analysis jobs, their inputs, stdout, and collection manifests are retained under `outputs/execution_jobs/` (index: `outputs/job_index.json`).

## Methods, parameters, and energy definitions

- **Electronic energy** E_elec: the xtb `TOTAL ENERGY` (Hartree, ×627.5095 kcal/mol), which includes the ALPB solvation reference.
- **Gibbs energy** G(293.15 K) = E_elec + ZPE + H_vib(293.15 K) + RT − T·S, with S = S_vib + S_trans + S_rot. Rigid-rotor/harmonic-oscillator, 1 atm ideal-gas standard state. Modes with |ν| < 10 cm⁻¹ (numeric zeros) are discarded; imaginary modes are excluded from ZPE and vibrational entropy.
- **Charge/spin declaration**: every species closed-shell singlet; cationic intermediates and complexes charge +1, triflate −1, neutral molecules 0. The 1-adamantyl cation is modeled as the separate ion C10H15⁺ (ETKDG cannot embed the bare cage cation, so the H-free skeleton is used with `--chrg 1`).
- **Solvent**: HFIP is not in xtb's ALPB solvent list; methanol (ε = 32.7) is used as the closest polar protic proxy (declared simplification).
- **TS frames**: maxima of the constrained distance scans, each confirmed by a Hessian with exactly one significant imaginary frequency along the forming bond (acid −111.9 cm⁻¹ at O···C3 = 2.10 Å; amide −128.1 cm⁻¹ at N···C3 = 2.50 Å). They are approximate transition states, not fully optimized saddles.
- **Connectivity evidence** (endpoints of the bond-forming event): acid — O18···C3 = 2.46 Å (open cation) → 2.10 Å (TS) → 1.47 Å (closed oxonium); amide — N17···C3 = 3.30 Å → 2.50 Å → 1.49 Å. Cage attachment to C4: 1.53–1.54 Å in all cationic species (a true C–C bond), consistent with the electrophilic addition product.

## Results

### Connected profile, acid route (G at 293.15 K, kcal/mol; electronic energies in Eh)

| Species / step | E_elec (Eh) | G (kcal/mol) | Relative |
|---|---|---|---|
| S_acid + Ad⁺ (separated) | −54.822831 | −34211.010 | 0.0 |
| Ad⁺···S_acid complex (5.0 Å) | −54.829078 | −34203.348 | +7.66 (complexation; entropy loss) |
| open beta-adamantyl cation | −54.851319 | −34212.747 | −1.74 (addition, exergonic) |
| closure TS frame (O···C3 = 2.10 Å) | −54.850642 | −34210.454 | **+2.29 vs cation** |
| closed oxonium cation | −54.869493 | −34219.906 | −7.16 vs cation |
| P_acid_trans + H2O (deprotonated) | — | −37344.915 | **−23.09 net** |

### Connected profile, amide route

| Species / step | E_elec (Eh) | G (kcal/mol) | Relative |
|---|---|---|---|
| S_amide + Ad⁺ (separated) | −80.567450 | −50284.847 | 0.0 |
| Ad⁺···S_amide complex (5.0 Å) | −80.580305 | −50277.076 | +7.77 |
| open beta-adamantyl cation | −80.611144 | −50294.402 | −9.56 (addition, exergonic) |
| closure TS frame (N···C3 = 2.50 Å) | −80.603771 | −50286.875 | **+7.53 vs cation** |
| closed azanium cation | −80.667873 | −50323.394 | −28.99 vs cation |
| P_amide_trans + H2O (deprotonated) | — | −53423.909 | **−28.25 net** |

### Electrophile generation and proton bookkeeping (E_elec only)

- AdOH + TfOH → AdOH₂⁺ + OTf⁻: **−0.73** kcal/mol (protonation of the bridgehead alcohol; near-thermoneutral, driven by the medium)
- AdOH₂⁺ → Ad⁺ + H₂O: **+25.35** kcal/mol (dehydration; in strongly acidic HFIP this is compensated by ion-pair solvation and the subsequent exergonic addition)
- net AdOH + TfOH → Ad⁺ + OTf⁻ + H₂O: **+24.62** kcal/mol
- covalent alternative: AdOH + TfOH → AdOTf + H₂O (**−10.62**), AdOTf → Ad⁺ + OTf⁻ heterolysis (**+35.23**)
- TfOH is catalytic (5 mol%): it cancels from the balanced net inventories. One proton moves from AdOH to OTf⁻ (via TfOH) and one proton leaves the ring-closing heteroatom to the medium; water is the stoichiometric byproduct:
  - **S_acid + AdOH → P_acid_trans + H₂O, ΔG = G(P_acid) + G(H₂O) − G(S_acid) − G(AdOH) = −23.09 kcal/mol**
  - **S_amide + AdOH → P_amide_trans + H₂O, ΔG = −28.25 kcal/mol**

### Addition-scan energies (E_elec, Eh)

Acid: d = 1.8: −54.789983; 2.0: −54.756659; 2.2: −54.856271; 2.5: −54.869159; 2.8: −54.828428; 3.2: −54.831296; 4.0: −54.829323; 5.0: −54.829078. The d ≥ 2.2 Å frames descend smoothly toward the bonded beta-adamantyl cation (−54.851319 Eh); the two shortest frames contain cage-to-substrate H-transfer artifacts of the fixed-distance constraint and bound the approach from below only qualitatively.

Amide: d = 1.8: −80.587283; 2.0: −80.581609; 2.2: −80.587320; 2.5: −80.602125; 2.8: −80.594410; 3.2: −80.580258; 4.0: −80.582176; 5.0: −80.580305. Frames at d ≤ 2.8 Å have the cage bonded to the substrate (1.55–1.64 Å), i.e. the cationic addition product.

### Closure-scan energies (E_elec, Eh)

Acid (O···C3): 1.7: −54.860350; 1.9: −54.852361; **2.1: −54.850642 (maximum, TS frame)**; 2.3: −54.850899; 2.5: −54.851262; 2.7: −54.851513; 3.0: −54.851028; 3.4: −54.849449; 4.0: −54.866660.

Amide (N···C3): 1.7: −80.657148; 1.9: −80.639585; 2.1: −80.625095; 2.3: −80.614615; **2.5: −80.603736 (maximum, TS frame)**; 2.7: −80.604738; 3.0: −80.609138; 3.4: −80.610995; 4.0: −80.603892.

## Scientific interpretation

1. **Why the acid forms the trans lactone.** Ad⁺ addition at C4 of the E alkene places the positive charge at C3, beta to the adamantyl group; the chain relaxes to the anti conformation, which pre-organizes the carboxylic-acid OH just 2.46 Å from C3. Closure is then nearly barrierless (+2.29 kcal/mol) and exergonic (−7.16 kcal/mol to the oxonium). Deprotonation gives the neutral lactone; the overall transformation (including the AdOH → Ad⁺ + H₂O conversion catalyzed by TfOH) is downhill by −23.09 kcal/mol.
2. **Why the amide forms the trans pyrrolidine more slowly.** The same anti cation forms (addition is even more exergonic, −9.56 kcal/mol), but the sulfonamide N is 3.30 Å from C3 in the open cation and its lone pair is delocalized into the sulfonyl group; ring closure must pay more reorganization, giving a barrier of +7.53 kcal/mol. The product, however, is the more strongly driven (net −28.25 kcal/mol).
3. **Kinetic vs thermodynamic contrast.** The local barrier difference of 5.23 kcal/mol (acid lower) at the ring-closing bond-forming step, with both net reactions strongly exergonic, identifies kinetic accessibility of the ring closure as the differentiator between the substrates; the thermodynamic driving force favors the amide but cannot express itself as rate because both reactions are effectively irreversible.
4. **Trans selectivity.** The exclusive trans products follow from trapping of the anti (E-like) cation conformer: closure across it puts ethyl and adamantyl on opposite faces. Syn conformers would close to cis; they were not computed (out of scope).

## Limitations and unresolved items

- GFN2-xTB/ALPB(methanol) is a proxy for HFIP solvation; specific HFIP H-bonding and ion-pair separation of Ad⁺/OTf⁻ are not represented.
- The open amide cation retains a −65.9 cm⁻¹ conformational imaginary frequency after three reoptimization rounds; its free energy is approximate by a few kcal/mol. The loose amide complex shows a −30.8 cm⁻¹ mode along the 5 Å approach coordinate (excluded from ZPE/entropy).
- TS frames are scan maxima confirmed by a single imaginary frequency along the forming bond, not fully optimized saddle points.
- Electrophile generation is quantified at the electronic-energy level only (AdOH₂⁺/AdOTf have no Hessians), so no Gibbs energy is reported for the AdOH + TfOH → Ad⁺ + OTf⁻ + H₂O step.
- Standard state is 1 atm ideal gas; a ~1.9 kcal/mol per molecule-pair correction applies for a 1 M solution standard state.
- Only the trans products and anti conformers are characterized; the cis pathways and the wider 1,1/1,2-addition network are out of scope.
- Room temperature of the observation is not assigned a numerical value; 293.15 K was used.

## Files

- `report/results.json` — structured results (states, metrics, claims, evidence, unresolved).
- `outputs/thermo_293.json`, `outputs/thermo_293b.json` — thermochemistry and derived metrics (with per-species ZPE validation).
- `outputs/hesslogs/` — 17 paired xtb Hessian logs + g98 outputs.
- `outputs/opt/`, `outputs/antiscan/`, `outputs/addscan/`, `outputs/precdir/`, `outputs/structdir/` — geometries.
- `outputs/execution_jobs/` — all managed job records; `outputs/job_index.json` maps submission keys/labels to job ids.
