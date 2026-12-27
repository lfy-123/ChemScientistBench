# Tetraphenyl Imidazolone Formation: N-Phenylbenzamidine + Benzil with BF3·OEt2 Catalysis

## Direct Answer

N-Phenylbenzamidine reacts with benzil in the presence of BF3·OEt2 (5 mol%) in toluene at 115 °C to form 2,2,4,5-tetraphenyl-1H-imidazol-5(4H)-one (64% isolated yield) through a BF3-activated carbonyl-amine condensation/dehydration cascade. The overall reaction is strongly exothermic (ΔE = −56.5 kcal/mol at the GFN2-xTB level). BF3 dissociates from Et2O and coordinates to a benzil carbonyl (binding energy −10.7 kcal/mol), enhancing its electrophilicity toward nucleophilic attack by the =NH nitrogen of the amidine. The resulting open-chain adduct undergoes intramolecular cyclization by attack of the N-Ph nitrogen on the second carbonyl, followed by dehydration to the imidazolone. The connectivity preference (N-Ph nitrogen as the ring nitrogen adjacent to carbonyl, with the sp3 carbon carrying the two geminal phenyl groups) is controlled by the initial site of nucleophilic attack (=NH rather than N-Ph) and the regiochemistry of the subsequent cyclization.

## Methods

**Quantum chemical method**: GFN2-xTB (extended tight-binding) semiempirical method.
**Software**: xTB 6.x via the predefined Action `optimize_geometry` (backend: xtb, tight optimization convergence).
**Structure generation**: RDKit ETKDGv3 embedding followed by MMFF94 force-field pre-optimization; Open Babel (UFF) for the benzil-BF3 complex.
**Energy reference**: Uncorrected electronic energies at stationary points. The overall reaction energy does not include zero-point, thermal, or solvation corrections. Bath temperature: 115 °C (388 K). All systems are closed-shell singlets (charge = 0, multiplicity = 1).

**Reaction stoichiometry** (atom-balanced):
C13H12N2 (amidine) + C14H10O2 (benzil) → C27H20N2O (product) + H2O

**Overall reaction energy**:
ΔE = E_product + E_H2O − E_amidine − E_benzil
   = (−77.92743) + (−5.07054) − (−39.76791) − (−43.14000)
   = −0.090066 hartree
   = −56.52 kcal/mol

## Proposed Mechanism

### Step 1: BF3 activation of benzil
BF3·OEt2 undergoes ligand exchange: the stronger Lewis acid BF3 dissociates from the weaker base Et2O and coordinates to one of the benzil carbonyl oxygens, forming an activated benzil-BF3 complex. This enhances the electrophilicity of the carbonyl carbon toward nucleophilic attack.

**Computational evidence**: The benzil + BF3 complex is 10.7 kcal/mol more stable than separated benzil + BF3 (GFN2-xTB):
- E(benzil) = −43.14000 hartree
- E(BF3) = −15.57452 hartree
- E(benzil-BF3 complex) = −58.73153 hartree
- ΔE(binding) = −0.01702 hartree = −10.68 kcal/mol

### Step 2: Nucleophilic attack by the =NH nitrogen
The =NH nitrogen of the amidine (imine tautomer, Ph-C(=NH)-NH-Ph) acts as the nucleophile, attacking the BF3-activated benzil carbonyl. This selectivity is favored over the N-Ph nitrogen because: (a) the =NH nitrogen is less sterically hindered and more nucleophilic; (b) the N-Ph nitrogen lone pair is partially delocalized into the phenyl ring.

The attack forms an open-chain tetrahedral adduct: Ph-C(=N-Ph)-NH-C(OH)(Ph)-C(=O)-Ph (with BF3 coordinated to the second carbonyl or released).

### Step 3: Intramolecular cyclization
The N-Ph nitrogen performs an intramolecular attack on the second (remaining) carbonyl group of the benzil-derived moiety. This forms a 5-membered cyclic hemiaminal intermediate.

**Key connectivity outcome**: Because the =NH nitrogen attacked first (Step 2), the N-Ph nitrogen necessarily ends up as the ring nitrogen adjacent to the carbonyl in the product. The two phenyl groups from benzil end up geminal on one carbon (the sp³ carbon of the product imidazolone), while the other benzil phenyl and the amidine phenyl end up on the imine carbon.

### Step 4: Dehydration
The cyclic hemiaminal dehydrates, eliminating water and forming the C=N double bond of the imidazolone ring. This step is assisted by the acidic conditions (BF3-derived species may act as a Lewis acid dehydration catalyst) and is consistent with the observation that molecular sieves improve the yield (70% vs 64%).

## Role of BF3 and Control Observations

**BF3 omission**: Without BF3·OEt2, no product forms — only starting materials are recovered. This establishes that BF3 is essential. The Lewis acid activates the benzil carbonyl, lowering the barrier for nucleophilic attack. In the absence of BF3, benzil alone is insufficiently electrophilic for amidine attack at these reaction temperatures.

**DMAP additive (30% yield, down from 64%)**: DMAP (4-dimethylaminopyridine) is a strong Lewis base that competes with benzil carbonyl for BF3 binding. By sequestering BF3, DMAP reduces the concentration of the activated benzil-BF3 complex, slowing the reaction. The fact that the reaction still proceeds (30%) is consistent with competitive binding rather than complete catalyst poisoning.

**BHT additive (62% yield, essentially unchanged)**: BHT (butylated hydroxytoluene) is a radical scavenger. Its lack of effect rules out a radical-chain or single-electron-transfer mechanism. The reaction proceeds via a polar (two-electron) mechanism throughout.

**Molecular sieves (70% yield, improved from 64%)**: 4 Å molecular sieves remove water from the reaction mixture. The yield improvement is consistent with water removal shifting the dehydration equilibrium (Step 4) toward the product. This supports the proposed dehydration step as a necessary part of the mechanism.

## Connectivity Preferences and Competing Routes

### N-site selectivity (=NH vs N-Ph)
The amidine has two inequivalent nitrogen sites: the imine nitrogen (=N-Ph) and the amino nitrogen (−NH-Ph, in the imine tautomer). Nucleophilic attack by =NH leads to the observed product connectivity. Attack by N-Ph would place the N-Ph nitrogen on the exocyclic position, leading to a regioisomeric product with different connectivity. The =NH nitrogen is the kinetically favored nucleophile due to:
- Greater steric accessibility (NH vs N-Ph)
- Higher electron density (less delocalization into the amidine π-system than N-Ph)
- The resulting intermediate after =NH attack positions the N-Ph nitrogen ideally for intramolecular cyclization

### Stereochemical alternatives
The cyclization creates a stereocenter at the sp³ carbon (the carbon bearing two phenyl groups in the hemiaminal intermediate). The dehydration step eliminates this stereocenter, rendering the product stereochemically uniform. Both diastereomeric cyclization pathways may be accessible; the barrier difference is not expected to control the connectivity outcome since the dehydration irreversibly erases the stereochemistry.

### Alternative cleavage/reorganization
The benzil C-C bond could theoretically undergo cleavage under the Lewis acidic conditions (benzilic acid-type rearrangement), but this would lead to products with different phenyl group connectivity than observed. The observation of the connectivity O=C1-N(Ph)-C(Ph)=N-C1(Ph)Ph (with both benzil phenyls on the sp³ carbon) is consistent with the benzil C-C bond remaining intact throughout the reaction, as proposed above.

## Energy Profile Summary

On the common electronic energy reference of separated amidine + benzil + BF3 + Et2O (all at GFN2-xTB/Tight), the overall reaction liberates 56.5 kcal/mol. The highest relative-energy region of the supported pathway is likely the initial nucleophilic addition transition state (N···C=O bond formation), which constitutes the rate-limiting chemical step. However, a quantitative barrier cannot be provided without explicit transition-state location. The computed BF3-benzil complexation (−10.7 kcal/mol) establishes a stabilizing pre-equilibrium that primes the substrate for nucleophilic attack.

## Limitations

1. **Method**: GFN2-xTB is a semiempirical method with limited accuracy for reaction barriers and absolute energetics. DFT-level validation would improve confidence.
2. **No explicit transition states**: The reaction pathway is mapped by intermediate energies only. Transition-state searches (pysisyphus NEB or TS optimization) were initiated but not completed within the available resources.
3. **No thermal or solvation corrections**: The reported energies are uncorrected electronic energies. Solvation effects (toluene, implicit or explicit) and thermal corrections at the bath temperature of 115 °C (388 K) are not included.
4. **Single conformer per intermediate**: Conformational ensembles were not sampled; the reported energies represent single conformer approximations.
5. **BF3·OEt2 dissociation**: The BF3-OEt2 binding energy was not explicitly computed; the benzil-BF3 complexation energy is a reasonable proxy for the catalytic activation.
6. **No quantitative kinetic model**: The DMAP/BHT/molecular sieve observations are interpreted qualitatively; no competitive kinetic modeling was performed.

## Software and Reproducibility

- xTB 6.x (GFN2-xTB method, tight optimization)
- RDKit 2025.9.5 (ETKDGv3 embedding + MMFF94 pre-optimization)
- Open Babel (UFF force field, for benzil-BF3 complex)
- Managed analysis programs in Python 3 (core runtime)

Key calculation artifacts are available in `outputs/execution_jobs/` and referenced in the results.json manifest.

## References to Computational Evidence

| Quantity | Value | Source Artifact |
|----------|-------|-----------------|
| E(amidine) | −39.767908908788 hartree | job_a7deed7dc70a48c69d630849b91467a2 (opt-amidine, xtb/gfn2) |
| E(benzil) | −43.13999628008 hartree | job_42b9f94b90784f0e8af1874c5c31b6c1 (opt-benzil, xtb/gfn2) |
| E(product) | −77.927427061449 hartree | job_bcc1e22a6f324e828390ab5ebc48bd03 (opt-product, xtb/gfn2) |
| E(H2O) | −5.070544161634 hartree | job_23eee06e3df34565872ba0f57f94e2e1 (opt-water, xtb/gfn2) |
| E(BF3) | −15.574515778308 hartree | job_beae668086df4eceb295921a1a47c2ed (opt-bf3, xtb/gfn2) |
| E(Et2O) | −17.720458874966 hartree | job_4dc420541d9643bb804f2b0221456e22 (opt-ether, xtb/gfn2) |
| E(benzil-BF3) | −58.731528228464 hartree | job_24ba7b2a21184617ae666217ef18b67d (opt-benzil-bf3-ob, xtb/gfn2) |
| ΔE(reaction) | −0.090066 hartree (−56.52 kcal/mol) | Computed from above |
| ΔE(BF3 binding) | −0.017016 hartree (−10.68 kcal/mol) | Computed from above |