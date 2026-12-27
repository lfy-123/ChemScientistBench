# Visible-light 4CzIPN photoredox difluoromethyl-sulfonylation of dienes: mechanism, 1,4/1,2 regiochemistry, and E/Z selectivity

**System (from the task inputs PI1–PI7).** Buta-1,3-diene (5 equiv), sodium difluoromethanesulfinate CHF2SO2Na (3 equiv) and methyl 2,3,4,5,6-pentafluorobenzoate (1 equiv), 4CzIPN (1.5 mol%), ZnCl2 (1 equiv), Na2CO3 (2 equiv), dry DMSO/THF, 30 °C, 5 W blue LEDs, 48 h, N2 → **E-1,4 sulfone 74% isolated, Z-1,4 7%, no 1,2 detected** (no detection limit given). The phenyl comparison uses (1E)-1-phenylbuta-1,3-diene (1.5 equiv) in **dry DMF, 40 W LEDs, no carbonate** (ZnCl2 retained) → **1,2 sulfone 74%** with E geometry at PhCH=CH and no reported configuration at the S-bearing carbon. Diene numbering: C1 = terminal CH2 attacked by CHF2•; in the phenyl diene Ph sits on C4. The two experiments differ in substrate **and** solvent/base/light power, so the reversal is *not* a controlled substituent-only comparison; this caveat propagates through every cross-system statement below.

**Model.** All calculations are managed ORCA 6.1.1 jobs. Minima and transition states: r2SCAN-3c Opt+Freq, CPCM(DMSO) for the butadiene system and CPCM(DMF) for the phenyl system, DEFGRID3, TightSCF, thermal corrections at 303.15 K, 1 atm ideal-gas standard state (monatomic F−: Sackur–Tetrode translational terms only). Electronic energies refined by DLPNO-CCSD(T)/def2-TZVPP with def2-TZVPP/C, TightPNO, same CPCM solvent. Reported "composite" free energies are G = E_DLPNO-CCSD(T) + (G−E)_r2SCAN-3c(303.15 K); every species entering a composite reaction energy is at the *same* electronic level (an early mixed-level fluoride reference was detected and corrected; see Reproducibility). Units kcal/mol unless noted; 1 Eh = 627.5094740631 kcal/mol, 1 Eh = 27.211386245988 eV. Charge and multiplicity were declared explicitly for every species (anions q=−1 singlet; C-radicals and sulfonyl radicals q=0 doublet; aryl σ-radical q=0 doublet; F− q=−1 singlet). E/Z labels are assigned from verified substituent dihedrals of the optimized geometries, not from builder tags (`research/ez_label_correction.json`, `research/phdiene_ez_definitive.json`).

Canonical numbers: `outputs/execution_jobs/job_05c85e774f2d46269490d9409b4f32e9/outputs/thermo_analysis_v9b.json` (final thermochemistry, level-consistent; phenyl 1,2-product composite now filled) and `outputs/execution_jobs/job_4824c5f1e09845a6ac7c7497f45632c0/outputs/kinetics_v6c.json` (located-TS barriers and Eyring ratios). Species table: `outputs/execution_jobs/job_12ca82e2f20c44baa68bbfab8be8ee7d/outputs/stage1_merged_v4.json`. TS connectivity audit: `research/ts_connectivity_v6.json` + `outputs/execution_jobs/job_4368d572beef402a8535ae8be4cc55e4/outputs/endpoint_check_v6.json`.

---

## 1. Connected molecular and energetic explanation of sulfone formation

### 1.1 Bond-change inventory (each step balanced in atoms, charge and spin)

| Step | Transformation | Bonds broken → formed | ΔG composite / r2SCAN-3c (kcal/mol) |
|---|---|---|---|
| A | CHF2SO2⁻ → CHF2SO2• + e⁻ (photocatalytic SET oxidation) | one electron removed from S/O lone-pair manifold | +120.3 / +117.4 *for the bare electron at rest in the continuum* (not a solution potential; see 1.3) |
| B | CHF2SO2• → CHF2• + SO2 | C–S σ broken; SO2 released intact | −7.6 / −0.02 |
| C | CHF2• + CH2=CH–CH=CH2 → •CH2–CH=CH–CH2CHF2 (attack at C1) | one C=C π broken; C–C σ formed; allyl delocalization gained | −26.2 (E-allyl), −27.2 (Z-allyl) / −28.9, −29.8 |
| D | allyl• + SO2 → allyl–SO2• (S attacks an allyl terminus) | S–C σ formed (butadiene: bonded, 1.97–2.01 Å); one S=O π weakened; allyl resonance lost. **Phenyl: the located "sulfonyl" minima are weakly-bound encounter complexes (S–C 2.73–2.74 Å), not covalent adducts** — see §4.3 | +11.5 (1,4 from Z-allyl), +13.3 (1,2 from E-allyl) / +5.9, +8.4 |
| E | allyl–SO2• + e⁻ → allyl–SO2⁻ (radical–polar crossover) | one electron added to sulfonyl SOMO | not computed as an isolated potential; sulfonyl radicals are well-known to be easily reduced, and the cycle closes because A and E exchange the same electron |
| F | allyl–SO2⁻ + Ar–F → allyl–SO2–Ar + F⁻ (SNAr at the ring carbon *para* to CO2Me) | C(aryl)–F broken; S–C(aryl) formed; aromaticity restored after Meisenheimer-type addition | surrogate radical-coupling energetics: −62.5 (E-1,4), −60.4 (Z-1,4), −63.3 (1,2), −55.6 (phenyl 1,2) / −43.9, −42.7, −45.3, −34.4 |

Net (A–F, the electron cancels): **CHF2SO2⁻ + diene + ArF → ArSO2-allyl + F⁻.** Atom inventories balance exactly (e.g. butadiene product C13H10F6O4S = C4H6 + CHF2O2S + C8H3F5O2 − F; 190 electrons on both sides). SO2 is *extruded and re-incorporated*: the sulfur atom in the product sulfone comes from SO2 released in step B, not from direct S-transfer — the net SO2 balance is zero, which is why the overall energetics are insensitive to the B/D pair.

**Overall reaction free energies (true endpoints, sulfinate + diene + ester → sulfone + F−):**

| Product | ΔG composite | ΔG r2SCAN-3c |
|---|---|---|
| butadiene E-1,4 | **−4.37** | +4.33 |
| butadiene Z-1,4 | −2.31 | +5.53 |
| butadiene 1,2 | −2.38 | +6.46 |
| phenyl 1,2 | **+2.79** | +11.60 |
| phenyl 1,4 (Z-styrenyl minimum) | n/a (SP running) | +9.13 |

The two levels agree that the transformation is **near thermoneutral** (|ΔG| ≲ 12 kcal/mol) and that all three butadiene products lie within ~2 kcal/mol of each other; they disagree on the *sign* of the small overall ΔG (−4.4 vs +4.3 kcal/mol), which bounds the absolute accuracy of the composite for an anion-to-anion reaction with CPCM-only solvation of F⁻ (see Limitations). **Selectivity differences** (same charge/spin on both sides) are far more robust: composite and r2SCAN agree within ~1 kcal/mol on every difference below.

### 1.2 Driving factors

1. **Radical addition (C) is strongly exergonic** (−26 to −31 kcal/mol): a π bond is traded for a σ bond plus allyl (or benzylic-allyl) resonance. This is the committed, effectively irreversible C–C bond-forming step.
2. **SO2 extrusion (B) is roughly thermoneutral-to-exergonic** (−7.6 composite / ~0 r2SCAN) and entropically assisted (fragmentation); the sulfonyl radical is a shallow intermediate, consistent with fast reversible SO2 loss/recapture.
3. **SO2 recapture (D) is endergonic** (+2.4 to +13.3 kcal/mol) because it destroys allyl resonance and forms a weak C–S(O2)• bond. This step is therefore **reversible** and funnels material toward whichever sulfonyl radical is drained fastest by the downstream irreversible steps — the classic Curtin–Hammett situation for the 1,2/1,4 branch.
4. **The aryl C–F substitution (F) is the thermodynamic sink**: the radical-coupling surrogate is exergonic by −60 to −63 kcal/mol (composite). In the real anionic SNAr the driving forces are the same in kind — formation of a strong S–C(aryl) bond, rearomatization, and expulsion of the very stable fluoride anion from a ring activated by four remaining F and the para ester. The para regiochemistry follows SNAr electronics: attack para to CO2Me places the Meisenheimer negative charge on the ester-bearing carbon.
5. **The photoredox cycle supplies the two SET steps** (A oxidation of sulfinate, E reduction of sulfonyl radical) so that no stoichiometric oxidant/reductant appears in the net equation.

### 1.3 Redox feasibility (computed, CPCM, vs literature catalyst potentials)

- Sulfinate: vertical IP 5.44 eV; **adiabatic (G) IP 5.09 eV** (DMSO, r2SCAN-3c). Absolute-scale conversion (E° ≈ IP_abs − 4.28 V vs SHE, then −0.24 V SHE→SCE) puts this near ~0.6–0.8 V vs SCE, the right order for oxidation by excited 4CzIPN (*E*red ≈ +1.35 V vs SCE, literature value — not computed here). The absolute offset of this conversion is uncertain at the several-tenths-of-a-V level.
- Ester: vertical EA 1.99 eV (DMSO) / 1.98 eV (DMF); adiabatic EA(G) 2.75 eV with a fully valid NumFreq anion minimum. The pentafluoroarene is thus a competent electron acceptor (literature E_red of pentafluorobenzoates ≈ −1.3 to −1.6 V vs SCE; 4CzIPN radical anion E_ox ≈ −1.21 V vs SCE), supporting a parallel aryl-radical chain (ArF + e⁻ → [ArF]•⁻ → Ar• + F⁻) that feeds exactly the Ar• + sulfonyl coupling used as our F-step surrogate. Our computed EA is an uncalibrated CPCM value; only its magnitude relative to the sulfinate IP is used.
- The 1,4-product still has vertical EA 2.46 eV — the tetrafluoroaryl sulfone remains reducible, a caution against over-reduction side paths at high light flux (relevant to the 40 W phenyl conditions).

### 1.4 What the model does and does not establish

The F step is modeled as **radical–radical coupling (allyl-SO2• + Ar•)** rather than the full anionic SNAr potential surface (no Meisenheimer minimum or SNAr TS was located). It balances atoms/charge/spin and captures the bond-change thermodynamics, but not the SNAr barrier. Steps A and E are energy bookkeeping for SET, not Marcus rate calculations. ZnCl2 (present in both experiments, likely a Lewis-acid activator of the ester/fluoride scavenger) and Na2CO3 were **not** modeled explicitly. The overall ΔG is a *local molecular reaction free energy* for the balanced organic equation — it excludes photon input, catalyst turnover, mixing/solvation of Na+/Zn2+ salts, and any work done by the illumination; it must not be read as the free-energy budget of the whole photoredox process.

---

## 2. Butadiene: why 1,4 and not 1,2 (and the competing-formation evidence)

All differences below share **common references** (same reactants on both sides), so they are true competing-branch free-energy differences, not activation energies.

| Quantity (composite / r2SCAN, kcal/mol) | Value | Meaning |
|---|---|---|
| G(1,2-sulfonyl•) − G(1,4-sulfonyl•), common ref allyl• + SO2 | **+2.83 / +3.55** | SO2 capture at the internal (1,2) terminus is disfavored already at the branch point |
| G(1,2 product) − G(E-1,4 product), common overall ref | **+1.99 / +2.13** | 1,2 product thermodynamically above E-1,4 |
| ΔG(D, 1,4 from Z-allyl) | +11.45 / +5.85 | reversible, slightly uphill |
| ΔG(D, 1,2 from E-allyl) | +13.35 / +8.43 | reversible, more uphill |

**Physical origin.** (i) SO2 attack at the *terminal* CH2 of the allyl unit (1,4 pathway) forms a bond at the sterically unencumbered primary carbon and leaves an internal, disubstituted C=C; attack at the internal carbon (1,2 pathway) forms a congested secondary C–S bond next to the CH2CHF2 arm and leaves a monosubstituted terminal alkene. (ii) The 1,2-sulfonyl radical is a secondary radical bearing the bulky SO2 group β to the CHF2 unit — gauche/steric strain that the linear 1,4 isomer avoids. (iii) Because D is endergonic and reversible while the downstream reduction/SNAr sequence is strongly exergonic, the branch populations are set by the *drain rates* through the two sulfonyl radicals; the ~3 kcal/mol stability gap at the branch point plus the ~2 kcal/mol product gap both point the same way. A 2–3 kcal/mol preference corresponds to ~30–150:1 at 303 K if fully expressed, consistent with 1,4 dominance and 1,2 below detection (no detection limit was supplied, so this is a consistency statement, not a quantitative prediction).

**Competing-formation evidence actually computed:** both 1,2 and 1,4 sulfonyl radicals and both products were located as genuine minima (no imaginary modes) at both levels, and their free energies compared on common references — the 1,2 channel is real but uniformly higher.

**Kinetic evidence (resume session): SO2-capture transition states located and connectivity-audited.** Four capture saddles (two per system) were located by OptTS+Freq (single imaginary mode each) and followed by IRC in both directions plus downhill optimizations of every endpoint, with a managed geometric audit of S–C distances and carbon substitution (`research/ts_connectivity_v6.json`, `outputs/execution_jobs/job_4368d572beef402a8535ae8be4cc55e4/outputs/endpoint_check_v6.json`):

| TS | imag (cm⁻¹) | ΔG‡ from separated allyl+SO2 (composite / r2SCAN, kcal/mol) | IRC-verified connectivity |
|---|---|---|---|
| `ts_so2_14_bd` (S→terminal CH2) | −83.8 | 16.05 / 10.39 (from Z-allyl+SO2) | **both sides relax to bound 1,4-sulfonyl** (S–C 1.96 Å): a conformational saddle on the bonded 1,4 surface → the true association barrier is **at or below** this value (upper bound) |
| `ts_so2_12_bd` (S→internal CH) | −148.4 | 9.30 / 7.19 (from E-allyl+SO2); 10.23 / 8.16 on common Z reference | backward side = loose 1,2 encounter complex (S–C 2.68 Å); **forward side downhill-optimizes to BOUND 1,4-sulfonyl (S–C 1.97 Å) — the sulfur migrates to the terminal carbon** |
| `ts_so2_12_ph` | −88.7 | 10.24 / 7.69 (from anti Ph-allyl+SO2, DMF) | both sides = 1,2 encounter complexes (S–C 2.62–2.74 Å) |
| `ts_so2_14_ph` | −40.8 | n/a / 8.28 (same reference; composite SP running) | both sides = 1,4 (benzylic) encounter complexes (S–C 2.75–2.89 Å) |

Two findings change the mechanistic picture beyond thermodynamics:

1. **The butadiene 1,2 approach leaks to 1,4.** The only located saddle on the 1,2-approach surface connects a loose 1,2 encounter complex to the *bonded 1,4* sulfonyl radical: downhill of the TS the S atom migrates from the internal CH to the terminal CH2 without a further barrier. Moreover the bonded 1,2 conformer used in the thermochemistry lies *above* this TS at the composite level (computed "release" barrier −4.05 kcal/mol), i.e. it is not a kinetically protected intermediate — any flux reaching it drains to 1,4 or back to allyl+SO2. This is direct computed evidence that the 1,2 channel cannot accumulate product, consistent with "no 1,2 detected".
2. **The naive TS-energy branch ratio is not the product ratio.** Because *both* located butadiene capture saddles deliver bound 1,4-sulfonyl, the Curtin–Hammett ratio built from their energies (k14/k12 ≈ 0.02 at r2SCAN, ~6×10⁻⁵ at composite level, i.e. formally favoring the "1,2" TS) does **not** predict 1,2 product; it counts trajectories that end up 1,4 anyway. The 1,4 dominance is therefore over-determined: thermodynamic gaps (+2.8/+2.0 kcal/mol) *and* the topological leak of the 1,2 approach. The 1,4-capture barrier itself is an upper bound (conformational TS), so association at the terminal carbon is at least as facile as 16.05 kcal/mol (composite, 1 atm) — and its electronic component is only +0.69 kcal/mol.

The reverse (SO2-release) barrier from the bound 1,4-sulfonyl radical is small (4.60 composite / 4.54 r2SCAN kcal/mol), confirming that D is rapidly reversible and that the downstream drain (E/F) selects the product — the Curtin–Hammett premise is now supported by computed barriers, not only by reaction energies.

---

## 3. Butadiene: why E and not Z

### 3.1 Product and radical energetics (common references)

| Quantity | composite / r2SCAN (kcal/mol) |
|---|---|
| G(E-1,4 product) − G(Z-1,4 product) | **−2.06 / −1.21** |
| G(E-allyl•) − G(Z-allyl•), common ref CHF2• + butadiene | **+0.94 / +0.98** |

The E product is the thermodynamic sink (internal E alkene avoids the A-strain of the cis chain). But the *radical* ordering is inverted: the Z(cis)-allyl radical is ~0.9 kcal/mol **below** E(trans) — a known preference of allyl radicals for the cis geometry (better hyperconjugative/terminal overlap). Hence the observed E product **cannot** come from simply carrying the more stable radical geometry through: the chain must isomerize somewhere between addition and product.

### 3.2 Precursor-state and interconversion analysis (explicit assumptions)

- **Assumption P1:** CHF2• adds to butadiene producing both allyl geometries; the Z-allyl is the slightly deeper well (computed above). The addition TS was not located for butadiene, so the initial E:Z radical ratio is unknown; we assume it is finite for both.
- **Located TS `ts_rot_rad14`** (one imaginary mode, −418.0 cm⁻¹): IRC in both directions relaxes into the **cis basin** (`outputs/execution_jobs/job_7a5680c4f31e4b11ba5b3ee6ace8b0d9/outputs/irc_rot_rad14_check_v3.json`; endpoint energies within 0.4–0.5 kcal/mol of the cis minimum), and the motion analysis (`.../job_545a6100536b4e6986a2ca8693beb7f3/outputs/ts_rot_rad14_motion.json`) shows the terminal CH2 hydrogens twisting to ±87° while the chain dihedral stays ~0°. This saddle is therefore a **terminal-CH2 twist that interconverts the two equivalent planar forms of the Z-allyl**, *not* the E/Z chain isomerization. Its barrier from Z is ΔG‡ 16.37 (r2SCAN) / ΔE 16.23 (composite electronic). Reporting it as the E/Z barrier would be wrong; we re-identified it explicitly.
- **E/Z chain isomerization — TRUE saddle now located and verified (resume session).** OptTS from the 90° scan point converged to `ts_ez_rad14` with a single imaginary mode (−226.6 cm⁻¹, chain twist). IRC in both directions followed by downhill optimizations gives: forward endpoint chain dihedral **179.9° = E(trans)-allyl minimum** (energy match to the canonical E minimum within 0.001 mEh), backward endpoint **0.6° = Z(cis)-chain allyl** (a shallow cis conformer 0.61 kcal/mol above the canonical planar cis minimum). The saddle is therefore the genuine E↔Z chain-isomerization TS. Barriers from the canonical Z minimum: **ΔG‡ 15.17 (composite) / 16.50 (r2SCAN) kcal/mol**; ΔE_electronic 16.20 (composite) / 17.52 (r2SCAN). From E: ΔG‡ 14.23 / 15.52. The earlier relaxed-scan maximum (16.24 kcal/mol) is confirmed as a tight upper bound. Physical origin: loss of allyl π delocalization at the ~90° twist.
- **Assumption P2 (timescale separation) — now quantified:** Eyring at 303.15 K with the composite ΔG‡ 15.17 kcal/mol gives **k(E/Z) ≈ 73 s⁻¹** (r2SCAN: ≈ 8 s⁻¹), i.e. isomerization on the ~10–100 ms timescale. The allyl radical is trapped by SO2 at a bimolecular capture barrier of ≥9–16 kcal/mol (1 atm standard state; §2) and the experiment runs 48 h with reversible D. E/Z equilibration of the radical is therefore fast compared with productive trapping, and the Curtin–Hammett (common-reference) treatment is justified by computed rates, not merely assumed. The product ratio is then governed by the **product-side** free energies and drain barriers, where E wins by ~2 kcal/mol. The computed E:Z product gap (−2.06 composite) is the right sign and magnitude for 74:7 (~10:1 ⇒ ~1.4 kcal/mol at 303 K if fully thermodynamic).
- **Local activation vs common-reference energies:** the 14.2–16.5 kcal/mol numbers are *local unimolecular activation* quantities relative to the allyl wells; the +0.94 and −2.06 kcal/mol numbers are *common-reference state* differences. They answer different questions (can the chain isomerize? vs which state is lower?) and are never subtracted from one another.

**Remaining limitation:** the butadiene CHF2-addition TS was still not located, so the initial E:Z radical ratio is unknown; the E preference rests on fast verified isomerization plus product-side thermodynamics, not on a complete kinetic network from the addition step. The Z product (7%) is consistent with the fraction trapped before isomerization.

---

## 4. (1E)-1-Phenylbuta-1,3-diene: the 1,2 preference under its own conditions

**Conditions caveat (carried everywhere):** DMF instead of DMSO/THF, 40 W instead of 5 W, no Na2CO3. Solvent polarity, base, and photon flux all change; the computed switch below is the *substrate-driven electronic* contribution evaluated in CPCM(DMF), not a claim that conditions are irrelevant.

### 4.1 Regiochemistry of CHF2• addition (the decisive step)

| Quantity (common ref CHF2• + (E)-Ph-diene) | composite / r2SCAN (kcal/mol) |
|---|---|
| G(C1-adduct, Ph-conjugated allyl) − G(C4-adduct, secondary benzylic) | **−8.05 / −9.26** |
| ΔG(C, C1 attack → anti allyl) | −29.06 / −31.07 |
| ΔG(C, C1 attack → syn allyl) | −23.03 / −25.04 |
| ΔG(C, C4 attack) | −21.01 / −21.81 |
| ΔG‡(C1 addition TS from separated reactants) | 10.28 (r2SCAN G, 1 atm); ΔE_elec only **+1.50** (composite) |

Attack at the **unsubstituted terminal CH2 (C1)** produces an allyl radical whose far terminus is **benzylic and styryl-conjugated** (Ph–CH=CH–CH•–CH2CHF2 ↔ Ph–CH•–CH=CH–CH2CHF2): double stabilization, worth ~8–9 kcal/mol over attack at the Ph-bearing C4, which would give only a secondary benzylic radical and sacrifice styryl conjugation. The located addition TS (`ts_add_ph`, one imaginary mode −80.6 cm⁻¹, forming C–C bond at C1) has a nearly vanishing electronic barrier (+1.5 kcal/mol); its 10.3 kcal/mol ΔG‡ is dominated by the bimolecular entropy penalty at the 1 atm ideal-gas standard state (in solution at these concentrations the effective barrier is smaller). **Once C1 attack fixes the radical skeleton, the sulfonyl group can only end up at C3 (the observed "1,2" product, S on the carbon β to CH2CHF2) or at C1 (the benzylic "1,4" product).**

### 4.2 The branch and product energetics — thermodynamics still says 1,4

| Quantity | composite / r2SCAN (kcal/mol) |
|---|---|
| G(1,4-sulfonyl•, benzylic) − G(1,2-sulfonyl•), common ref Ph-allyl• + SO2 (both are weakly-bound complexes, §4.3) | **−2.59 / −1.98** |
| G(1,4 product, Z-styrenyl min) − G(1,2 product), common overall ref | n/a / **−2.47** |
| ΔG(D, 1,4 capture) | +10.58 / +2.43 |
| ΔG(D, 1,2 capture) | +13.17 / +4.41 |

So for the phenyl system, **the computed thermodynamic preference remains 1,4** (benzylic sulfonyl complex and 1,4 product both lower), yet the experiment gives 74% of the **1,2** product. The reversal therefore cannot be thermodynamic; it must be **kinetic control at the SO2-capture/drain stage** — now supported by located capture transition states (§4.3):

1. **Spin/steric accessibility:** in the dominant *anti* Ph-allyl radical, the benzylic terminus (C1' = the Ph-bearing carbon) is shielded by the phenyl ring and carries delocalized spin; SO2 capture at the less hindered internal CH terminus (giving the 1,2 skeleton) is sterically favored even though the resulting complex is ~2–2.6 kcal/mol less stable. Capture at the benzylic carbon would also destroy styryl conjugation in the TS. The located TSs confirm this: the 1,2-capture TS lies **0.60 kcal/mol below** the 1,4-capture TS on the common anti-Ph-allyl+SO2 reference (§4.3).
2. **Reversibility asymmetry:** D is endergonic for both branches (+2.4 vs +4.4 r2SCAN). The *less stable* 1,2 complex reverts faster; but if its downstream reduction/SNAr drain is faster (less hindered secondary sulfonyl vs a congested benzylic neopentyl-like sulfone-forming SNAr), Curtin–Hammett delivers the 1,2 product. The 40 W flux in DMF accelerates the SET drain (E), pushing the system further into kinetic control — consistent with, though not proof of, the conditions dependence.
3. **E geometry at PhCH=CH is preserved automatically:** the anti Ph-allyl radical is **6.03 kcal/mol below syn** (composite; common ref), and its anti→syn rotation TS (`ts_rot_phrad12`, −62.5 cm⁻¹, connectivity **verified by IRC + downhill optimizations on both sides**, `research/irc_rot_phrad12_verified.json`) sits **11.65 kcal/mol above anti** (ΔG‡ r2SCAN; ΔE 10.33 composite) but only 5.61 above syn. The styryl unit thus stays E from the (E)-diene through the product — no isomerization is needed or likely, unlike the butadiene case where the *product-defining* alkene is the isomerizable allyl bond. In the phenyl 1,2 product the PhCH=CH bond is never part of the allyl radical (it is the spectator styryl bond), which is exactly why its E geometry survives.
4. The (E)- and (Z)-Ph-diene starting materials are essentially degenerate (ΔG = +0.007 composite / +0.009 r2SCAN kcal/mol), so the E-selectivity of the product is inherited from the specified (E)-substrate plus the anti-radical preference, not from diene thermodynamics.

**Quantified reversal (the deliverable):** on common references, the 1,2-minus-1,4 product gap changes from **+1.99 kcal/mol (butadiene, composite; +2.13 r2SCAN, CPCM-DMSO)** to **−2.47 kcal/mol (phenyl, r2SCAN, CPCM-DMF)** — i.e. thermodynamics *does not* reverse; and the addition-regiochemistry gap changes from ~0 (symmetric butadiene termini) to **−8.05 kcal/mol favoring C1 attack** for the phenyl diene. The observed 1,2 outcome is therefore attributed to (a) the strongly biased C1 addition fixing the skeleton and (b) kinetic control of the reversible SO2 capture — now *computed*: the phenyl 1,2-capture TS is 0.60 kcal/mol below the 1,4 TS (Eyring ≈ 2.7:1 at 303 K, §4.3) — under different solvent/base/flux conditions. The phenyl 1,2-product composite is now available (overall ΔG +2.79 composite / +11.60 r2SCAN kcal/mol); the phenyl 1,4-product DLPNO refinement is still running (44-atom job; the 4-core attempt hit the 24 h walltime at triples ~80%, an 8×12 GB retry was OOM-killed at the 100 GB process-group limit, and the current attempt runs 8×6 GB within a 140 GB envelope — same geometry/method throughout), so the 1,4 product comparison uses the level-consistent r2SCAN value.

### 4.3 Located phenyl SO2-capture transition states and the weakly-bound-complex finding (resume session)

Both phenyl capture saddles were located (OptTS+Freq, CPCM-DMF, single imaginary mode) and IRC/downhill-verified with the same geometric audit as the butadiene system:

| Quantity | composite / r2SCAN (kcal/mol) |
|---|---|
| ΔG‡(1,2-capture TS from anti Ph-allyl + SO2) | **10.24 / 7.69** (ΔE_elec composite −1.86) |
| ΔG‡(1,4-capture TS from same reference) | n/a (SP running) / **8.28** |
| G(1,2 TS) − G(1,4 TS), common reference | r2SCAN: **−0.60** → Eyring k12/k14 ≈ **2.7** at 303.15 K |
| "SO2-release" barrier from canonical 1,2 complex | −2.93 / +3.28 (composite negative ⇒ the canonical 1,2 complex minimum lies above the TS at composite level and is not a protected intermediate; at r2SCAN it is a shallow 3.3 kcal/mol well) |

**Computed kinetic 1,2 preference.** On the common anti-Ph-allyl+SO2 reference the 1,2-capture TS lies 0.60 kcal/mol (r2SCAN G) below the 1,4 TS, giving a capture-branch ratio ≈ 2.7:1 favoring 1,2 at 303 K. The sign and order of magnitude match the observed 74% 1,2 (≈ 3:1 over all other products); the magnitude is within the ~±1 kcal/mol level-agreement uncertainty, so this is a consistency-level quantitative statement, not a precise prediction. Both TSs are *conformational* saddles on their respective encounter-complex surfaces (both IRC sides stay on the same branch), so each absolute barrier is an upper bound on association; their **difference** on the shared separated reference is nevertheless a meaningful branch-selectivity estimate.

**Structural revision — phenyl "sulfonyl radicals" are weakly-bound complexes.** The geometric audit shows that *all* phenyl allyl–SO2 minima (canonical and IRC endpoints) have S–C distances of **2.62–2.89 Å**, versus 1.96–2.01 Å for the bonded butadiene sulfonyl radicals. At r2SCAN-3c/CPCM(DMF) the phenyl D-step therefore forms a shallow **encounter complex**, not a covalent S–C bond; the benzylic/allylic spin delocalization plus steric shielding apparently prevent a bonded radical minimum. The covalent S–C bond of the isolated sulfone most plausibly forms **after reduction (step E)**, when the sulfonyl anion attacks the allyl/benzylic carbon (radical–polar crossover), or during the SNAr sequence. Consequences: (i) the phenyl D-step thermochemistry (+2.4/+4.4 kcal/mol) describes complex formation and is a *lower bound* on the cost of reaching a bonded sulfonyl; (ii) the 1,2/1,4 branch decision is made at the complex/TS stage and can be locked in by the fast SET drain at 40 W before any bonded radical forms; (iii) this is a model-level finding (r2SCAN-3c geometries) — a bonded phenyl sulfonyl minimum might exist at other levels or with explicit solvent, and was not found here despite downhill optimizations from both TS sides.

**Not established:** no absolute configuration at the S-bearing stereocenter is inferred (none was measured); no SNAr TS was located for either system; the E-styrenyl phenyl-1,4 product minimum was not found (rotated guesses wandered to broken structures and were discarded) — the 1,4 comparison uses the located Z-styrenyl minimum, which if anything *understates* the 1,4 stability, strengthening the kinetic-control conclusion.

---

## 5. Limitations (summary)

1. **F-step surrogate:** radical coupling instead of full anionic SNAr surface; no Meisenheimer intermediate or SNAr TS. Overall ΔG uses true endpoints (sulfinate/diene/ester → sulfone/F−) so the surrogate affects only the step decomposition, not the net balance.
2. **Solvation/standard states:** CPCM only; 1 atm ideal-gas thermal corrections; F− (and sulfinate) solvation free energies carry several-kcal/mol uncertainty — the sign disagreement of the small overall ΔG between levels (−4.4 vs +4.3) reflects this. Selectivity *differences* are same-charge comparisons and much more reliable (~±1 kcal/mol level agreement).
3. **Kinetics — partially computed (resume session).** Located and IRC-verified: the true allyl E/Z saddle (ΔG‡ 15.17 composite from Z, k ≈ 73 s⁻¹) and four SO2-capture TSs. Caveats: the butadiene 1,4-capture TS and both phenyl capture TSs are *conformational* saddles on their product/complex surfaces, so their absolute association barriers are **upper bounds**; the butadiene 1,2-approach TS leaks to bound 1,4 (S migration), so TS-energy ratios alone do not give the butadiene product branching. Still not located: butadiene CHF2-addition TS, SNAr TSs (both systems), and the phenyl 1,4-capture composite refinement (SP running). The phenyl 1,2-vs-1,4 TS gap (−0.60 kcal/mol r2SCAN) is a common-reference difference and is the quantitative kinetic statement; the ~2.7:1 Eyring ratio carries the ~±1 kcal/mol level uncertainty.
4. **Conditions not controlled:** phenyl vs butadiene experiments differ in solvent, base and light power; ZnCl2 and Na2CO3 absent from the model; photon-driven photostationary state not simulated. Literature 4CzIPN potentials used only for feasibility ordering, with an uncertain absolute-scale offset.
5. **Missing species / pending refinements:** E-styrenyl phenyl-1,4 minimum not located; phenyl 1,4-product DLPNO single point still running (4-core attempt timed out at 24 h with triples ~80%; 8×12 GB retry OOM-killed at the 100 GB process-group limit; current attempt 8×6 GB @140 GB, same geometry/method); phenyl 1,4-capture TS DLPNO single point running; step E sulfonyl-radical reduction potential not computed. Phenyl 1,2-product composite IS available (overall +2.79 kcal/mol).
6. **Model chemistry:** r2SCAN-3c geometries/Hessians with DLPNO-CCSD(T)/def2-TZVPP(TightPNO) single points; no explicit conformer search beyond the located minima (flexible sulfone chains may have lower conformers; both branches treated alike). The weakly-bound phenyl allyl–SO2 complexes (S–C ≈ 2.7 Å) are a *model-level* structural finding: no bonded phenyl sulfonyl-radical minimum was found at r2SCAN-3c/CPCM(DMF) despite downhill searches from both capture TSs; other levels or explicit solvent might stabilize a bonded form.

## 6. Reproducibility notes

- Software: ORCA 6.1.1 (all electronic structure); managed Python analysis programs (runtime `core`) for parsing, merging, and thermochemistry — every number in this report is produced by a recorded managed job.
- Full job audit trail incl. infrastructure incidents: `research/job_registry_v6.json` (and v1–v5), the final-session addendum `research/job_registry_v7_final.json`, and the resume-session registries `research/job_registry_v8_resume.json` / `research/job_registry_v9_resume.json`. Notable incidents, all resolved or explicitly pending: (i) shared-filesystem **disk-quota exhaustion** killed queued jobs; scratch cleaned and all affected calculations **retried under new submission keys**; (ii) two corrupted analytic Hessians (cis-1,4 product, sul14_ph) repaired by **NumFreq** re-runs; (iii) 44-atom phenyl-sulfone DLPNO jobs OOM-killed at 6×10 GB, re-run at 4×12 GB; (iv) an initial **aryl-radical model was the wrong species (C9)** — replaced by the true C8H3F4O2 σ-radical built from the optimized ester; (v) **E/Z builder labels were swapped** relative to geometry — corrected by explicit dihedral audit (`research/ez_label_correction.json`); (vi) `ts_rot_rad14` initially misassigned as the E/Z saddle — **re-identified by IRC + motion analysis** as the terminal-CH2 twist, and the true E/Z saddle subsequently located and IRC-verified (resume); (vii) a **mixed-level composite** (fluoride at r2SCAN-3c while all other species at DLPNO) shifted overall energies by ~68 kcal/mol — detected by level-consistency gating in the analyzer and fixed with new fluoride DLPNO-CCSD(T) single points (`research/sp_manifest_v8.json`); the corrected overall E-1,4 composite is **−4.37 kcal/mol**; (viii) the old calendar deadline cancelled the two phenyl-product DLPNO SPs — resubmitted under new keys after recovery; the 1,2-product SP completed (E(CCSD(T)) = −2027.732174650 Eh, overall_ph_12 composite **+2.79 kcal/mol**, analysis `job_05c85e774f2d46269490d9409b4f32e9`), while the 1,4-product SP hit the 24 h walltime at triples ~80%, was resubmitted at 8×12 GB (`job_79da09cc...`, OOM-killed at the 100 GB process-group limit during PNO integral batches), and is now running at 8×6 GB within a 140 GB envelope (`job_dd5b95ec14af48f58a8a85c78312ccb2`, same geometry/method); (ix) IRC "both-direction" decks aborted in GUESS for the 1,2-bd TS — split into forward/backward-only decks with robust SCF (CNVZerner/CNVSOSCF), all converged; two transient SHARK Startup aborts handled by retry (new key) or by using the near-converged IRC endpoint for the downhill optimization; (x) an initial endpoint mislabeling in the connectivity notes was caught and corrected by a **managed geometric audit** of all 14 endpoint structures (`job_4368d572beef402a8535ae8be4cc55e4`).
- Key artifacts: final thermochemistry `outputs/execution_jobs/job_05c85e774f2d46269490d9409b4f32e9/outputs/thermo_analysis_v9b.json` (supersedes `job_f06600273f8f4b1882c5f76aaaf19e83/outputs/thermo_analysis_v5b.json`, identical except phenyl 1,2-product composite filled); kinetics `outputs/execution_jobs/job_4824c5f1e09845a6ac7c7497f45632c0/outputs/kinetics_v6c.json` (and v6a `job_36307e7cf0ae4e039c411154826e25b7`); merged species table `outputs/execution_jobs/job_12ca82e2f20c44baa68bbfab8be8ee7d/outputs/stage1_merged_v4.json`; SP manifests `research/sp_manifest_v8.json`, `research/sp_manifest_v9.json`; TS connectivity `research/ts_connectivity_v6.json` + endpoint audit `outputs/execution_jobs/job_4368d572beef402a8535ae8be4cc55e4/outputs/endpoint_check_v6.json`; IRC/TS evidence `research/irc_rot_phrad12_verified.json`, `outputs/execution_jobs/job_7a5680c4f31e4b11ba5b3ee6ace8b0d9/outputs/irc_rot_rad14_check_v3.json`, `outputs/execution_jobs/job_545a6100536b4e6986a2ca8693beb7f3/outputs/ts_rot_rad14_motion.json`; E/Z scan `outputs/execution_jobs/job_f05b77085c1f418cb761a741c92fe16b/outputs/scan_rad14_chain_v2.json`; analyzer/merger/audit source `code/analyze_thermo_v5.py`, `code/analyze_thermo_v9.py`, `code/analyze_kinetics_v6.py`, `code/check_endpoints_v6.py`, `code/merge_stage1_v4.py`; new TS/IRC/downhill decks `outputs/decks12/`.
