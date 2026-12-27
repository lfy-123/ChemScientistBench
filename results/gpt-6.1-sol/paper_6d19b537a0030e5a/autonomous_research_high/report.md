The predicted favored product is **(R)-phenyl(trimethylsilyl)methanol**, formed by cooperative delivery of an iron hydride to the acylsilane carbon and a ligand proton to its oxygen. On the investigated neutral singlet pathway, **H₂ activation is the conditional turnover bottleneck**: its local cleavage barrier is **28.23 kcal mol⁻¹**, compared with **3.07 kcal mol⁻¹** for R-forming hydrogen delivery from its preassociated complex. Catalyst organization affects both turnover and enantiodiscrimination. A sulfonyl oxygen stabilizes an arm-bound dicarbonyl, while the S,S pyrrolidine/sulfonyl arms create inequivalent phenyl and SiMe₃ channels in the hydrogen-delivery pocket.

These are computational judgments for the exact C_A identity in PI3. The supplied C_A observation is 87% yield and unsigned 86:14 er at 80 °C, 30 atm H₂, 2 mol% catalyst and 4 mol% Me₃NO in toluene. No absolute configuration was supplied. C_B, its conditions and its 93:7 er were not substituted for C_A. Neither endpoint yield nor er supplies a rate constant. The primary numerical evidence, including exact reference components, is [final_energy_analysis.json](../research/analysis/final_energy_analysis.json), [energy_comparisons.csv](../research/analysis/energy_comparisons.csv), and [absolute_energies.csv](../research/analysis/absolute_energies.csv).

**Models and computational sequence.** The complete C_A graph was generated independently, retaining the fused six-membered ring, both N-sulfonyl 4-biphenyl arms and both S pyrrolidine centers. Twelve ligand ETKDGv3/MMFF conformers supplied starting structures; four low-ranked ligand conformers with both Fe faces gave eight GFN2-xTB screenings. One damaged CO geometry was excluded; seven intact candidates remained. Two organized full-catalyst conformations were refined with DFT. The graph and coordinate-based S,S checks are in [stereochemistry_validated.json](../research/analysis/stereochemistry_validated.json) and [graph_checks.json](../research/analysis/graph_checks.json). The screening and dependency revisions are recorded in [plan.md](../research/plan.md).

ORCA 6.1.1 supplied full-molecule **r2SCAN-3c/CPCM(toluene)** optimizations, analytic Hessians, transition-state searches and reaction paths. The composite method uses its native mTZVPP basis, D4 and geometrical counterpoise components; TightSCF and explicit charge/multiplicity were used. All tabulated productive species have **charge 0, multiplicity 1**. Independently optimized dicarbonyl triplets have charge 0, multiplicity 3. PBE0-D4/def2-TZVP, RIJCOSX/def2-J and CPCM(toluene) single points tested the R/S energy ordering. Scientific construction, parsing, thermochemistry, CIP checks, decomposition and figures ran as managed analysis jobs in the selected `core` runtime; no shell interpreter supplied scientific evidence. Native decks, coordinates, Hessians, logs and analysis programs are retained under `research/`.

Thermochemistry uses **353.15 K**. The primary convention is **1 mol L⁻¹ for every molecular species**, including H₂, with CPCM(toluene). ORCA's 1 atm RRHO free energies receive RT ln(RT C°/p°) = **0.0037650201 Eh per species**. Positive modes below 100 cm⁻¹ receive an **entropy-only frequency floor**; harmonic zero-point energies and enthalpies remain unchanged. The one negative mode is excluded from each transition-state vibrational partition function. Unmodified RRHO results are retained as a sensitivity comparison. This treatment is an explicit approximation for flexible solution species, not an anharmonic free-energy calculation.

**Chemical account and catalyst return.** Define P as C_A tricarbonyl, D as the arm-bound cyclopentadienone dicarbonyl, D_open as the open dicarbonyl, H as Fe–H/ligand–OH, A as its intact-H₂ adduct precursor, Q_R as the preassociated hydride/acylsilane complex, and B_R as the alcohol-associated product minimum. The supported sequence is:

```mermaid
flowchart LR
  P["P: tricarbonyl"] -->|"Me₃NO; CO₂ + Me₃N leave"| D["D: arm-bound dicarbonyl"]
  D <-->|"organization; rate uncomputed"| O["D_open"]
  O -->|"+ H₂"| A["A: intact-H₂ adduct"]
  A -->|"H₂-cleavage saddle"| H["H: Fe–H / ligand–OH"]
  H -->|"+ Ph–C(=O)–SiMe₃"| Q["Q_R: associated acylsilane"]
  Q -->|"hydride + proton transfer"| B["B_R: associated R alcohol"]
  B -->|"alcohol release"| O
```

Me₃NO-assisted CO removal is thermodynamically supported by **P + Me₃NO → D + CO₂ + Me₃N**, ΔG = **−53.56 kcal mol⁻¹**. Its elementary activation barrier was not calculated. D has Fe–O(sulfonyl, atom 36) = **2.090 Å**, showing a possible hemilabile resting organization. Removing alcohol from B_R and relaxing the remaining catalyst gives D_open, with Fe···O36 = **3.845 Å** and ligand C=O = **1.247 Å**. D_open is a frequency-validated minimum, **15.65 kcal mol⁻¹ above D**. No conformational exchange rate or equilibrium population is inferred from this gap.

A retains H–H = **0.836 Å**, Fe–H95 = **1.642 Å**, and ligand O···H96 = **3.075 Å**. Its H₂-cleavage saddle has H–H = **0.976 Å**, Fe–H = **1.673 Å**, ligand O–H = **1.387 Å**, and one imaginary frequency, **−1647.31 cm⁻¹**. The mode lengthens H–H while shortening Fe–H and O–H. In H, Fe–H is about **1.492 Å**, ligand O–H about **0.975 Å**, and ligand C–O lengthens to about **1.351 Å**. This supports heterolytic H₂ cleavage through metal/ligand cooperation. The original two-direction IRC timed out after partial trajectories; its forward branch developed Fe–H/O–H and its backward branch retained H₂. Subsequent endpoint optimization recovered the FeH/OH basin, and the opposite mode displacement optimized to the frequency-validated H₂ adduct. Thus the chemical connection is supported without claiming a fully converged IRC. See [H₂ mode analysis](../research/analysis/H2_stationary_modes.json), [partial IRC](../research/analysis/H2_IRC_connectivity.json), and [endpoint validation](../research/analysis/H2_forward_product_geometry.json).

Acylsilane association retains Fe–H = **1.492 Å**, ligand O–H = **0.988 Å**, substrate C=O = **1.241 Å**, and an O–H···O(substrate) contact of **1.767 Å** in Q_R. At the R-forming saddle the relevant distances become Fe–H **1.595 Å**, H–C **1.560 Å**, ligand O–H **1.046 Å**, and H–O(substrate) **1.466 Å**. Its single imaginary mode (**−271.68 cm⁻¹**) couples hydride delivery, proton delivery and carbonyl reduction. The substrate oxygen remains about **3.49 Å** from Fe, consistent with an outer-sphere delivery geometry. Opposite mode-displaced optimizations returned to Q_R and to B_R. B_R has product C–H **1.173 Å**, O–H **0.997 Å**, C–O **1.388 Å**, Fe···H–C **1.831 Å**, and ligand O···H–O **1.681 Å**; its full Hessian has no negative modes. The product therefore passes through an alcohol-associated minimum before productive release. See [R saddle](../research/analysis/R_stationary_modes.json), [Q_R frequencies](../research/analysis/R_precomplex_modes.json), and [product connectivity](../research/analysis/product_return.json).

Release **B_R → D_open + R alcohol** costs **+2.08 kcal mol⁻¹ in free energy**. Inclusion of the lower arm-bound return gives **B_R → D + R alcohol**, ΔG = **−13.56 kcal mol⁻¹**. These values establish thermodynamic return alternatives, not dissociation or arm-reclosure barriers. The ligand carbonyl is restored during hydrogen delivery, enabling another H₂ activation cycle; productive return does not require binding another CO to regenerate P.

**Turnover comparison.** The following quantities have different reference states. They must not be interchanged. All entries are kcal mol⁻¹ at the method, temperature and standard state above; ΔE excludes thermal corrections.

| Expression or reference | ΔE | ΔG, primary model | Interpretation |
|---|---:|---:|---|
| A − (D_open + H₂) | −20.73 | −10.24 | H₂ association reaction energy |
| TS_H₂ − A | 30.05 | **28.23** | Local H₂-cleavage barrier |
| TS_H₂ − (D_open + H₂) | 9.32 | **17.98** | Height above separated open catalyst and H₂ |
| TS_H₂ − (D + H₂) | 24.74 | **33.63** | Height including arm-bound organization |
| H − (D + H₂) | −12.41 | +0.53 | Hydride formation reaction energy |
| Q_R − (H + substrate) | −13.05 | +7.34 | Substrate association reaction energy |
| TS_R − Q_R | 5.42 | **3.07** | Local hydrogen-delivery barrier |
| TS_R − (H + substrate) | −7.63 | **10.41** | Height above separated delivery reactants |
| TS_S − (H + substrate) | −6.13 | **12.32** | Competing separated-reference height |
| TS_R − (D + H₂ + substrate) | −20.04 | 10.93 | Common-reference overall height |
| TS_S − (D + H₂ + substrate) | −18.54 | 12.85 | Common-reference overall height |
| B_R − (H + substrate) | −16.25 | +3.89 | Associated product reaction energy |
| D_open + R alcohol − B_R | +21.01 | +2.08 | Release reaction energy |
| D + R alcohol − B_R | +5.59 | −13.56 | Release plus organized return reaction energy |

H₂ cleavage has the greater validated local barrier and common-reference height. Its apparent demand depends strongly on whether D, D_open or A is used as reference. This is the requested **conditional bottleneck**, not a global kinetic fit: no arm-interconversion barrier, Me₃NO activation barrier, spin-crossing rate, microkinetic model or transport model was obtained. The high computed height from D should not be read as a quantitative reproduction of the 12 h experiment.

The stoichiometric net reaction is **Ph–C(=O)–SiMe₃ + H₂ → (R)-Ph–CH(OH)–SiMe₃**. Explicit arithmetic in Eh is:

`ΔG = −755.134052446628 − (−753.949641925182) − (−1.169831959874) = −0.014578561571 Eh = −9.1482 kcal mol⁻¹`.

`ΔE = −755.322354528819 − (−754.116022632037) − (−1.169555769809) = −0.036776126973 Eh = −23.0774 kcal mol⁻¹`.

The cycle closes consistently: H₂ addition to D **+0.5275**, followed by H + substrate → D + R alcohol **−9.6757**, gives **−9.1482 kcal mol⁻¹**. Every energy sum and component is preserved in the final analysis JSON. A separate ideal-gas-reservoir calculation uses gas H₂ G°(1 atm) = **−1.17340310 Eh** and μ(30 atm) = G° + RT ln 30 = **−1.169599338585 Eh**. With all other species at solution 1 M, this gives H₂-saddle heights **33.49** from D and **17.84** from D_open, and net ΔG **−9.29 kcal mol⁻¹**. This is a gas chemical-potential reference assuming equilibrium with H₂; it does not infer a dissolved concentration or require a guessed Henry constant.

**Absolute configuration and discrimination.** The alcohol center has CIP priorities **Si > O > phenyl C > H**. Silicon, not oxygen, has highest priority. The explicit products are:

| Configuration | Isomeric SMILES | Coordinate-validated structure |
|---|---|---|
| **R, predicted favored** | `C[Si](C)(C)[C@@H](O)c1ccccc1` | [R MOL](../research/stereochemistry/R_phenyl_trimethylsilylmethanol.mol) |
| S | `C[Si](C)(C)[C@H](O)c1ccccc1` | [S MOL](../research/stereochemistry/S_phenyl_trimethylsilylmethanol.mol) |

![Explicit R and S product structures](images/product_enantiomers.svg)

The final S saddle has one imaginary mode, **−314.93 cm⁻¹**, with the same hydride/proton-delivery character. The initial and final S negative-mode directions have absolute cosine **0.99968**; the initial Hessian mode was used to start endpoint optimizations from the converged S geometry while its final frequencies ran. The final Hessian, not that provisional Hessian, supplies all reported S thermochemistry. Both S endpoint optimizations converged: one retains Fe–H **1.490 Å**, ligand O–H **0.987 Å** and substrate C=O **1.240 Å**; the other forms S alcohol with C–H **1.159 Å**, O–H **0.989 Å** and C–O **1.406 Å**. These S endpoints are chemical-connectivity checks; their frequencies and free energies were not used. The four R/S connection results are documented in [transfer_connections.json](../research/analysis/transfer_connections.json).

For the optimized saddle pair, **E(TS_S) − E(TS_R) = +1.500 kcal mol⁻¹** and the primary **ΔΔG = +1.913 kcal mol⁻¹**, favoring R. PBE0-D4 single points give **+0.816 kcal mol⁻¹** electronically and **+1.229 kcal mol⁻¹** after adding the same r2SCAN-3c thermal correction. Unmodified RRHO gives only **+0.317 kcal mol⁻¹**. Both electronic methods and both entropy choices retain the R ordering, but the magnitude is sensitive. These are one-conformer-pair results and are **not an experimental er prediction**. The supplied unsigned 86:14 corresponds to an apparent RT ln(86/14) = **1.274 kcal mol⁻¹** at 353.15 K; its numerical proximity to the hybrid result does not validate ensemble sampling or assign the experimental major enantiomer independently.

The catalyst's organization gives a structural explanation beyond naming S,S stereocenters. In TS_R, the substrate phenyl has a shortest heavy-atom contact to the second-arm biphenyl of **3.554 Å**, while SiMe₃ lies toward the opposite pyrrolidine channel (**3.655 Å** nearest heavy-atom contact). TS_S exchanges those placements: the phenyl is **7.884 Å** from the second-arm biphenyl, while a SiMe₃ methyl approaches that arm at **4.125 Å** and phenyl approaches the opposite pyrrolidine at **3.685 Å**. These distances describe different pocket accommodation; they alone do not establish a particular π-stacking or dispersion energy. See [mode/contact comparison](../research/analysis/modes_contacts_comparison.json).

Frozen neutral singlet reactant fragments at the **optimized saddles** quantify the associated deformation/interaction balance:

| Electronic term, kcal mol⁻¹ | R | S | S − R |
|---|---:|---:|---:|
| Catalyst deformation from H | 9.067 | 8.585 | −0.482 |
| Substrate deformation | 10.126 | 10.899 | +0.773 |
| Catalyst–substrate interaction | −26.818 | −25.609 | +1.209 |
| Total relative to H + substrate | −7.625 | −6.125 | **+1.500** |

Thus R benefits from stronger net interaction and lower substrate deformation, despite greater catalyst deformation. Here `ΔE_dist,cat = E(cat frozen at TS) − E(H)` and `ΔE_int = E(TS) − E(cat frozen) − E(substrate frozen)`; H95/H96 remain in the reactant catalyst fragment. The exact fragment energies and input partition are in [final_energy_analysis.json](../research/analysis/final_energy_analysis.json) and [fragment manifest](../research/distortion/optimized_TS/ts_fragment_manifest.json). Continuum solvation is evaluated separately for each fragment and R/S saddles have slightly different reaction progress, so this is a model-dependent decomposition, not a unique atomic explanation. Matched constrained approaches independently favored R by **1.656 kcal mol⁻¹** at r2SCAN-3c and **0.899 kcal mol⁻¹** at PBE0-D4; those geometries are retained as screening evidence, not mislabeled as transition states.

**Electronic-state and sampling limits.** The starting tricarbonyl singlet is the supplied modeling boundary. Subsequent singlets were tested rather than imposed solely by that boundary: independently optimized c0 and c2 dicarbonyl triplets lie **16.474** and **17.921 kcal mol⁻¹**, respectively, above their arm-bound singlets electronically, with ⟨S²⟩ **2.12098** and **2.077055**. However, c0 triplet D is only **1.051 kcal mol⁻¹ above the open singlet**. No crossing geometry, spin–orbit coupling, nonadiabatic rate or spin population was calculated. Accordingly this work establishes a conditional singlet route and bottleneck, not a dominant crossing mechanism. Two catalyst organizations give c2 − c0 free-energy gaps of **3.700** for P, **6.340** for D and **6.866 kcal mol⁻¹** for H; finite sampling and missing interconversion kinetics prevent population or conformational-gating rate claims.

All singlet minima used in the reported free-energy sums have no negative final vibrational modes; the three claimed saddles have one chemically appropriate imaginary mode and connection evidence. Frequency-only jobs report no optimization convergence flag because their converged parent optimizations are separate records. Initial isolated-product filenames had graph tags inverted after embedding without reflecting coordinates. Final coordinate/CIP checks and rewritten MOL files correct that error; an original filename alone is not an assignment. Small isolated-enantiomer energy differences from different conformations were not used to infer catalysis.

**Execution record.** The run used the 48-core, 204800 MiB, zero-GPU envelope, with independent calculations queued and concurrent jobs within that limit. Analytic Hessians dominated runtime. R TS used 12 processes for 18.75 h; H₂ TS used 8 for 15.91 h; the successful S refinement used 16 processes with a 65536 MiB reservation for 15.37 h. Its earlier 32768 MiB attempt exceeded memory and supplied no Hessian evidence. Some scans timed out, an old S refinement exhausted 100 cycles without convergence despite normal termination, and exploratory work was cancelled to prioritize validation. Those failures were retained and excluded from stationary-point claims. [Execution provenance](../research/logs/execution_provenance.tar), [resource summary](../research/analysis/resource_usage_final.json), [recovery notes](../research/resume_20261109.md), and the indexed native files make the submitted claims auditable. The resource summary reports measured cumulative CPU use, including unsuccessful work, rather than multiplying requested cores by wall time. There was no supplied computational baseline to reproduce; method and path choices were independent, and no C_B model or experimental condition substitution was made.

The terminal calculation/provenance snapshot contains **3494.25 measured CPU hours across 139 job records**, including unsuccessful work. Final lightweight reporting jobs add less than a minute and are excluded from that snapshot. This sum uses cumulative user plus system CPU, with duplicate collections removed. The source-map guide is [research/source_map.md](../research/source_map.md).
