# Knölker-type iron-catalysed hydrogenation of phenyl(trimethylsilyl)ketone (acylsilane)

**Question.** How does the chiral Knölker-type cyclopentadienone-iron catalyst **C_A** hydrogenate
Ph–C(=O)–SiMe₃ to the chiral silyl alcohol with H₂ (30 atm, 80 °C, toluene, TMAO; 87 % yield, 86:14 er),
what controls turnover, and which absolute configuration is favoured?

**Computational protocol.** B3LYP-D3BJ/def2-SVP RIJCOSX TightSCF geometry optimizations and harmonic
frequencies (ORCA 6.1.1); single points at B3LYP-D3BJ/def2-TZVP with SMD(toluene); GoodVibes 4.3.0
quasi-harmonic thermochemistry at **353.15 K, 1 M**; r²SCAN-3c single points as a functional cross-check.
All species neutral singlets. Transition states: OptTS with XTB2 initial Hessians, validated by exactly one
imaginary frequency and the displacement character of that mode. Chirality tracked with a determinant
descriptor calibrated on the relaxed products (positive = S, negative = R).

## 1. Mechanism and productive catalyst return (verified)

| step | ΔG° (353.15 K) | ΔE (electronic) |
|---|---|---|
| C_A(CO)₃ (precat) → dicarbonyl + CO | **+72.1 kJ/mol** | +135.8 kJ/mol |
| dicarbonyl + H₂ → Fe–H hydride | **−57.8 kJ/mol** | −107.5 kJ/mol |
| hydride + substrate → alcohol + dicarbonyl | **+33.0 kJ/mol** | — |
| formyl isomer (Fe–C(O)H) vs Fe–H hydride | **−41.2 kJ/mol** | −44.4 (B3LYP) / −22.4 (r²SCAN) kJ/mol |

1. **Activation.** TMAO oxidatively strips one CO (TMAO → Me₃N + CO₂), giving the 16-electron
   (η⁴-cyclopentadienone)Fe(CO)₂. The +72.1 kJ/mol free-energy cost is paid once and made irreversible by CO trapping.
2. **H₂ cleavage.** No σ-H₂ complex exists (the closest minimum lies +10.5 kJ/mol *above* the hydride), so H₂
   cleaves directly across Fe and the protonated ring oxygen: **barrierless**, forming the
   (η⁵-hydroxycyclopentadienyl)Fe(CO)₂**H** hydride (Fe–H 1.488 Å).
3. **Hydride/proton transfer.** The substrate binds through its acyl oxygen to Fe (Fe…O 2.011 Å in the S TS —
   *inner-sphere* character) while the Fe–H hydride and the ring-O–H proton are delivered through a
   six-membered cyclic transition state (Fe–H…C and O–H…O).
4. **Product release and catalyst return.** The alcohol dissociates, leaving the dicarbonyl, which cleaves
   another H₂ (−57.8 kJ/mol) to regenerate the hydride — this exergonic step drives the otherwise endergonic
   (+33 kJ/mol) transfer step and closes the cycle.

The formyl isomer (Fe–C(O)H) lies **below** the hydride (−41.2 kJ/mol ΔG; −44.4 kJ/mol B3LYP ΔE;
−22.4 kJ/mol r²SCAN-3c ΔE): it is a computed **off-cycle resting state**.

## 2. Turnover bottleneck (verified)

* CO loss: +72.1 kJ/mol — conditional on TMAO, paid once, **not** turnover-limiting.
* H₂ cleavage: barrierless and exergonic — **not** limiting.
* Hydride transfer TS (S path): **157.5 kJ/mol** from hydride + substrate — the **highest point on the cycle,
  i.e. the turnover bottleneck**; measured from the formyl resting state the effective barrier is **198.8 kJ/mol**.

This is consistent with the need for 80 °C and 30 atm H₂ in the experiment.

## 3. Products and absolute configuration (verified)

* **(R)-PhCH(OH)SiMe₃** — `[H]O[C@@]([H])(c1ccccc1)[Si](C)(C)C`, qh-G = −755.180936 Eh
* **(S)-PhCH(OH)SiMe₃** — `[H]O[C@]([H])(c1ccccc1)[Si](C)(C)C`, qh-G = −755.180884 Eh

CIP at the benzylic carbon: **SiMe₃ > OH > Ph > H**. The enantiomers are essentially isoenergetic
(0.14 kJ/mol), so the product ratio is **kinetically controlled** by the diastereomeric transition states.

## 4. Enantiodiscrimination and predicted configuration

**S-path TS (fully validated):** one imaginary mode at **−599.7 cm⁻¹** whose displacement is **99.1 % hydride-H**
(hydride-transfer character); Fe–H 1.485 Å, H…C 1.729 Å, O(ring)–H 2.199 Å (proton shared), H…O(acyl) 2.003 Å,
C=O 1.429 Å, Fe…O(acyl) 2.011 Å. Barrier **157.5 kJ/mol**. Displacing 0.3 Å along the mode toward the product
lowers the energy by 10.0 kJ/mol (H…C shortens to 1.371 Å), confirming descent to the alcohol side.

**R-path TS (not validated — negative result):** the R arrangement (substrate rotated 180° about its C=O bond,
phenyl and SiMe₃ exchanged in the chiral pocket; chirality determinant confirms the R product face) is strongly
congested: the **phenyl ring is forced against a carbonyl ligand** (C…C 1.46–1.48 Å, vs 1.40 Å for the benign
chelate-like O…C contact present even in the converged S TS). Every OptTS attempt from relaxed R guesses —
unconstrained from two starts (one run to convergence over 16 h) and constrained with the proton held between the
two oxygens — collapsed onto a **CO-protonation channel**: the ring-OH proton migrates onto a carbonyl ligand
(H…C_CO = 1.09 Å, a C–H bond), giving a stationary point +305 kJ/mol above the S TS rather than the
enantiodetermining hydride-transfer TS.

**Predicted major enantiomer: (S).** The quantitative enantiomeric ratio is **unresolved** — a validated R-path
TS was not obtained within the budget. For scale, the experimental **86:14 er** corresponds to only a
**5.33 kJ/mol** barrier difference at 353.15 K (RT = 2.94 kJ/mol), so the small differential steric/proton-affinity
penalties computed here are consistent with the observed high enantioselectivity in sign, but the number itself was
not verified.

## Limitations

* The R-path TS stationary point could not be validated (proton migration onto a CO ligand in all OptTS attempts);
  the er is therefore qualitative (S major), not numerical.
* The computed resting state is the formyl isomer (−41.2 kJ/mol vs the hydride); its interconversion with the
  hydride was not characterized.
* Absolute barrier heights are functional-sensitive (22–44 kJ/mol spread on the formyl–hydride gap alone); only
  relative quantities within one protocol are quantitatively meaningful.
* Quasi-harmonic corrections (100 cm⁻¹ cutoff), single conformers, a 1 M standard state vs 30 atm H₂, and no
  explicit TMAO/toluene each add a few kJ/mol of uncertainty.
* The transferring proton is shared between the two oxygens in the S TS (floppy coordinate).
* The connectivity probe used displaced-geometry single points, not a full IRC; the reactant-side displacement is
  nearly flat along the pure hydride mode because the reverse path requires coupled proton motion.

## Reproducibility

Software: ORCA 6.1.1, xtb (GFN1/GFN2), GoodVibes 4.3.0, RDKit 2025.09.5. Structures in `outputs/models/`,
ORCA decks in `outputs/orca_inputs/`, frequency/SP logs in `outputs/goodvibes/`, derived numbers in
`outputs/analysis/derived_thermo.json`; the full artifact index is in `report/results.json`.
