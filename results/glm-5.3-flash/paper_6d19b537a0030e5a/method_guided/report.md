# C_A-Catalyzed Hydrogenation of Phenyl(trimethylsilyl)methanone — Computational Reproduction

## Executive summary

The chiral cyclopentadienone–iron tricarbonyl precatalyst C_A is activated by Me3NO-assisted
CO removal (strongly exergonic at both computed levels), generating a 16-electron
Fe(CO)2(eta4-cyclopentadienone) dicarbonyl whose open iron face is the hydrogen-accepting site.
H2 association and cleavage are favorable on the constrained GFN2-xTB screening surface but
could not be confirmed at B97-3c, because in every unsaturated DFT minimum an intramolecular
sulfonate oxygen occupies the vacancy (Fe–O 1.95–2.10 Å) and an eta2-H2 adduct was not retained.
The cooperative Fe–H / cyclopentadienone O–H delivery of both hydrogens to one acylsilane C=O
is geometrically impossible under the frozen Fe–diene framework (donor–donor distance
5.4–5.8 Å vs a 1.25 Å C=O). Substrate hydrogenation itself is strongly exergonic
(B97-3c electronic −18.7 kcal/mol; xTB screening −66.3 kcal/mol). Azimuthal steric mapping of
the computed chiral pocket identifies two substituent slots of unequal clearance (1.97 Å vs
1.28 Å); placing the bulkier SiMe3 group in the open slot predicts **(R)-phenyl(trimethylsilyl)methanol**
as the favored product. No delivery transition state was computed; this is a bounded steric
prediction, stated with its assumptions.

---

## 1. The chemical account of hydrogenation and productive catalyst return

**Model identity.** C_A was built as an explicit graph exactly as specified in PI3:
cyclopentadienone C1(=O)–C2=C3–C4=C5–C1 with the C3–(CH2)4–C4 bridge (fused six-membered ring),
pyrrolidine-2-yl on C2 and C5 (both 3D-CIP **S** by RDKit `AssignStereochemistryFrom3D`),
N–SO2–(4-phenylphenyl); Fe coordinated to the four diene carbons plus three terminal CO.
The neutral (charge 0), singlet (multiplicity 1) tricarbonyl was embedded with ring-bond
verification (max ring C–C 1.474 Å), CO azimuths chosen to clear the ketone (2.73 Å), and the
framework relaxed under FC=5 distance constraints (`outputs/models/CA_precat_ringintact.xyz`).

**Activation.** Me3NO oxygen transfer to one coordinated CO:

- GFN2-xTB screening: Me3NO + CO → Me3N + CO2, ΔE = **−123.8 kcal/mol** (gas, screening only)
- ORCA B97-3c (def2-mTZVP, D3(BJ), gas, electronic): ΔE = **−80.7 kcal/mol**

Both levels agree the activation is strongly downhill. The resulting 16-electron dicarbonyl
was optimized under framework constraints at B97-3c (quasi-stationary, 114 cycles):
E = −4357.7118 Eh, ring closed (1.42–1.48 Å), Fe–CO 1.80/1.81 Å, eta4 diene preserved,
with the **sulfonate oxygen of one arm coordinated to Fe at 1.95 Å**.

**Hydrogen activation.** On the constrained xTB surface, eta2-H2 association is favorable
(−10.9 kcal/mol) and the H–H stretch descends monotonically toward a Fe–H / ligand O–H pair
(≈ −15 kcal/mol relative to the adduct; no intermediate maximum resolved). At B97-3c the
constrained adduct did **not** retain bound H2 (Fe–H 2.6–3.4 Å) and the cleaved pair is
+48.4 kcal/mol relative to dicarbonyl + free H2 — a result we attribute to the sulfonate-O-occupied
vacancy and an unproductive O–H orientation (see §2), not to a genuine mechanistic barrier.

**Delivery and return.** Hydrogenation of the free substrate is strongly exergonic
(B97-3c −18.7 kcal/mol; xTB −66.3 kcal/mol), so once two hydrogens are delivered, alcohol
release regenerates the 16-electron species that accepts H2 again — productive return is the
reverse of the association/cleavage step. The delivery TS itself was not computed (§2/§5);
the account above is the computation-supported skeleton, with the delivery step explicitly open.

## 2. The conditional turnover bottleneck

Comparing the stages (all gas-phase electronic energies; not free energies):

| Step | xTB (constrained, qualitative) | B97-3c (constrained, quasi-stationary) |
|---|---|---|
| Me3NO + CO → Me3N + CO2 | −123.8 kcal/mol | −80.7 kcal/mol |
| dicarb + H2 association | −10.9 kcal/mol | **not bound** (H2 drifts; sulfonate O in site) |
| H2 cleavage → Fe–H/O–H | ≈ −15 kcal/mol | +48.4 kcal/mol (unproductive geometry) |
| substrate + H2 → alcohol | −66.3 kcal/mol | −18.7 kcal/mol |

Activation is easy; the **bottleneck is hydrogen activation/delivery on the 16-electron
dicarbonyl**: the site that must accept H2 is occupied by an intramolecular sulfonate oxygen
in every DFT minimum, and the Fe–H and cyclopentadienone O–H donors end up 5.4–5.8 Å apart —
a single 1.25 Å C=O cannot bridge both simultaneously. This is a *conditional* identification:
no transition state was located (xTB TS1/TS2 attempts failed SCF convergence; B97-3c TS
optimization exceeded budget), and the sulfonate occupation may itself be an artifact of the
frozen Fe–diene constraints.

## 3. Alcohol formation preference and product structures/CIP

Product: phenyl(trimethylsilyl)methanol, **Ph–CH(OH)–Si(CH3)3** (SMILES `OC(c1ccccc1)[Si](C)(C)C`).
Carbinol-carbon CIP priorities: **OH > SiMe3 > Ph > H**.

- The two isolated enantiomers are exactly degenerate at GFN2-xTB (ΔE = 0.000 kcal/mol):
  an achiral isolated-molecule calculation cannot produce the discrimination.
- In the computed chiral pocket, the two substrate orientations place SiMe3/Ph in two slots
  of different steric clearance: slot 1 (azimuth 172°) 1.97 Å minimum clearance, slot 2
  (azimuth 88°, toward the arm-1/bridge shield) 1.28 Å.
- SiMe3 (bulkier) in slot 1 / Ph in slot 2 → **(R)-phenyl(trimethylsilyl)methanol** (favored);
  mirror arrangement → (S). The CIP assignment used a geometric-CIP routine validated against
  RDKit on four independent stereocenters (4/4 agreement).
- **Prediction: (R) favored.** The experimental 86:14 er (PI4) fixes only the unsigned ratio.

## 4. Catalyst organization and enantiodiscrimination

Azimuthal clearance mapping of the ring-intact precatalyst face (15° resolution, probe 3.5 Å
from the diene centroid, 3.0 Å toward Fe):

- **Blocked arc 30–105°** (clearance 0.68–1.26 Å): contains the arm-1 pyrrolidine stereocenter
  (azimuth 82°) and the fused-bridge methylenes.
- **Open arc 105–240°** (2.3–3.6 Å): contains the ketone direction (131°) and leaves room up to
  the arm-2 stereocenter (255°).

The fused six-membered bridge locks the eta4 diene plane, pinning Fe(CO)3 to one face and
projecting both S,S sulfonamide arms over the same face; the substrate carbonyl carbon must sit
in the open arc, hydride arriving from the Fe side, and its two substituents face the unequal
slots. That asymmetry — not any direct Fe–substrate coordination (substrate never bound to Fe
in any stable computed species) — discriminates the faces. C_B (context only, not computed)
carries bulkier 3,5-di-tert-butyl-4-methoxyphenyl arms, which would deepen the same asymmetry,
consistent with its higher er (93:7 vs 86:14).

## 5. What was computed, what failed, and what is unavailable

**Methods.** GFN2-xTB 6.7.1 (screening; FC=5 constraints) and ORCA 6.1.1 B97-3c
(def2-mTZVP, D3(BJ)) with `%scf Guess PAtom` — mandatory here, because the default EHT guess
crashes with "Diagonalization failed, error code −5" on this 97-atom Fe complex
(`outputs/execution_jobs/job_01b95212ce5246ff99add3d05dfb260e/stdout.log` documents the fix).
ORCA `%geom` constraint indices are zero-based.

**Documented failures (not invented around):**

1. **Invalid first ORCA round (INV7):** decks with 1-based constraint indices; the validator
   flagged `[96,97]` for a 97-atom system. Those jobs (job_9272de…, job_22444ad…,
   job_482cbcc…, job_a1839bf…) are disclosed and excluded.
2. **GFN2-xTB artifacts** (three classes, `research/notes_xtb_findings.md`): spurious C–H→Fe
   hydrogen migration with no H2 present; coordinated C–O relaxed to 1.36–1.45 Å (backbonding
   overestimate); partial ring opening despite FC=5 constraints. xTB catalyst numbers are
   qualitative screening only.
3. **SCF failures** for xTB TS1 (4-center Fe–H–H–O) and delivery orientation A; the alkoxide
   state oscillated in the singlet and was rejected as a doublet by electron parity.
4. **B97-3c cycle-cap terminations:** all four catalyst optimizations (291/114/106/148 cycles)
   ended without formal convergence (quasi-stationary; energies stable <0.01 Eh over the last
   50 cycles). No frequencies were computed → no certified minima or TSs.
5. **Singlet–triplet conflict:** triplet 13.5 kcal/mol *below* singlet at B97-3c
   (⟨S²⟩ = 2.37) on the dicarb geometry, but 5 kcal/mol *above* at xTB on artifact geometries.
   No crossing or population claim is made.

**Unavailable quantities** (budget/wall-clock bound; each optimization consumed 8–17 h on
8 cores): free-energy corrections (GoodVibes stage never reached), the 1 M standard-state term,
delivery transition-state energies for both orientations, an eta2-H2 binding energy at DFT,
and solvent (toluene) effects.

## 6. Resource use (actual)

- ~30 GFN2-xTB native jobs (minutes each) and ~25 ORCA B97-3c jobs: 7 reference SPs
  (15–45 s each on 4 cores), 1 precatalyst SP (53 min on 8 cores), 4 constrained catalyst
  optimizations (8.4–21 h each on 8 cores), 2 dicarbonyl SPs (singlet/triplet), plus 3
  invalid-round jobs cancelled or discarded and 1 guess-crash diagnostic.
- Peak per-job RSS ≈ 1.0 GB (limit 32 GB); 8 cores per catalyst job within the 48-core budget.

## 7. Conclusions (mapped to results.json)

1. **Mechanism** (C1): Me3NO/CO2 activation → 16e dicarbonyl → H2 association/cleavage →
   cooperative Fe–H/O–H delivery → alcohol release and return. Activation and hydrogenation
   thermodynamics are strongly exergonic; the delivery step's detailed connectivity is open.
2. **Bottleneck** (C2): hydrogen activation/delivery on the 16e dicarbonyl — conditional on
   the sulfonate-O occupation and the geometric incompatibility found here; no barrier computed.
3. **Product** (C3): (R)-phenyl(trimethylsilyl)methanol predicted via unequal steric slots
   (1.97 vs 1.28 Å) with validated CIP assignment; qualitative confidence.
4. **Organization** (C4): the fused bridge and S,S arms create a one-sided pocket with a
   blocked arc (30–105°) and an open arc (105–240°); facial discrimination is steric.

All numerical values, their definitions, units, charge/spin conditions, and artifact paths are
in `report/results.json` (EV1–EV7); failed attempts retain their native logs under
`outputs/execution_jobs/`.
