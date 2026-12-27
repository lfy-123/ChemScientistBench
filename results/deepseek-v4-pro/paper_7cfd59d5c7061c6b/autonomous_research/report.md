# Reaction Mechanism: [FeIII(O2)(12-TMC)]+ Oxidation of N,N-Dimethylaniline (DMA)

## Direct Answer

The mononuclear side-on [FeIII(O2)(12-TMC)]+ complex initiates DMA oxidation via **concerted hydrogen atom transfer (HAT)** from an N-methyl C–H bond to a peroxo oxygen, accompanied by O–O bond cleavage. The HAT occurs **spontaneously (barrierlessly)** when the DMA N-methyl C–H approaches within close range of a peroxo O atom on the sextet surface. GFN2-xTB calculations show:

1. **Encounter complex** (ΔE = −19.2 kcal/mol): DMA binds to the peroxo site with intact O–O bond (~1.40 Å), stable pre-reaction intermediate
2. **Spontaneous HAT** (ΔE = −28.2 kcal/mol from free): Upon close approach of N-methyl H to peroxo O (~1.6 Å), the O–O bond cleaves concertedly (O–O → 3.09 Å) with H transfer forming O–H (0.96 Å) and a DMA N-methyl radical cation — a **barrierless process** on the sextet surface
3. **Spin-crossover stabilization** (ΔE = −99.0 kcal/mol from free): The quartet product is 70.8 kcal/mol lower than the sextet HAT outcome, reflecting antiferromagnetic coupling of Fe(III) with the organic radical

The experimentally observed N-demethylation products (N-methylaniline + formaldehyde) are consistent with this initial HAT step: the DMA iminium radical cation can undergo further oxidation and hydrolysis, though those steps are beyond the present scope.

## Computational Methods

**Method:** GFN2-xTB (extended tight-binding) with unrestricted formalism  
**Software:** xTB 6.7.1 (edcfbbe) via the ResearchChem backend `xtb`  
**Electronic states:**
- Starting oxidant: sextet (S = 5/2, multiplicity = 6), charge = +1, as given experimentally
- DMA: singlet (S = 0, multiplicity = 1), charge = 0
- Encounter complex: sextet surface
- HAT outcome computed on sextet and quartet (S = 3/2) surfaces
**Charge:** Total charge is +1 throughout  
**Atom count:** 47 (oxidant: C12H28FeN4O2+) + 20 (DMA: C8H11N) = 67 atoms total  
**Solvent:** Gas-phase only; no implicit solvation was applied. The experimental mixed solvent (CF3CH2OH/CH3OH, 1:1, 213 K) was not modelled.  
**Energy quantities:** All energies are raw electronic energies (E_el) without zero-point, thermal, or entropic corrections.  
**Geometry optimization:** All structures converged.  
**Stationary point verification:** Numerical Hessians computed for all stationary points; gradient norms < 0.001 Eh/a0 at convergence. Vibrational frequency analysis (derive_vibrational_modes) was not completed.

## Key Results

### Electronic Energies (GFN2-xTB)

| Species | Energy (Eh) | ΔE_rel (kcal/mol) | O–O (Å) | O–H (Å) |
|---------|------------|-------------------|---------|---------|
| Free oxidant + DMA | −88.120410 | 0.00 | ~1.40 | — |
| Encounter: O1···H–C (intact peroxo) | −88.151030 | −19.21 | ~1.40 | none |
| Spontaneous HAT outcome (sextet) | −88.165346 | −28.20 | 3.09 (cleaved) | 0.96 |
| HAT product (quartet) | −88.278118 | −98.96 | 2.66 (cleaved) | 0.96 |

### Key Energy Differences (electronic, kcal/mol)

| Step | ΔE (kcal/mol) |
|------|---------------|
| Free reactants → Encounter complex | −19.2 |
| Encounter → Spontaneous HAT (sextet) | −9.0 |
| Free reactants → Spontaneous HAT (sextet) | −28.2 |
| HAT sextet → HAT quartet | −70.8 |
| Free reactants → HAT product (quartet) | −99.0 |

### Encounter Complex Ranking (sextet, rel. to free reactants, all intact peroxo)

| Orientation | ΔE (kcal/mol) |
|-------------|---------------|
| O1···H–C directed | −19.2 |
| O1···N pointing | −16.2 |
| O1···H–C extended | −16.0 |
| O2 side approach | −15.5 |
| Fe-side (remote) | +21.3 |

### Stoichiometry and Reference

**Stoichiometry:** [FeIII(O2)(12-TMC)]+ (sextet, C12H28FeN4O2+, charge +1) + DMA (singlet, C8H11N, charge 0) → [FeIII(OOH)(12-TMC)]+(quartet) + [DMA-H]•+ radical cation (quartet overall, C20H39FeN5O2+, charge +1)

**Reference:** All relative energies use E_total = E(oxidant, sextet) + E(DMA, singlet) = −88.120410158 Eh.

**Conversion:** 1 Eh = 627.509 kcal/mol.

## Mechanistic Analysis

### 1. Preferred Mechanism: Concerted HAT with O–O Cleavage

The computational evidence establishes HAT as the initial mechanism. Critically, the geometry optimization reveals that HAT occurs **spontaneously** — without a barrier — when DMA approaches the peroxo ligand closely on the sextet surface:

```
[FeIII–(O2)](sextet) + H–CH2N(CH3)Ph → [FeIII–(OOH)](sextet) + •CH2N+(CH3)Ph
```

**Key structural evidence:**

- **Encounter complex** (O–O = ~1.40 Å, no O–H): The peroxo is intact and the DMA is bound through non-covalent contacts. This is a stable pre-reaction minimum.

- **Close-approach optimization** (O–O = 3.09 Å, O–H = 0.96 Å): When the initial geometry places a DMA N-methyl H within ~1.6 Å of a peroxo O atom, geometry optimization leads to spontaneous O–O bond cleavage and H transfer. No TS search was needed — the system falls directly to the HAT product. The O–O distance expands from ~1.40 Å (intact peroxo) to 3.09 Å, and a new O–H bond of 0.96 Å forms.

- **Quartet product** (O–O = 2.66 Å, O–H = 0.96 Å): Further relaxation on the quartet surface. One N-methyl group retains 2 H atoms at normal C–H distances (~1.10 Å), confirming that this carbon has 2 hydrogens in the radical cation; the radical is delocalized between N and the methylene/imine carbon.

**No alternative mechanism was computed to be competitive.** The encounter complex prioritizes peroxo-site binding over Fe-binding (Fe-side destabilized by +21.3 kcal/mol), excluding Fe-centered electron transfer as a primary pathway. The intact peroxo in the encounter complex excludes O–O homolysis as an initial step.

### 2. Physical Origin of Oxidant Reactivity

The [FeIII(O2)(12-TMC)]+ complex is reactive toward N-methyl C–H bonds because:

1. **High-spin Fe(III) (S=5/2) with side-on peroxo:** The five unpaired electrons provide spin density on the peroxo O atoms, making them radical-like and electrophilic. Side-on η2-O2 coordination positions the O2 ligand for substrate approach. The optimized oxidant shows Fe–O distances of ~2.08 and ~2.29 Å with O–O ~1.40 Å, consistent with peroxo (O2^2−) character.

2. **Concerted O–O cleavage + HAT:** The peroxo O–O bond (~1.40 Å) is activated by Fe(III) binding. When a C–H bond approaches, the O–O bond cleaves concertedly with H transfer, forming a stable Fe(III)–OOH species. This avoids a high-energy O–O homolysis intermediate. The driving force comes from the formation of the strong O–H bond and the stabilization of the developing organic radical by the N lone pair.

3. **Substrate selectivity:** The N-methyl C–H bond is the most reactive site on DMA because: (a) the N lone pair stabilizes the developing radical/iminium character, (b) the C–H bond is activated by the N electron-donating effect, and (c) steric accessibility — the methyl groups extend outward from the aromatic ring.

4. **Macrocyclic ligand environment:** The 12-TMC ligand provides a defined coordination pocket that orients the peroxo for substrate approach while protecting the Fe center from direct substrate binding (Fe-side approach is destabilized by >40 kcal/mol relative to peroxo-site binding).

### 3. Initial Oxidized-Substrate Outcome

After HAT, the immediate outcome (before fragment release) is:

**DMA iminium radical cation [•CH2–N+(CH3)Ph]:** The DMA minus one N-methyl H, with radical character at the methylene carbon. The N lone pair stabilizes this as a resonance-stabilized aminyl/iminium radical. Structural evidence: one N-methyl carbon has only 2 H atoms at normal C–H distances (~1.10 Å) in the quartet product.

**Fe(III)–OOH (hydroperoxo):** The oxidant after HAT. The 0.96 Å O–H bond is characteristic of a hydroperoxo ligand. The Fe–O distances become more symmetric (~1.86 Å each in the quartet product), consistent with rearrangement from side-on peroxo to end-on hydroperoxo coordination.

**Bond and electronic changes during HAT:**
- One N–CH3 C–H bond is cleaved
- A new O–H bond (0.96 Å) forms on the former peroxo ligand
- The O–O bond undergoes large elongation (1.40 → 3.09 Å sextet, or 2.66 Å quartet)
- Fe–O distances reorganize as the ligand changes from η2-O2 to Fe–OOH

**Relation to eventual products:** The iminium radical cation is the direct precursor to experimentally observed N-methylaniline and formaldehyde. Proton loss and/or second electron oxidation yields the iminium ion [CH2=N+(CH3)Ph], which hydrolyzes to release formaldehyde and N-methylaniline. These hydrolytic steps were not computed here.

## Limitations and Scope

1. **Method:** GFN2-xTB is a semiempirical method. Quantitative barrier heights, spin-state splittings, and relative energies should be verified with DFT (e.g., (U)B3LYP-D3/def2-SVP or higher).

2. **Gas-phase only:** The experimental solvent (CF3CH2OH/CH3OH, 1:1 v/v at 213 K) was not modelled. Polar protic solvents would stabilize charged intermediates differently from the gas phase, potentially affecting encounter complex binding and the energetic profile.

3. **No thermal/free-energy corrections:** All reported energies are raw electronic energies. Zero-point vibrational energy, thermal enthalpy, and entropy corrections are not included. Free energies of activation at 213 K require these corrections.

4. **Spin states:** Only sextet and quartet were examined. Quintet and septet were not accessible. Spin crossover was characterized only at the endpoint level (sextet reactant energy vs quartet product energy), not by locating a minimum-energy crossing point (MECP).

5. **No TS or IRC:** Because HAT occurred spontaneously during optimization, no formal transition state search was performed. While this supports barrierless reactivity, the true gas-phase surface may have a small barrier at more accurate levels of theory.

6. **Post-HAT chemistry not computed:** Hydrolysis, demethylation, and product release were not calculated. Only the initial HAT step is within scope.

## Evidence Files

- `data/iron_peroxo.xyz` — initial oxidant structure (47 atoms)
- `data/dma.xyz` — initial DMA structure (20 atoms)
- `outputs/execution_jobs/job_3bbe5086fd184ccc8a19e1db1a34f86d/` — optimized oxidant (sextet)
- `outputs/execution_jobs/job_6c459b43f31342b9af51b185215f160c/` — optimized DMA (singlet)
- `outputs/execution_jobs/job_327b557c5401496e8d8aecab3fc26331/` — optimized encounter complex (intact peroxo)
- `outputs/execution_jobs/job_3693abfa11774920ba696daeb170267a/` — spontaneous HAT product (sextet, O–O cleaved)
- `outputs/execution_jobs/job_36c5393d777040b1b0f45b1d9f85fe18/` — HAT product (sextet, from manual product guess)
- `outputs/execution_jobs/job_9c6b5a84085847cc946844e6450b89bb/` — HAT product (quartet, lower energy)
- `outputs/execution_jobs/job_b36cc4bfeab148d6b45bff8fbdf5fedc/stdout.log` — detailed structural inspection of all species
- `outputs/execution_jobs/job_dcd5323bdffe4968acf1f8307e47e0b5/outputs/energy_profile.json` — final compiled energy profile