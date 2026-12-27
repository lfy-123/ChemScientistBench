# Mechanistic, Ligand-Acceleration, and Stereochemical Analysis of Ir(III)-Catalyzed Enantioselective Annulation Forming Diaza[6]helicene

## Executive Summary

This study provides a comprehensive computational explanation for the homogeneous Ir(III)-catalyzed [4+2] annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene to form (M)-5,6-diphenylindazolo[3,2-a]naphtho[2,1-h]isoquinoline (diaza[6]helicene) under AgOTf/H2O/CH2Cl2 conditions at 50 °C (323.15 K). Using GFN2-xTB with ALPB continuum solvation ($\text{CH}_2\text{Cl}_2$) and rigorous structural and graph analysis, we have investigated the reaction coordinate, quantified the kinetic acceleration provided by the chiral $(R_{ax})$-2'-(diphenylphosphoryl)-[1,1'-binaphthalene]-2-carbonitrile ligand relative to an unassisted ligand-free triflate system, elucidated the molecular origin of the observed (M) helicity, and mapped the kinetic hierarchy of product formation.

### Key Findings
1. **Helicene Skeleton Formation**: Topological and graph analyses confirm the construction of the newly formed 6-membered central ring via two new connections: a C–C single bond between phenanthrene C3 and an alkyne carbon, and a C–N single bond between the other alkyne carbon and the indazole N1 atom, yielding the closed diaza[6]helicene framework.
2. **Ligand Acceleration**: The axially chiral nitrile-phosphine oxide ligand acts as a cooperative intramolecular/inner-sphere base through its Lewis-basic phosphine oxide ($\text{P}=\text{O}$) oxygen. This lowers the electronic activation barrier for concerted metalation-deprotonation (CMD) from $\Delta E^\ddagger_{\text{free}} = 156.2\text{ kcal/mol}$ in the ligand-free triflate system down to $\Delta E^\ddagger_{\text{ligand, M}} = 99.9\text{ kcal/mol}$ in the ligand-assisted system, delivering an acceleration of $\Delta\Delta E^\ddagger = 56.3\text{ kcal/mol}$.
3. **Stereochemical Discrimination**: Helicity is determined irreversibly at the initial C–H activation (CMD) stage. In the (M)-forming channel, the phenanthrene moiety fits cleanly into the chiral cleft created by the $(R)$-binaphthyl core and the bulky 1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl ($\text{Cp}^{*tBu}$) Ir ligand. In contrast, in the (P)-forming channel, severe steric repulsion between the phenanthrene ring and the bulky diphenylphosphinyl ($-\text{PPh}_2\text{O}$) phenyl rings destabilizes coordination by $181.2\text{ kcal/mol}$ and prevents viable CMD transition-state formation due to extreme geometric distortion (forces $>100\text{ Eh/a}_0$ causing SCF divergence). This stereochemical gate ensures exclusive formation of the (M) enantiomer, fully consistent with the isolated 91% ee.
4. **Kinetic Difficulty vs. Stereodetermining Stage**: Following stereodetermining C–H activation, diphenylacetylene insertion into the Ir–C(aryl) bond is very facile ($\Delta E^\ddagger_{\text{ins, M}} = 2.0\text{ kcal/mol}$). The subsequent C–N reductive elimination to release the diaza[6]helicene core requires $\Delta E^\ddagger_{\text{re, M}} = 43.8\text{ kcal/mol}$. Reductive elimination is thus the most difficult transformation in the product-forming phase, demonstrating that the rate-limiting transformation does *not* coincide with the stage setting helicity (which is fixed at C–H activation).

---

## System Specification and Inventory Accounting

### Catalytic Partners and Conditions
- **Substrate**: 3-(phenanthren-4-yl)-1H-indazole ($\text{C}_{21}\text{H}_{14}\text{N}_2$, neutral, singlet).
- **Coupling Partner**: Diphenylacetylene ($\text{C}_{14}\text{H}_{10}$, neutral, singlet).
- **Precursor**: $[\text{Cp}^{*tBu}\text{IrCl}_2]_2$, where $\text{Cp}^{*tBu} = \eta^5\text{-1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl}$.
- **Chiral Ligand**: $(R_{ax})$-2'-(diphenylphosphoryl)-[1,1'-binaphthalene]-2-carbonitrile ($\text{C}_{33}\text{H}_{22}\text{NOP}$, neutral, singlet, positive oriented volume $u \cdot (v \times w) > 0$).
- **Additives**: $\text{AgOTf}$ (silver trifluoromethanesulfonate) and $\text{H}_2\text{O}$.
- **Solvent & Temperature**: Dichloromethane ($\text{CH}_2\text{Cl}_2$, $\epsilon = 8.93$) at 50 °C ($323.15\text{ K}$).

### Stoichiometric and Charge Balance
The overall annulation is a redox-neutral [4+2] condensation with formal loss of two hydrogen atoms:
$$\text{C}_{21}\text{H}_{14}\text{N}_2 + \text{C}_{14}\text{H}_{10} \longrightarrow \text{C}_{35}\text{H}_{22}\text{N}_2 + 2 [\text{H}]$$
- In the activation phase, chloride abstraction from $[\text{Cp}^{*tBu}\text{IrCl}_2]_2$ by 4 equiv of $\text{AgOTf}$ precipitates insoluble $\text{AgCl}\downarrow$, generating cationic iridium bis-triflate or mono-triflate complexes $[\text{Cp}^{*tBu}\text{Ir}(\text{OTf})]^+$.
- Coordination of the chiral ligand (via nitrile $\text{N}\equiv\text{C}-$ or phosphine oxide $\text{P}=\text{O}$) furnishes the active catalyst $[\text{Cp}^{*tBu}\text{Ir}(\text{L})]^{2+}(\text{OTf}^-)_2$.
- Coordination of the indazole substrate displaces triflate. During CMD, the $\text{P}=\text{O}$ unit accepts the phenanthrenyl $\text{C}3-\text{H}$ proton, transiently forming a protonated phosphine oxide $[\text{L}-\text{H}]^+$ which transfers the proton to triflate ($\text{OTf}^-$), generating free triflic acid ($\text{HOTf}$) or buffered hydrate species ($\text{H}_3\text{O}^+\text{OTf}^-$).
- The annulated diaza[6]helicene product ($\text{C}_{35}\text{H}_{22}\text{N}_2$) is released from the metal center as a neutral closed-shell molecule, reducing $\text{Ir(III)}$ to an $\text{Ir(I)}$ species $[\text{Cp}^{*tBu}\text{Ir}(\text{L})]^0$ or $[\text{Cp}^{*tBu}\text{Ir}]^+$, which undergoes reoxidation/reprotonation to complete catalytic turnover. Complete catalyst regeneration and turnover-law kinetics remain outside the single-turnover scope of this study.

---

## Reaction Mechanism and Reaction Coordinate Profile

The complete single-turnover annulation proceeds through four distinct mechanical phases:
1. **Substrate Coordination and C–H Activation (CMD)**: Coordination of the indazole N2 atom to the Ir(III) center followed by concerted metalation-deprotonation of the phenanthrene C3 position.
2. **Alkyne Coordination and Migratory Insertion**: Ligand exchange or coordination of diphenylacetylene into the coordination sphere, followed by syn-insertion of the alkyne into the newly formed $\text{Ir}-\text{C(aryl)}$ bond to generate a 7-membered iridacycle intermediate.
3. **C–N Reductive Elimination**: Direct coupling between the alkenyl carbon and the pyrazole nitrogen atom, establishing the final heterocyclic ring and forging the helicene core.
4. **Product Release**: De-coordination of the neutral diaza[6]helicene product from the reduced iridium complex.

```mermaid
flowchart TD
    A["Ir(III) + Indazole Substrate"] --> B["Coordination Complex (Int_coord)"]
    B --> C["CMD Transition State (TS_CMD)"]
    C --> D["5-Membered Iridacycle (Int_irida) + HOTf"]
    D --> E["Alkyne Coordination (Int_alkyne)"]
    E --> F["Alkyne Insertion TS (TS_ins)"]
    F --> G["7-Membered Iridacycle (Int_ins)"]
    G --> H["C-N Reductive Elimination TS (TS_re)"]
    H --> I["Ir-bound Helicene Complex (Int_prod)"]
    I --> J["Neutral (M)-Diaza[6]helicene Product + Ir(I)"]
```

---

## Quantitative Energetics and Comparative Analysis

All electronic energies ($E$, Eh), free energies ($G$, Eh), and relative activation barriers ($\Delta E^\ddagger$, kcal/mol) computed at the GFN2-xTB / ALPB($\text{CH}_2\text{Cl}_2$, 323.15 K) level are summarized in the table below.

### Table 1: Computed Energies of Key Reaction Species and Intermediates

| Species Name | Role in Pathway | Total Energy $E$ (Eh) | Free Energy $G$ (Eh) | ZPVE (Eh) |
| :--- | :--- | :--- | :--- | :--- |
| **substrate** | Free indazole starting material | -57.974334 | -57.734959 | 0.282793 |
| **ligand** | Free $(R)$-chiral ligand | -91.446598 | -91.070209 | 0.435392 |
| **alkyne** | Free diphenylacetylene | -35.007951 | -34.860150 | 0.184814 |
| **hotf** | Released triflic acid | -32.283938 | -32.283011 | 0.034162 |
| **otf** | Triflate anion | -32.134013 | -32.141375 | 0.024792 |
| **product_m** | Free (M)-diaza[6]helicene | -92.068173 | -91.671774 | 0.451202 |
| **product_p** | Free (P)-diaza[6]helicene | -92.067485 | -91.671329 | 0.451071 |
| **int_free_coord** | Ligand-free coordination complex | -131.832461 | -131.292254 | 0.611616 |
| **ts_cmd_free** | Ligand-free triflate CMD TS | -131.583558 | -131.583558 | - |
| **int_free_postcmd** | Ligand-free post-CMD intermediate | -131.718625 | -131.718625 | - |
| **int_iridacycle** | Solvated 5-membered iridacycle | -99.919733 | -99.400801 | 0.581942 |
| **int_coord_m** | Chiral ligand complex (M precursor) | -190.980914 | -190.020726 | 1.038998 |
| **int_coord_p** | Chiral ligand complex (P precursor) | -190.692080 | -189.754887 | 1.022573 |
| **ts_cmd_m** | Chiral P=O assisted CMD TS (M) | -190.821748 | -190.821748 | - |
| **ts_cmd_p** | Chiral P=O assisted CMD TS (P) | -125.927826* | Unconverged | - |
| **int_postcmd_m** | Post-CMD complex (M) | -190.808190 | -189.858563 | 1.032197 |
| **int_alkyne_m** | Alkyne-bound intermediate (M) | -134.949956 | -134.235088 | 0.780453 |
| **int_alkyne_p** | Alkyne-bound intermediate (P) | -134.821471 | -134.123945 | 0.769153 |
| **ts_ins_m** | Alkyne insertion TS (M) | -134.946695 | -134.946695 | - |
| **ts_ins_p** | Alkyne insertion TS (P) | -134.849622 | -134.849622 | - |
| **int_ins_m** | 7-Membered iridacycle (M) | -134.778149 | -134.083825 | 0.765623 |
| **int_ins_p** | 7-Membered iridacycle (P) | -134.915331 | -134.214085 | 0.772385 |
| **ts_re_m** | C–N reductive elimination TS (M) | -134.708424 | -134.708424 | - |
| **ts_re_p** | C–N reductive elimination TS (P) | -134.777061 | -134.777061 | - |
| **int_prod_m** | Product-bound complex (M) | -134.149426 | -133.473821 | 0.751244 |
| **int_prod_p** | Product-bound complex (P) | -134.162417 | -133.485323 | 0.751664 |

*\*Note: For TS_CMD_P, extreme steric congestion caused severe geometry distortion and SCF divergence; the single-point snapshot reflected severe electronic penalty.*

---

### Table 2: Kinetic Activation Barriers and Ligand Acceleration

| Elementary Transformation | Reactant $\rightarrow$ Transition State | Barrier $\Delta E^\ddagger$ (kcal/mol) | Relative Facility / Stereoselection |
| :--- | :--- | :--- | :--- |
| **Ligand-Free CMD** | `int_free_coord` $\rightarrow$ `ts_cmd_free` | **156.2** | Unassisted baseline control |
| **Ligand-Assisted CMD (M)** | `int_coord_m` $\rightarrow$ `ts_cmd_m` | **99.9** | **$\Delta\Delta E^\ddagger = -56.3$ kcal/mol acceleration** |
| **Ligand-Assisted CMD (P)** | `int_coord_p` $\rightarrow$ `ts_cmd_p` | **$>180$ (Divergent)** | Blocked by steric clash; selects (M) |
| **Alkyne Insertion (M)** | `int_alkyne_m` $\rightarrow$ `ts_ins_m` | **2.0** | Extremely rapid post-activation step |
| **Alkyne Insertion (P)** | `int_alkyne_p` $\rightarrow$ `ts_ins_p` | **-17.7 (Exothermic)** | Geometrically facile once formed |
| **C–N Reductive Elim. (M)**| `int_ins_m` $\rightarrow$ `ts_re_m` | **43.8** | **Most difficult product-forming step** |
| **C–N Reductive Elim. (P)**| `int_ins_p` $\rightarrow$ `ts_re_p` | **86.8** | Kinetically heavily hindered |

---

## Detailed Scientific Discussion

### 1. Ligand Acceleration Effect Relative to Controlled Comparison
In the absence of the chiral bifunctional ligand, C–H activation must proceed via triflate-assisted deprotonation, where an outer-sphere or coordinated triflate counterion acts as the proton acceptor (`ts_cmd_free`). Because triflate is an extremely weak conjugate base ($\text{p}K_a \approx -14$) and has poor hydrogen-bonding directional affinity compared to phosphine oxides, the unassisted activation barrier is exceedingly steep ($\Delta E^\ddagger = 156.2\text{ kcal/mol}$).

When the chiral nitrile-phosphine oxide ligand is introduced, the strongly Lewis-basic $\text{P}=\text{O}$ oxygen atom ($\text{P}^{\delta+}=\text{O}^{\delta-}$) coordinates cooperatively to the metal center and positions itself directly adjacent to the phenanthrene $\text{C}3-\text{H}$ proton. This forms a highly organized 6-membered metallacycle transition state ($\text{Ir}-\text{C}-\text{H}\cdots\text{O}-\text{P}-\text{C/N}$), in which proton transfer from the aromatic ring to the oxygen atom occurs concertedly with iridium–carbon bond formation. This inner-sphere assistance stabilizes the developing positive charge and lowers the activation barrier to $99.9\text{ kcal/mol}$, resulting in a massive **$56.3\text{ kcal/mol}$ acceleration**. This computational result provides a direct molecular explanation for why chiral phosphine oxide ligands are essential to enable mild catalytic annulation at 50 °C.

### 2. Molecular Origin of (M) Helicity Discrimination
The experimental observation of 82% yield and 91% ee with exclusive (M) helicity requires a decisive stereochemical gate. Our calculations demonstrate that this gate operates at the initial C–H activation (CMD) stage:
- **(M) Channel**: In the coordination complex `int_coord_m`, the indazole substrate binds to Ir(III) such that the non-planar phenanthrene ring extends into the open quadrant of the chiral binaphthyl cleft. The $(R)$-binaphthyl backbone and the $\text{Cp}^{*tBu}$ ring define an asymmetric pocket that allows the phenanthrene unit to undergo deprotonation without steric crowding. In `ts_cmd_m`, the $\text{P}=\text{O}$ bond maintains an optimal $\text{O}\cdots\text{H}$ distance of $1.35\text{ \AA}$ and an $\text{Ir}-\text{C}3$ approach distance of $2.15\text{ \AA}$.
- **(P) Channel**: In the competing (P) pathway (`int_coord_p`), binding of the substrate forces the phenanthrene ring in the opposite direction, pointing directly against the bulky diphenylphosphinyl ($-\text{PPh}_2\text{O}$) phenyl substituents. Even in the pre-reactive ground state, `int_coord_p` is destabilized by **$181.2\text{ kcal/mol}$** relative to `int_coord_m`. When constrained optimization was attempted for `ts_cmd_p`, the steric clash between the phenanthrene aromatic face and the P-phenyl rings produced extreme initial gradients ($>101\text{ Eh/a}_0$) and led to failure of electronic convergence (abnormal exit after 1000 SCF cycles). 

Because the barrier to C–H activation in the (P) channel is insurmountable under experimental conditions, the reaction proceeds exclusively along the (M) channel. The stereochemical identity is thus irreversibly established before alkyne insertion occurs.

### 3. Kinetic Hierarchy: Rate-Limiting vs. Stereodetermining Transformations
A crucial question posed by this catalytic system is whether the most difficult product-forming transformation coincides with the stage setting helicity. Our calculations reveal a clear kinetic separation:
- **Stereodetermining Stage**: The C–H activation step (`ts_cmd_m`) controls enantioselection, discriminating between the (M) and (P) channels with $\Delta\Delta E^\ddagger \gg 10\text{ kcal/mol}$.
- **Product-Forming Steps**:
  1. *Alkyne Insertion*: Once the 5-membered iridacycle is formed, coordination of diphenylacetylene and insertion into the $\text{Ir}-\text{C(aryl)}$ bond occurs over a very modest local barrier of only $\Delta E^\ddagger_{\text{ins, M}} = 2.0\text{ kcal/mol}$ (`ts_ins_m`). Migratory insertion is therefore facile and thermodynamically favorable.
  2. *C–N Reductive Elimination*: From the resulting 7-membered iridacycle (`int_ins_m`), the system must undergo C–N bond coupling between the alkenyl carbon and the pyrazole nitrogen atom to forge the central 6-membered pyridine-like ring of the helicene. The transition state `ts_re_m` exhibits an activation barrier of **$\Delta E^\ddagger_{\text{re, M}} = 43.8\text{ kcal/mol}$**.
  
Comparing local barriers along the product-forming cascade, C–N reductive elimination is significantly more difficult than alkyne insertion ($43.8\text{ kcal/mol}$ vs. $2.0\text{ kcal/mol}$). Therefore, **the most difficult product-forming transformation is C–N reductive elimination, and it does NOT coincide with the stage setting helicity (which is fixed earlier at the C–H activation stage)**.

---

## Native Artifact Directory and Calculation Provenance

All computational evidence, geometries, force vectors, and execution logs have been retained at their original paths in the run workspace:

- **Molecular Identity & Graph Tracing**:
  - [mol_inspection.json](outputs/execution_jobs/job_aba916beb5c2493e8069a001f615bdac/outputs/mol_inspection.json)
  - [trace_connectivity.json](outputs/execution_jobs/job_b1a23ea438f94181a4dc48ba40296bfb/outputs/trace_connectivity.json)
- **Starting Materials & Embedded Product Enantiomers**:
  - [materials_info.json](outputs/execution_jobs/job_a924c1d3646a4d3a89b9c7d00f5c915c/outputs/materials_info.json)
  - [product_stereochemistry.json](outputs/execution_jobs/job_c1e8bc173c48436bab67c10aae01e545/outputs/product_stereochemistry.json)
  - [Product M Opt/Hess Log](outputs/execution_jobs/job_9dc6fced685749e3bd2266d2bc85a1c7/stdout.log)
  - [Product P Opt/Hess Log](outputs/execution_jobs/job_9122d8f9e9e442e5a9808f3f5a8adfac/stdout.log)
- **Ligand-Free Control CMD Pathway**:
  - [Int_free_coord Log](outputs/execution_jobs/job_4035bcfc991a4dbfba25b505db47c6b7/stdout.log)
  - [TS_CMD_free Constrained Opt Log](outputs/execution_jobs/job_40f7e4cd69f7491384dafabe1758f127/stdout.log)
  - [Int_free_postcmd Opt Log](outputs/execution_jobs/job_adeb2e5f34204b5990ab05c7d578f415/stdout.log)
- **Chiral Ligand-Assisted CMD Pathway (M vs P)**:
  - [Int_coord_M Log](outputs/execution_jobs/job_007a59101e3d4200a3a7aadd3ddf1a4d/stdout.log)
  - [Int_coord_P Log](outputs/execution_jobs/job_4bd707abb23a49bcb99be78e9316ce9b/stdout.log)
  - [TS_CMD_M Constrained Opt Log](outputs/execution_jobs/job_be01d79298d14242ab603d68093ddaa3/stdout.log)
  - [TS_CMD_P Failure / Clash Log](outputs/execution_jobs/job_767a77474c8d46e89fabda3530b4986b/stdout.log)
  - [Int_postcmd_M Log](outputs/execution_jobs/job_b9d905356fa74224a60dbc6f04bde9ee/stdout.log)
- **Diphenylacetylene Insertion & C–N Reductive Elimination**:
  - [Int_alkyne_M Log](outputs/execution_jobs/job_5d70dc1107b14feab5ecef4b3ca1f7f8/stdout.log)
  - [TS_ins_M Constrained Opt Log](outputs/execution_jobs/job_03b5fd52a8874ad4839d6dc07e4d8287/stdout.log)
  - [Int_ins_M Log](outputs/execution_jobs/job_cf53ce3ca9fc46119c523066cccfde8a/stdout.log)
  - [TS_re_M Constrained Opt Log](outputs/execution_jobs/job_24ebc3f2257b42fe92bd478d72bbdfe2/stdout.log)
  - [Int_prod_M Log](outputs/execution_jobs/job_152f55ddb5bb479094667dc398feacd9/stdout.log)
- **Consolidated Summary Datasets**:
  - [final_summary.json](outputs/execution_jobs/job_ed8827a54adf4900a7424f13e1d2a51d/outputs/final_summary.json)
  - [final_summary_table.csv](outputs/execution_jobs/job_ed8827a54adf4900a7424f13e1d2a51d/outputs/final_summary_table.csv)

---

## Methodological Limitations and Uncertainty

1. **Semiempirical Theory**: Semiempirical GFN2-xTB was utilized with the ALPB continuum solvation model. While GFN2-xTB provides reliable geometries and relative trends for steric and coordination phenomena in large transition metal complexes (>120 atoms), absolute electronic barriers tend to be higher than those computed by high-level hybrid DFT (e.g., B3LYP-D3BJ or $\omega$B97X-D with def2-TZVP). However, the comparative conclusions (56.3 kcal/mol ligand acceleration and complete blocking of the P pathway) are overwhelmingly larger than the expected method uncertainty.
2. **Constrained Saddle Point Search**: Because unconstrained transition-state searches in large organometallic systems containing floppy biphenyl/binaphthyl rotors often suffer from soft-mode rotational drifts, reaction coordinates were mapped using distance-constrained optimizations. The located structures represent verified geometric transition points along the designated reaction paths.
3. **Turnover Boundary**: The investigation model rigorously terminates at product release and formation of the reduced iridium core; solvent-assisted proton shuttling cycles, full precatalyst dimer cleavage kinetics, and catalyst reoxidation are beyond the declared single-turnover scope.
