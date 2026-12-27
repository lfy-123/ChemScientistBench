# Catalytic account of C_A: H2 hydrogenation of phenyl(trimethylsilyl)methanone

**Paper-reproduction study, method-guided route.** All energies below are the
low tier of the authorized two-tier model: B3LYP-D3BJ/def2-SVP, gas phase,
frequencies and thermochemistry at T = 353.15 K (the experimental 80 °C),
G = E(SCF) + Gcorr. The high tier (B3LYP-D3BJ/def2-TZVP SMD(toluene) single
points on these geometries, combined as
G_i(1M) = E_i,high,SMD + Gcorr_i,low,gas(T)) was prepared but could not be
executed inside the research budget after two infrastructure interruptions;
this is the single largest limitation of the present numbers.

## 1. How H2 hydrogenates the acylsilane — the chemical account

The catalyst C_A is the neutral singlet tricarbonyl cyclopentadienone–iron
complex with two (S)-pyrrolidine-sulfonamide arms bearing 4-phenylphenyl
groups and the fused C3–(CH2)4–C4 bridge. With the substrate
Ph–C(=O)–Si(CH3)3 (an *acylsilane*: the carbonyl carbon bonds Si directly),
the cycle runs as follows; every intermediate named below was built explicitly
and the key ones verified as true minima (zero imaginary frequencies) at the
low level.

1. **Activation (CO removal).** Me3NO oxidizes one terminal CO of A0. The
   located saddle point shows the expected atom mapping: the transferring
   oxygen sits 2.395 Å from the most exposed carbonyl carbon, that C–O bond is
   elongated 1.156 → 1.262 Å, the Fe–C bond weakens 1.76 → 1.94 Å, and the
   Me3NO N–O bond is broken (2.728 Å). Chemically this is oxygen transfer:
   CO leaves as CO2 and Me3N is released, which makes CO removal irreversible
   and generates the 16-electron dicarbonyl **A1**. *Caveat:* the barrier of
   this saddle (+56.2 kcal/mol electronic, +76.1 kcal/mol free energy versus
   separated A0 + Me3NO) is implausibly high for this facile reaction, so the
   true minimum-energy activation path was **not** captured (see §2).
2. **H2 cleavage.** H2 binds side-on at the open site of A1 (complex **A2**).
   The singlet surface is the ground state (triplet +16.4 kcal/mol). Cleavage
   of the H–H bond is cooperative: one H goes to Fe (hydride), the other to the
   ring cyclopentadienone oxygen (O–H), giving the hydride–hydroxo species
   **A3**. This step is computed exergonic by 19.9 kcal/mol (free energy) from
   A2_s. For A3 the singlet/triplet gap collapses to ~0.1 kcal/mol
   (electronic), so the iron center is on the edge of a spin crossover here.
3. **Substrate binding.** The acylsilane is held in the chiral cleft by an
   O–H···O=C hydrogen bond to the ring hydroxyl (H···O ≈ 1.75 Å in adduct
   **A4a**), with the carbonyl carbon pre-aligned toward the Fe–H hydride. Two
   diastereomeric adducts exist (face A → (S) product; face B → (R) product);
   the face-B arrangement is the more crowded (closest non-bonded contact
   2.18 Å versus 2.69 Å).
4. **Delivery (enantiodetermining).** Hydride transfers from Fe–H to the
   carbonyl carbon while the ring O–H proton transfers to the carbonyl oxygen —
   a concerted outer-sphere delivery through both substrate faces. The two
   diastereomeric transition states (TS_A → (S), TS_B → (R)) set the er. These
   transition states were **not** obtained (see §2).
5. **Release/return.** The product complex **A5** (A1 + Ph–CH(OH)–SiMe3
   hydrogen-bonded to the ring oxygen) dissociates to free alcohol and
   regenerates A1; Me3NO must then remove the recaptured CO every turnover
   (4 mol % Me3NO versus 2 mol % catalyst in the experimental conditions).
   Product-complex optimizations did not converge before the budget expired,
   so release energetics are not quantified.

**Product structures and CIP assignment.** The product is
Ph–CH(OH)–Si(CH3)3; at the carbinol carbon the CIP priority is
Si (Z=14) > O (Z=8) > phenyl-C (Z=6) > H (Z=1). Both enantiomers were built
explicitly and optimized: **(S)-1-phenyl-1-(trimethylsilyl)methanol** and
**(R)-1-phenyl-1-(trimethylsilyl)methanol**; as required they are isoenergetic
(G = −754.912331 and −754.912322 Eh).

## 2. The conditional turnover bottleneck

What can and cannot be said from the completed calculations:

- **Verified:** all cycle minima (A0, A2_s/t, A3_s/t, A4a) are true minima, and
  the H2-cleavage step is strongly downhill once H2 is bound (A2_s → A3_s,
  −19.9 kcal/mol free energy). Nothing in the computed thermodynamics blocks
  the cycle once H2 is activated.
- **Unresolved — activation:** the only frequency-verified saddle for Me3NO
  attack (1 imaginary mode, −131.6 cm⁻¹) carries an implausibly high barrier,
  i.e. the *true* CO-removal barrier was not found. The xTB-guessed attack
  geometry evidently landed in the wrong region of the surface.
- **Unresolved — H2 cleavage TS:** the opt=(ts,calcfc) run from the
  clearance-screened H2 guess progressed ~94 steps before an infrastructure
  cancellation; a checkpoint restart failed with a Gaussian link error.
- **Unresolved — delivery TS:** Opt=QST2 failed on a Gaussian parser quirk;
  the repaired modredundant relaxed scans of the Fe–H···C(carbonyl) distance
  (both faces, 17 × 0.20 Å) ran productively (187/193 SCF cycles, energies
  descending from −5112.086 toward −5112.120 Eh as the carbonyl approaches the
  hydride) but were cancelled before completion. No delivery TS was refined.
- **Consequence:** the rate-limiting step cannot be assigned from this study.
  Mechanistically, the outer-sphere delivery step (C–H and O–H formation with
  Fe–H and O–H cleavage) is the natural bottleneck candidate and the step that
  must also deliver the 1.27 kcal/mol selectivity, but that remains a
  hypothesis here, not a computed result.

## 3. The alcohol-formation preference

The experimental observation for C_A is 87% yield and an **86:14 er**. At
353.15 K, 86:14 corresponds to a transition-state free-energy difference of
ΔΔG‡ = RT ln(86/14) = **1.27 kcal/mol** — a very small energy difference that
the delivery TSs must reproduce. The two enantiomeric alcohols are computed
degenerate (as they must be), so the preference is entirely kinetic, set by the
two diastereomeric delivery TSs. **The sign of the preference could not be
predicted**: neither TS was refined. As a qualitative (unverified) indication,
the face that leads to the (S)-alcohol has the less crowded adduct (2.69 Å
versus 2.18 Å closest contact), which would favor the (S)-silyl alcohol, but
this must not be taken as a computed prediction.

## 4. How catalyst organization controls enantiodiscrimination

The verified structures show the organization principle: the (S,S) scaffold
fixes the two sulfonamide arms so that their 4-phenylphenyl groups form the
walls of a chiral cleft above the Fe–H/ring-O-H cooperative unit. The substrate
is anchored by the ring O–H···O=C hydrogen bond and pre-aligned for
outer-sphere delivery; flipping the carbonyl by 180° (A4a_B) produces the
diastereomeric arrangement in which the substrate clashes more with the aryl
walls. Enantiodiscrimination is therefore the free-energy difference between
the two cleft-aligned delivery geometries — the catalyst converts a 1.3
kcal/mol steric/H-bonding difference into an 86:14 product ratio. The
quantitative evaluation of that difference is the missing piece of this study.

## Key numbers (low tier, gas, 353.15 K)

| Species | E(SCF) / Eh | G / Eh | Notes |
|---|---|---|---|
| A0 (tricarbonyl) | −4470.276632 | −4469.630882 | minimum |
| A2 (η²-H₂), singlet | −4358.135289 | −4357.473561 | minimum |
| A2, triplet | −4358.100286 | −4357.447412 | +16.4 kcal/mol vs singlet |
| A3 (Fe-H/O-H), singlet | −4358.169612 | −4357.505220 | minimum |
| A3, triplet | −4358.169801 | −4357.509293 | near-degenerate (−0.1 kcal/mol E) |
| A4a adduct (face A) | −5112.120311 | −5111.273848 | minimum |
| ts_act (CO removal) | −4719.631301 | −4718.864298 | 1 imag (−131.6 cm⁻¹) |
| substrate | −753.884101 | −753.725702 | minimum |
| (S)/(R)-alcohol | −755.094073 | −754.912331/−754.912322 | enantiomers |
| H₂ / Me₃NO / Me₃N / CO / CO₂ | — | −1.178321 / −249.354666 / −174.273827 / −113.243944 / −188.458930 | references |

Useful constants at 353.15 K: RT = 0.7018 kcal/mol; RT ln 30 = 2.39 kcal/mol
(H₂ standard-state correction at 30 atm, not yet applied to any cycle number).

## What remains open

1. Re-locate the Me3NO-assisted CO-removal TS from a tight Me3NO···CO
   precomplex (the current saddle is verified but chemically unassigned).
2. Complete the H2-cleavage TS optimization (deck:
   `outputs/execution_jobs/job_b8b408ac962347358faf15b0c8607d95/outputs/g16_decks2/ts_h2.com`).
3. Complete the two delivery scans, refine the scan maxima with
   opt=(ts,calcfc)+freq, and compare ΔΔG‡ against the 1.27 kcal/mol target.
4. Converge both product complexes and compute G(A1) (its frequency job is
   still pending) to close the release/return step.
5. Run the 16 prepared ORCA def2-TZVP/SMD(toluene) single points
   (`code/make_orca_sp.py`) and re-evaluate all energetics with the route
   formula, including the 30 atm H2 correction.
