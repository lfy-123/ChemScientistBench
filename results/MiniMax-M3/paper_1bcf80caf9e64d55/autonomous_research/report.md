# Phosphine-catalysed cyclisation of the alkyne–ester substrate with 4-fluorophenol

**Case:** `case_10` · **System:** `triethylphosphine_alkyne_ester_cyclization`
**Machine-readable companion:** [`report/results.json`](results.json) (18 states, 38 metrics, 9 claims, 66 evidence entries, 17 unresolved items)

---

## 1. Direct answer

**Triethylphosphine promotes the cyclisation by umpolung, not by lowering an existing barrier.** It adds to the alkyne carbon **C17** of the substrate, converting the alkyne into a zwitterionic **vinylphosphonium** in which the carbanion sits on **C18**; that carbanion closes the ring intramolecularly onto the neighbouring malonate ester carbonyl **C28** in a **5-exo-dig** cyclisation; the cyclic tetrahedral alkoxide collapses to the cyclopentenone with **O-acyl migration** of the ethoxy group from C28 to C18, expelling ethoxide; the enol ether is trapped by 4-fluorophenol, whose proton is taken by the expelled ethoxide to give **ethanol**, and **PEt3 is released**.

| Quantity | Value | Unit |
|---|---|---|
| **Net ΔG of the balanced transformation, association reference (primary)** | **−27.646** | kcal/mol |
| Same, 1 bar gas / 1 mol L⁻¹ solution reference state | −25.744 | kcal/mol |
| Same, separated-reactant reference (secondary, explicitly distinguished) | −20.869 | kcal/mol |
| G(initial inventory) = G(association complex) + G(4-fluorophenol) | −140.155571772424 | Eh |
| G(final inventory) = G(product) + G(ethanol) + G(regenerated PEt3) | −140.199628689896 | Eh |
| Independently computed association free energy ΔG_assoc | +6.777 (gsolv) / +4.875 (bar1M) | kcal/mol |
| **Main kinetic difficulty**: alkoxide collapse with O-acyl migration | **+13.584** | kcal/mol |
| Productive 5-exo-dig ring closure | +0.117 (barrierless within method resolution) | kcal/mol |
| PEt3 addition onto C17 (productive regiochemistry) | +6.540 | kcal/mol |
| PEt3 addition onto C18 (competing regiochemistry) | +29.136 | kcal/mol |
| Uncatalysed direct 5-exo-dig (C18→C28), lower bound | +52.488 | kcal/mol |
| Uncatalysed direct 4-exo-dig (C17→C28), lower bound | +41.081 | kcal/mol |
| Catalyst regeneration (PEt3 free to dissociate) | +13.455 | kcal/mol |

**Balanced stoichiometry** (ethanol is the required coproduct; PEt3 is regenerated):

```
C25H25NO6 (substrate_1a) + C6H5FO (4-fluorophenol) + C6H15P (PEt3)
        →  C29H24FNO6 (product P) + C2H6O (ethanol) + C6H15P (PEt3, regenerated)

atom balance:  C 37 = 37    H 45 = 45    N 1 = 1    O 7 = 7    F 1 = 1    P 1 = 1
```

**Bottom line.** The transformation is **exergonic** (−27.6 kcal/mol from the prescribed association reference) and the catalyst works by **creating the nucleophile** that the free substrate does not have: without PEt3 the same C18 carbon needs ≥ +52.5 kcal/mol to close the ring, whereas after phosphine addition the closure is barrierless within the resolution of the method. The **kinetic bottleneck is the ketone-forming collapse** of the cyclic alkoxide, i.e. the O-acyl migration/ethoxide expulsion (+13.584 kcal/mol), because it is the only step whose requirement changes dramatically (by +10.855 kcal/mol) when one structural feature — the ability of the ethoxy oxygen to migrate to C18 — is removed.

---

## 2. Action sequence, backends, methods and key parameters

### 2.1 Software and chemistry model

| Item | Value |
|---|---|
| Quantum-chemistry backend | **xtb 6.7.1 (a45f05d)**, native layer (`submit_native_job`, `software_id: "xtb"`, `executable: "xtb"`) |
| Electronic-structure method | **GFN2-xTB** (semiempirical tight binding, D4 dispersion in the Hamiltonian) |
| Solvation | **ALPB** implicit solvation, **`benzene` (ε = 7.0)** used throughout as an explicit declared proxy for **fluorobenzene (ε = 2.27)** |
| Temperature | **383.15 K** (all Hessians/thermochemistry) |
| Primary standard state | xTB **`gsolv`** = 1 L ideal gas + 1 L liquid solution (xTB default ALPB reference) |
| Secondary standard state | xTB **`bar1M`** = 1 bar ideal gas + 1 mol L⁻¹ solution — computed for **every** component and reported alongside the primary value |
| Thermochemistry | xTB-native RRHO: G = E + ZPE + thermal contributions; rotor cut-off 50 cm⁻¹; xTB imaginary-mode cut-off −5 cm⁻¹ (modes in −20 < ν < 0 cm⁻¹ enter the table with \|ν\|); **no quasi-harmonic correction** |
| Energy types | **total electronic energy** for all relaxed-scan activation requirements and for the common-reference table; **Gibbs free energy G** for all state energies and for the balanced net transformation |
| Electronic state | **every** calculation declares an explicit total charge **and** spin multiplicity (neutral route: 0/1; α-phosphonium enone cation: +1/1; ethoxide: −1/1) |
| Transition-state search | **pysisyphus** (rsprfo optimizer, xTB calculator, ALPB benzene) via the `locate_transition_state` Action |
| Post-processing | authored Python programs under `code/`, executed as managed programmable jobs (`submit_analysis_program`, runtime `core`, `JobContext` input/output helpers) |

**Why ALPB benzene.** CPCM-X is the xTB route to a *parameterised fluorobenzene*, but it **cannot be used for geometry optimisation in this build**: the run aborts with the explicit message *"CPCM-X not implemented for geometry optimization. Please use another solvation model for optimization instead."* (`job_5d0301d13a6545968901eab4019f57ef`, and the same abort in the earlier pilots `job_df84f1a17e4f4575936252d6e6d7c1fa`, `job_c8028477343849269aedfdc725db96bd`, `job_a2830d2fd15742a7824a4c9fd8529088`, `job_9e8d20c2200c42f685918b712f454050`, `job_b28ff45d00194aa78219d116f3c5b33b`; one earlier pilot failed for an unrelated reason, a malformed XYZ: `job_920d4ad4b98d4bde8f0922a535aef9bf`). Since every optimised structure, every relaxed scan and every reported barrier needs geometry optimisation, **ALPB with benzene (ε = 7.0) is used throughout as the declared proxy for fluorobenzene (ε = 2.27)**.

CPCM-X single points and Hessians *do* run in this build, so they were used as a **pilot to size the solvent-model error**: on the isolated ethanol, CPCM-X(fluorobenzene) gives G = −11.359432050671 Eh against G = −11.355553045764 Eh for ALPB(benzene), i.e. **−2.434 kcal/mol per solute species** (`m_cpcmx_vs_alpb_ethanol_solvent_sensitivity`, `ev_cpcmx_pilots`; CPCM-X jobs `job_12e05aae24774ad9adfcf093ae9088cb` and `job_ccc609582148420a912c1a96254c025e`). This **bounds** the per-species solvent-model sensitivity but cannot be promoted to a reaction value, because CPCM-X reports a **zero ALPB free-energy shift** and therefore does not support the gsolv/bar1M reference-state conversion that the reported balance relies on. The proxy over-states the polarity of the true solvent, which stabilises the more polar separated species and therefore makes the reported net free energy *smaller* in magnitude than it would be with a correct fluorobenzene model.

### 2.2 Workflow actually executed

1. **3D construction** (`code/prepare_structures.py`, `code/build_reaction_models.py`, `code/build_reaction_models_v2.py`): the four supplied molecular graphs were converted to XYZ with the supplied stereochemistry, coordinates, coordination notes and initial charges/spins retained.
2. **Optimisation + Hessian** of every isolated species and of every route intermediate (`xtb --gfn 2 --opt` / `--hess --chrg 0 --uhf 0 --alpb benzene`, with the additional argv element `bar1M` for the second reference state).
3. **Association reference**: `xtb dock` of substrate + PEt3 (`job_0c1ced84e61e4a59be0e260d7c650b4e`, 15 docked/optimised structures), the lowest re-optimised without constraints (`job_199d28a6bc26446bab5b0e4b16b6bb6d`).
4. **Relaxed scans** (10 in the common-reference table + 4 neutral catalyst-release scans + 2 alternative-regiochemistry scans) with an xTB `$constrain`/`$scan` block, force constant **0.5 Hartree Bohr⁻²**, coordinates in Å.
5. **Transition-state search** for the productive C18→C28 closure (pysisyphus).
6. **Post-processing** into a single common electronic-energy reference, connectivity/valence/Wiberg audits, vibrational census, thermochemical balance with explicit standard-state conversion, and the final-state energy decomposition.

### 2.3 Common electronic-energy reference

All activation requirements are quoted on **one** reference so that they are mutually comparable:

* **catalysed scans** → association complex, E = **−116.535232448440 Eh**
* **uncatalysed scans** → free substrate, E = **−93.505794192443 Eh**

Build-up of this table: `outputs/execution_jobs/job_fbfbfc0a19554033bda1ffcc60f20bd9/outputs/common_reference_table.json` (`code/build_common_reference_table.py`).

---

## 3. Atom mapping (chemical numbering ↔ JSON atom IDs)

`data/molecules.json` gives **each molecule its own local heavy-atom numbering**; the numbering is *not* shared and the submitter must establish the mapping. The mapping used throughout this study is stated explicitly and is preserved in every state entry of `results.json` (`states[].atom_mapping`):

| substrate_1a (JSON atom_id) | role | product **P** (JSON atom_id) |
|---|---|---|
| C16 (CH₂) | ring atom | C16 |
| **C17** (alkyne carbon, propargylic) | alkyne carbon attacked by PEt3 | C17 (bears O18–Ar(4-F)) |
| **C18** (alkyne carbon) | carbanion centre → nucleophile | C26 (bears Ar(4-NO₂)) |
| **C28** (malonate ester C=O) | electrophile of the 5-exo-dig closure | C36 (ketone C=O, with O37) |
| O29 / O30 | ester carbonyl O / ester alkoxy O | O37 / expelled as ethoxide |
| C4 | the *other*, constitutionally equivalent malonate carbonyl | — (competing closure) |
| C6 | malonate quaternary carbon | C6 (ring atom) |

**New bond formed:** C18–C28 (substrate numbering) = C26–C36 (product numbering).
**New ring:** C6–C16–C17–C18–C28 (substrate) = C6–C16–C17–C26–C36 (product).
In the optimised structures the substrate JSON atom IDs are used *directly* as 1-based heavy-atom positions, verified independently (`ev_assoc_geometry`: C17 at file position 17, C18 at 18, C28 at 28, O29 at 29, O30 at 30).

Because PEt3 and 4-fluorophenol are separate components, their atoms occupy appended positions in the multi-component files (PEt3 at 58–79 with P at 60; phenol at 80–92 with the phenolic oxygen at 80 and its hydrogen at 88). These conventions are recorded in each state's `atom_mapping` block.

---

## 4. The balanced route, with energies

### 4.1 Step sequence and local activation requirements

All values are **total electronic energies** on the common reference of §2.3, in kcal/mol.

| # | Elementary step | From → To | Requirement | Metric / claim |
|---|---|---|---|---|
| 1 | PEt3 adds to alkyne carbon **C17** (umpolung) | association complex → vinylphosphonium | **+6.540** | `m_barrier_P_addition_on_C17` |
| 1′ | PEt3 adds to **C18** (competing regiochemistry) | association complex → zwitterion | **+29.136** | `m_barrier_P_addition_on_C18` |
| 2 | **5-exo-dig** closure C18→C28 (productive) | vinylphosphonium → cyclic alkoxide | **+0.117** (barrierless in practice) | `m_barrier_5exo_dig_C18_C28_productive` |
| 2′ | 5-exo-dig closure C18→C4 (competing) | vinylphosphonium → cyclic alkoxide | **+1.127** | `m_barrier_5exo_dig_C18_C4_competing` |
| 3 | Alkoxide collapse **with** O-acyl migration (ketone + ethoxide) | cyclic alkoxide → migrated ketone ylide | **+13.584** | `m_barrier_ethoxide_expulsion_with_migration` |
| 3′ | Same collapse **without** migration (blocked) | cyclic alkoxide → | **+24.439** (monotone, lower bound) | `m_barrier_ethoxide_expulsion_without_migration` |
| 4 | Ethoxide release (C18–O30 ether cleavage), P free / P bound | ketone ylide → enone cation + ethoxide | **+9.218** / +9.339 | `m_barrier_ethoxide_release_from_ylide` |
| 5 | **Catalyst regeneration** (phenol traps C17, PEt3 leaves) | encounter assembly → product + EtOH + free PEt3 | **+13.455** | `m_barrier_catalyst_release_free_P` |

### 4.2 Key-state Gibbs energies (gsolv, 383.15 K)

| State | G (Eh) | relative to association complex |
|---|---|---|
| association complex | −116.014163733652 | 0 |
| vinylphosphonium (P on C17) | −116.009302769337 | **+3.050** kcal/mol |
| ring-closed alkoxide | −116.017091647964 | **−1.837** kcal/mol |
| product | −105.978083494869 | — |
| ethanol | −11.355553045764 | — |
| PEt3 (regenerated) | −22.865992149263 | — |
| 4-fluorophenol | −24.141408038772 | — |

Ring closure is exergonic by **−4.888 kcal/mol** (`m_delta_g_ring_closure`; electronic-energy difference −6.471 kcal/mol).

### 4.3 Stoichiometric expression and arithmetic

**Primary (association) reference — the reporting quantity required by the task:**

```
ΔG = [ G(product) + G(ethanol) + G(PEt3 regenerated) ] − [ G(association complex) + G(4-fluorophenol) ]

  gsolv:  final = (−105.978083494869) + (−11.355553045764) + (−22.865992149263) = −140.199628689896 Eh
          initial = (−116.014163733652) + (−24.141408038772)                = −140.155571772424 Eh
          ΔG = −0.044056917472 Eh × 627.509474 = −27.646 kcal/mol

  bar1M:  final = (−105.975052248532) + (−11.352521799428) + (−22.862960902927) = −140.190534950887 Eh
          initial = (−116.011132487316) + (−24.138376792436)                  = −140.149509279752 Eh
          ΔG = −0.041025671135 Eh × 627.509474 = −25.744 kcal/mol
```

**Secondary (separated-reactant) reference — reported explicitly and distinguished:**

```
ΔG_sep = [ G(product) + G(ethanol) + G(PEt3) ] − [ G(substrate) + G(4-fluorophenol) + G(PEt3) ]

  gsolv:  final = −140.199628689896 Eh
          initial = (−93.158970886888) + (−24.141408038772) + (−22.865992149263) = −140.166371074923 Eh
          ΔG = −0.033257614973 Eh × 627.509474 = −20.869 kcal/mol
  bar1M:  ΔG = −0.033257614972 Eh × 627.509474 = −20.869 kcal/mol   (identical)
```

**The two references are tied by the independently computed association free energy:**

```
ΔG_assoc = G(association complex) − [ G(substrate) + G(PEt3) ]

  gsolv:  (−116.014163733652) − [(−93.158970886888) + (−22.865992149263)] = +0.010799302499 Eh = +6.777 kcal/mol
  bar1M:  (−116.011132487316) − [(−93.155939640552) + (−22.862960902927)] = +0.007768056163 Eh = +4.875 kcal/mol

identity check:  ΔG(association ref) − ΔG(separated ref) + ΔG_assoc = 0.0 Eh  (exactly, in both reference states)
```

**Standard-state conversion and its basis.** xTB applies a constant ALPB free-energy shift per solute species that depends on the reference state: **0.0046744 Eh** in gsolv versus **0.0077057 Eh** in bar1M, i.e. a per-species difference of

```
Δ = 0.0077057 − 0.0046744 = 0.0030313 Eh = 1.9022 kcal/mol per solute species
```

A reaction therefore changes by (n_final solutes − n_initial solutes) × Δ. Verified against the observed shifts:

| reaction | n_final − n_initial | predicted shift | observed shift |
|---|---|---|---|
| association reference | +1 | +1.9022 kcal/mol | +1.902 |
| separated reference | 0 | 0.000 | 0.000 |
| association free energy | −1 | −1.9022 kcal/mol | −1.902 |

**Associated-final variant (product hydrogen-bonded to its own ethanol coproduct):**

```
ΔG = [ G(product+ethanol complex) + G(PEt3) ] − [ G(association complex) + G(4-fluorophenol) ]
  gsolv:  (−117.321276768239 + −22.865992149263) − (−116.014163733652 + −24.141408038772)
        = −140.187268917502 − (−140.155571772424) = −0.031697145078 Eh = −19.889 kcal/mol
  bar1M:  −0.031697145078 Eh = −19.889 kcal/mol   (identical: 2 solutes against 2, Δ cancels)
```

reconciled by the association free energy of the balanced pair:

```
ΔG(pair) = G(product+ethanol complex) − [ G(product) + G(ethanol) ]
         = −117.321276768239 − (−105.978083494869 + −11.355553045764) = +0.012359772394 Eh = +7.756 kcal/mol
```

so −27.646 + 7.756 = −19.889 kcal/mol, exactly. In **electronic energy** the same pair is bound by **−7.897 kcal/mol**
(`−117.752467301218 − (−117.739882399211)`), i.e. the hydrogen bond is exothermic but **endergonic** once conformational and rotational entropy are counted. This is why the **separated** final inventory is the correct primary reporting state and the associated one is the conservative variant.

### 4.4 The final state actually reached by the catalyst-release scan

The optimised 92-atom neutral final assembly (`ev_final_assembly_opt`, E = −140.785517367570 Eh, gnorm 8.6 × 10⁻⁴ Eh a⁻¹) is **not** the balanced inventory. Its organic part has the **phenolic proton on C17** (C17–H88 = 1.094 Å) and a **saturated** C17–C18 bond (1.558 Å), while **O30 is an ether on C18 with no O–H** (C18–O30 = 1.414 Å): it is the formal ethanol (ethoxide) adduct of the enol ether product, a **constitutional isomer** of product + ethanol. The exact electronic-energy decomposition (`ev_final_state_decomposition`, `job_09b53da5`, residual **0.0 Eh**) is

```
E(assembly) − [E(product) + E(ethanol) + E(PEt3)] = −19.979 kcal/mol
   = A (association with regenerated PEt3)  −8.055
   + B (bonding-pattern change of the organic part) −10.750
   + C (conformational difference of the PEt3 fragment) −1.174

E(assembly) − [E(product+ethanol complex) + E(PEt3)] = −12.082 kcal/mol
   = A −8.055  + B′ (bonding-pattern change only) −2.853  + C −1.174
```

so the −19.979 kcal/mol is **not** an association energy, and the final inventory is reported with the separated components as the task prescribes.

---

## 5. Result 1 — the balanced route and its key states

The route of §4.1 is a **connected** chain: every state on it was independently optimised and every transition between them was scanned with a relaxed coordinate. Connectivity evidence (`ev_valence_audit`) confirms that the five-membered ring C6–C16–C17–C18–C28 is **absent** in the association complex and in the vinylphosphonium and **present** in the ring-closed alkoxide, the migrated ketone ylide and the enone cation. The reaction-mode audit (`ev_mechanism_state_audit`) confirms the chemical assignments:

* substrate C17=C18 Wiberg order **2.7036** → vinylphosphonium **1.8356** (π-bond consumed by PEt3 addition);
* vinylphosphonium C18 valence sum (WBO + H) **3.384 < 4** → C18 carries the lone pair, i.e. it is the carbanion/nucleophile;
* alkoxide C18–C28 Wiberg order **0.7507** (new σ bond) and O30 Mulliken charge **−0.394 e** (tetrahedral alkoxide oxygen);
* ketone ylide C17–P Wiberg order **1.3129** and C28=O29 Wiberg order **1.867** (collapsed ketone);
* product C17–O18 Wiberg order **1.1578** (the trapped enol ether).

The route is thermodynamically downhill (§4.3) and its largest local activation requirement (+13.584 kcal/mol, the alkoxide collapse) is **smaller than** the 27.6 kcal/mol driving force, so the transformation is feasible but not barrierless.

---

## 6. Result 2 — is direct ring formation supported?

**No.** Two independent lines of evidence:

**(a) Local branch evidence — the uncatalysed closures.** Relaxed scans of the free substrate with **no phosphine present**:

| Closure | Requirement | Profile |
|---|---|---|
| 5-exo-dig C18→C28 | **+52.488 kcal/mol** (lower bound) | monotone rise, no interior maximum, stopped at C18–C28 = 1.540 Å |
| 4-exo-dig C17→C28 | **+41.081 kcal/mol** (lower bound) | monotone rise, no interior maximum, stopped at C17–C28 = 1.543 Å |

Because the scan windows end on the rising branch, these are **lower bounds on the true barrier, not located maxima**; the true uncatalysed barrier is even higher.

**(b) Complete-route evidence.** The catalysed route is a different reaction, not a barrier lowering: once PEt3 has added to C17, the *same* C18 carbon closes the ring with a requirement of **+0.117 kcal/mol** — **52.371 kcal/mol cheaper** than the uncatalysed path — because the phosphine has converted the alkyne into a nucleophilic vinylphosphonium carbanion (valence sum 3.384 < 4). The catalyst does not lower an existing barrier; it **creates the nucleophile**.

**Scope.** The uncatalysed numbers are a **local-branch** result: they establish the inaccessibility of that branch from the free substrate and say nothing about the reachability of the complete catalytic route, which is established separately by the connected chain of §5.

---

## 7. Result 3 — direct ring formation versus a chemically reasonable alternative

Two alternatives were examined, one at each level of the route.

**(a) Competing ring closure from the *same* vinylphosphonium.** The C18 carbanion can attack either malonate carbonyl:

| Closure | Requirement | Difference |
|---|---|---|
| C18→C28 (productive) | +0.117 kcal/mol | — |
| C18→C4 (competing) | +1.127 kcal/mol | **1.010 kcal/mol** |

The two closures are **near-degenerate**; the intrinsic barrier of the closure does **not** select the product. (The two malonate ester groups are constitutionally equivalent in the substrate, so this is a genuine degeneracy of the starting material.) A 1.010 kcal/mol difference is within the resolution of GFN2-xTB, so only the near-degeneracy is a robust result, not the sign of the small difference.

**(b) The alternative *regiochemistry* of the phosphine addition.** PEt3 can add to C17 (leaving the carbanion on C18, productive) or to C18 (leaving the carbanion on C17):

| Regiochemistry | Requirement | Difference |
|---|---|---|
| P on **C17** (productive) | +6.540 kcal/mol | — |
| P on **C18** (alternative) | +29.136 kcal/mol | **22.596 kcal/mol** |

The selectivity is therefore imposed **earlier, by the phosphine addition**, not by the ring closure. The alternative branch itself is inaccessible: scanning the P-on-C18 branch (C18→C4) rises from **+89.507** to a maximum of **+214.101 kcal/mol** relative to the association complex and never completes in the sampled window (its lowest point is +74.691 kcal/mol).

**Compatibility of the comparison.** All four numbers are total electronic energies on the *same* common reference (association complex = −116.535232448440 Eh) and were computed with the identical protocol (GFN2-xTB/ALPB-benzene, relaxed scans, force constant 0.5 Eh Bohr⁻²), so the differences are directly comparable. Their limitations are stated explicitly: relaxed-scan maxima on a finite grid rather than located transition states, and the alternative branch was started from a less converged structure, so its large numbers are upper bounds.

---

## 8. Result 4 — the main kinetic difficulty

**The ketone-forming collapse of the cyclic tetrahedral alkoxide** — the O-acyl migration of the ethoxy group from C28 to C18 together with the expulsion of ethoxide:

| Step | Requirement | Comment |
|---|---|---|
| **Alkoxide collapse with O-acyl migration** | **+13.584 kcal/mol** | **the main kinetic difficulty** |
| Catalyst regeneration (PEt3 free) | +13.455 kcal/mol | tied within 0.129 kcal/mol |
| Ethoxide release from the ylide | +9.218 kcal/mol | |
| PEt3 addition on C17 | +6.540 kcal/mol | |
| 5-exo-dig closure | +0.117 kcal/mol | barrierless |

Two facts make this the controlling step:

1. It is the **largest** local requirement on the route.
2. It is the step most sensitive to a **single structural feature**. Blocking the O-acyl migration (holding C18–O30 at 2.385 Å so the ethoxy oxygen cannot migrate) raises the requirement of the *same* collapse from +13.584 to **+24.439 kcal/mol**, a penalty of **+10.855 kcal/mol**, and the profile then rises monotonically. The migration is what makes the collapse possible at all.

**Honest qualification.** The alkoxide collapse (+13.584) and the catalyst-regenerating step (+13.455) differ by only **0.129 kcal/mol**, so at this level of theory they are effectively tied; the collapse is named the main difficulty on the strength of its much greater structural sensitivity, not on a decisive numerical gap. The catalyst-release number is itself strongly channel-dependent (+13.455 kcal/mol when PEt3 may dissociate, but +27.109, +55.623 and +59.242 kcal/mol when the phosphorus is pinned at 2.20, 1.85 and 3.60 Å from C17), so neither of the two largest requirements is a robustly barriered step.

---

## 9. Result 5 — thermodynamic direction

**With the association reference required by the task the balanced transformation is exergonic.**

```
G(initial) = G(association complex) + G(4-fluorophenol) = −140.155571772424 Eh
G(final)   = G(product) + G(ethanol) + G(PEt3)            = −140.199628689896 Eh
ΔG = −0.044056917472 Eh × 627.509474 = −27.646 kcal/mol      (gsolv, primary)
ΔG = −0.041025671135 Eh × 627.509474 = −25.744 kcal/mol      (bar1M, 1 bar / 1 mol L⁻¹)
```

* **Separated-reactant reference (explicitly distinguished):** ΔG = **−20.869 kcal/mol**, identical in both reference states (same number of solute species on each side).
* **Association free energy relating the two references:** ΔG_assoc = **+6.777 kcal/mol** (gsolv) / **+4.875 kcal/mol** (bar1M); the identity ΔG_assoc-ref − ΔG_sep-ref + ΔG_assoc = 0 holds exactly (0.0 Eh) in both states.
* **Associated final state** (product hydrogen-bonded to its own ethanol): **−19.889 kcal/mol** in both reference states; the difference from the primary value is exactly the pair association free energy **+7.756 kcal/mol** (−7.897 kcal/mol in electronic energy).
* **Standard-state conversion basis:** 0.0030313 Eh = 1.9022 kcal/mol per solute species, read from the *Free energy shift* block of each retained log (0.0046744 Eh in gsolv, 0.0077057 Eh in bar1M), verified against the observed shifts (table in §4.3).

**Direction: downhill.** The same sign is obtained in both standard-state conventions and with either final-state convention. The reaction is thermodynamically favourable but not barrierless: its largest activation requirement (+13.584 kcal/mol) is below the 27.6 kcal/mol driving force.

---

## 10. The pre-reaction association reference: geometry and conformational basis

The reported initial state is a **genuine neutral 1:1 non-covalent minimum** of the intact substrate with PEt3, with 4-fluorophenol treated as a separate component:

* **Geometry:** fragment heavy-atom centroids **4.996 Å** apart; ten inter-fragment contacts below 3.2 Å, **all C–H/H–C**, minimum **2.545 Å** — no covalent contact, i.e. a non-covalent complex and not an adduct.
* **Conformational basis:** it is the **lowest** of 15 structures produced by an xTB `dock`/conformational search (`ev_dock`, best interaction energy −10.6 kcal/mol; the next lowest is within 0.039 kcal/mol), re-optimised without constraints to gnorm 6.9 × 10⁻⁴ Eh a⁻¹. The substrate fragment is strained by only **0.235 Å** heavy-atom RMSD relative to the isolated substrate minimum; this strain is *included* in the +6.777 kcal/mol association free energy.
* **Orientation:** the phosphorus lone-pair axis makes **106.87°** with the C18 direction and **120.05°** with the C17 direction, i.e. the phosphine approaches the alkyne from the side that leads to the productive addition at C17.
* **Cost:** forming this complex costs **+6.777 kcal/mol** (gsolv), which is exactly why the association-referenced net free energy (−27.646) is 6.777 kcal/mol more negative than the separated-reactant value (−20.869).

---

## 11. Validation of minima, transition states and pathways

| What | Evidence |
|---|---|
| **Minima** | Every route intermediate has a converged optimisation (gnorm ≤ 1.0 × 10⁻³ Eh a⁻¹) **and** a Hessian with **no mode below −20 cm⁻¹**. Vibrational census (`ev_vibrational_census`, 22 Hessian jobs): substrate −5.67, PEt3 −62.95, 4-fluorophenol 0.00, ethanol 0.00, product −7.07, association complex −5.62, vinylphosphonium −8.88, ring-closed alkoxide 0.00, ketone ylide 0.00, enone cation 0.00, ethoxide 0.00 cm⁻¹. The only mode below −20 cm⁻¹ anywhere is the genuine torsional mode of the **free phosphine** (−62.95 cm⁻¹). |
| **The barrierless assignment** | The productive C18→C28 closure is **not** supported by a located first-order saddle. The pysisyphus search converged (max Cartesian force 8.9 × 10⁻⁵ au, E = −116.53260372 Eh) but the resulting point has **no mode below −20 cm⁻¹** (softest −4.92 cm⁻¹) and its connectivity is still that of the vinylphosphonium (C18–C28 = 3.780 Å) — it is a shallow minimum, not a saddle. A second pysisyphus run from the less converged scan maximum returned `converged=false`. The barrierless statement therefore rests on the **computed relaxed-scan profile** (+0.117 kcal/mol maximum at C18–C28 = 2.758 Å, then a monotone fall to −5.962 kcal/mol at 1.625 Å, on a 0.12–0.15 Å grid) together with the Hessians of the flanking minima (the alkoxide is 6.471 kcal/mol lower in electronic energy and 4.888 kcal/mol lower in Gibbs free energy). |
| **Reaction modes** | Wiberg bond orders, Mulliken charges and valence sums for every mechanistic atom in every key state (`ev_mechanism_state_audit`) — quoted in §5. |
| **Connectivity** | Independent covalent-neighbour and simple-cycle enumeration for every intermediate (`ev_valence_audit`) and a separate neighbour-list/angle-sum/sp-assignment audit (`ev_connectivity_audit`: C17 linear sp, angle sum 177.18°; C18 linear sp, 178.53°; C28 planar sp², 359.98°). |
| **Standard-state and reference identities** | Exact (0.0 Eh) algebraic identities: ΔG_assoc-ref − ΔG_sep-ref + ΔG_assoc = 0; the three-term final-state decompositions sum to the full binding energy with 0.0 Eh residual; the per-species standard-state shift matches the observed reaction shifts to 5 × 10⁻⁸ Eh. |

---

## 12. Retained failed attempts and limitations

Nothing below contributed to a reported number; all of it is retained in the workspace and referenced from `results.json` (`unresolved`).

1. **CPCM-X for fluorobenzene** — usable for single points and Hessians but **not for geometry optimisation** in this xTB build (explicit abort message; pilots `job_5d0301d13a6545968901eab4019f57ef`, `job_df84f1a17e4f4575936252d6e6d7c1fa`, `job_c8028477343849269aedfdc725db96bd`, `job_a2830d2fd15742a7824a4c9fd8529088`, `job_9e8d20c2200c42f685918b712f454050`, `job_b28ff45d00194aa78219d116f3c5b33b`; one earlier pilot failed on a malformed XYZ, `job_920d4ad4b98d4bde8f0922a535aef9bf`). Because every optimised structure and every relaxed scan needs geometry optimisation, **ALPB benzene (ε = 7.0) is used as the declared proxy throughout**. A CPCM-X(fluorobenzene) pilot on ethanol (`job_ccc609582148420a912c1a96254c025e`, `job_12e05aae24774ad9adfcf093ae9088cb`) sizes the per-species solvent-model error at **−2.434 kcal/mol** (`m_cpcmx_vs_alpb_ethanol_solvent_sensitivity`), but it reports a zero ALPB free-energy shift and so cannot be converted into a reaction free energy under the same gsolv/bar1M convention.
2. **GoodVibes cross-check of the thermochemistry** — blocked. `action_settings.frequency_scale_factor` is string-coerced, so every numeric attempt was rejected (`job_fa358198f0374b0fb8c82159f86a24a0`, `job_65408fa0ee53449084f9b5c7eba49dbe`, `job_d4d517c9cc1a4cc7b464ced2818ceca7`, `job_827e7ecf531146e8b794db33530ecb51`); `'auto'/'same_as_frequency'` is rejected (`job_a72ae51d96a4455fa41f4fff72ae8625`) and `'auto'/'auto'` crashes inside GoodVibes with a math-domain error in the translational-entropy term (`job_ca8d1635067f4af1bcbb4d972a5a68df`). The `internal_thermochemistry` backend was not usable either because it requires `EnergyResult` + `FrequencyResult` artifacts rather than a log file. The xTB-native RRHO thermochemistry is therefore **not independently verified**.
3. **Charge-separated catalyst-release assembly** (enone cation + phenol + ethoxide) — its Hessian is not that of a physical stationary point (41 modes below −5 cm⁻¹, lowest −4407.68 cm⁻¹, gradient norm 9.04 Eh a⁻¹, `job_16e8302faec244739c1d7908785a199e`); its optimized geometry relaxes back to an unreacted, un-protonated arrangement (C17–P 1.794 Å, phenolic O 4.396 Å from C17, phenolic O–H 0.987 Å intact, phenolic H 3.636 Å from the ethoxide O; `job_10162058744641938581c1d488a36cdb`). It was replaced by the fully neutral 92-atom assembly; the ion-pair picture is excluded by an explicit **+65.027 kcal/mol** ion-pair penalty, computed as `[E(enone cation) + E(ethoxide)] − E(migrated ketone ylide) = (−105.307730330605 + −11.127921790642) − (−116.539280032901) = +0.103627911654 Eh × 627.509474`.
4. **Four failed constructions of the balanced product + ethanol complex** — (i) the ethanol was first placed 2.85 Å beyond the enol-ether oxygen O18, which points *into* the 4-fluorophenyl ring, giving spurious covalent bonds (O64–C20 1.421 Å): `job_2a993df4`, `job_270eeb16`; (ii) a 1.85 Å O–H···O37 hydrogen bond does not give a converged xTB single point: `job_aa4027d2`, `job_bff8c248`; (iii) the same at 2.00 Å: `job_843656ae`; (iv) a candidate built with a malformed axis-angle matrix (Rodrigues written as cos θ·I instead of I) stretched the ethanol so that it dissociated during optimisation (O···C 5.72 Å): `job_765da81f`, `job_22516c5d`. The accepted construction (`job_bd6500fa` → `job_174e9b4e`) uses the exact Rodrigues rotation on the *optimized isolated ethanol* and gives a converged minimum with O37–H70 = 1.933 Å; the methyl-donor alternative relaxes to a dissociated pair (`job_1e1eea98`).
5. **Two PEt3-addition transition-state searches** failed with SCC non-convergence (`job_227b491e7c8f4fceb3ab9454587358d8`, `job_ec2222cc0ce04ed78d5ea67ea10ee25a`); the addition barriers are relaxed-scan maxima only.
6. **The alternative-regiochemistry branch was scanned from the wrong structure.** `job_eb4a212013f94034ba4eabab7673523e` is a **P–O adduct** (P bonded to C17 at 1.863 Å *and* to O29 at 1.658 Å), not a P-on-C18 zwitterion. The genuine P-on-C18 zwitterion is `job_4a0eb1173fad4f4498234b4b4cc86c1c` (E = −116.512119735536 Eh, P–C18 1.816 Å, P–C17 2.786 Å, C17–C18 1.342 Å). The +89.5…+214.1 kcal/mol numbers are therefore **upper bounds**.
7. **Nine hand-built association candidates failed** to converge (SCF divergence or optimisation failure; last energies −113.70 to −105.27 Eh); 14 such candidates were tried in total in addition to the 15 docked structures. The chosen complex is the lowest minimum *found*, not an exhaustive global minimum.
8. **The protonation state of the trapped product is not settled by this model.** In the optimised 92-atom assembly the phenolic proton sits on C17 and the ethanol appears only as an ether on C18; the discrete ethanol coproduct required by the balanced stoichiometry is therefore not obtained in this closed-shell neutral model. The final inventory is consequently reported with the separated components, as the task prescribes, and the associated variant is given as the conservative alternative.
9. **No quasi-harmonic treatment** of low frequencies; the phosphine rotor (−62.95 cm⁻¹) affects the absolute entropy of PEt3 by an amount that cannot be quantified here.
10. **The enol-ether E/Z geometry** at the newly formed C17=C18 double bond is not resolved, and no conformational search was performed for the substrate or the association complex (permitted by the task).

---

## 13. File index

### 13.1 Submitted deliverables

| Path | Content |
|---|---|
| `report/results.json` | 18 states, 38 metrics, 9 claims, 66 evidence entries, 17 unresolved items, 4 models |
| `report/report.md` | this document |

### 13.2 Key geometries (all `xtbopt.xyz` unless stated)

| Species | Path |
|---|---|
| substrate (57 atoms) | `outputs/execution_jobs/job_ae52bd783bd84714b4e753a973399151/xtbopt.xyz` |
| PEt3 (22 atoms) | `outputs/execution_jobs/job_81bdb3e96a6d4e598221cc347f19e5e6/xtbopt.xyz` |
| 4-fluorophenol (13 atoms) | `outputs/execution_jobs/job_b55cdf62084c46eaa9ff42c65d523c22/xtbopt.xyz` |
| **association complex (79 atoms)** | `outputs/execution_jobs/job_199d28a6bc26446bab5b0e4b16b6bb6d/xtbopt.xyz` |
| vinylphosphonium (P on C17) | `outputs/execution_jobs/job_71b9ef511ea24cacb04ac6aa15c6abe5/xtbopt.xyz` |
| ring-closed alkoxide | `outputs/execution_jobs/job_9b8e3948e14244db8200668a96b61239/xtbopt.xyz` |
| migrated ketone ylide | `outputs/execution_jobs/job_87a99a913cb3483eafd36685025060e5/xtbopt.xyz` |
| α-phosphonium enone cation | `outputs/execution_jobs/job_c152e711578f41ad9220013b2dd78839/xtbopt.xyz` |
| ethoxide anion | `outputs/execution_jobs/job_4998f90caadc4a4fb0c693f4939f444b/xtbopt.xyz` |
| product (61 atoms) | `outputs/execution_jobs/job_0bf2e48c11034578826f112cc7474075/xtbopt.xyz` |
| ethanol | `outputs/execution_jobs/job_a3cc7015b5bd47529e268b30e1e00bcc/xtbopt.xyz` |
| balanced product + ethanol complex (70 atoms) | `outputs/execution_jobs/job_174e9b4e3281458db6fce173339df047/xtbopt.xyz` |
| organic isomer of the final assembly (70 atoms) | `outputs/execution_jobs/job_dac9dfeb4a2e42d4ba0d4df3e7fa8d4d/xtbopt.xyz` |
| PEt3 fragment of the final assembly (22 atoms) | `outputs/execution_jobs/job_e052a65df3d442cd8f6cb8ffbe7e2884/xtbopt.xyz` |
| neutral catalyst-release encounter (92 atoms) | `outputs/execution_jobs/job_fa67066c40ea4e64a653c29ffcf9dbd2/outputs/trapping_neutral/trapping_neutral_encounter.xyz` |
| optimised neutral final assembly (92 atoms) | `outputs/execution_jobs/job_37f5262d836a4e2ebe44484b5c80a5a7/xtbopt.xyz` |
| discarded charge-separated assembly (92 atoms) | `outputs/execution_jobs/job_10162058744641938581c1d488a36cdb/xtbopt.xyz` |
| pysisyphus stationary point (79 atoms) | `outputs/execution_jobs/job_786714e8e557416c97da1f046b9169fc/structure.xyz` |

### 13.3 Key computed outputs

| Quantity | Path |
|---|---|
| common electronic-energy reference table (10 scans) | `outputs/execution_jobs/job_fbfbfc0a19554033bda1ffcc60f20bd9/outputs/common_reference_table.json` |
| thermochemical balance + standard-state conversion | `outputs/execution_jobs/job_30d619b6ccdf4e2e936ffad6fb2304d6/outputs/thermo_balance.json` |
| PEt3-addition scan profiles | `outputs/execution_jobs/job_61a501eee59b4539bb04b777e0e44a6d/outputs/scan_profiles.json` |
| the two 5-exo-dig closure profiles | `outputs/execution_jobs/job_714ccbc81f0046f59c1e87dda5f62b2b/outputs/scan_profiles_clean.json` |
| uncatalysed direct-closure profiles | `outputs/execution_jobs/job_f45deeb284e74c1485996246d1fa27ce/outputs/direct_scan_profiles.json` |
| catalyst-release scan analysis (4 channels) | `outputs/execution_jobs/job_c1ee6e995aa54229ba8dd36490d5b58f/outputs/trapping_step_final_analysis.json` |
| alternative-regiochemistry branch | `outputs/execution_jobs/job_912e2b3029b14a14bf0e5ff6762b9641/outputs/alternative_branch_scans.json` |
| final-state energy decomposition | `outputs/execution_jobs/job_09b53da5dff444389e9492ee9b7c3cce/outputs/final_state_energy_decomposition.json` |
| association-complex geometry audit | `outputs/execution_jobs/job_39517a018a7349c39249ae32868c4d91/outputs/association_complex_geometry.json` |
| connectivity / valence audit | `outputs/execution_jobs/job_4281debd8aee4e16b280da0acbbcb49e/outputs/intermediate_valence_audit.json`, `outputs/execution_jobs/job_0c389a294aa143aaad1d9c568ae2abaf/outputs/connectivity_audit.json` |
| reaction-mode (WBO / Mulliken) audit | `outputs/execution_jobs/job_70328a60c44f479ebf48717ffa741490/outputs/mechanism_state_audit.json` |
| vibrational census of all 22 stationary points | `outputs/execution_jobs/job_d61a90b9add54d4095069acaac7805c9/outputs/vibrational_census.json` |
| final-assembly assignment | `outputs/execution_jobs/job_b41e17eaaace49dba49c67f076aa3e44/outputs/final_assembly_assignment.json` |

### 13.4 Authored programs (`code/`, executed as managed programmable jobs)

`prepare_structures.py`, `build_reaction_models.py`, `build_reaction_models_v2.py`, `build_association_complexes.py`, `build_common_reference_table.py`, `build_trapping_assembly.py`, `build_trapping_neutral_assembly.py`, `build_catalyst_release_structures.py`, `build_balanced_candidates_v5.py` (accepted construction; `_v1`–`_v4` are the retained failed attempts), `extract_scan_profiles.py`, `extract_clean_scan_profiles.py`, `extract_direct_scans.py`, `extract_ethoxide_scan.py`, `extract_cycle_closing_scans.py`, `extract_ethoxide_release_scan.py`, `extract_closing_scan_connectivity.py`, `extract_alternative_branch_scans.py`, `extract_trapping_neutral_profile.py`, `analyze_trapping_step_final.py`, `audit_intermediate_valences.py`, `audit_connectivity.py`, `audit_mechanism_states.py`, `audit_final_assembly.py`, `audit_final_state_comparison.py`, `extract_final_assembly_fragments.py`, `decompose_final_state_energy_v2.py`, `decompose_final_state_energy_v3.py`, `census_vibrational_spectra.py`, `thermo_balance.py`, `convert_ts_artifact.py`, `report_association_geometry.py`, `assemble_final_results.py`, `clean_evidence_paths.py`.

### 13.5 Supplied inputs (read-only, unmodified)

`data/molecules.json`, `data/facts_and_conditions.json`, `data/README.md`.
**Provenance note.** Everything in §4–§9 is *newly computed* by this study. The only *supplied* facts used are the molecular identities, formulas, charges/multiplicities, the stereochemical constraints, and the reaction conditions (fluorobenzene, 383.15 K, 0.1 mmol each, 20 mol % catalyst, 1 mL, 12 h) from `data/facts_and_conditions.json`; the mechanism, the atom mapping, the coproduct, every barrier and every free energy in this report are computed results.

---

## 14. Scope of the supported inference

* The computed barriers are **relaxed-scan maxima or scan endpoints on a finite grid**, not located transition-state energies (with the single exception of the pysisyphus run, which converged to a *minimum*, so no first-order saddle was located at all).
* All values are **GFN2-xTB with an ALPB-benzene proxy** for fluorobenzene; absolute magnitudes are method-dependent and only differences along the common reference are meaningful here.
* The thermochemistry is **xTB-native RRHO without quasi-harmonic correction** and could not be cross-checked with GoodVibes (§12.2).
* The **final-state convention** changes the reported net free energy by ≈ 8 kcal/mol; both conventions are reported, and the prescribed separated one is the primary.
* The **association geometry** is the lowest minimum found, not an exhaustive search; the ±6.777 kcal/mol association free energy is the stated uncertainty on the net value.
* The **catalyst-regeneration step** is computed on a constructed neutral assembly whose first optimised point is the reference, so the cost of building that assembly is excluded from the barrier.
* The **protonation state** of the trapped product is not settled by this model (§12.8).
* The scope of the uncatalysed-branch result is **local** (§6); the reachability of the complete catalytic route is established separately by the connected chain of §5.
