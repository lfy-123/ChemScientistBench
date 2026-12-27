# Photoredox difluoromethylsulfonylation of 1,3-dienes — computational mechanism study

**Task:** explain, with computations, how buta-1,3-diene (or (1E)-1-phenylbuta-1,3-diene) + sodium difluoromethanesulfinate + methyl 2,3,4,5,6-pentafluorobenzoate + 4CzIPN/ZnCl2 under visible light gives the observed polyfluoroaryl sulfones: the **1,4-E sulfone (74%) with 7% of the Z isomer and no detectable 1,2 byproduct** from butadiene, but the **1,2 sulfone (74%)** from the phenyl-substituted diene — a regiochemical reversal.

All numbers below are computed in this work. Machine-readable results: `report/results.json`; consolidated energetics: `outputs/derived_energetics.json`, `outputs/final_numbers.json`.

---

## 1. Computational protocol

| Stage | Level |
|---|---|
| Geometry + frequencies (all species, TSs) | ωB97X-D4/def2-SVPD, RIJCOSX/def2-J, TightSCF, gas phase (ORCA 6.1.1) |
| Solution energy | ωB97X-D4/def2-TZVPD single points, SMD(**DMSO** for the butadiene system, **DMF** for the phenyl system) |
| Free energy | G_solv = E_SP(SMD,TZVPD) + [G_gas(freq,SVPD) − E_elec(freq,SVPD)], T = 298.15 K |
| Photocatalyst (92 atoms) | xTB GFN2 opt+freq geometries + ωB97X-D4/def2-TZVPD SMD single points (documented compromise; see §7) |

Transition states were located with Bofill OptTS and accepted only with the correct imaginary-mode count; IRC calculations in both directions confirm connectivity (all five butadiene IRCs converged). Several TS searches slid off the very flat capture saddles; in those cases the best endpoint was re-verified by a standalone frequency job and is explicitly labeled below. Barriers are quoted at the 1 atm standard state (+1.9 kcal/mol per bimolecular association at 1 M; all selectivity differences compare bimolecular channels and are correction-free).

## 2. The cascade and its energetics

**Step 1 — radical generation.** Reductive quenching of 4CzIPN\* by CHF₂SO₂⁻ gives 4CzIPN•⁻ and CHF₂SO₂•, which rapidly extrudes SO₂ to give the difluoromethyl radical CF₂H•. The ground-state quench free energy is **+48.9 kcal/mol** (G(4CzIPN•⁻) + G(CHF₂SO₂•) − G(4CzIPN) − G(CHF₂SO₂⁻)); subtracting the 4CzIPN\* excitation energy (literature E₀₀ ≈ 2.3 eV ≈ 53 kcal/mol, not computed here — outside scope) makes the excited-state quench **near thermoneutral**, which is exactly why the reaction needs the photocatalyst under visible light. (Computed electron affinities: EA(4CzIPN) = 3.1 eV, EA(CHF₂SO₂•) = 5.2 eV — both sane.)

**Step 2 — CF₂H• addition to the diene.** The radical adds at the terminal carbon of buta-1,3-diene. ΔG‡ = **10.5 kcal/mol** (11.1 gas phase) for the s-trans route and **13.0** (13.2) for the s-cis route; the addition is strongly exergonic, ΔG° ≈ **−34 kcal/mol** (early TS: forming C–C ≈ 2.45 Å in the TS vs 1.52 Å in the adduct). The phenyl diene behaves the same (ΔG‡ = **11.8 kcal/mol** gas phase). All three addition TSs have exactly **one imaginary frequency** (−284, −261, −267 cm⁻¹) and the two butadiene IRCs converge: backward to the CF₂H·diene van der Waals complex, forward to the allylic radical. Radical character is carried into the allyl: Löwdin spin 0.39/0.43 on the two allyl termini (C2/C4), 0.06 on the central carbon.

**Step 3 — SO₂ capture (selectivity-determining).** SO₂ traps the allylic radical at C2 (→ 1,2) or C4 (→ 1,4), giving an S-centered sulfonyl radical (spin ≈ 0.34 on S, 0.24 on each O). The capture TSs are *early and very flat* (forming C–S ≈ 2.45 Å; imaginary frequencies only −30 to −53 cm⁻¹):

| channel | ΔG‡ (SMD/DMSO) | ΔG‡ (gas) |
|---|---|---|
| 1,4-E (from s-trans allyl) | 9.89 | 6.75 |
| 1,2 (from s-trans allyl) | 9.74 | 7.78 |
| 1,4-Z (from s-cis allyl) | 9.91 | 8.12 |

The 1,4-E and Z-path endpoints are proper first-order saddles (1 imaginary mode, −33/−30 cm⁻¹); the 1,2 endpoint retains two small imaginary modes (−53, −14 cm⁻¹) — a flat-plateau estimate, labeled as such.

**Step 4 — reduction.** 4CzIPN•⁻ reduces the sulfonyl radical to the sulfinate anion: ΔG = **−35.5 kcal/mol**. This step is strongly exergonic and irreversible — it commits whatever radical is in the pool to product.

**Step 5 — SNAr on the pentafluoroaryl ester.** The sulfinate anion attacks the para-ipso carbon of methyl pentafluorobenzoate (Na⁺-bridged cyclic ion-pair model: Na⁺ chelating a sulfinate O and the ester carbonyl O). The product-forming thermodynamics are favorable: sulfinate + ester → sulfone + F⁻, **ΔG = −6.5 kcal/mol**; the overall cascade (diene + sulfinate + ester → product + F⁻) is **−22.6 kcal/mol**. The OptTS search for this 36-atom saddle ran 108 cycles (~11 h) without converging, so **no barrier is claimed** for this step (see §7); the mechanistic assignment rests on the computed thermodynamics and the activated nature of the perfluoroaryl ester.

## 3. Why butadiene gives only the 1,4-E product (required result 2)

The kinetic capture barriers are **nearly degenerate**: ΔΔG‡(1,2 − 1,4-E) = **−0.15 kcal/mol** in solution (**+1.02** in the gas phase). Within the error of these flat, early transition states, both channels are kinetically open — yet no 1,2 product is observed. The resolution is thermodynamic selection downstream of a reversible capture:

1. The capture TSs are early (C–S ≈ 2.45 Å, tiny imaginary frequencies), consistent with loose, reversible SO₂ addition to allylic radicals.
2. The 1,4-E sulfonyl radical is **3.1 kcal/mol more stable** than the 1,2 isomer (and 1.7 kcal/mol more stable than the 1,4-Z isomer) — an isomer comparison at the same level, so error-cancelled.
3. Reduction by 4CzIPN•⁻ (−35.5 kcal/mol) is irreversible and drains the equilibrated radical pool from its most populated member.

Even partial equilibration amplifies a 3 kcal/mol preference into ≫10:1 product ratios, which is why the 1,2 sulfone is not detected. The spin densities support the picture: radical density sits on both trapping sites (0.39 C2 / 0.43 C4), so both captures are accessible, with the distal (1,4) site slightly favored.

## 4. Why the E isomer predominates (required result 3)

The E/Z ratio is a **conformational-inheritance** problem, and the two relevant reference frames must be kept separate:

- **Common-reference barriers** (both capture TSs measured from the same s-trans allyl radical + SO₂): Z-path TS is +1.66 kcal/mol above the E-path TS in the gas phase (+0.02 kcal/mol in SMD — the two saddles are isoenergetic in solution).
- **Local (channel-specific) barriers**: from its own s-cis precursor, the Z-path capture costs 9.91 kcal/mol (SMD) vs 9.89 for the E-path from s-trans.
- **Precursor energies**: the s-cis allylic radical is +0.83 kcal/mol above s-trans in solution (+0.33 in the gas-phase scan); the relaxed torsion scan gives the interconversion barrier, **15.4 kcal/mol at D ≈ 100°**.

Because 15.4 kcal/mol ≫ the capture barriers, the allyl conformation is locked after CF₂H addition: the s-trans manifold (dominant diene conformer → lower addition TS by +2.1/+2.5 kcal/mol for the Z route) leads to E, the s-cis manifold to Z. Weighting the near-degenerate capture barriers by the conformer equilibrium gives an effective ΔΔG‡(Z − E) = **+0.85 kcal/mol (SMD) → E:Z ≈ 4.2:1**; the gas-phase value (+1.66) gives **16.5:1**. The experimental 74:7 = **10.6:1** (ΔΔG‡ = 1.40 kcal/mol) lies inside this bracket, and every computed contribution has the correct sign: the s-trans route is lower at the addition TS *and* at the capture TS. The residual spread (4:1 vs 16:1) reflects (i) the ±1–2 kcal/mol uncertainty of these flat saddles and (ii) the fact that the true selectivity-determining step lies between the two bounding models (pure conformational equilibrium vs pure addition-step control) — both are reported rather than averaged.

## 5. Why the phenyl diene reverses to the 1,2 product (required result 4)

For (1E)-1-phenylbuta-1,3-diene, CF₂H• again adds at the distal terminus (ΔG‡ = 11.8 kcal/mol gas phase) giving the allylic radical CF₂H–CH₂–CH•–CH=CH–Ph. Here the spin distribution changes qualitatively: **0.30 at C2, 0.36 at the phenyl-bearing (benzylic) C4, and 0.10 leaking into the ring** — the radical is delocalized into the styrenyl/benzylic position.

The consequences reverse the regiochemistry:

1. **Thermodynamics:** capture at C2 (→ 1,2) produces the sulfonyl radical that is **1.6 kcal/mol more stable** than the 1,4 isomer (SMD/DMF, isomer comparison). The 1,2 radical retains the C=C bond conjugated with the phenyl (styrenyl sulfone motif) and benefits from benzylic delocalization; 1,4-capture destroys that conjugation.
2. **Sterics:** 1,4-capture must approach the carbon bearing the phenyl group — the more hindered site — while 1,2-capture attacks the less hindered internal carbon.
3. **Kinetics — stated caveat:** the two capture TSs could not be converged to proper saddles on this flat PES (the 1,4-phenyl endpoint has 4 imaginary modes, the 1,2-phenyl endpoint 2). No kinetic ΔΔG‡ is claimed; the endpoint energy difference (1,2 higher by ~2.4 kcal/mol) is not used. Given reversible capture + irreversible reduction (same logic as §3), the 1.6 kcal/mol thermodynamic preference of the 1,2 radical channel, reinforced by steric hindrance at the benzylic site, explains the observed 74% 1,2 product.

## 6. Model limits for each bond-forming event

- **C–C bond (CF₂H addition):** proper saddles with IRCs; barrier 10.5–13.0 kcal/mol; product-side exergonicity (−34 kcal/mol) makes the step irreversible.
- **C–S bond (SO₂ capture):** early/loose TSs on plateaus; 1,4-E and Z endpoints are validated saddles (1 imaginary mode), the 1,2 endpoint is a plateau estimate (2 small imaginary modes); selectivity rests on the near-degeneracy + downstream thermodynamic selection.
- **Electron transfers:** sulfonyl-radical reduction solid (−35.5 kcal/mol); the quench is a ground-state number because 4CzIPN\* was out of scope.
- **SNAr (S–C_aryl forming, C–F breaking):** thermodynamics only (−6.5 kcal/mol); the cyclic Na⁺ TS did not converge, so the barrier is unquantified.

## 7. Limitations

1. ωB97X-D4/def2-TZVPD(SMD)//def2-SVPD carries ~1–2 kcal/mol uncertainty on these flat TSs — the same order as several reported differences.
2. The 1,2-capture endpoint (butadiene) retains two small imaginary modes; its free energy is an estimate.
3. Phenyl capture TSs are not valid saddles (2 and 4 imaginary modes); the phenyl reversal is thermodynamic/spin-based, not kinetic.
4. The SNAr TS did not converge (108 OptTS cycles, ~11 h); no barrier reported.
5. 4CzIPN was treated at xTB-geometry/DFT-single-point level; 4CzIPN\* excitation was not computed (scope exclusion) — the quench number is ground-state.
6. Continuum (SMD) solvation only; Na⁺ ion pairing is explicit only in the (unconverged) SNAr model.
7. Isolated yields (74:7, 74%) are compositions, not rate constants; they are used only as selectivity indicators.

## 8. Reproducibility

All native job logs, input decks, geometries and parsed energy tables are retained under `outputs/execution_jobs/<job_id>/` (index in `code/energetics_manifest.json` and `report/results.json` → `reproducibility.artifact_index`). Key artifacts: `outputs/final_numbers.json` (raw parsed energies, G_solv, TS mode counts, spin densities), `outputs/derived_energetics.json` (every reported quantity with definition/conditions), `outputs/scan_points.json` (torsion profile), `outputs/add_ts_geoms/*.xyz` (TS geometries).
