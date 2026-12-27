# Zn / L-proline promoted Cadiot–Chodkiewicz coupling of p-tolylacetylene with bromo(phenyl)acetylene in ethanol

**System (public input, `data/system.json`).** R1 = p-tolylacetylene `Cc1ccc(cc1)C#C`, R2 = bromo(phenyl)acetylene
`BrC#Cc1ccccc1`, precatalyst `CC[Zn]CC` (Et2Zn), ligand `O=C(O)[C@@H]1CCCN1` (L-proline), base/electrolyte
`[Cs+].[Cs+].[O-]C([O-])=O` (Cs2CO3), solvent ethanol, 125 °C, 1 atm, results reported at 298.15 K.

**What was done.** Every species was geometry-optimised and frequency-analysed at B97-3c/CPCM(ethanol)
(level 1, `! B97-3c Opt|OptTS Freq CPCM(ethanol) TightOpt TightSCF DefGrid3`, ORCA 6.1.1) and its electronic energy
refined by a B3LYP-D3(BJ)/def2-TZVP/CPCM(ethanol) single point (level 2, RIJCOSX/def2/J). The composite free energy is

> G(composite) = G_RRHO(level 1) + [E(level 2) − E(level 1)],

with ideal-gas rigid-rotor/harmonic-oscillator thermochemistry at 1 atm (101325 Pa), rotational symmetry numbers
applied (Et2Zn σ = 2, C2H6 σ = 6), at 298.15 K and 398.15 K, plus a 100 cm⁻¹ quasi-harmonic sensitivity variant.
For the zinc-containing species the level-2 correction is very large (165–968 kcal/mol, from the def2-mTZVP → def2-TZVP
change plus the Zn ECP), so **level-1 and composite columns are never mixed inside one number**; the composite column is
primary and the level-1 column is given beside it as a check. Nothing here is a measured rate or a turnover frequency.

All reported free energies are quoted on **one balanced reference**, written as an explicit stoichiometric vector and
verified element-by-element and in charge (10/10 states balance to zero residual):

> **REF = 1 Et2Zn + 1 L-proline + 1 R1 + 1 R2** (all separated, 1 atm ideal-gas standard states)

---

## 1. The supported active catalyst and its balanced accessibility

Proline is a carboxylic acid, and Et2Zn is a strong enough base that protonolysis of the Zn–C bonds is essentially
irreversible. Two balanced formation reactions were computed:

| # | balanced expression | ΔG°₂₉₈ (level 1) | ΔG°₂₉₈ (composite) | K₂₉₈ |
|---|---|---|---|---|
| (1a) | Et2Zn + L-proline → Zn(Et)(prolinate) + C₂H₆ | **−39.76** | **−38.22** | 1.4 × 10²⁹ (level 1) |
| (1b) | Et2Zn + 2 L-proline → Zn(prolinate)₂ + 2 C₂H₆ | **−77.04** | **−74.24** | — |
| (1c) | 2 Zn(Et)(prolinate) → Zn(prolinate)₂ + Et2Zn | **+2.47** | **+2.19** | 1.5 × 10⁻² |

(quasi-harmonic variant of 1a: −39.45 kcal/mol; of 1c: +0.90 kcal/mol)

**Supported catalyst: Zn(Et)(prolinate)** — the mono-prolinate, three-coordinate ethyl zinc formed in (1a). The argument
is not only thermodynamic. Both (1a) and (1b) are strongly downhill, so the zinc inventory consists of mono- and
bis-prolinate species rather than free Et2Zn; (1c) shows that the two are interconvertible at essentially no cost
(≈ +2 kcal/mol, K ≈ 10⁻², i.e. a genuine equilibrium mixture with the mono-prolinate favoured by roughly two orders of
magnitude in the computed standard free energies). What singles out the mono-prolinate is its **ligand inventory**: it
carries exactly one exchangeable σ-bonded site (the ethyl) that can later hold the alkynyl unit, whereas Zn(prolinate)₂
has two chelating (O,N) prolinates and no hydride/alkyl/alkynyl site at all. A coupling cycle therefore needs the
mono-prolinate, or a species derived from it; (1b)/(1c) are a reversible proline buffer, not a competing catalyst.

The competing route-B entry point was also computed, to avoid claiming an exclusion that the data do not support:

| # | balanced expression | ΔG°₂₉₈ (level 1) | ΔG°₂₉₈ (composite) |
|---|---|---|---|
| (1d) | Zn(prolinate)₂ + HC≡C–Tol → Zn(prolinate)₂···(η²-HC≡C–Tol) | −19.22 | −16.34 |

Side-on binding of the terminal alkyne to the bis-prolinate is favourable, but **no C–H activation step from that
π complex converged to a validated saddle**, so route B is neither supported nor excluded (§7).

*Reservoirs.* In (1a)–(1c) the only exchanged species is **ethane** (two equivalents per Et2Zn). The two Cs⁺ ions and
the carbonate are not part of any balanced step of this finite path: carbonate is the Brønsted base/halide reservoir that
would remove the proton released in alkyne activation and the bromide released in a regeneration step, and Cs⁺ is a
non-coordinating spectator. They are carried as an external reservoir and appear in no free-energy difference reported
here. Returning zinc to the catalyst is not part of this path and was not computed.

---

## 2. Coupling bond changes, mapped product connectivity, zinc oxidation state

### 2.1 The two reaction centres and the bond that forms

The coupling was modelled from a docked encounter complex of Zn(prolinate)(C≡C-p-Tol) with Br–C≡C–Ph
(`adduct_320`, 47 atoms, C₂₂H₂₀BrNO₂Zn). Bonds were perceived from coordinates with a covalent-radius criterion
(f = 1.25, 1.18 when Zn is involved) — no force field, no assumed atom ordering — and cross-checked with Mayer bond
orders from the ORCA population analysis.

| quantity | encounter complex | coupling saddle (validated) | product complex |
|---|---|---|---|
| C25···C34 (forming C–C) / Å | 4.867 | **1.966** | 1.341 (C26–C27, bonded) |
| C34–Br / Å | 1.785 | 1.869 | — (Br on Zn) |
| Zn···Br / Å | 3.691 | 3.976 | **2.304** |
| Zn–C25 / Å | 1.900 | 1.927 | 2.529 |
| Zn–O(carboxylate) / Å | 2.002 | 1.993 | 1.873 |
| Zn–N(amine) / Å | 2.038 | 2.038 | **3.182** |

So the coupling step is: **C(sp)–C(sp) bond formation between the Zn-bound alkynyl carbon (C25) and the
bromine-bearing alkynyl carbon (C34), with bromide leaving carbon and binding the same zinc.** At the saddle the C–C
distance is 1.97 Å while C34–Br is still 1.87 Å and Zn···Br is 3.98 Å: the C–C bond forms first and the bromide
migration is not synchronous — a stepwise halide shift after C–C formation cannot be excluded from these data
(§7, H3).

### 2.2 Mapped product connectivity

The product was built as the coupled C₁₇ skeleton and its isolated minimum characterised independently
(`diyne_product`, C₁₇H₁₂, 29 atoms):

* two C≡C units with short contacts **1.220 Å (C7–C8)** and **1.221 Å (C9–C10)**;
* one **central sp–sp single bond C8–C9 = 1.344 Å** joining them;
* sp-carbon neighbours: C7→{C4, C8}, C8→{C7, C9}, C9→{C10, C8}, C10→{C11, C9};
* two six-membered carbon rings (C1–C6 and C11–C16), one methyl-like carbon (C0) of degree 1;
* carbon degrees consistent with p-Tol–C≡C–C≡C–Ph, i.e. **1,4-bis(aryl)butadiyne**.

The same unit is present inside the product complex: C25–C26 = 1.229, C26–C27 = 1.341, C27–C28 = 1.219 Å, closed by
the aryl bonds C25–C22 = 1.406 and C28–C29 = 1.403 Å. A maximum-common-substructure map (RDKit rdFMCS) between the
encounter and product complexes returns exactly the unchanged prolinate fragment (17 atoms, 17 bonds,
`[#30]-[#8]-[#6](-[#8])-[#6]1(...)-[#7]-1`), which confirms that the zinc ligand set is untouched; the two aryl/alkynyl
fragments are necessarily outside the MCS because bonds are broken and formed. All 47 atoms are accounted for, and the
element multiset is preserved between the encounter and product complexes.

Mayer orders (Mulliken/Loewdin/Mayer analysis of the level-1 wavefunction) support bond *presence*: new central bond
C26–C27 = 1.90, new Zn–Br = 0.83, Zn–O = 0.62 (encounter: Zn–C25 = 2.39, Zn–O = 0.48, Zn–N = 0.47). Their magnitudes
are compressed in these zinc complexes (even the diyne triple bonds print 1.81–1.90), so they are used only qualitatively
and never to rank bond strengths.

### 2.3 Zinc oxidation state — chemical, not atomic-charge, assignment

Formal oxidation states were assigned from **ligand counts and charge balance**, not from atomic charges:

* prolinate = −1 (one per N, with its carboxylate O), alkynyl = −1, ethyl = −1, bromide = −1;
* Et2Zn: 2 C-donors → 2 × (−1); Zn(prolinate)₂: 2 prolinates → 2 × (−1); Zn(Et)(prolinate): ethyl + prolinate;
  Zn(prolinate)(C≡C–Tol): prolinate + alkynyl; Zn(prolinate)Br: prolinate + bromide;
  encounter complex and product complex: prolinate + alkynyl (encounter) / prolinate + bromide (product);
* **every species carries exactly two monoanionic ligands** → formal Zn(II), closed-shell d¹⁰, in all nine species
  examined, including the coupling saddle.

The coupling therefore exchanges an alkynyl ligand for a bromide on the same metal: **no change in d-electron count, no
redox event**, the diyne-forming step is redox-neutral. Atomic charges are reported only to show why they cannot be used:
the Mulliken charge on the same formal Zn(II) runs from **+0.40 e** (Zn(prolinate)(C≡C–Tol)) to **+0.88 e**
(Zn(prolinate)Br) over the eight species analysed, and the summed Mulliken charge of a neutral species deviates from
zero by up to 1.6 e — so charge partitioning is not a reliable oxidation-state probe.

### 2.4 Proline stereochemistry

The L-proline (S) configuration was checked by the signed volume of the three substituent bond vectors at the α carbon
(rotation/translation invariant, sign flips under reflection). All **nine** prolinate-containing structures (free acid,
Zn(prolinate)₂, Zn(Et)(prolinate), Zn(prolinate)(C≡C–Tol), Zn(prolinate)Br, the π complex, the encounter complex, the
product complex, the coupling saddle) have the same sign as the supplied `O=C(O)[C@@H]1CCCN1`: **(S) is retained
throughout** — no step of the computed path touches the α carbon.

---

## 3. Balanced free-energy profile at 298.15 K

State vectors (each balanced to REF; ethane is the only byproduct, and R2 enters at S2/S3):

| state | balanced expression | ΔG (composite) | ΔG (level 1) |
|---|---|---|---|
| REF | 1 Et2Zn + 1 L-proline + 1 R1 + 1 R2 | 0.00 | 0.00 |
| S1 | Zn(Et)(prolinate) + C₂H₆ + R1 + R2 | −38.22 | −39.76 |
| TS2 | [alkyne-activation candidate] + C₂H₆ + R2 (unvalidated) | (−4.37) | (−5.18) |
| S2 | Zn(prolinate)(C≡C–Tol) + 2 C₂H₆ + R2 | −54.95 | −56.73 |
| S3 | [Zn(prolinate)(C≡C–Tol)···Br–C≡C–Ph] + 2 C₂H₆ | −52.22 | −53.64 |
| TS3 | [coupling saddle] + 2 C₂H₆ | **−26.68** | −35.35 |
| S4 | [diyne···Zn(prolinate)Br] + 2 C₂H₆ | −87.46 | −91.23 |
| S5 | diyne + Zn(prolinate)Br + 2 C₂H₆ | **−105.75** | −110.58 |

Sensitivity (composite, quasi-harmonic 100 cm⁻¹ cap): S1 −37.91, TS2 −6.78, S2 −54.39, S3 −46.10, TS3 −21.94,
S4 −82.08, S5 −105.24 kcal/mol. At 398.15 K (composite, harmonic) the same states are 0, −37.65, +4.93, −53.39, −47.82,
−21.42, −82.73, −103.76 kcal/mol.

Reading of the profile: the net reaction
**Et2Zn + L-proline + HC≡C–Tol + Br–C≡C–Ph → p-Tol–C≡C–C≡C–Ph + Zn(prolinate)Br + 2 C₂H₆** is strongly exergonic
(−105.75 kcal/mol composite, −110.58 level 1). Catalyst formation and the alkyne-activation step are the two large
downhill events; the coupling is a small uphill from the encounter complex and a large downhill overall.

**Retained Zn species.** Zn(prolinate)Br: the metal keeps its prolinate and gains the bromide; its amine donor is lost
(Zn–N = 3.18 Å) so the prolinate becomes O-monodentate, and the diyne leaves the coordination sphere.
**Exchanged reservoirs:** two equivalents of ethane (the two original ethyl groups), the prolinate consumed one
equivalent of L-proline, R2 donates Br to zinc, and Cs₂CO₃/Cs⁺ sit outside every balanced step as the base/halide
reservoir. No catalyst regeneration (Zn(prolinate)Br → Zn(Et)(prolinate)) is computed or required here.

**Caveat carried from §7.** The TS2 entry is a *candidate* structure with eight true imaginary modes; it is included in
the table because the state vector is balanced, but its free energy is not a saddle free energy and no barrier is claimed
from it.

---

## 4. The principal activation demand: local barrier vs common-reference height

Two barriers were evaluated, each between a balanced precursor state and a saddle state on the same common reference:

| step | local ΔG‡ (from its precursor) | height on the common reference | precursor offset |
|---|---|---|---|
| alkyne activation (TS2, **unvalidated**) | 33.85 (comp) / 34.58 (L1) | −4.37 (comp) / −5.18 (L1) | −38.22 / −39.76 |
| **C(sp)–C(sp) coupling (TS3, validated)** | **25.53 (comp) / 18.28 (L1) / 24.16 (qh-comp)** | **−26.68 (comp) / −35.35 (L1) / −21.94 (qh-comp)** | −52.22 / −53.64 |

**Principal activation demand among the tested product-forming transformations: the C(sp)–C(sp) coupling**, with
ΔG‡ = 25.53 kcal/mol (composite) above the encounter complex, 18.28 kcal/mol at level 1 and 24.16 kcal/mol with the
quasi-harmonic entropy treatment.

**Why the two numbers differ.** They are the same saddle referred to two different states. The contact pair that must
come together (S3, −52.22) already lies 52.22 kcal/mol below the separated reactants, so a barrier measured from it is
"local" and large while the same saddle sits at −26.68 kcal/mol on the catalyst/reactant reference. The difference is
exactly the free energy of the precursor:

> ΔG‡(common) = ΔG‡(local) + ΔG(precursor) = 25.53 + (−52.22) = −26.68 kcal/mol.

Both numbers are needed for different questions: the local value is the one that enters a rate expression for the
elementary step; the common-reference height is the one that can be compared with catalyst formation or with a
different mechanism without re-referencing.

**This is a finite-path comparison**, i.e. a comparison of the tested product-forming transformations on one balanced
reference. It is **not** an energy span and not a rate-determining-step analysis of a catalytic cycle: no
catalyst-regeneration step is included, no steady-state populations are computed, and no claim is made that the
largest barrier of this path would be the largest barrier of a closed cycle.

**Consistency with the independent constrained scan.** The constrained-relaxation curve along the forming C25···C34
bond (electronic energies, each point a constrained minimum; no Hessian) gives 0.00 (4.87 Å), 9.02 (2.43 Å), 16.19
(2.10 Å) and **17.29 (1.90 Å)** kcal/mol. That maximum is an *upper bound* to the electronic barrier of this path, and it
brackets the validated saddle's own electronic height (17.26 kcal/mol above the encounter complex) — a useful
cross-check, since the two were obtained independently (scan without Hessian, saddle with OptTS + Hessian). The
free-energy barrier is larger (25.53 kcal/mol composite, 18.28 kcal/mol at level 1) because the free-energy difference
also carries the unfavourable loss of translational/rotational entropy in going from the loose contact pair to the tight
saddle. The scan by itself is never used as a barrier.

---

## 5. Conditional temperature effect on a timescale

**Kinetic model.** Transition-state theory in its thermodynamic formulation,

> k = (k_B T / h) · exp(−ΔG‡/RT),

with 1 atm ideal-gas standard states, unit activity for every species, no transmission coefficient, no tunnelling, no
diffusion or mixing limitation. ΔG‡ is the *local* barrier of the elementary step. The output is a conditional
timescale estimate for one elementary step — **not a TOF, not a yield and not a measured rate**. For a bimolecular
association the activity product would have to be supplied; this is not modelled.

**Two distinct temperature treatments.**

*Conditional constant-ΔG Eyring illustration* — ΔG‡ frozen at its 298.15 K value and only k_BT/h varied:
ratio k(398.15)/k(298.15) = **6.71 × 10⁴** for the coupling step and **2.28 × 10⁶** for the alkyne candidate.

*Real 398.15 K free-energy calculation* — the RRHO partition functions (frequencies, rotations, translations) are
re-evaluated at 398.15 K and ΔG‡ re-formed. For the coupling step ΔG‡ changes from 25.53 to **26.40** kcal/mol
(+0.87, an unfavourable entropy of activation), so the computed acceleration is only **2.24 × 10⁴**; for the alkyne
candidate ΔG‡ rises from 33.85 to **42.58** kcal/mol and the acceleration is only ≈ 37, not 10⁶.

| quantity (coupling step) | 298.15 K | 398.15 K (real ΔG‡) |
|---|---|---|
| ΔG‡ / kcal mol⁻¹ | 25.53 | 26.40 |
| k / s⁻¹ | 1.19 × 10⁻⁶ | 2.67 × 10⁻² |
| t₁/₂ / s | 5.82 × 10⁵ (≈ 6.7 d) | 26.0 |

The alkyne candidate gives k = 9.61 × 10⁻¹³ s⁻¹ at 298.15 K and 3.53 × 10⁻¹¹ s⁻¹ at 398.15 K — quoted only to show
the direction and magnitude of the entropy effect on an *unvalidated* saddle.

Interpretation: the computed 398 K acceleration is real but much smaller than the constant-ΔG illustration, because the
activation entropy is negative (a loose contact pair → a tight four-centre saddle and a rigid diyne). With ΔG‡ ≈ 26
kcal/mol the coupling step has a half-life of days at 298 K and of tens of seconds at 398 K, i.e. the computed
activation energetics is consistent with a reaction that needs the experimental 125 °C to proceed on a practical
timescale — but it remains a single-step TST estimate, not an observed rate.

---

## 6. Validation and evidence trail

| check | result |
|---|---|
| balance of every profile state to REF (elements + charge) | 10/10 zero residual |
| coupling saddle: mode count | **exactly one** imaginary mode, −458.58 cm⁻¹, displacements dominated by C25/C34; OptTS converged from the 1.90 Å constrained minimum; C25···C34 1.966 Å |
| minima: mode count | all profile minima have zero true imaginary modes **except** `diyne_product`, which shows one −16.2 cm⁻¹ torsion; retained and flagged, not removed |
| alkyne candidate: mode count | **fails** — 8 true imaginary modes (−1407.3, −775.3, −365.7, −223.9, −193.8, −170.9, −136.3, −32.4 cm⁻¹); the 1.65 Å constrained point has 4 (−187.0, −123.3, −76.4, −17.2 cm⁻¹) |
| rejected coupling candidates | `ts3_coupling` 12 imaginary modes (−706 to −55.8 cm⁻¹); `ts1_precursor` 6 |
| product connectivity | independent perception + MCS + short-contact analysis; C₁₇H₁₂ with 1.344 Å central sp–sp bond |
| oxidation state | ligand-count assignment consistent across 9 species; Mulliken charges reported separately and shown to be unusable |
| stereochemistry | 9/9 structures retain the L-proline signed volume |
| temperature treatment | real 398.15 K recomputation kept strictly separate from the constant-ΔG illustration |
| constrained scans | used only as electronic upper bounds; no Hessian at the coupling scan points |

Every ORCA run and every Python analysis is a managed toolbox job; inputs, outputs, final geometries
(`outputs/structures/final/*.xyz`), analysis datasets (`outputs/analysis/*.json`) and program sources (`code/*.py`) are
retained and hashed (`outputs/analysis/artifact_hashes.json`, 96 files). `report/results.json` links 96 of them as
artifacts with SHA-256, together with 48 quantitative results, 17 model identities, 12 operations, 7 claims and
9 validations.

---

## 7. Unresolved points, failures and limitations

**Failed / unresolved.**

* **No validated saddle for terminal-alkyne activation.** Four OptTS/scan-based attempts (two OptTS guesses, constrained
  scans at H···C = 2.15, 1.65 and 1.15 Å, one analytic Hessian at 1.65 Å) never produced a single-imaginary-mode
  structure. The electronic constrained scan peaks at **+13.69 kcal/mol** (1.65 Å; 0.04 at 2.15 Å, −23.56 at 1.15 Å where
  the H has transferred and Zn–C(alkyne) has closed to 1.90 Å). That is an *upper bound to an electronic barrier*, not a
  free energy, and it is much smaller than the coupling barrier — but an upper bound cannot exclude a higher true
  barrier, so the alkyne step is reported as **unresolved** rather than as the larger or smaller demand.
* **Route B (π-complex pathway)** is computed only to the side-on complex (−16.34 composite); no activation step from it
  converged. Neither supported nor excluded.
* **Synchronous vs stepwise bromide transfer** at the coupling saddle: C–C forms while C–Br is essentially intact and
  Zn···Br is 3.98 Å, so a stepwise halide migration after C–C bond formation remains possible.
* Two coupling OptTS candidates (`ts3_coupling`, `ts3_coupling_v2b`) and one constrained point (1.70 Å) failed
  (12–18 imaginary modes; ORCA GUESS/Startup abort; LEANSCF error after 87 cycles). They are retained as negative
  controls but contribute no result.

**Limitations of the model.**

1. Standard states are ideal gas at 1 atm for all species; translational entropy in solution is overestimated, which
   biases every association free energy (catalyst formation, encounter-complex formation) and hence the *local*
   barriers by an unquantified amount. The common-reference heights are affected the same way as the states they
   compare, so relative comparisons are more robust than absolute local barriers.
2. The composite correction is a single point at a B97-3c geometry: no B3LYP geometry or frequency exists, so composite
   free energies inherit B97-3c frequencies. For Zn species the correction is 165–968 kcal/mol; level-1 and composite
   columns are therefore reported separately and never combined.
3. No explicit ethanol, no Cs⁺ counter-ion, no carbonate; CPCM is a continuum. Cs₂CO₃ is treated as an external
   base/halide reservoir that appears in no balanced step.
4. One conformer per species; no conformational search, so conformational entropy and alternative binding modes are not
   represented.
5. Constrained scan points (except the 1.65 Å alkyne point) carry no Hessian and are not stationary points of the full
   surface; they are used only as upper bounds.
6. Mayer orders and Mulliken charges are basis-set dependent and are used only qualitatively; formal oxidation states
   come from ligand counts and charge balance.
7. Only closed-shell singlets were computed: no radical, open-shell, Zn(I) or Zn(III) pathway is excluded by these data.

---

## 8. Answer in brief

1. **Catalyst:** Zn(Et)(prolinate), formed from Et2Zn + L-proline at −39.76 kcal/mol (level 1) / −38.22 (composite),
   K ≈ 1.4 × 10²⁹; the bis-prolinate is also strongly formed (−77.04 / −74.24) and the two are linked by a
   near-thermoneutral disproportionation (+2.47 / +2.19 kcal/mol). Only the mono-prolinate has exactly one exchangeable
   site for the two bond-forming events.
2. **Bond changes / connectivity / oxidation state:** C25···C34 4.87 Å → 1.97 Å at the validated saddle → a 1.341 Å
   C–C bond in the product; simultaneously Br moves from C34 (1.87 Å at the saddle) to Zn (2.30 Å in the product). The
   product is p-Tol–C≡C–C≡C–Ph (C₁₇H₁₂, two C≡C at 1.22 Å, one central sp–sp bond at 1.344 Å). Zinc remains **Zn(II)**
   throughout (two monoanionic ligands in every species, d¹⁰, no redox step); L-proline stays (S) in all nine
   structures.
3. **Profile (298.15 K, 1 atm, composite, kcal/mol):** 0 → −38.22 (catalyst) → −54.95 (alkynyl zinc) → −52.22
   (encounter complex) → −26.68 (coupling saddle) → −87.46 (product complex) → **−105.75** (diyne + Zn(prolinate)Br +
   2 C₂H₆). Retained Zn species: Zn(prolinate)Br; exchanged reservoirs: 2 C₂H₆ and, outside the balanced steps,
   Cs₂CO₃/Cs⁺.
4. **Principal activation demand:** the C(sp)–C(sp) coupling, ΔG‡ = **25.53 kcal/mol** above the encounter complex and
   **−26.68 kcal/mol** on the common reference; the difference is exactly the precursor's offset (−52.22), a
   finite-path comparison, not an energy span. The alkyne step has no validated barrier (electronic upper bound
   13.69 kcal/mol).
5. **Temperature:** TST k = 1.19 × 10⁻⁶ s⁻¹ at 298.15 K (t₁/₂ 5.8 × 10⁵ s) and 2.67 × 10⁻² s⁻¹ with ΔG‡ recomputed at
   398.15 K (t₁/₂ 26 s), a 2.24 × 10⁴-fold acceleration; a constant-ΔG Eyring illustration would wrongly give
   6.71 × 10⁴-fold. Not a TOF, not a measured rate.