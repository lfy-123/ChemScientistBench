# Predicted competition from the E N-allyl gem-difluoroenamine

**The bicyclic family is kinetically favored in the defined model:** its connected route has an overall activation free energy of **29.63 kcal/mol**, compared with **32.80 kcal/mol** for the lowest supported imine route. The bicyclic-minus-imine difference is **−3.17 kcal/mol**. These are predictions at **298.15 K, 1 M in toluene**, distinct from the supplied preparation context of 80 °C (353.15 K), toluene, N₂. No experimental product preference, rate or yield was used to select the winner.

![Calculated competing routes](images/energy_routes.png)

The primary bicyclic and direct-imine connections are converged. The higher alternative-imine branch is supplementary: its productward cleavage IRC reaches the imine graph but is iteration limited.

## Model, search and reference

Every chemical state contains the complete neutral C₂₃H₁₉F₂N inventory: 45 atoms including H. Both net reactions are unimolecular isomerizations, **S → B** and **S → I**; no atoms, protons, electrons or other particles are exchanged. The supplied product-map numbers were treated as local labels. A new consistent atom order was constructed from the substrate and independently checked against both supplied product graphs. Below, C1, C3, N10, C17, C18 and C19 are **zero-based substrate indices**, corresponding to supplied substrate maps 2, 4, 11, 18, 19 and 20. C1 is CF₂; C3 is the N/phenyl-substituted enamine carbon; C17–C18=C19–Ph is the N-bound allyl segment.

Screening used RDKit ETKDGv3/MMFF conformers and stereoisomers, followed by ORCA 6.1.1 optimizations, frequencies, constrained paths and GFN2-xTB NEB pilots. Six substrate conformers, independently folded imine saddles, bicyclic stereoisomers, closed-shell, broken-symmetry singlet and triplet hypotheses were investigated. Failed NEB/TS attempts and a spurious torsional saddle were retained but excluded as chemical barriers. Decisions used curvature, modes, graph connections and electronic state, not energy alone.

The final model is **B3LYP-D3BJ/def2-TZVP/SMD(toluene)//B3LYP-D3BJ/def2-SVP/SMD(toluene)** with RIJCOSX/def2-J, TightSCF and TightOpt. ORCA's native Grimme QRRHO entropy treatment with its 100 cm⁻¹ reference was used once at 298.15 K; imaginary reaction modes were excluded from vibrational thermochemistry. Closed-shell states are neutral singlets. Open-shell states are unrestricted broken-symmetry singlets, initialized from a high-spin determinant and continued from saved orbitals; they are not spin-pure singlet wavefunctions.

For every retained state:

```text
G°(1 M) = E(TZVP,SMD) + [G(QRRHO,SVP,SMD) − E(SVP,SMD)] + RT ln(24.4654)
ΔG°(X)  = [G°(X) − G°(S_c1)] × 627.5094740631 kcal mol⁻¹ Eh⁻¹
```

The standard-state term is converted to hartree before addition and cancels from these one-molecule-to-one-molecule differences. S_c1 has G° = −1141.8523452568 Eh. It remains lowest among the stable starting conformers checked with the composite model: S_c0 and S_c2 are +0.81 and +1.84 kcal/mol. The common folded entrance is +1.86 kcal/mol. Starting candidates with residual negative frequencies or missing thermochemistry were excluded from the stable reference set.

A relaxed substrate torsional scan reaches only +1.78 kcal/mol electronically at SVP. Refinement gives a soft −39.41 cm⁻¹ saddle candidate at **+2.65 kcal/mol** in the composite free-energy model. Its IRC remains in E-enamine conformations in both directions, but the initial electronic path points are slightly uphill (less than 1 kcal/mol); this is supporting low-rotation-cost evidence, not a rigorously validated elementary barrier. The relaxed forward endpoint matches S_c1 within 0.055 Å; the backward endpoint is another rotamer, 0.594 Å from the folded entrance. Rapid access through single-bond rotamers is therefore an explicit assumption. Every chemical saddle is referenced to S_c1, so its folding energy is included rather than removed by resetting the zero. Both primary chemical branches return to symmetry-equivalent folded substrate conformers (heavy-atom RMSD 0.028 Å).

## Connected pathways and energy arithmetic

| State | ΔG° from S_c1 (kcal/mol) | Curvature/role |
|---|---:|---|
| S_c1 | 0.00 | Minimum; supplied E isomer |
| Soft substrate torsional candidate | 2.65 | −39.41 cm⁻¹; supporting reorganization estimate |
| Bicyclic first-bond TS | 29.63 | One imaginary mode, −884.63 cm⁻¹ |
| Five-member open-shell intermediate | 15.30 | Minimum; C1–C18 formed |
| Bicyclic closure TS | 24.45 | One imaginary mode, −397.97 cm⁻¹ |
| IRC-reached bicyclic product | 7.02 | Minimum; supplied net graph |
| Direct imine TS0 | 32.80 | One imaginary mode, −472.65 cm⁻¹ |
| Direct imine TS1 | 33.92 | One imaginary mode, −330.19 cm⁻¹ |
| Imine minimum | −8.88 | Supplied net graph |
| Alternative imine first-bond TS | 37.58 | One imaginary mode, −829.32 cm⁻¹ |
| Six-member open-shell intermediate | 29.25 | Minimum; C1–C19 formed |
| Alternative imine C–N cleavage TS | 35.38 | One imaginary mode, −840.68 cm⁻¹ |

The bicyclic route forms C1–C18 first, then C3–C19. Bidirectional IRCs from both saddles converge in both directions. Formation returns to the E-enamine and reaches the open-shell first-bond intermediate; closure returns to that intermediate graph and reaches the bicyclic graph. Unconstrained relaxation of both intermediate endpoints reproduces the independently optimized minimum within 0.0022 and 0.0028 Å heavy-atom RMSD. Thus no unexamined intermediate conformer switch is inserted between the saddles. The closure product was separately optimized/frequency-checked; its generated stereochemistry is recorded in the identity analysis. The initially embedded bicyclic minimum is a different member/conformation at +6.18 kcal/mol and is not substituted for the IRC endpoint.

The overall barrier is the highest necessary route height:

```text
Bicyclic overall: max[2.64505, 29.62758, 15.30302, 24.44643] = 29.62758 kcal/mol
Local closure:   24.44643 − 15.30302 = 9.14341 kcal/mol
Lowest imine:    min[32.80218, 33.91768] = 32.80218 kcal/mol
ΔΔG‡(B−I):       29.62758 − 32.80218 = −3.17460 kcal/mol
```

The direct imine route is an aza-Claisen-like rearrangement: break N10–C17, form C1–C19, shift C18=C19 to C17=C18, and increase C3–N10 to imine bonding. Both folded saddles have bidirectional IRCs connecting E-enamine and supplied imine graphs. In TS0, N10–C17 is 2.125 Å and C1–C19 is 2.278 Å. Its unstable mode lengthens the former while shortening the latter; Mayer orders are approximately 0.404 for each.

A stepwise imine alternative forms C1–C19 before C–N cleavage. Its formation saddle is 37.58 kcal/mol and cleavage saddle 35.38 kcal/mol, so it does not lower the imine family barrier. A local cleavage cost of about 6.13 kcal/mol above its own intermediate cannot be used as an overall barrier. The formation IRC converges in both directions; the cleavage IRC converges toward the intermediate and reaches the supplied imine graph in its productward direction at the 60-step limit. This branch is partially converged and is not substituted for either validated primary route.

The imine is thermodynamically lower despite its higher entrance barrier. Explicit reaction arithmetic is:

```text
S → B_IRC: [−1141.8411650144 − (−1141.8523452568)] × 627.5094740631
          = +7.01571 kcal/mol
S → I:    [−1141.8665019335 − (−1141.8523452568)] × 627.5094740631
          = −8.88345 kcal/mol
```

## Bonding and electronic explanation

A thermal concerted suprafacial [2+2] interpretation is not supported by the calculated route. Two distinct bond-changing saddles, a real intervening minimum and connected IRCs support **stepwise open-shell singlet cyclization**. The −884.63 cm⁻¹ mode is dominated by C1–C18 formation (bond-length derivative magnitude 1.160 in an arbitrary normal-mode coordinate). The closure mode is dominated by C3–C19 (1.081); its already formed C1–C18 derivative is only 0.013. The rejected −33 cm⁻¹ candidate instead had a forming-bond derivative of only 0.043 and principally torsional motion.

C1–C18 is 1.960 Å in TS1 and 1.548 Å in the intermediate; its Mayer order rises from 0.625 to 1.014. The two original π-bond orders decrease from 1.647 and 1.801 in S to about 1.000 and 0.994 in the intermediate. C3–C19 remains unformed there (3.167 Å), develops order 0.344 at closure, and becomes a σ bond in B. The intermediate has ⟨S²⟩ = 1.045 and opposite Loewdin spin populations on C3 (+0.455) and C19 (−0.621), with additional spin on N10 (+0.159) and the aryl groups. Its determinant passes an explicit SCF stability test. The resting substrate and direct imine TS0 closed-shell determinants also pass their tested stability analyses.

The molecular advantage is favorable first-bond topology and radical placement. C1–C18 cyclization builds a five-member N-containing ring and leaves spin on an N/aryl-stabilized carbon and benzylic C19. Recombination closes the second bond below the first saddle. C1–C19 cyclization toward stepwise imine instead leaves strong spin on C18 (−0.829 in the six-member intermediate), rather than the benzylic carbon. That intermediate is **13.95 kcal/mol** above the bicyclic intermediate, and its formation barrier is higher. Direct imine rearrangement avoids that expensive intermediate but requires the folded C–N cleavage/C–C formation geometry and remains 3.17 kcal/mol above bicyclic formation. No fluorination-control calculation was performed; these data do not isolate a numerical fluorine substituent effect.

## Evidence and reproducibility

[results.json](results.json) contains identities, steps, native job IDs, submission keys, hashed artifacts and numerical results. Native decks, stdout, XYZ geometries, Hessians, saved orbitals and IRC trajectories remain in the linked job directories.

The managed [evidence audit](evidence_audit.json) checks 129 artifact entries against exact staged bytes and retains an index of 121 saved calculation/analysis requests. [Finalization source](../code/finalize_submission.py) recomputes the barrier arithmetic, hashes and cross-references. The public output contract validates successfully; format validation is separate from the scientific limitations below.

- [Main thermochemistry](../outputs/execution_jobs/job_5a52f58b7e204dbdb97a3d123dd521e0/outputs/composite_thermochemistry.json), [IRC-product/alternative-imine energies](../outputs/execution_jobs/job_f6a9b4ecb4054def91984d39b7ae3c90/outputs/composite_extension.json), and [alternative-formation/folded-entrance energies](../outputs/execution_jobs/job_b0734e6ad7ee40e6afad1448081265d6/outputs/composite_altformation.json).
- Bicyclic [first-bond output](../outputs/execution_jobs/job_8605317bfbdf4877858c71df8d27570d/stdout.log), [closure output](../outputs/execution_jobs/job_51d2372fbcc14741bfeb8340165d378f/stdout.log), [formation IRC](../outputs/execution_jobs/job_9656c641c21a48569fda159d65c41775/stdout.log), and [closure IRC](../outputs/execution_jobs/job_f979ec6d8a9d456b9c20f4932bd8e6ad/stdout.log).
- Direct imine [TS0](../outputs/execution_jobs/job_be49b295fc7147d8b699b05ec0f21db7/stdout.log), [TS1](../outputs/execution_jobs/job_1e41b18f43304bd082be64729919ea0f/stdout.log), [IRC0](../outputs/execution_jobs/job_eeadbd8ee0554ee6903e915982127f9f/stdout.log), and [IRC1](../outputs/execution_jobs/job_a12ebc02386642de93b478f310372bbc/stdout.log).
- [State/first-imine audit](../outputs/execution_jobs/job_2e6fe32a1dee4903830b9b95931857cf/outputs/connection_validation_pilot.json), [second-imine audit](../outputs/execution_jobs/job_58584c9bfca44a9595bd37468cdf3fc1/outputs/connection_validation_imine1.json), [formation audit](../outputs/execution_jobs/job_6c6dd262ccf946b191dc324adaad7059/outputs/formation_connection.json), [closure audit](../outputs/execution_jobs/job_c42289384a8646efa1716cf5f45376e9/outputs/closure_connection.json), and [endpoint matching](../outputs/execution_jobs/job_8cfecc53818845d083c11b4e825b9520/outputs/endpoint_matching.json).
- [Normal modes](../outputs/execution_jobs/job_a854e23e9ae24cc89e851323fafb580a/outputs/bs_mode_analysis.json), [electronic analysis](../outputs/execution_jobs/job_e53e65c86e6542dca16ac25681647179/outputs/electronic_analysis.json), [BS stability](../outputs/execution_jobs/job_efa5c6d506fa4d06996748cadafbe599/stdout.log), and [identity/stereochemistry](../outputs/execution_jobs/job_ccf2ac4844384a89bc915fe443f4908e/outputs/identity_and_stoichiometry.json).
- Managed analysis source: [composite arithmetic](../code/composite_analysis.py), [state/connection audit](../code/connection_validation.py), [identity validation](../code/identity_analysis.py), and [plot generation](../code/plot_energy_routes.py).
- [Last side-branch and torsion connection audit](../outputs/execution_jobs/job_492fb9e0555a4e13bbdb8e39dc58f507/outputs/final_connections.json), [torsion composite arithmetic](../outputs/execution_jobs/job_4dfe1fbd56a84edc8a34de0676c7486e/outputs/composite_reorganization.json), and [relaxed torsion endpoint matching](../outputs/execution_jobs/job_7ad4ab0479b347789f1ed8c1698513c6/outputs/reorganization_endpoint_matches.json).

Final native refinement/validation jobs used 8–16 cores, with up to 48 cores concurrently reserved. Requested resources, run times and submission identities are retained in the calculation records. Original IRC wall times were approximately 8.50, 9.30, 8.08 and 6.80 hours for imine0, imine1, bicyclic formation and closure. Recovery queried durable submissions and reused the original jobs.

## Limits of the prediction

The **modest advantage is model-dependent**, not an experimental yield prediction. Broken-symmetry singlets are spin contaminated; no spin projection, multireference benchmark, singlet–triplet crossing or nonadiabatic rate was calculated. A low triplet intermediate appeared in screening, but its accessibility is not inferred from its energy. The tested singlet pathway supports thermal bicyclic formation without requiring an asserted intersystem crossing.

Sampling of conformers, stereoisomers and paths is finite. “Lowest supported” means lowest established among the investigated routes, not proof over every conceivable mechanism. QRRHO and continuum solvent approximate low-frequency motion and solvation; torsional scans are not sampled free-energy surfaces. Increasing the basis from SVP to TZVP preserves the preference but shifts heights; no independent functional or correlated calculation bounds residual error. Several-kcal/mol uncertainty is plausible.

An equal-prefactor, irreversible two-channel transition-state estimate is about 212:1 bicyclic/imine at 298.15 K; it is not a product yield. Reversibility, intermediate branching, conformer degeneracy, recrossing and temperature dependence affect accumulation. The uphill bicyclic product can reopen, and the lower imine may matter at longer times. These 298.15 K results must not be presented as 80 °C free energies or directly converted to experimental selectivity.
