# Case 06 — Configuration-resolved olefination and isolated S/P inversion

## Scope and outcome

This study attempted two independent problems: configuration-resolved productive routes from racemic substrate **S** plus tert-butyl acrylate **A** under the supplied Pd/L-pyroglutamic-acid conditions, and configurational inversion of isolated S and product P under their separately specified conditions.

The calculations establish molecular models, A/B configuration labels, optimized isolated-molecule minima, and selected-minimum thermochemistry. They also characterize several saddle structures and IRCs and reject specific pathway assignments and catalytic starting assemblies. **They do not establish a chemically valid productive route for either configuration, a matched catalytic ΔΔG‡, or a validated selected-A↔selected-B inversion Gibbs barrier for either S or P.** Consequently, the requested computational explanation of product enrichment and configurational retention remains unresolved. The supplied yield and ee observations are reproduced below only as observations, not as computed results.

## Supplied identities, observations, and conditions

S is C₂₄H₁₅F₃N₂, A is C₇H₁₂O₂, and P is C₃₁H₂₅F₃N₂O₂. All isolated-molecule calculations used charge 0 and singlet multiplicity. The mapped-SMILES map number is the heavy-atom JSON `atom_id`. In XYZ files the heavy atoms retain this order and hydrogens follow; XYZ indices quoted here are zero-based.

* S: N atom 1 (XYZ 0) is bonded to mapped atoms 2, 8, and 29 (XYZ 1, 7, 28).
* P: N atom 1 (XYZ 0) is bonded to mapped atoms 2, 8, and 38 (XYZ 1, 7, 37).
* The supplied P graph defines the E alkene through `[c:28](/[CH:29]=[CH:30]/[C:31]...)`; the correct C28–C29=C30–C31 torsion uses XYZ indices 27, 28, 29, 30.
* The attempted Cat(23)+S(44)+A(21) assemblies place reactive C28 and its H at combined XYZ indices 50 and 66, and acrylate A1/A2 at 67/68. Earlier use of a different reactive-H index was incorrect and was not used as valid evidence.

The supplied catalytic conditions are S (0.1 mmol), A (4 equiv), Pd(OAc)₂ (10 mol%), L-pyroglutamic acid (20 mol%), AgNO₃ (2 equiv), MeCN (2 mL), 363.15 K, 36 h. Supplied observations are 82% yield and 95% product ee; yields of 27/41/63/82% at 6/12/24/36 h; and recovered-S ee of 0% at each sampled time. Isolated-P observations in MeCN after 2 h are 95/94/92/87% ee at 373.15/383.15/393.15/403.15 K. These conditions are distinct from the isolated-P calculation in n-octane at 398.15 K.

The precursors define composition and formal oxidation states—Pd(II) in Pd(OAc)₂ and Ag(I) in AgNO₃—not a unique active Pd monomer, aggregate, or coordination geometry. No active-species geometry was supplied.

## Configuration labels and structures

**A and B are arbitrary fixed geometric labels, not asserted R/S descriptors.** For S, A is the selected structure with positive signed N-pyramidality `q`, and B has negative `q`. For P, A has negative `q` and B positive `q`. Here `q` is the signed distance of N from the mean plane of its three bonded heavy neighbors, with the neighbor-order cross product fixing the sign. Mirror images were generated explicitly. Configuration comparisons used unchanged atom order, all non-H atoms, and proper-rotation Kabsch alignment without reflection.

The optimized-xTB `q` values are +0.136831/−0.136831 Å for S(A)/S(B) and −0.103011/+0.103011 Å for P(A)/P(B). The corresponding selected DFT geometries have `q` = +0.027639/−0.027636 Å for S(A)/S(B) and −0.001651/+0.003849 Å for P(A)/P(B). The very small DFT values for P are geometric diagnostics, not evidence of planarity or of inversion. Proper-rotation heavy-atom RMSD between selected A and B is 3.09815 Å for S and 3.05919 Å for P, showing that unconstrained proper-rotation alignment does not collapse the configurations.

S(A) and P(A) have converged r2SCAN-3c optimizations and frequency calculations with no imaginary frequencies. S(B) and P(B) are explicit mirror-generated/configuration-preserved models; their optimized geometries are retained. P(B) also has a converged r2SCAN-3c optimization/frequency output with no imaginary frequencies. Enantiomeric isolated structures are expected to be isoenergetic in an achiral implicit solvent; no unsupported A/B free-energy difference was introduced. A/B labels are inherited by the corresponding P configurations for bookkeeping only; a productive A→P(A) or B→P(B) route was not established.

## Electronic structure and thermochemical definitions

Higher-level structures used ORCA 6.1.1, r2SCAN-3c, TightSCF, charge 0, multiplicity 1, and SMD(acetonitrile) for S or SMD(n-octane) for P. Exploratory paths used GFN2-xTB/pysisyphus; acetonitrile was used for S and hexane only as an xTB nonpolar-solvent proxy for P. No xTB energy is substituted for a requested DFT Gibbs barrier.

GoodVibes 4.3.0 processed the ORCA harmonic frequencies at 353.15 K for S and 398.15 K for P. The standard state is 1 mol L⁻¹ (`--conc 1.0`). Reported enthalpies use RRHO vibrational contributions (`--fh 0`); Gibbs energies use Grimme quasi-harmonic entropy with a 100 cm⁻¹ cutoff (`--qs grimme --fs 100`). Frequency and ZPE scale factors are 1.0, symmetry correction is enabled, and imaginary frequencies are retained without inversion. Absolute `G_qh` values therefore mean electronic energy plus ZPE, thermal enthalpic/entropic contributions as implemented by GoodVibes, and the specified solution standard-state treatment. GoodVibes warns that with SMD/CPCM the enthalpic and entropic terms cannot safely be separated.

| Isolated selected minimum | Electronic E / Eh | ZPE / Eh | RRHO H / Eh | quasi-harmonic G / Eh | Conditions |
|---|---:|---:|---:|---:|---|
| S(A), reference for S(B) | −1332.462269342285 | 0.328959326596 | −1332.102168983401 | −1332.190468247423 | MeCN, 353.15 K, 1 M |
| P(A), reference for P(B) | −1755.612324337011 | 0.487823933817 | −1755.067315482489 | −1755.210940978705 | n-octane, 398.15 K, 1 M |

Ordinary harmonic G values are −1332.195953565052 Eh (S) and −1755.223578288792 Eh (P); they are retained to expose the low-frequency treatment rather than mixed with the quasi-harmonic values. The absolute energies above use different molecular compositions and temperatures and must not be subtracted from each other.

For any reported difference, ΔX = X(saddle) − X(selected minimum), with 1 Eh = 2625.499639 kJ mol⁻¹. For catalysis, a valid barrier would additionally require matched, balanced component inventories and a common stoichiometric reference. No such pair of validated A/B barriers was obtained. Stoichiometrically, the overall covalent olefination inventory is S + A → P + H₂ (44 + 21 = 63 + 2 atoms); this relation alone does not specify or validate a Pd-bound pathway.

## Isolated S at 353.15 K in MeCN

### Original high-energy saddle

A converged r2SCAN-3c saddle has one final imaginary frequency at −108.52 cm⁻¹. Relative to the selected S minimum, the candidate differences are ΔE = 601.453 kJ mol⁻¹, ΔH = 590.938 kJ mol⁻¹, and ΔG_qh = 600.994 kJ mol⁻¹. IRC branches converge to opposite-`q` structures (forward −0.139905 Å; backward +0.094490 Å), but their proper-rotation heavy-atom RMSDs to the selected B and A minima are 1.42341 and 1.23902 Å, respectively. Thus the IRC connects opposite-signed, conformationally different endpoints, **not the selected A/B pair**. The 600.994 kJ mol⁻¹ difference is not a validated selected-state inversion barrier.

### Alternative low-energy local-planar saddle

A second converged saddle has one final imaginary frequency at −32.29 cm⁻¹ and thermochemistry E = −1332.462130417934 Eh, H = −1332.103197240746 Eh, and G_qh = −1332.189150759444 Eh. Its small energy separation from the selected minimum is not an inversion barrier: the IRC forward endpoint has `q` = +0.027468 Å and heavy RMSD to A/B = 0.00663/3.09829 Å; the backward endpoint has `q` = +0.025332 Å and heavy RMSD to A/B = 0.32804/3.10704 Å. Both are A-like. This result falsifies assignment of this saddle to selected-A↔selected-B inversion.

**S persistence is therefore not quantitatively resolved.** Neither a validated inversion ΔG‡ nor an audited TST rate/half-life is reported.

## Isolated P at 398.15 K in n-octane

### Original saddle and completed IRC

The original r2SCAN-3c saddle converged with one final imaginary frequency at −31.39 cm⁻¹. Its selected-minimum-to-saddle differences are ΔE = 136.727798 kJ mol⁻¹, ΔH = 132.513665 kJ mol⁻¹, and ΔG_qh = 139.810260 kJ mol⁻¹. The completed IRC has optimized forward and backward endpoints with positive final Hessian eigenvalue lists. One endpoint is A-like (`q` = −0.002513 Å; heavy RMSD to A/B = 0.09861/3.05972 Å). However, the available analysis duplicated that endpoint for both branches and used an incorrect alkene-dihedral index order. It therefore cannot establish the second endpoint's configuration or selected-A↔selected-B connectivity. The 139.810260 kJ mol⁻¹ value is reported **only as a candidate selected-minimum-to-saddle Gibbs difference**, not as a validated inversion barrier.

### Alternative local-planar saddle

A second converged saddle has one final imaginary frequency at −23.09 cm⁻¹, E = −1755.611882181509 Eh, H = −1755.068251412883 Eh, and G_qh = −1755.210711409719 Eh. Its subsequent IRC was cancelled and is not complete pathway-validation evidence. Small energy changes and a shallow imaginary mode alone do not establish inversion. This saddle likewise supplies no validated persistence barrier.

**P persistence is therefore not quantitatively resolved.** No same-condition S/P activation or rate ordering is inferred: the S and P calculations use different solvents and temperatures, and neither selected-A↔selected-B pathway is validated. Stored rate constants and half-lives in derivation files are excluded because their prefactor implementation was dimensionally inconsistent.

## Productive catalytic pathways and selectivity

Several explicit Pd-containing association models were constructed with preserved S `q` signs and corrected atom identities, but none survived basic chemical screening:

* Corrected Cat+S+A models had minimum interfragment contacts of 0.768–0.939 Å, including Pd–H ≈ 0.963 Å.
* A C–H-activation-oriented pair had minimum Cat–S contacts of 0.520 Å (A) and 0.573 Å (B).
* Pd-pyroglutamate/S models had minimum other interfragment contacts near 0.413 Å and Pd–C28 ≈ 6.158 Å.
* Open models had Pd–C28 = 8.421 Å (A) and 7.653 Å (B), so they were not C–H activation complexes.

These are rejected starting structures, not optimized intermediates or transition states. Acetate-free Pd-pyroglutamate models additionally lacked a completed formal-charge justification. A restrained Pd/L optimization that reached its cycle limit and had no final frequency block is not a validated catalyst minimum. Earlier jobs based on incorrect atom indices or colliding inputs were cancelled and are not evidence.

Accordingly, there is no established connected sequence of key states from either S(A) or S(B) to its corresponding E-P, no balanced common-reference Gibbs profile, no matched configuration-discriminating activation step, and no ΔΔG‡. Neither configuration can be identified as kinetically preferred by these calculations.

## Integration with enrichment and retention

The supplied 95% product ee and racemic recovered S are qualitatively compatible with a dynamic kinetic resolution in which substrate configurations interconvert while one reacts preferentially, and with product retention after formation. That is a **mechanistic hypothesis suggested by the observations**, not a conclusion demonstrated by the present calculations. Establishing it would require validated A/B inversion pathways, a chemically defined active catalyst, balanced productive profiles, matched A/B Gibbs barriers, and treatment of their kinetic coupling. No exact ee is predicted.

The isolated-S/P calculations cannot repair the missing productive selectivity, and their differently conditioned candidate saddles cannot be combined into a same-condition S/P rate ordering. The defensible final conclusion is therefore limited: the structures and selected-minimum thermochemistry are established, specific S inversion-saddle assignments are falsified, specific Pd assemblies are rejected, and the requested enrichment/retention mechanism and configurational-persistence barriers remain unresolved.

## Evidence and reproducibility

`results.json` links each state and metric to retained native ORCA/GoodVibes outputs, IRC logs and endpoint geometries, analysis programs and outputs, and rejected-model diagnostics. Successful job termination was not treated as proof of chemical validity. Conversely, a converged saddle and one imaginary mode were not treated as sufficient for an inversion assignment without endpoint connectivity. No failed, unconverged, duplicated-endpoint, wrongly indexed, or dimensionally inconsistent result is presented as a validated scientific conclusion.
