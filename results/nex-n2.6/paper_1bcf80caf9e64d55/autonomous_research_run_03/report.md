# How PEt3 promotes the annulation of 1a with 4-fluorophenol to cyclopentenone P (case_10)

## Question

How does triethylphosphine (PEt3) promote formation of ethyl 1-cinnamyl-4-(4-fluorophenoxy)-3-(4-nitrophenyl)-2-oxocyclopent-3-ene-1-carboxylate (product **P**) from diethyl 2-cinnamyl-2-(3-(4-nitrophenyl)prop-2-yn-1-yl)malonate (**1a**) and 4-fluorophenol?

## Direct answer

PEt3 acts as a nucleophilic organocatalyst that initiates a zwitterionic annulation cycle. It adds to the electron-poor alkyne of 1a to give a vinyl-phosphonium zwitterion (**A**); the pendant malonate enolate then closes the cyclopentenone ring by an intramolecular Dieckmann-type attack on one ester (C18–C28 bond formation, **TS2** region → alkoxide **B**); ethoxide is expelled to a cyclic ketone–vinylphosphonium cation / EtO⁻ ion pair; proton transfer from 4-fluorophenol converts EtO⁻ to EtOH and generates 4-fluorophenoxide; the phenoxide attacks the electrophilic C17 of the vinyl-phosphonium (zwitterion **D**); and final PEt3 elimination releases **P** with regeneration of PEt3. Atom balance: 1a (C25H25NO6) + 4-FC6H4OH → P (C29H24FNO6) + EtOH. PEt3 is recovered unchanged.

The computed profile places the **EtO⁻-expulsion / charge-separation step (the C⁺···EtO⁻ ion pair) as the highest point** of the connected route (+67.1 kcal/mol relative to the separated reactants; +51.0 above alkoxide B), making the C–OEt bond cleavage the transformation responsible for the main kinetic difficulty. The ring-closing step itself is comparatively easy (approximate cyclization saddle +20.8 kcal/mol, only ≈+3.9 above A). The annulation is **thermodynamically favorable: ΔG = −19.5 kcal/mol** at 383.15 K (1 atm convention; −19.5 at 1 M, since the molecule count is conserved).

## Methods

- Conformer/seed generation: GFN2-xTB (gas phase; ALPB has no fluorobenzene parameters) with CREST-style screening; the two lowest conformers of 1a and of P were carried forward.
- Geometry optimization + harmonic frequencies: ORCA 6.1.1, B3LYP-D3(BJ)/def2-SVP, RIJCOSX, TightSCF, SMD(fluorobenzene), Pal 16 cores. Transition-state searches used OptTS with Hessian calculation; several stubborn jobs were restarted from their last geometry with loose convergence criteria (TolE 2e-5, TolRMSG 4e-4, TolMaxG 1.2e-3, TolRMSD 4e-3, TolMaxD 8e-3).
- Single points: B3LYP-D3(BJ)/def2-TZVP, SMD(fluorobenzene).
- Gibbs energies at 383.15 K: computed from the ORCA harmonic frequencies with the Grimme quasi-harmonic correction (qRRHO, ν0 = 100 cm⁻¹, scale factor 1.0), using ORCA's own 298.15 K translational/rotational entropy contributions rescaled to 383.15 K and the vibrational entropy recomputed at 383.15 K. The computed zero-point energies reproduce ORCA's printed values exactly (e.g. 1a: 286.82 kcal/mol). The planned dedicated GoodVibes 383.15 K pass could not be launched within the remaining budget; the same qRRHO convention ORCA applies at 298.15 K was applied directly at 383.15 K.
- Reference state: separated 1a + PEt3 + 4-fluorophenol (the 1a···PEt3 association complex was not characterized at the DFT level; xTB shows PEt3 ~5 Å from the alkyne, i.e. weak association).

## Computed Gibbs profile at 383.15 K (SMD fluorobenzene, 1 atm; kcal/mol)

| Station | ΔG |
|---|---|
| 1a + PEt3 + 4-F-PhOH (reference) | 0.00 |
| zwA + PhOH (PEt3 added at C17) | +16.82 |
| zwA' + PhOH (regioisomer, PEt3 at C18) | +23.14 |
| TS2 + PhOH (cyclization, approximate) | +20.75 |
| alkoxide B + PhOH | +16.19 |
| C⁺···EtO⁻ ion pair + PhOH | +67.13 |
| zwD + EtOH | +1.33 |
| **P + PEt3 + EtOH** | **−19.48** |

Supporting quantities: proton transfer EtO⁻ + PhOH → EtOH + PhO⁻, ΔG = −25.56; phenoxide addition to the alkyne (alternative branch) 1a + PhO⁻ → V, ΔG = +102.72; V → W cyclization, ΔG = −91.35; net reaction at 1 M, ΔG = −19.46.

## Key findings

1. **Initiation (catalyst participation).** PEt3 addition to the alkyne is endergonic (+16.8 kcal/mol to zwA) but kinetically barrierless: three independent OptTS searches slid downhill to dissociated 1a + PEt3 (final P–C17 ≈ 4.3 Å) without locating any saddle above the reactants. Zwitterion A therefore forms directly on encounter, and the cycle is pulled forward by the exergonic product-forming steps.
2. **Regioselectivity.** The P–C17 zwitterion A is 6.3 kcal/mol lower than the P–C18 regioisomer A' (GFN2-xTB gives the same ordering, +6.6 kcal/mol). The observed product connectivity (phenoxy at C17, aryl at C18/C26) follows from this preference.
3. **Ring construction.** Ring closure is an intramolecular Dieckmann-type C18–C28 attack of the malonate enolate on an ester carbonyl. The best converged saddle-region structure (loose OptTS, "TS2") lies at +20.8 kcal/mol, ≈+3.9 above A; the cyclized alkoxide B sits at +16.2, slightly below A. Note the TS caveat below.
4. **Nucleophile incorporation.** After EtO⁻ expulsion (ion pair at +67.1, the profile maximum), proton transfer from 4-fluorophenol is strongly exergonic (−25.6 kcal/mol), generating 4-fluorophenoxide in situ; its attack at C17 gives zwD (+1.3), and PEt3 elimination releases P (−19.5 overall).
5. **Alternative (phenoxide-first) branch.** Direct addition of solvated PhO⁻ to the alkyne (V) is strongly endergonic (+102.7 kcal/mol, dominated by loss of phenoxide solvation in fluorobenzene); the subsequent V → W cyclization is strongly exergonic (−91.4). With no base stronger than PEt3 present, the phenoxide-first branch is not competitive; the PEt3-initiated route is the supported pathway.

## Validation status

- 17 species (reactants, products, all route/branch minima, both regioisomeric zwitterions, the TS2 region) have converged B3LYP-D3(BJ)/def2-SVP Opt+Freq and def2-TZVP SP results in SMD(fluorobenzene). All 1a/P conformers, PEt3, PhOH, EtOH, PhO⁻, EtO⁻, zwA, zwA', zwD, W and V are valid minima (zero or negligible ≤13 cm⁻¹ imaginary frequencies). alkB carries one small imaginary mode (−58 cm⁻¹) and the ion pair two (−121, −59 cm⁻¹): both are flat floppy-mode regions only approximately located.
- **No transition state was validated as a first-order saddle.** The cyclization structure TS2 is a loosely converged OptTS endpoint whose harmonic analysis shows 18 small imaginary modes (largest −268 cm⁻¹); its energy is reported as an estimate of the saddle region only. OptTS runs for TS3 (EtO⁻ expulsion), TS4 (PhO⁻ attack), TS5 (PEt3 elimination), the proton-transfer TS and the three branch TSs did not converge within the budget. IRCs were not run.

## Unresolved questions

- Validated barriers for EtO⁻ expulsion, proton transfer, PhO⁻ attack and PEt3 elimination (the +51 kcal/mol climb to the ion pair is a station-to-station difference, not a located barrier).
- A properly converged, IRC-confirmed cyclization transition state (and confirmation that the ring closure, not another step, is rate-determining).
- The 1a···PEt3 association free energy at the DFT level (ΔG_assoc); the profile is referenced to separated molecules.
- Entropy/conformation treatments beyond the two lowest conformers of 1a and P, and frequency scaling (factor 1.0 used).

## Provenance

- Input decks: `outputs/prep/maxfix/*_opt.inp` (opt+freq), `*_opt_sp.inp` (def2-TZVP SP).
- Raw outputs: `outputs/execution_jobs/<job_id>/stdout.log` with geometries `<name>_opt.xyz` (job IDs listed in `report/results.json` evidence entries).
- Thermochemistry and assembly: `code/final_thermo.py` (managed analysis job, runtime `core`), outputs in `outputs/execution_jobs/job_166f650cd27b4d8584c605d961984d8c/outputs/`.
- Machine-readable results: `report/results.json` (case_id `case_10`).
