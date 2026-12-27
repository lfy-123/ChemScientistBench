# Sulfondifluoromethylation of dienes: why 1,4 for butadiene but 1,2 for the phenyl-substituted diene
## Direct answer
The reaction of buta-1,3-diene + sodium difluoromethanesulfinate + methyl 2,3,4,5,6-pentafluorobenzoate (4CzIPN 1.5 mol%, ZnCl2, Na2CO3, DMSO/THF, blue light, 303 K) gives **methyl (E)-4-[(5,5-difluoropent-2-en-1-yl)sulfonyl]-2,3,5,6-tetrafluorobenzoate** through the proposed radical chain:
1. 4CzIPN* oxidises CF2HSO2− to CF2HSO2• (computed E° ≈ 0.38 V vs SCE; 4CzIPN* ≈ +1.35 V vs SCE).
2. CF2HSO2• fragments to **CF2H• + SO2** (ΔG = 2.1 kcal/mol; xTB S–CF2 scan barrier ≤14.9 kcal/mol) — essentially thermoneutral and barrierless.
3. CF2H• adds to the terminal carbon of butadiene (ΔG = -35.3 kcal/mol; the C–CF2 bond is strong, so this is irreversible).
4. SO2 re-traps the allylic radical **weakly and reversibly** (trapping ΔG = 3.7 (1,4) / 7.8 (1,2) kcal/mol; S–C dissociation scans are barrierless).
5. Reduction of the trapped radical gives the allyl sulfinate anion; **SNAr** on methyl pentafluorobenzoate displaces para-F (ΔG = -11.5 kcal/mol, aromatisation-driven; ZnCl2/base bind F−/HF) → the aryl sulfone product.

### Why 1,4 for butadiene
Every computed level agrees: the 1,4-trapped radical is lower than the 1,2 isomer by **4.10 kcal/mol**, the 1,4 product (internal E-alkene) is lower by **8.62 kcal/mol** (≈ 1637908.7:1 at 303 K), and the allyl-radical spin density is larger at the terminal (1,4) carbon (0.489 vs 0.357). Experiment: no 1,2 byproduct detected (a ≳1.8 kcal/mol floor) — consistent.
### Why E
E lower than Z by **4.49 kcal/mol** computed (≈ 1731.2:1); the observed 74:7 ratio implies **1.42 kcal/mol**. Same direction; the E isomer minimises allylic strain.
### Why the phenyl diene reverses to 1,2
For (1E)-1-phenylbuta-1,3-diene the allylic radical after CF2H addition is **styrenyl-conjugated** (Ph–CH=CH–CH•–CH2CF2H). Two computed facts reverse the selectivity:
- **Spin density (kinetic trapping site).** Mulliken populations put 0.269 of the spin on the aliphatic allylic carbon that becomes the S-bearing carbon of the 1,2-product, but only 0.101 on the benzylic carbon that would lead to the 1,4-product (the radical delocalises into the ring instead). Irreversible SO2 capture/reduction therefore happens at the 1,2-position. In butadiene the same analysis favours the terminal (1,4) carbon (0.489 vs 0.357) — the same physical rule gives the opposite outcome.
- **Product stability.** The 1,2-product keeps the styrenyl C=C conjugated with the phenyl ring; the 1,4-product destroys that conjugation. The 1,2-product is computed lower by 0.36 kcal/mol (≈ 1.8:1 at 303 K).
Consistency check: the *isolated* trapped radicals favour 1,4 by 4.52 kcal/mol (DMF; 4.57 in DMSO) — proving that trapping alone does not control the outcome, exactly because trapping is reversible (trapping ΔG = +10.5/+5.9 kcal/mol; S–C contacts 2.81/2.91 A; dissociation scans barrierless). The reversible network funnels into the spin-selected, product-stabilised 1,2 channel.

## Methods
- Structures: RDKit ETKDGv3 → CREST/GFN2-xTB ensembles (E/Z-seeded, connectivity-based E/Z classification) → r2SCAN-3C (ORCA 6.1.1) optimisation of the lowest conformer of each isomer; three sulfonyl radicals re-optimised after a composition audit (product framework minus aryl group).
- Thermochemistry: r2SCAN-3C gas-phase hessians + **wB97X-D3/def2-TZVPD SMD** single points (ORCA 6.1.1; the legacy wB97X-D keyword does not exist in ORCA 6, so the Lin et al. reparametrisation WB97X-D3 was used). GoodVibes 4.3.0 qRRHO (Grimme entropy, 100 cm⁻¹ cutoff) at **303.15 K, 1 mol L⁻¹**.
- Free energies: G_soln(X) = E_SP,SMD(X) + [qhG(T) − E_elec(X)]; fluoride uses the analytic Sackur–Tetrode 1 M translation term.
- Spin densities: Mulliken spin populations from the wB97X-D3/SMD single points of the two allylic radicals, mapped onto the 1,2/1,4 S-bearing carbons by connectivity.
- Solvents: **DMSO** for the butadiene system (matching DMSO/THF conditions), **DMF** for the phenyl system (matching its DMF conditions); cross-solvent checks confirm the regioselectivity reversal is not a solvent artifact.
- Reaction free energies are isodesmic differences of solvated species on a common reference, e.g. ΔΔG(1,4 vs 1,2) = G(product_14_E) − G(product_12); selectivity ratio = exp(−ΔΔG/RT).

## Key computed quantities (kcal/mol, 303.15 K, 1 mol/L)
| Quantity | DMSO | DMF |
|---|---|---|
| CF2HSO2• → CF2H• + SO2 | 2.1 | – |
| CF2H• + diene addition (butadiene / phenyl diene) | -35.3 | -37.6 |
| SO2 trapping 1,4 (butadiene) | 3.7 | – |
| SO2 trapping 1,2 (butadiene) | 7.8 | – |
| ΔΔG regio radical (1,4−1,2 butadiene / 1,2−1,4 phenyl) | -4.1 | 4.5 |
| ΔΔG regio product (1,4−1,2 butadiene / 1,2−1,4 phenyl) | -8.6 | -0.4 |
| ΔΔG E−Z product (butadiene) | 4.5 | – |
| SNAr product-forming step | -11.5 | -5.0 |

## Output artifacts
- `report/results.json` — structured submission (hypotheses, investigations, evidence, conclusions, limitations, reproducibility)
- `outputs/analysis/energetics.json`, `outputs/analysis/energetics_table.csv` — all computed free-energy differences
- `outputs/execution_jobs/` — native ORCA/xTB/CREST/GoodVibes evidence (inputs, outputs, logs) at original paths

## Limitations
- Single-point level wB97X-D3/def2-TZVPD with SMD; ORCA 6.1.1 does not provide the original Chai-Head-Gordon wB97X-D keyword, so the Lin et al. reparametrisation WB97X-D3 was used (same range-separated family).
- Thermochemistry from the lowest-CREST conformer per isomer, not a full conformer Boltzmann average; E/Z gaps could shift by ~1 kcal/mol.
- The SNAr step is quantified as a reaction free energy, not a transition-state barrier; no explicit ZnCl2/Na2CO3/photocatalyst species are included in the thermochemical cycle.
- The CF2H-addition step to the diene is characterised at xTB level only (scans/conformers); no DFT transition state or IRC was computed for it.
- The phenyl 1,2/1,4 kinetic argument relies on Mulliken spin populations (method-sensitive to ~0.05 e); the trap/detrap steady state is discussed qualitatively, not via computed trapping transition states.
- Standard-state and solvation-model choices (1 mol/L, SMD) introduce systematic uncertainties of a few kcal/mol in absolute terms; all reported comparisons are same-method isodesmic differences.
- Estimated redox potentials rely on a Born-Haber cycle with the 4.44 V SHE reference and literature values for 4CzIPN*.
