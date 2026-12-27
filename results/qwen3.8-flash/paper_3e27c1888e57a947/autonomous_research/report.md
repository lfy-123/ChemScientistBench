# Mechanism and selectivity of the metal-free photoredox difluoroalkenylsulfonylation of butadienes

**System.** Visible-light (blue LEDs) three-component coupling of a 1,3-diene, sodium
2,2-difluoro-2-sulfinylacetate surrogate NaSO2CHF2 (source of •CF2H after desulfonylation),
methyl pentafluorobenzoate (C6F5CO2Me, radical acceptor/electrophile), 1.5 mol% 4CzIPN,
1 equiv ZnCl2, 2 equiv Na2CO3, dry DMSO/THF, 30 °C.

* Buta-1,3-diene → methyl (E)-4-[(5,5-difluoropent-2-en-1-yl)sulfonyl]-2,3,5,6-tetrafluorobenzoate,
  **E 74% / Z 7%, no 1,2-product**.
* 1-Phenylbuta-1,3-diene (dry DMF, 40 W, no carbonate) → **preferential 1,2 addition (74%)**.

**Computational model.** Gaussian 16 Rev. C.01, M06-2X/6-31+G(d), UHF for open-shell
doublets (Mulliken charges/spins via `Pop=(MK,Spin)`; NPA crashes this build), SMD implicit
solvation (DMSO for the butadiene manifold, DMF for the phenyl manifold), T = 303.15 K,
`Int=UltraFine`. Minima: Opt+Freq with 0 imaginary frequencies; TSs:
`Opt=(TS,CalcFC,NoEigenTest)`+Freq with exactly one imaginary frequency plus visual mode
inspection. All numerical work was executed as managed MCP native/analysis jobs
(~100 g16 jobs + 10 parser/assembler programs, ≈460 CPU-hours; per-job records at
`outputs/execution_jobs/<job_id>/`). Energy differences in kcal/mol (1 a.u. = 627.5095 kcal/mol).
Master energy bookkeeping: `research/energy_table.json`, `research/energy_summary.txt`;
all job ids with submission keys: `research/submission_registry.json`.

---

## 1. The connected mechanism (bond changes and driving forces)

```
(1) initiation/propagation-SET   4CzIPN*+ (hv, blue LEDs) oxidizes CF2HSO2−  →  CF2HSO2•   (SET, not computed)
(2) β-desulfonylation            CF2HSO2•  →[TS ~10–11.5]*  CF2H• + SO2
(3) difluoromethylation          CF2H• + CH2=CH–CH=CH2 →[TS 9.5]* E-allyl• (CF2H–CH2–CH=CH–CH2•)
(4) chain transfer / SO2 trap    E-allyl• + SO2 →[TS ≈6]* CF2H–CH2–CH=CH–CH2–SO2•   (net 1,4; allyl C attacks S of SO2)
                                 (C2 trapping → secondary sulfonyl• → 1,2 sulfone route, +1.0 kcal/mol)
(5) Giese-type/Wheland addition  sulfonyl• + C6F5CO2Me →[TS 29.8]* σ-radical (ipso-F, para to CO2Me)
(6) SET reduction                σ-radical• + e− (4CzIPN•− / chain) → σ-anion        (SET energy not computable at this level; anion geometry converged)
(7) rearomatization              σ-anion → product + F−           ΔG = −18.0 kcal/mol
(8) fluoride sink                ZnCl2 + F− → [ZnCl2F]−           ΔG = −18.3 kcal/mol
```

Bond-by-bond: step (2) cleaves the S–C bond of the sulfonyl radical (scan from 1.92 Å:
+10.0 kcal/mol at 3.12 Å, plateau; failed direct TS plateaued at 11.1–11.5 kcal/mol;
fragmentation is +13.4 kcal/mol electronically but **ΔG = −0.6 kcal/mol** at 303 K in DMSO —
entropy makes it thermoneutral-to-slightly-exergonic and therefore reversible, held in check
by rapid capture of CF2H•). Step (3) forms the new C–C bond (imaginary mode −401 cm⁻¹
along the CF2H–C(diene) coordinate) while shifting the diene π-system to the allyl radical;
strongly exergonic (−34.1 kcal/mol). Step (4) forms the C–S bond (modes −60/−25 cm⁻¹ with
S attacking the allyl terminus); sulfonyl radicals sit only +2.5…+6.7 kcal/mol above
allyl•+SO2 (trapping reversible; re-establishes the SO2 chain carrier). Step (5) forms the
C(ring)–S(=O) bond at the ipso-para carbon (mode −342 cm⁻¹) and dearomatizes the ring;
endergonic by +27.6 kcal/mol, i.e. reversible until (6)–(8) commit. Steps (7)+(8) release
F⁻ (rearomatization) and lock it as [ZnCl2F]⁻ — together ~36 kcal/mol of downhill driving
force that makes the tail of the chain effectively irreversible; this is the computed role
of ZnCl2 (and explains why omitting carbonate/Zn chemistry changes outcomes: F⁻ management).

**Model limits for §1:** the photo-SET events (4CzIPN*+/•− vs sulfinate and σ-radical redox
potentials) were not quantified — implicit-solvation absolute single-electron energetics are
unreliable at this level; they enter as literature-consistent bookkeeping. Free F⁻
solvation in SMD is likewise a known weak point, so the two −18 kcal/mol figures are
*qualitative driving forces*. [ZnCl2F]⁻ retains one very low imaginary mode (−21 cm⁻¹;
flat DMF-scale anion PES) and is treated as a near-minimum.

## 2. 1,4 vs 1,2 selectivity (butadiene): computed free energies and physical origin

Both channels share the same allyl radical + SO2; the difference is *which terminus traps SO2*
(C4 = net 1,4; C2 = net 1,2).

| quantity (kcal/mol, G at 303.15 K, SMD/DMSO) | 1,4 (C4 trap) | 1,2 (C2 trap) |
|---|---|---|
| barrier ΔG‡ from (allyl• + SO2) | 6.09 (Z-allyl, located TS) / ≤6.1 (E-allyl, scan-bounded) | 7.10 (E-allyl, located TS) |
| sulfonyl adduct stability ΔG vs (allyl• + SO2) | +2.49 (E) / +3.82 (Z) | +6.69 |
| final product stability ΔG | 0.00 (E, reference) | +4.14 |

* **Kinetics:** the located 1,2 trapping TS is 1.01 kcal/mol above the terminal-trapping
  barrier (k1,4/k1,2 ≈ 5:1 at 303 K). The dedicated 1,4-E TS could not be located (4 restarts;
  final one exceeded the job memory ceiling — exit 241); a relaxed scan of the forming C7–S8
  bond shows only a 1.8 kcal/mol corrugation between 2.55–3.99 Å, so the 1,4-E barrier is
  *bounded from above* by the analogous 1,4-Z value — a conservative proxy stated in
  `results.json` (evidence `ev_trapping`).
* **Thermodynamics amplification:** because trapping is only mildly exergonic/endogenetic
  (+2.5…+6.7 above dissociation edge) the adducts equilibrate back through (4)⇄allyl+SO2
  until arene addition (5)–(8) commits; under such Curtin–Hammett-like partitioning the
  kinetic edge is felt and the 1,2 sulfone remains 4.14 kcal/mol higher in G even in the
  product manifold. Together these give "1,4 exclusively" at the observed 74% conversion.
* **Physical origin.** (i) Radical-coefficient/steric argument: in the primary vs secondary
  allyl terminus the terminal CH2 carries the larger singly-occupied coefficient (MK spin
  densities localize on the CH2 ends) and suffers no substituent crowding on S-attack; the
  secondary C2 position is a σ-busy site, raising the forming-C–S TS by ~1 kcal/mol.
  (ii) Product relief: the 1,2 adduct forces CF2H–CH(–)– sp3 branching and places the
  difluoromethyl group on the internal carbon, forfeiting the conjugated terminal-alkene
  stabilization the E-1,4 isomer keeps (its alkene stays disubstituted with a CH2CF2H donor
  arm) — reflected in the 4.1 kcal/mol product gap.
  (iii) Addition (3) itself always places CF2H• at a diene terminus (the allylic resonance
  structure is what makes 1,4 and 1,2 share the same intermediate at all); the two channels
  therefore differ only at trapping, which is where the computed discrimination sits.

## 3. E-selectivity: precursor-state assumption, energetics, and no post-addition equilibration

* **Precursor state (explicit).** Barriers are measured from **separated CF2H• + s-cis-butadiene**
  (no pre-reactive complex is included; a van-der-Waals complex would lower both barriers
  roughly equally and barely touch the 2.8 kcal/mol difference). ΔG‡(E) = 9.51,
  ΔG‡(Z) = 12.28 kcal/mol; ΔΔG‡(Z−E) = **+2.77 kcal/mol**, i.e. addition itself is E-selective
  (Eyring ratio ≈ 99:1 at 303 K).
* **Where the difference comes from.** In TS_addE the CF2H–C bond forms at C1 with the incipient
  double bond C2=C3 placing the bulky CF2H-bearing chain trans across it (the mode −401 cm⁻¹ is
  the forming C–C stretch; same mode for Z at −406 cm⁻¹, so the TSs are the same reaction
  coordinate in two diene-attack orientations). The Z path forces the CHF2 arm cis to the
  allylic H-pair on the forming σ-complex (steric + developing dipole alignment), +2.8 kcal/mol.
* **E/Z interconversion assumption (explicit).** If the allyl radicals rotated faster than they
  trapped SO2, product E:Z would instead be set by trapping-stage branching or by product
  equilibration. Computed: rotation TS (R14E⇄R14Z via C2–C3 torsion, mode −204 cm⁻¹) lies
  **13.77 / 13.66 kcal/mol above the E / Z allyl radicals**, i.e. ~7–8 kcal/mol above the
  6–7 kcal/mol trapping barriers. Trapping wins by 10²–10³ in rate; geometry is **frozen at
  the addition step**, so product E:Z mirrors ΔΔG‡(Z−E) of step (3). The allyls themselves are
  degenerate (−0.11 kcal/mol), ruling out a thermodynamic origin, and the final products add
  a further 3.0 kcal/mol in favor of E (p14E vs p14Z), consistent with the observed
  dominance. Caveat: the computed 2.77 kcal/mol implies ~99:1 whereas 74:7 (10.6:1,
  ΔΔG‡≈1.4) is observed — an overestimate of typical functional-level magnitude error;
  the *direction and site-determination* are robust, the *magnitude* is not calibrated.
* **Local activation vs common reference.** ΔG‡(E)=9.51 and ΔG‡(Z)=12.28 are *local
  activations* from each path's own entrance valley (identical separated-fragment reference;
  the two TSs are also compared TS-to-TS directly, +2.77, reference-free). ΔG‡(rot)=13.77 is
  stated from the local E-allyl minimum; relative to the common CF2H•+butadiene reference the
  rotation TS sits at −20.3 kcal/mol (already past the addition barrier), which is the form
  used in the interconversion argument.

## 4. Phenyl diene: the 1,2/1,4 competition and why it reverses

1-phenylbutadiene attacks give allyl radicals in which the two trapping termini now lead to
structurally distinct channels:

| quantity (kcal/mol, G at 303.15 K, SMD/DMF) | value | note |
|---|---|---|
| G(1,2-channel allyl, styryl-type PhCH=CH–CH•–) − G(1,4-channel allyl, benzylic-type) | **−4.00** | phenyl conjugation sits in the 1,2-channel radical |
| ΔG‡ 1,2-trapping TS from (styryl + SO2) | 6.95 | located, 1 IM (−32.6 cm⁻¹) |
| ΔG‡ 1,4-trapping TS from (benzylic + SO2) | 2.81 | located, 1 IM (−30.9 cm⁻¹) |
| both TSs on the common (styryl + SO2) reference | 6.95 vs **6.81** → ΔΔG‡ = **−0.14** | channels kinetically **tied** |
| covalent 1,4 sulfonyl adduct | **does not exist** | best optimization relaxes to an SO₂·radical π-complex, nearest S–C = 3.05 Å |
| bonded 1,2 sulfonyl radical | +10.43 vs styryl+SO₂ | also endergonic but a genuine minimum |
| product gap G(1,2 sulfone) − G(1,4 sulfone) | **−3.17** | 1,2 product thermodynamically preferred |

**Reading of the reversal.** For butadiene, terminal trapping is ~1 kcal/mol faster *and* the
1,4 product is 4.1 kcal/mol more stable — both forces align. For the phenyl diene:
(i) the allyl that feeds the 1,2 channel is *the* phenyl-stabilized (styryl) radical and lies
4 kcal/mol below the 1,4 feeder, so it dominates the resting-state equilibrium (pre-equilibrium
concentration factor); (ii) on that common reference the two trapping barriers collapse to a
0.14 kcal/mol near-tie — the "terminal-position" advantage is gone because SO₂ attack at the
benzylic terminus costs phenyl conjugation in the TS product state while attack at the styryl
terminus retains it; (iii) crucially, the covalent 1,4 sulfonyl adduct has **no minimum** —
the only Pph14 stationary point is an entropic SO₂ complex (S–C 3.05 Å), so that arm
immediately dissociates back, whereas the 1,2 sulfonyl radical is a real bonded intermediate
which proceeds through Wheland addition; (iv) at the product level 1,2 is 3.2 kcal/mol lower,
reversing the butadiene ordering, because only the 1,2 isomer keeps the styryl Ph–CH=CH–
conjugation intact. Under reversible trapping the chain therefore drains through 1,2 — the
observed 74% 1,2 adduct.

**Condition confound (explicit).** The phenyl experiment also changed solvent (DMF), base
(no Na₂CO₃), and lamp power (40 W), so this is *not* a substituent-only controlled comparison:
we quantify the intrinsic substituent-effect channel structure (computed) but cannot attribute
the experimental selectivity solely to it. All phenyl energies quoted are computed in DMF-SMD
to match the experiment; the qualitative reversal is solvent-robust (butadiene values in DMSO
differ by <0.2 kcal/mol when re-referenced).

## Failed / partial computations (honesty ledger)

* TS_desulfonyl: link-9999, NStep=31, energy plateau 11.1–11.5 (log
  `outputs/execution_jobs/job_83f4a281…/stdout.log`) → replaced by relaxed scan + frozen-fragment
  QC scans (frozen-2.0 deck also link-103 "Bend failed" — near-linear O–S–O fragment artifact;
  frozen-3.2 SCF converged but no minimum search, so scan curve retained).
* TS_so2_14E: three step-limit failures + one `memory_limit_exceeded` (exit 241, %Mem 4000 MB
  deck inside a 4000 MB cgroup; documented for restart hygiene) → replaced by relaxed forming-bond
  scan (`outputs/g16_submit5/P14E_rad_so2scan.com`, 13 points).
* TS_Felim: 180 steps, 11 h CPU×8, no convergence.
* TS_arene_ortho: converged only at r3 (146 steps, 16.8 h): +30.73 kcal/mol barrier, single −50.7 cm⁻¹
  mode, forming S–C 1.80 Å → included in evidence (para/ortho ΔΔG‡ = 0.90 kcal/mol).
* TS_add_ph1_q4: final restart failed at NStep=144 after 9.3 h; all three C1-addition attempts exhausted —
  no phenyl addition barrier is quoted.
* TS_add_ph4: converged single-IM structure at +74.96 kcal/mol vs CF2H•+diene with an H-shift
  mode — rejected as an artifact (limitations in results.json).
* ZnCl2F⁻: one −21 cm⁻¹ mode (accepted with caveat); arene reference uses the rebuilt
  ester-rotamer deck (input-order coordinates).

## Resource use

~100 Gaussian jobs (4–8 procs, 3–9 GB per job; aggregate ≈ 460 CPU-hours over waves 1–5) plus
10 managed analysis programs (log parsing, scan extraction, energy assembly), supervised with
`wait_execution_jobs`; budget 48 CPU / 204 800 MiB RAM / 0 GPU, peak concurrent reservation
36 CPU. Every artifact above is a workspace-relative path retained at its original location;
submission keys and receipts are in `research/submission_registry.json`.
