# Zn/L-proline-promoted coupling of p-tolylacetylene with bromo(phenyl)acetylene

**Question.** What molecular catalyst, bond-forming chemistry and finite product-formation free-energy
profile explain the Zn/proline-promoted coupling of p-tolylacetylene (R1) with bromo(phenyl)acetylene
(R2), and what do the supported activation energetics establish about heating to 125 °C?

**Short answer.**
The active species supported by the inventory is **zinc(II) bis(L-prolinate), Zn(Pro)₂**, formed
exothermically by double prolinolysis of diethylzinc (ΔG°₂₉₈ = −65.8 kcal mol⁻¹ in ethanol at 1 atm).
It activates the terminal alkyne by **prolinate-assisted C–H deprotonation** to give
**(Pro)Zn–C≡C–p-Tol**, which then couples with R2 by a **single-step σ-bond metathesis**: a new
C(sp)–C(sp) bond forms between the carbon that carried H (C9) and the carbon that carried Br (C20),
bromide moves to zinc, and the product is the unsymmetrical 1,3-diyne
p-Tol–C≡C–C≡C–Ph. Zinc stays **Zn(II)** throughout; no Zn(0)/Zn(I)/Zn(IV) species is involved.
The retained zinc species at the end of the finite path is **(S)-prolinatozinc(II) bromide, (Pro)ZnBr**.
The principal activation demand among the tested product-forming steps is the **C–C bond-forming
coupling**: its saddle is the highest point on the balanced profile, **51.6 kcal mol⁻¹** above the common
Zn(Pro)₂ + R1 + R2 reference. That height is *not* the elementary barrier. Measured from the immediately
preceding zinc-acetylide/R2 encounter complex the local barrier is only **26.9 kcal mol⁻¹**; the remaining
24.7 kcal mol⁻¹ is the thermodynamic cost of accumulating that precursor. The preceding C–H deprotonation
is the opposite case: a *larger* intrinsic barrier (38.4 kcal mol⁻¹ taken from the separated reference,
an upper bound) but a *lower* saddle (+38.4). Its precursor pre-equilibrium is zero by construction, because the encounter complex could not be converged (§7.3).
Because the computed barrier changes almost not at all with temperature,
the heating effect is almost purely the exponential T-dependence of the Eyring expression: the coupling step
goes from an impractical t₁/₂ ≈ 7 × 10¹ days at 298 K to roughly a minute at 398 K (125 °C).

All free energies below are **298.15 K, 1 atm ideal-gas standard state, SMD(ethanol)**, computed as
`G = E(B3LYP-D3BJ/def2-TZVP, SMD) + [G_mRRHO(298) − E(B3LYP-D3BJ/def2-SVP, SMD)]`.

---

## 1. What was computed

| item | choice |
|---|---|
| geometry / frequencies | B3LYP-D3(BJ)/def2-SVP, SMD(ethanol), `Opt Freq`, `Int=UltraFine` |
| single points | B3LYP-D3(BJ)/def2-TZVP SMD(ethanol), then wB97X-D/def2-TZVP SMD(ethanol) (Gaussian 16 Link1) |
| thermochemistry | GoodVibes 4.3.0, quasi-harmonic mRRHO (`--qs grimme --fs 100`), vibrational scale 1.0, at 298.15 K and 398.15 K |
| pre-screening / scans | GFN2-xTB 6.7.1, ALPB(ethanol) |
| charge / multiplicity | every species is a closed-shell singlet, total charge 0 |
| stereochemistry | both proline α-carbons are (S) in every zinc species (RDKit CIP check on the built 3D structures) |
| solvent | continuum SMD(ethanol); no explicit ethanol molecules were included |

Free energies are formed as `G(T) = E(SP) + [G_mRRHO(T; SVP) − E(SVP)]`, i.e. the TZVP single point
carries the electronic energy and the SVP frequency calculation carries the thermal correction.
The difference between the two files is exactly the quantity that is re-used at both temperatures, so
G(398 K) is a genuinely recomputed quantity, not ΔG(298 K) relabelled.

### 1.1 Species inventory

| id | formula | atoms | role |
|---|---|---|---|
| `ZnPro2` | C₁₀H₁₆N₂O₄Zn | 33 | active catalyst, Zn(II) bis((S)-prolinate), N,O-chelated |
| `R1` | C₉H₈ | 17 | p-tolylacetylene |
| `R2` | C₈H₅Br | 14 | bromo(phenyl)acetylene |
| `RC_CH` | C₁₉H₂₄N₂O₄Zn | 50 | ZnPro₂·R1 encounter complex (intact C–H, both N–H present); single point only, no converged minimum — not used in the profile (§7.3) |
| `TS_CH` | C₁₉H₂₄N₂O₄Zn | 50 | C–H activation saddle |
| `ProZnCCAr_ProH_Ocarbonyl` | C₁₉H₂₄N₂O₄Zn | 50 | (Pro)Zn–C≡C–p-Tol with the protonated proline O-bound |
| `ProZnCCAr` | C₁₄H₁₅NO₂Zn | 33 | (S)-prolinatozinc(II) p-tolylethynylide |
| `ProZnCCAr_R2_Br` | C₂₂H₂₀BrNO₂Zn | 47 | (Pro)Zn–C≡C–p-Tol · R2 encounter complex |
| `TS_coupling` | C₂₂H₂₀BrNO₂Zn | 47 | coupling saddle |
| `PC_coupling` | C₂₂H₂₀BrNO₂Zn | 47 | (Pro)ZnBr with a nearby 1,3-diyne |
| `ProZnBr` | C₅H₈BrNO₂Zn | 18 | retained Zn(II) species, (S)-prolinatozinc bromide |
| `P_diyne` | C₁₇H₁₂ | 29 | p-Tol–C≡C–C≡C–Ph |
| `ProH` | C₅H₉NO₂ | 17 | L-proline, used as the zwitterion (see §7) |
| `Et2Zn`, `EtZnPro`, `ethane`, `Cs2CO3`, `CsPro`, `CsHCO3`, `CsBr` | — | — | precursor and base reservoirs |

Every profile mixture below is checked element-by-element against the reference
**Zn(Pro)₂ + R1 + R2 = C₂₇H₂₉BrN₂O₄Zn (64 atoms)**; the check is written into the analysis
(`balanced_against_reference` in `outputs/profile_analysis.json`) and passes for every reported state.

---

## 2. Result 1 — the supported active catalyst and its balanced accessibility

**Et₂Zn + 2 L-ProH → Zn(L-Pro)₂ + 2 C₂H₆**
ΔG°₂₉₈ = **−65.8** kcal mol⁻¹ (wB97X-D: −64.9; ΔG°₃₉₈ = −64.4)

The two prolinolyses were resolved separately:

| reaction | ΔG°₂₉₈ (B3LYP-D3/TZVP) | ΔG°₂₉₈ (wB97X-D/TZVP) |
|---|---|---|
| Et₂Zn + ProH → EtZnPro + C₂H₆ | −33.3 | −32.7 |
| EtZnPro + ProH → ZnPro₂ + C₂H₆ | −32.6 | −32.2 |

Each successive Zn–ethyl/proline exchange releases ethane and is downhill by more than 30 kcal mol⁻¹, so
the mono-amido species `EtZnPro` is not a thermodynamic resting state: the equilibrium lies
overwhelmingly on **Zn(Pro)₂**. The optimised structure has Zn bound to two carboxylate oxygens
(2.01 Å) and two amine nitrogens (2.10 Å) in a distorted tetrahedron, with both N–H bonds intact —
i.e. a neutral Zn(II) complex of two prolinate monoanions, not a protonated "proline" adduct.

This is the species whose prolinate can act as an internal base for the terminal alkyne, so it is the
catalyst taken forward. Its accessibility is therefore **thermodynamic**: no barrier was located for
amide/alcohol exchange, and no kinetic competition between `Et2Zn` and `ZnPro₂` is claimed.

---

## 3. Result 2 — bond changes, product connectivity and zinc oxidation state

### 3.1 Where the new bond is made

Atom mapping is direct because both reactants are computed separately and then combined:
C8≡C9–H is the terminal alkyne of R1 (C9 carries the acidic H, and is the carbon bound to Zn in the
acetylide); C20≡C21 is the bromoalkyne carbon pair of R2 (C20 carries Br).

The measured internal coordinates along the validated coupling path are:

| | ProZnCCAr·R2 (complex) | TS_coupling | PC_coupling (product) | IRC forward end | IRC reverse end |
|---|---|---|---|---|---|
| C9···C20 / Å | 3.801 | **2.045** | 1.364 | 1.491 | 2.653 |
| C20–Br / Å | 1.797 | 1.865 | 3.779 | 2.005 | 1.783 |
| Zn–C9 / Å | 1.943 | 1.981 | 3.114 | 2.179 | 1.904 |
| Zn···Br / Å | 3.661 | 3.209 | 2.377 | 3.177 | 3.227 |
| C8≡C9 / Å | 1.229 | 1.249 | 1.229 | — | — |
| C20≡C21 / Å | 1.217 | 1.261 | 1.225 | — | — |

So the transformation is, in one concerted step:

- **formed:** C9–C20, a new C(sp)–C(sp) bond (3.80 → 2.05 → 1.36 Å)
- **broken:** C20–Br (1.80 → 1.87 → 3.78 Å) and Zn–C9 (1.94 → 1.98 → 3.11 Å)
- **formed:** Zn–Br (3.66 → 3.21 → 2.38 Å)
- **untouched:** both C≡C triple bonds remain intact through the TS (1.249 / 1.261 Å, lengthened only
  slightly), and the product has two essentially unperturbed C≡C units

The product is therefore the unsymmetrical **1,3-diyne, p-Tol–C≡C–C≡C–Ph** (C₁₇H₁₂, 29 atoms),
with the tolyl-derived alkyne on one end and the phenyl-derived alkyne on the other. The new bond joins
the *terminal* carbon of R1 to the *brominated* carbon of R2, which is exactly the Cadiot–Chodkiewicz
regiochemistry and gives the head-to-head (unsymmetrical) diyne rather than the symmetrical dimers.

The IRC confirms the connection rather than just the imaginary frequency: following the mode downhill in
one direction gives C9–C20 = 1.49 Å with C20–Br stretched to 2.01 Å (products), and in the other gives
C9···C20 = 2.65 Å with C20–Br = 1.78 Å and Zn–C9 = 1.90 Å intact (reactants).

### 3.2 Zinc oxidation state

Zinc is **+2 at every stage**, and this is a formal/chemical assignment, not a Mulliken charge:

| species | ligands carried by Zn | formal Zn count |
|---|---|---|
| Zn(Pro)₂ | 2 × prolinate(−1) | +2 (d¹⁰) |
| (Pro)Zn–C≡C–p-Tol | prolinate(−1), acetylide(−1) | +2 (d¹⁰) |
| (Pro)ZnBr | prolinate(−1), bromide(−1) | +2 (d¹⁰) |

No ligand is redox-active and no Zn–Zn or Zn–H species appears, so no formal oxidation-state change is
possible along this path. Supporting evidence: every species is a closed-shell singlet; and in the
GFN2-xTB scan of a hypothetical oxidative addition of C20–Br across Zn (scan D) the energy rises to
~+50 kcal mol⁻¹ with **no Zn(IV) minimum**, collapsing instead directly to the C–C coupled product.
The coupling is therefore a **σ-bond metathesis / heterolytic ligand exchange at a fixed Zn(II) centre**,
not an oxidative-addition–reductive-elimination sequence.

---

## 4. Result 3 — balanced free-energy profile in ethanol

**Common reference:** Zn(Pro)₂ + R1 + R2 in SMD(ethanol), 298.15 K, 1 atm.
All values in kcal mol⁻¹. "wB97X-D" is the same protocol with the wB97X-D/def2-TZVP single points.

| state | description | ΔG₂₉₈ (B3LYP-D3) | ΔG₂₉₈ (wB97X-D) | ΔG₃₉₈ |
|---|---|---|---|---|
| **S0** | Zn(Pro)₂ + R1 + R2 | 0.0 | 0.0 | 0.0 |
| **S1** | Zn(Pro)₂·R1 encounter complex + R2 | *not resolved — §7.3* | | |
| **S2a** | [TS_CH]‡ + R2 | **+38.4** | +39.3 | +43.3 |
| **S2b** | (Pro)Zn–C≡C–p-Tol · (ProH) O-bound + R2 | +30.6 | +29.8 | +35.3 |
| **S3** | (Pro)Zn–C≡C–p-Tol + ProH + R2 | **+12.3** | +11.1 | +12.4 |
| **S4** | (Pro)Zn–C≡C–p-Tol · R2 + ProH | +24.7 | +24.3 | +30.0 |
| **S5a** | [TS_coupling]‡ + ProH | **+51.6** | +57.9 | +57.1 |
| **S5b** | (Pro)ZnBr · diyne + ProH | **−19.0** | −14.7 | −13.5 |
| **S6** | (Pro)ZnBr + ProH + diyne | **−22.3** | −19.1 | −22.5 |

### 4.1 The balanced reactions

| # | balanced equation | ΔG₂₉₈ | ΔG₃₉₈ |
|---|---|---|---|
| R-1 | Et₂Zn + 2 ProH → Zn(Pro)₂ + 2 C₂H₆ | −65.9 | −64.4 |
| R-2 | **Zn(Pro)₂ + R1 → (Pro)Zn–C≡C–p-Tol + ProH** (terminal-alkyne activation) | **+12.3** | +12.4 |
| R-3 | **(Pro)Zn–C≡C–p-Tol + R2 → (Pro)ZnBr + p-Tol–C≡C–C≡C–Ph** (coupling) | **−34.6** | −34.9 |
| R-4 | **Zn(Pro)₂ + R1 + R2 → (Pro)ZnBr + ProH + diyne** (net finite path) | **−22.3** | −22.5 |
| R-5 | R1 + R2 + Cs₂CO₃ → diyne + CsBr + CsHCO₃ (base-balanced net) | −54.6 | −54.0 |
| R-6 | ProH + Cs₂CO₃ → CsPro + CsHCO₃ (base reservoir) | −5.1 | −5.2 |

R-4 is the finite path that this study actually computed: the zinc species is **not** returned to
Zn(Pro)₂, so no catalyst-regeneration step and no cycle closure is claimed. R-5 is the reaction as it is
actually written with the base present, and it is much more exergonic because Cs₂CO₃ removes the HBr
that the proline shuttle would otherwise retain.

### 4.2 Retained zinc species and exchanged reservoirs

- **Retained zinc species:** **(S)-prolinatozinc(II) bromide, (Pro)ZnBr** — 18 atoms, Zn still Zn(II),
  still carrying one bidentate prolinate, now with bromide instead of the acetylide. Its computed
  geometry has Zn–O 1.98 Å, Zn–N 2.07 Å, Zn–Br 2.36 Å and no Zn–C bond.
- **Proton/ligand reservoir:** L-proline. It is consumed in R-2 and regenerated in R-3, so it is
  formally a catalyst in the proton-transfer sense, but it is also the ligand reservoir. Its two
  protonation states were both computed (zwitterion and neutral, §7).
- **Base reservoir:** Cs₂CO₃/CsHCO₃. The prolinate/base couple R-6 is favourable by 5.1 kcal mol⁻¹,
  so Cs₂CO₃ can act both as a HBr scavenger (R-5) and as a sink for proline, but the finite path R-4
  is already balanced **without** it — proline alone suffices to carry the proton.
- **Halide reservoir:** Br⁻ is transferred from carbon to zinc; no free Br⁻ is required in the path.

### 4.3 Thermodynamic relationships inside the finite path

- Terminal-alkyne activation is **slightly endergonic** (+12.3). The zinc acetylide is a genuine but
  modest thermodynamic sink, not a strongly stabilised species.
- Coupling is **strongly exergonic** (−34.6), which is what pulls the sequence forward; the overall
  finite path is downhill by 22.3 kcal mol⁻¹.
- The two bound adducts (S2b and S4) lie **above** their separated counterparts at the 1 atm standard
  state (+18.3 and +12.3 kcal mol⁻¹ respectively). This is the ordinary translational/rotational
  entropy penalty for association in a 1 atm ideal-gas standard state, not a strained structure; it is
  why the 1 atm convention matters when a bimolecular adduct is compared with separated molecules.

---

## 5. Result 4 — principal activation demand

Two product-forming transformations were carried to a validated saddle: the **prolinate-assisted C–H
deprotonation** of the terminal alkyne (`TS_CH`) and the **C(sp)–C(sp) coupling** (`TS_coupling`).
They point in opposite directions depending on which criterion is used, and that is the substance of the
answer, not an ambiguity to be smoothed over.

| step | local barrier | height on the common reference | difference | wB97X-D local | wB97X-D height |
|---|---|---|---|---|---|
| C–H activation (`TS_CH`) | **38.4** (upper bound, §7.3) | **+38.4** | 0.0 | 39.3 | 39.3 |
| coupling (`TS_coupling`) | **26.9** | **+51.6** | **24.7** | 33.6 | 57.9 |

**The principal activation demand is the coupling step, judged by the height on the common balanced
reference: its saddle is the highest point on the profile at +51.6 kcal mol⁻¹, 13.2 kcal mol⁻¹ above the
C–H saddle.**

**Why the two quantities differ, and why they invert the ordering of the steps.**

- The **local barrier** is `G(TS) − G(immediately preceding reactant-side minimum)`. It is the barrier of
  an elementary step.
- The **height on the common reference** is `G(TS mixture) − G(Zn(Pro)₂ + R1 + R2)`. It also contains the
  free energy of the precursor state itself, i.e. the thermodynamic pre-equilibrium needed to reach the
  step. Algebraically the difference is *exactly* that precursor's free energy relative to the reference,
  and it can be read straight off the profile.
- For the coupling the precursor is the (Pro)Zn–C≡C–p-Tol·R2 encounter complex plus a free proline,
  **S4 = +24.7**; hence 26.9 + 24.7 = 51.6. That 24.7 kcal mol⁻¹ is the price of the endergonic C–H step
  (+12.3) plus the entropy of binding R2 to the zinc acetylide (+12.3). It has to be paid before the
  coupling saddle can be reached, so it belongs in the overall demand even though it is not part of
  the barrier.
- For the C–H step the precursor used here is the separated Zn(Pro)₂ + R1 reference state, so the
  difference is zero **by construction, not by physics**. A bound encounter complex would lower the local
  barrier and push the difference positive; the 38.4 figure is therefore an *upper bound* on the local
  C–H barrier (§7.3). If the encounter complex binds by ~12 kcal mol⁻¹ the C–H local barrier would fall
  to the same ~26 kcal mol⁻¹ range as the coupling's.
- Neither number is a turnover frequency, a steady-state energy span, or a rate-limiting-step assignment
  for a full catalytic cycle; only the finite product-forming path was computed. The coupling saddle is
  the highest point of the *computed* path, and on that basis it is what heating has to overcome.

---

## 6. Result 5 — the 125 °C effect

### 6.1 Kinetic model

A **conditional Eyring estimate for one elementary step**:

k(T) = (k_B T / h) · exp(−ΔG‡/RT),  t₁/₂ = ln 2 / k

- ΔG‡ is the computed local barrier of the coupling step (26.9 kcal mol⁻¹ at 298.15 K).
- Transmission coefficient 1. The standard state is 1 atm; the 1 M variant is given because rate laws
  use concentrations (converting 1 atm → 1 M changes ΔG‡ by RT·ln 24.46 per unit change in the number
  of solute molecules: +1.89 kcal mol⁻¹ at 298 K, +2.53 at 398 K).
- This is a **pseudo-first-order, unimolecular interpretation of one step**. It is not a turnover
  frequency, not a steady-state rate, and not a comparison with any measured rate. No reactant
  concentrations are assumed beyond the standard state.
- It deliberately uses the **local** barrier (26.9), not the reference height (51.6). Feeding the height
  into Eyring would describe a composite sequence rather than an elementary step; those numbers are
  present in `outputs/profile_analysis.json` but are labelled as such and are not used here.

### 6.2 Numbers

| T | ΔG‡ used | k / s⁻¹ | t₁/₂ |
|---|---|---|---|
| 298.15 K | 26.9 (computed at 298) | 1.13 × 10⁻⁷ | **7.1 × 10¹ days** |
| 398.15 K | 26.9 (298 K value held fixed) | 1.37 × 10⁻² | 50 s |
| 398.15 K | 27.1 (**recomputed** at 398 K) | 1.06 × 10⁻² | **1.1 min** |

### 6.3 What this explains about heating to 125 °C

The computed barrier is almost **temperature-independent**: recomputing all free energies at 398.15 K
changes ΔG‡ by only +0.2 kcal mol⁻¹ (26.9 → 27.1). Nearly the whole acceleration therefore comes from
the exponential term and the T prefactor, not from a temperature-dependent barrier:
k(398)/k(298) ≈ 9 × 10⁴.

Concretely, the same elementary step has a half-life of about 71 days at room temperature and about
one minute at 125 °C. That is the expected signature of a reaction that is *thermodynamically*
quite favourable (R-4 is −22.3 kcal mol⁻¹) but *kinetically* blocked by a ~27 kcal mol⁻¹ barrier at
ambient temperature, and which therefore requires heating to proceed on a practical timescale. Nothing
in this estimate says the 125 °C reaction is fast in an absolute sense, and nothing in it is a
turnover frequency.

---

## 7. Validation status, unresolved alternatives and limitations

### 7.1 Validated

- **`TS_coupling`**: one imaginary frequency, **461.75i cm⁻¹**, whose mode is the C9–C20 approach.
  Geometry: C9–C20 2.045 Å, C20–Br 1.865 Å, Zn–C9 1.981 Å, Zn···Br 3.209 Å (bromide is *not* yet on
  zinc at the saddle).
- **IRC of `TS_coupling`**: both directions descend from the saddle; the forward branch forms C9–C20
  and stretches C20–Br, the reverse branch restores the intact acetylide and the intact alkynyl bromide.
  This is the connectivity evidence for §3.
- **`TS_CH`**: one imaginary frequency, **−1082.41i cm⁻¹** (IR intensity 11351 km mol⁻¹), whose mode is
  the coupled C9–H / O21–H proton motion. Geometry: C9–H 1.407 Å, O21–H 1.196 Å, C9···O21 2.602 Å —
  a proton roughly midway between the alkyne carbon and the carboxylate oxygen, in the same region the
  constrained scan located (§7.3).
- **`PC_coupling`**: a genuine minimum (47 atoms, lowest frequency 17.9 cm⁻¹, no imaginary mode);
  C9–C20 1.364 Å, C20–Br 3.779 Å (broken), Zn–Br 2.377 Å (formed).
- All other profile minima are computed `Opt Freq` minima with no imaginary frequency, except as noted.
- **`ZnPro2_R1_Hbond` was discarded.** Its optimisation produced a chemically unreasonable isomer
  (one prolinate nitrogen lost its hydrogen and is not bound to Zn, the other became NH₂⁺, and the
  alkyne formed a Zn–C bond); its SVP energy lies 122 kcal mol⁻¹ above separated ZnPro₂ + R1, which is
  impossible for an encounter complex. It is **not** used anywhere in the profile. The intended
  replacement, `RC_CH`, has a DFT single point but no converged `Opt Freq` minimum (§7.3), so S1 is
  left out of the free-energy profile.

### 7.2 Not fully resolved — recorded as alternatives, not as exclusions

| # | alternative | status |
|---|---|---|
| A-1 | **Cs₂CO₃-first deprotonation**: Cs₂CO₃ deprotonates R1 to a cesium acetylide, which then transmetalates to zinc. This would bypass the prolinate-assisted C–H step and could be much faster. | **Not computed.** The encumbrance is a Cs-containing transition state; it is chemically the most likely reason the experiment uses a carbonate base, and the computed proline-only C–H activation (§7.3) is slow enough to be consistent with that need. |
| A-2 | **Zn–Br-assisted four-centre coupling** (bromide bridging Zn and C20 in the TS) | DFT TS search run; did not converge within the compute budget. The computed `TS_coupling` has Zn···Br = 3.21 Å, i.e. essentially unassisted. |
| A-3 | **Carbozincation / β-Br elimination** (C20 adds to the Zn–C bond, then β-bromide elimination) | DFT TS search run; did not converge. GFN2-xTB scans put this path ≥ 5 kcal mol⁻¹ above the metathesis path. |
| A-4 | **Oxidative addition of C20–Br to Zn(IV)** then reductive elimination | Ruled out at the xTB level only (no Zn(IV) minimum, energy rises to ~+50 kcal mol⁻¹ and collapses to C–C coupling). Not a DFT exclusion. |
| A-5 | Proline released as the **neutral** rather than zwitterionic form | Changes R-2 from +12.3 to about +22 (the neutral form is 9.8 kcal mol⁻¹ higher in SMD ethanol). This propagates into every state that carries a free proline. |
| A-6 | Explicit ethanol molecules / microsolvation of the separated ions | Not included; continuum SMD only. |

### 7.3 The C–H activation step

**A validated saddle now exists.** `TS_CH` (`code/g16/TS_CH_v4_optfreq.com`,
`Opt=(TS,CalcFC,NoEigenTest,MaxStep=10) Freq`) converged to a first-order saddle with exactly one
imaginary frequency, **−1082.41i cm⁻¹** (IR intensity 11351 km mol⁻¹). The mode is the coupled C9–H /
O21–H proton motion; the geometry has C9–H 1.407 Å, O21–H 1.196 Å, C9···O21 2.602 Å. It lies in the same
region that the constrained scan below located, which is an independent consistency check between the
two approaches.

| quantity (`TS_CH`) | value |
|---|---|
| ΔG‡ above the common reference, `G(TS_CH + R2) − G(ZnPro2 + R1 + R2)` | **+38.4** kcal mol⁻¹ |
| same, wB97X-D/def2-TZVP single points | +39.3 |
| same, RRHO instead of mRRHO | +36.3 |
| same, recomputed at 398.15 K | +43.3 |
| imaginary frequency | −1082.41i cm⁻¹ |

Before the saddle was found, the deprotonation coordinate was mapped with a **relaxed scan at two frozen
coordinates** (C9–H and the transferring O–H held on the C9···O line, everything else optimised),
starting from the GFN2-xTB maximum:

| C9–H / Å | O–H / Å | E(SVP) / Ha | ΔE vs the O-bound proline adduct |
|---|---|---|---|
| 4.366 (adduct minimum) | 1.036 | −2927.442375 | 0.0 |
| 1.420 | 1.126 | −2927.422315 | +12.6 |
| **1.350** | **1.196** | **−2927.419746** | **+14.2** ← constrained maximum |
| 1.280 | 1.266 | −2927.420298 | +13.9 |

The three scanned points span only 1.6 kcal mol⁻¹ about the maximum, so the barrier region is very flat
and the constrained maximum is only weakly defined in height (it is well defined in position:
C9–H ≈ 1.35 Å, O–H ≈ 1.20 Å). This is why the unconstrained saddle was pursued: the constrained scan is
consistent with `TS_CH`, but it is not used as the barrier value.

**What is *not* resolved: the reactant-side minimum of this step.** The reaction free energy R-2 (+12.3)
is a state function and is solid. The *local* barrier, however, needs the Zn(Pro)₂·R1 encounter complex,
and that minimum is not frequency-validated:

- An xTB-built adduct optimised (`ZnPro2_R1_Hbond`) to a chemically unreasonable isomer and was discarded
  (§7.1); its SVP energy is 122 kcal mol⁻¹ above separated ZnPro₂ + R1.
- Three further DFT attempts (`RC_CH`, v1–v4) either did not converge or oscillated on an extremely flat
  surface. The final attempt was still at Maximum Force ≈ 2 × 10⁻³ with ΔE < 10⁻⁵ Ha per step after 104
  of 150 allowed steps, i.e. it was walking on a plateau rather than converging to a well.
- Consequently the local C–H barrier quoted in §5 is referenced to the **separated** Zn(Pro)₂ + R1 state
  (50 atoms, identical composition to `TS_CH`). No encounter-complex stabilisation is credited, so
  **38.4 kcal mol⁻¹ is an upper bound** on the true local barrier. It is reported as the local barrier
  only because it is the only reactant-side reference that is fully balanced; it is *not* evidence that
  the C–H step is intrinsically harder than the coupling.

**IRC of `TS_CH`.** Both directions were integrated from the saddle checkpoint (GS2, RCFC, step size 5,
30 points each; jobs `irc-ts-ch-forward-v1`, `irc-ts-ch-reverse-v1`, both terminating normally). Both
branches descend monotonically away from the saddle region, and they separate the proton onto opposite
partners:

| IRC branch | C9–H / Å | O21–H / Å | C9···O21 / Å | Zn–C9 / Å | ΔE at last point vs saddle |
|---|---|---|---|---|---|
| Gaussian "forward" → **reactant side** | 1.129 | 1.580 | 2.708 | 2.274 | −0.00631 Ha (−4.0 kcal mol⁻¹), still descending |
| Gaussian "reverse" → **product side** | 1.688 | 1.039 | 2.725 | 2.067 | −0.00209 Ha (−1.3 kcal mol⁻¹), still descending |

- The reactant-side branch re-forms the alkyne C–H bond and leaves R1 bound to zinc through C9
  (Zn–C9 2.27 Å). That is a Zn(Pro)₂·R1 encounter complex, the species `RC_CH` was meant to represent.
- The product-side branch puts the proton on the carboxylate oxygen (O–H 1.04 Å) and shortens Zn–C9
  to 2.07 Å. That is the zinc acetylide·proline adduct, S2b.
- So `TS_CH` connects the encounter complex to S2b, which is the assignment used in §4 and §5.

Both branches stopped at the 30-point limit before reaching a stationary point. The surface is very flat:
−4 and −1.3 kcal mol⁻¹ electronic energy after about 1.6 amu^½ bohr. This confirms what the `RC_CH`
optimisations found: the reactant-side well is shallow and poorly defined. The IRC therefore validates the
*connection* but does not give the encounter-complex free energy. The 38.4 kcal mol⁻¹ upper bound on the
local C–H barrier, referenced to separated Zn(Pro)₂ + R1, stands unchanged. The IRC adds only that the
saddle lies at least ~4 kcal mol⁻¹ (electronic, SVP) above the reactant-side well; it does not say how
far that well lies below the separated reactants. The first IRC points lie about 0.5 kcal mol⁻¹ above the optimised
saddle energy, a small ridge-flatness artefact of the very soft proton-transfer mode. It does not affect
the direction assignment.

### 7.4 Other limitations

- **Standard state.** The profile is 1 atm throughout. Every reported step is atom-balanced, but the
  number of solute molecules is *not* constant: the reference and S3/S6 contain three solute species,
  while S2a, S2b, S4, S5a and S5b contain two (one species has been bound). Converting 1 atm → 1 M
  therefore does **not** cancel for those states: each moves down by RT ln 24.46 = 1.89 kcal mol⁻¹ at
  298.15 K (2.53 at 398.15 K). On a 1 M basis the C–H saddle is +36.5 and the coupling saddle +49.7
  instead of +38.4 and +51.6. **The local barriers are unaffected**, because a saddle and its immediate
  precursor are both single species (Δν = 0). This is the one place where the standard-state choice
  matters, and it is reported explicitly rather than absorbed.
- **Entropy of binding.** Comparing a bound adduct with two separated molecules at 1 atm carries the
  full translational entropy penalty; this is why S2b and S4 sit above their separated counterparts.
  A 1 M or explicit-solvent treatment would shift these states by a few kcal mol⁻¹ but does not change
  the ordering of the saddle.
- **Single conformer per species.** One conformer per minimum was carried through; no systematic
  conformer search was done on the zinc complexes, so the reported ΔG values carry an unquantified
  conformational uncertainty.
- **Local-barrier ordering between the two steps is not robust.** With the C–H local barrier referenced
  to the separated state (an upper bound, §7.3), the C–H step shows the larger *local* barrier
  (38.4 vs 26.9) while the coupling shows the larger *height* (51.6 vs 38.4). A bound Zn(Pro)₂·R1
  encounter complex would lower the C–H local barrier and could invert the local ordering; it cannot
  change the height ordering, which is built only from validated states.
- **Dispersion and functional sensitivity.** wB97X-D single points change the coupling local barrier
  from 26.9 to 33.6 kcal mol⁻¹ — a large sensitivity that reflects the different description of the
  Zn···Br / C···C region. The two functionals agree on the *ordering* of states, but the absolute
  barrier should be read with this ~7 kcal mol⁻¹ spread in mind.
- **No catalyst regeneration, no cycle closure, no TOF.** Out of scope by construction.
