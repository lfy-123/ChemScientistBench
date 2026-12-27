# Local N-N bond formation between a Ru-bda nitrido complex and NH₃: mechanism and the ligand's role

**System studied.** The intact RuC₂₂H₁₆N₅O₄ cation (charge +1) with both pyridines and the
complete bda framework, plus one neutral NH₃, in acetonitrile at 298.15 K.
**Level of theory.** ORCA 6.1.1, B97-3c composite method, CPCM(acetonitrile), `TightOpt`/`TightSCF`,
analytical frequencies at the same level. All Gibbs quantities are 298.15 K QRRHO values with an
explicit 1 mol L⁻¹ standard state (RT ln 24.4654 = 1.894 kcal mol⁻¹ applied once per solute species
that disappears between a two-solute reactant side and a one-solute product).

---

## 1. Direct answer

**The best-supported local account is a "swing-cap then attack" sequence, and its rate-limiting
feature is not the N-N bond step but a nearly free carboxylate motion of the bda ligand.**

1. **The resting state is a capped nitrido complex.** In the lowest closed-form singlet minimum
   (`obj_A_closed`) the terminal nitride (Ru-N = 1.658 Å) is capped by one oxygen of the ring-A bda
   carboxylate at **N···O = 2.011 Å** (Mayer bond order 0.276), while the *other* carboxylate
   (ring-B, O15) is the Ru-bound one at 2.063 Å. The nitride is therefore not a bare, exposed
   electrophile.
2. **The cap opens through a genuine but almost barrierless saddle.** An `OptTS` search located a
   first-order saddle 0.85 kcal mol⁻¹ (ΔG‡) / 1.00 kcal mol⁻¹ (ΔE‡) above that minimum with a single
   imaginary mode at -20.9 cm⁻¹ whose squared amplitude is **48 % on the ring-A carboxylate**, 1.3 %
   on the nitride and 0.1 % on Ru. Stepping ±0.30 Å along that mode and re-optimising returns the
   **closed** minimum on one side (N···O 2.011 Å, ΔG = -0.01) and an **open** minimum on the other
   (N···O 2.975 Å, ΔG = -1.42) -- a verified two-minimum connection. "Opening" is a carboxylate
   *swing*, not decoordination: the ring-B Ru-O bond stays at 2.04 Å and the ring-A carboxylate stays
   attached to its ring.
3. **N-N bond formation is downhill once the nitride is exposed.** NH₃ attack on the open form gives a
   N-N-bonded hydrazido adduct (`obj_adduct`, RuC₂₂H₁₉N₆O₄⁺) with **N-N = 1.448 Å**, Ru-N(nitride)
   1.815 Å, Mayer N-N bond order 0.80, and no imaginary frequencies; ΔG = **-3.20 kcal mol⁻¹** from
   open form + NH₃ (-5.16 kcal mol⁻¹ from the capped resting state + NH₃). The relaxed N-N
   dissociation curve in the open form is monotonic with **no electronic barrier** (10.17 kcal mol⁻¹
   to stretch N-N from 1.70 to 3.40 Å).
4. **The ligand then acts as a built-in proton relay.** In the adduct one NH proton is already
   hydrogen-bonded to the *same* ring-A carboxylate oxygen that had capped the nitride
   (N-H 1.083 Å, H···O 1.547 Å). Completing that transfer gives `obj_relay`: **N-N = 1.261 Å**
   (Mayer 1.44), **O-H = 0.974 Å** (Mayer 0.702), Ru-N 1.910 Å, all-real frequencies, and
   **ΔG = -17.95 kcal mol⁻¹** relative to the adduct (-23.11 kcal mol⁻¹ overall from
   A_closed + NH₃). A relaxed O···H scan from the adduct to the relayed product is monotonic within
   0.7 kcal mol⁻¹ and 17.4 kcal mol⁻¹ downhill.

**The competing direct attack on the capped nitride is not competitive in this model.** NH₃ cannot
form a N-N bond while the cap is engaged: the relaxed capped-form N-N scan shows the carboxylate
oxygen stays at 2.05-2.14 Å from the nitride for N-N ≥ 2.70 Å and only lets go (jumps to ≈2.95 Å)
once NH₃ is within ≈2.5 Å, i.e. the cap must be displaced *during* the attack. The best constrained
estimate of the direct-attack demand is **ΔG ≥ +9.1 kcal mol⁻¹** above A_closed + NH₃ (constrained
N-N = 2.70 Å stationary point, one soft NH₃ libration at -24.7 cm⁻¹), with a converged but
non-bond-forming `OptTS` at +5.74 kcal mol⁻¹ as a looser bound. Five `OptTS` attempts failed to give
a single-imaginary-mode saddle with a genuine N-N-forming coordinate, so **ΔG‡_direct is bounded, not
measured**.

**Ligand role, stated exactly.** The bda carboxylates do two distinct jobs with atom-resolved
evidence: (i) a *steric/electronic cap* that controls access to the nitride -- a geometric scan over
3154 clash-free ligand arrangements finds the closest achievable N(nitride)···O(carboxylate) contact
is 2.86 Å, but only for a narrow roll/azimuth/torsion window, with a **median of 4.57 Å** -- and
(ii) an *intramolecular proton acceptor/relay* positioned exactly where the N-N bond forms, which
converts a weakly bound N-N adduct (Mayer 0.80) into a strongly bound hydrazide (Mayer 1.44) at no
extra barrier. The ligand thus **gates** the reaction (it must move) and then **drives** the
proton-transfer half of it.

**What this finite model does not establish.** A connected 0.85 kcal mol⁻¹ path is not a prediction of
a global rate or of kinetic preference over all configurations: the model is a single-conformer-family
cluster in an implicit solvent, contains no redox step, no N₂ release, no diffusion, and no explicit
treatment of the 0.50 V / pH 15.1 reservoirs of the real electrolysis. See §7.

---

## 2. Starting structure and electronic description (Required result 1)

### 2.1 Composition, construction and verification

The bda ligand was built as 2,2′-bipyridine-6,6′-dicarboxylate, constrained to the cisoid inter-ring
torsion (N···N = 2.723 Å, bite 82.7°), and rigidly fitted onto octahedral directions with the two
pyridines and the bda N,N′ chelate (`code/search_nitride_access.py`). A kappa³-N,N′,O five-membered
chelate was tested first and rejected: the N,O chelate is strained (0.42 Å fit residual), so the
primary model is **kappa²-N,N′ bda with a terminal nitride and pendant carboxylates**, one of which
caps the nitride.

Element counts of the optimised structures confirm the inventory exactly: 48 atoms
Ru₁O₄C₂₂N₅H₁₆ for the complex and 52 atoms Ru₁O₄C₂₂N₆H₁₉ after NH₃ addition. Total charge +1 is
conserved through every step, including the internal proton transfer (changing a ligand's formal
charge does not change the assembly's net charge). Files:
`outputs/atom_map.json`, `outputs/execution_jobs/job_3a4e7ebb00b24352ab88a213ea3e0310/A_closed_s_optfreq.xyz`,
`.../job_ecb2b19940f94086a37479b186f1b37e/A_closed_bridge_optfreq.xyz`.

### 2.2 Two closed-form singlet minima -- the cap is a real contact

Two distinct closed-form minima were found, both true minima (144/144 real modes, lowest 18.2 and
27.3 cm⁻¹):

| quantity | `A_closed_s` | `A_closed_bridge` (reference) |
|---|---|---|
| Ru-N(nitride) / Å | 1.626 | **1.658** |
| N(nitride)···O(cap) / Å | 2.162 | **2.011** |
| Ru-O(cap) / Å | 3.134 | 3.036 |
| Ru-O(ring-B carboxylate) / Å | 2.217 | 2.063 |
| Ru-N(py) / Å | 2.235, 2.146, 2.466, 2.114 | **2.133, 2.079, 2.174, 2.084** |
| G (Hartree) | -1516.78213494 | **-1516.79014332** |

`A_closed_bridge` is 5.03 kcal mol⁻¹ below `A_closed_s` (its pyridine trans influence is relieved:
2.466 → 2.174 Å) and is used as the closed-form reference; `A_closed_s` is retained as a conformer
control because the cap-opening saddle does *not* connect to it (§3.1).

### 2.3 Electronic description

* **Ground state is singlet.** The closed-form triplet lies **+23.47 kcal mol⁻¹** in ΔG
  (+25.3 kcal mol⁻¹ in ΔE) above the singlet. The triplet optimisation converged to S² = 2.007
  (negligible spin contamination) but **lost the cap** (N···O 4.77 Å, Ru-O 2.38 Å) and collapsed to
  the same structure from both the closed and the open starting points. The capped contact is
  therefore a **singlet-state feature**, and the open-shell surface is not competitive here.
* **Ru-N(nitride) is a multiple bond.** Mayer bond order **2.186** in the capped singlet -- consistent
  with a formally Ru≡N-type terminal nitride. The cap is weak by comparison (**0.276**) yet
  structurally decisive.
* Charges: Loewdin Ru +0.176, capping O -0.553, nitride N +0.178; Mulliken Ru +0.422, O(cap) -0.387,
  N(nitride) -0.095. The nitride N is the most electropositive nitrogen in the molecule, as expected
  for the electrophilic site that NH₃ must attack. HOMO-LUMO gap 2.06 eV (B97-3c orbitals).

### 2.4 What the bonding environment means for access to the nitrogen site

A dedicated geometric scan (3154 clash-free roll/azimuth/carboxyl-torsion combinations, clash
thresholds d_min ≥ 2.60 Å, d_RuO ≥ 4.0 Å, d_CC ≥ 3.10 Å) quantifies how hard it is for *either*
carboxylate to reach the nitride:

* closest achievable N(nitride)···O = **2.86 Å** (needs roll 324°, azimuth 222°, torsion 278°),
* 5th percentile 3.20 Å, **median 4.57 Å**, maximum 5.73 Å (1577 samples per carboxylate).

So the ligand *can* cap the nitride, but only in a narrow conformational window -- which is exactly
what is observed: the optimised cap is 2.01 Å, and the whole reaction hinges on swinging it away.

---

## 3. Candidate mechanisms, saddles and finite paths (Required result 2)

### 3.1 Cap opening: a verified saddle connecting two minima

Input deck `code/orca/TS_open_v3.inp` (B97-3c/CPCM, `OptTS Freq`, `TS_Mode {B 3 47}`, three active
atoms, `Recalc_Hess 8`). Converged in 17 cycles with **exactly one imaginary frequency, -20.9 cm⁻¹**.

| quantity | value |
|---|---|
| G(TS_open) / Hartree | -1516.78878844 |
| E(TS_open) / Hartree | -1517.082925942449 |
| imaginary frequency | -20.9 cm⁻¹ (1 mode; next mode +27.5 cm⁻¹) |
| N···O(cap) at the saddle / Å | 2.514 |
| Ru-N(nitride) at the saddle / Å | 1.623 |
| imaginary-mode amplitude on ring-A carboxylate | **0.477** (fraction of squared norm) |
| on nitride N / on Ru | 0.013 / 0.001 |
| O(cap)-N relative displacement | 0.626 Å (the dominant coordinate) |

**Connection verified numerically**, not assumed: displacing the converged saddle by ±0.30 Å along the
imaginary mode and re-optimising without constraints gives

* **- side → closed minimum**: N···O 2.011 Å, Ru-O(ring-B) 2.063 Å, G = -1516.79015787 (ΔG = -0.01
  vs `A_closed_bridge`), 144/144 real modes;
* **+ side → open minimum**: N···O 2.975 Å, Ru-O(ring-B) 2.041 Å, Ru···O(cap) 3.833 Å,
  G = -1516.79240179 (ΔG = -1.42), 144/144 real modes.

Hence, with the route formula and the **actual reactant state this saddle connects to**:

> **ΔG‡_open = G(TS_open) - G(A_closed) = 0.85 kcal mol⁻¹**
> **ΔE‡_open = 1.00 kcal mol⁻¹**

Two independent open-form minima exist: the saddle's + branch (-1.42) and a separately optimised
`A_open_s` (-1.96, N···O 2.871, Ru-O15 2.041). They are conformers 0.54 kcal mol⁻¹ apart, not
different chemical species; `ΔG(closed → open) = -1.96 kcal mol⁻¹` for the more stable one. In every
open form the ring-B Ru-O bond is intact (2.04 Å): **the ligand never dissociates, it swings.**

Consistency cross-check: an independent relaxed scan of the same N···O coordinate (2.10 → 3.10 Å,
`code/orca/scan_open_NO.inp`) shows only a 1.25 kcal mol⁻¹ maximum at 2.475 Å -- i.e. the same very
flat, ~1 kcal mol⁻¹ feature, with the cap already effectively free beyond 2.6 Å. The two methods
agree that this coordinate is soft, which is why the harmonic-TST rate below is quoted only as an
order of magnitude.

### 3.2 Direct attack on the capped nitride: bounded, not measured

The encounter complex (`D_encounter`, NH₃ 3.524 Å from the nitride, cap intact at 2.027 Å) puts NH₃
3.05 kcal mol⁻¹ *below* separated A_closed + NH₃ in electronic energy, but its optimisation did not
converge (156 cycles, `MaxIter`) and it carries no thermochemistry, so it cannot serve as a Gibbs
reference.

Five `OptTS` attempts were made (v1 free cone approach, v2 from the capped-scan maximum, v3 with
three active atoms from the N-N = 2.70 Å shoulder). Outcomes:

| attempt | result |
|---|---|
| v1 (free 5-coordinate guess) | 6 imaginary modes at the final geometry -- not a saddle |
| v2 (from capped N-N scan maximum) | job lost with the host (partial: 2 imaginary, -98.1/-26.8 cm⁻¹) |
| v3 (3 active atoms, N-N = 2.70 shoulder) | converged, **one imaginary mode -24.1 cm⁻¹**, but it is an **NH₃ rotation/libration** (H49/H50/H51 carry 0.67/0.62/0.33 of the squared amplitude; N-N relative motion only 0.13 Å) at N-N 3.358 Å -- **not an N-N-forming saddle** |

Because no valid N-N-forming saddle could be located, the direct demand is reported as a **bound**,
using two independent stationary points:

* **constrained shoulder** at N-N = 2.700 Å (`code/orca/shoulder_NN270_optfreq.inp`, N···O(cap)
  2.141 Å, one soft NH₃ libration at -24.7 cm⁻¹): ΔG = **+9.11 kcal mol⁻¹**, ΔE = -0.64 kcal mol⁻¹
  relative to A_closed + NH₃ (the large ΔG/ΔE gap is the entropy of freezing a freely rotating NH₃).
* **converged but non-bond-forming saddle** v3: ΔG = **+5.74 kcal mol⁻¹**, ΔE = -2.67 kcal mol⁻¹.

> **ΔG‡_direct ≥ 5.7-9.1 kcal mol⁻¹ (bounded, not measured)**, versus **ΔG‡_open = 0.85**.

The structural reason is in the capped-form relaxed N-N scan (`code/orca/scan_capped_NN.inp`, 3.30 →
1.90 Å), which tracks the capping oxygen atom by atom:

| N-N / Å | 3.30 | 3.10 | 2.90 | 2.70 | 2.50 | 2.30 | 2.10 | 1.90 |
|---|---|---|---|---|---|---|---|---|
| N···O(cap) / Å | 2.15 | 2.05 | 2.09 | 2.14 | **2.98** | 2.93 | 2.97 | 3.02 |
| ΔE / kcal mol⁻¹ (vs 1.90) | 12.58 | 7.90 | 8.60 | 10.03 | 7.28 | 2.59 | 1.38 | 0.00 |

The cap stays engaged until NH₃ is within ~2.5 Å and then **snaps open** -- the direct attack must
pay for cap displacement as it forms the bond, which is precisely the motion that the open-first
route performs for free. (Note the electronic profile is non-monotonic: the constrained points at
3.10-2.70 Å sit above both endpoints, which is the signature of the cap/NH₃ mutual repulsion before
the cap releases.)

### 3.3 N-N formation and the adduct

From the open form, NH₃ binds the nitride. `obj_adduct` (52 atoms, RuC₂₂H₁₉N₆O₄⁺, charge +1,
singlet, 156/156 real modes):

| quantity | value |
|---|---|
| N(nitride)-N(ammonia) / Å | **1.448** |
| Ru-N(nitride) / Å | 1.815 (from 1.619 in the open form) |
| Ru-N(ammonia) / Å | 2.857 (no bond: Mayer 0.00) |
| Mayer bond order N-N | **0.800** |
| Ru-N(nitride) Mayer | 1.685 |
| one N-H / Å, H···O(cap) / Å | 1.083, **1.547** |
| N···O(cap) / Å | 3.018 (cap fully displaced) |
| ΔG(open + NH₃ → adduct) / kcal mol⁻¹ | **-3.20** |
| ΔG(closed + NH₃ → adduct) / kcal mol⁻¹ | **-5.16** |
| ΔE(closed + NH₃ → adduct) / kcal mol⁻¹ | -18.62 |

Arithmetic (1 M): [G(adduct) - G(A_closed) - G(NH₃)] = [-1573.32161171 - (-1516.79014332) -
(-56.52626292)] Ha = -0.00520547 Ha = -3.267 kcal mol⁻¹, plus the -1.894 kcal mol⁻¹ standard-state
term for two solute reactants → one product = **-5.16 kcal mol⁻¹**.

The connectivity is Ru-N(H)-NH₂ (a hydrazido-type adduct), not a Ru-NH₃···N hydrogen bond: the
ammonia nitrogen has no bond to Ru and a 0.80-order bond to the nitride. The relaxed N-N
dissociation curve on the open form (1.70 → 3.40 Å) rises monotonically to +10.17 kcal mol⁻¹ with no
maximum, so in the open form **N-N formation itself has no electronic barrier**.

### 3.4 Proton relay to the ligand (Required result 3)

The adduct already directs one N-H at the ring-A carboxylate oxygen (H···O 1.547 Å). Completing the
transfer (`obj_relay`, same 52-atom inventory, charge +1, singlet, 156/156 real modes):

| quantity | adduct | relayed product |
|---|---|---|
| N-N / Å | 1.448 | **1.261** |
| Mayer N-N | 0.800 | **1.440** |
| N-H / Å | 1.083 (H-bonded) | 1.021, 1.015 (two N-H) |
| O(cap)-H / Å | 1.547 (H···O) | **0.974** (covalent) |
| Mayer O-H | -- | **0.702** |
| Ru-N(nitride) / Å | 1.815 | 1.910 |
| Loewdin O(cap) | -0.639 | -0.488 |
| Loewdin N(ammonia) | -0.211 | -0.172 |
| ΔG vs adduct / kcal mol⁻¹ | 0 | **-17.95** |
| ΔG vs A_closed + NH₃ / kcal mol⁻¹ | -5.16 | **-23.11** |

The proton sits on the carboxylate (O-H 0.974 Å, Mayer 0.702) and the N-N bond contracts by 0.19 Å
with its bond order rising from 0.80 to 1.44 -- the ligand has accepted a proton and, in doing so,
stabilised the N-N unit. A relaxed O···H scan from the adduct geometry to the relayed product
(`code/orca/scan_relay_OH.inp`, O-H 1.55 → 0.97 Å) is essentially monotonic: a 0.68 kcal mol⁻¹
shoulder near O-H 1.32 Å, then **-17.4 kcal mol⁻¹** to the product. Electronically the proton
transfer is barrierless within the resolution of a relaxed scan; its Gibbs driving force is
-17.95 kcal mol⁻¹.

**The proton acceptor is the same oxygen that capped the nitride.** That is the atom-resolved
statement of the ligand's second role: the cap that must be displaced to let NH₃ in is also the
base that removes the proton afterwards.

---

## 4. Why this account is preferred over the local competition

| route | highest point on the connected path | status |
|---|---|---|
| **open first, then N-N** (`A_closed → TS_open → open → +NH₃ → adduct → relay`) | **+0.85 kcal mol⁻¹** (saddle, verified connection) | supported |
| direct attack on capped nitride | **≥ +5.7 to +9.1 kcal mol⁻¹** (bound; no valid saddle) | disfavoured |
| triplet surface | +23.5 kcal mol⁻¹, and it loses the cap | not competitive |
| open-form N-N formation | no electronic barrier; adduct at -3.2 | not rate-limiting |
| proton relay | ≤0.7 kcal mol⁻¹, -17.95 kcal mol⁻¹ | not rate-limiting |

The comparison is finite and local: it compares two activation demands on the same B97-3c/CPCM
surface with the same 1 M convention, and it does **not** claim a global ranking of every conceivable
route. Its honest content is: *within the tested candidate set, the nitride's capping carboxylate --
not the N-N bond -- is the control point, and everything after cap opening is thermodynamically
favourable.*

Applying harmonic TST with unit transmission (k = k_BT/h · exp(-ΔG‡/RT)) for orientation only:
k(0.85 kcal mol⁻¹) ≈ 1.5 × 10¹² s⁻¹ versus k(9.11) ≈ 1.3 × 10⁶ s⁻¹, a factor ~10⁶. A 0.8 kcal mol⁻¹
barrier is at the edge of what a composite-DFT harmonic surface can resolve, so this is quoted as
"the cap is labile on the reaction timescale", not as a rate constant.

---

## 5. Inventory and stoichiometry used for every number

Every elementary step keeps the atoms and the total charge:

| step | inventory change | charge |
|---|---|---|
| A_closed → A_open | none (conformational, carboxylate swing) | +1 |
| A_closed + NH₃ → adduct | +NH₃ (RuC₂₂H₁₆N₅O₄ + NH₃ → RuC₂₂H₁₉N₆O₄) | +1 |
| adduct → relayed product | internal proton transfer, no net change | +1 |

Standard-state treatment: unimolecular steps (closed→open, saddle, adduct→relay) carry no correction;
bimolecular associations (A_closed/A_open + NH₃ → adduct) carry -1.894 kcal mol⁻¹. Electronic
energies (ΔE) and Gibbs energies (ΔG) are reported separately throughout, and the N-N approach
profiles are labelled as electronic energies because they are constrained scans, not Gibbs surfaces.

---

## 6. What the finite model establishes, and what it does not

**Establishes (within the tested domain):**

* a chemically admissible singlet resting state with a real, quantified nitride-carboxylate contact
  (2.011 Å, Mayer 0.276) and a quantified ligand conformational barrier to closing that contact
  (closest 2.86 Å; median 4.57 Å over 3154 arrangements);
* a first-order saddle with a verified two-minimum connection and a single imaginary mode whose
  character is carboxylate motion, giving ΔG‡_open = 0.85 kcal mol⁻¹;
* a connected, atom-mapped route to a N-N-bonded hydrazido adduct (N-N 1.448 Å) and to a
  proton-relayed hydrazide product (N-N 1.261 Å, O-H 0.974 Å) with consistent inventories;
* atom-resolved evidence that the ligand's carboxylate is both the access gate and the proton
  acceptor, with the same oxygen atom playing both roles.

**Does not establish:**

* any global kinetic preference, rate law, TOF or N₂ yield -- the model has no N₂ release step, no
  second oxidation, no redox reservoir and no diffusion;
* a measured ΔG‡_direct: no valid N-N-forming saddle was found (five attempts), so only bounds
  (+5.7 to +9.1 kcal mol⁻¹) are quoted;
* the true solution free-energy surface: CPCM is a continuum, QRRHO entropy is harmonic, and several
  key modes (cap swing 20.9 cm⁻¹, NH₃ libration 24.7 cm⁻¹) are far below the harmonic regime;
* the experimental catalyst itself: the calculations use two pyridines (as specified) whereas the
  experimental catalysts carry NH₃ axial ligands, as flagged in `data/observations.json` (obs_02).

---

## 7. Limitations and unresolved work (honest record)

1. **No verified direct-attack saddle.** Five `OptTS` attempts: v1 gave six imaginary modes; v2 was
   lost with a host failure; v3 converged to an NH₃ rotation mode, not N-N formation. The reported
   direct demand is therefore a bound from a constrained stationary point (+9.11) and a
   non-bond-forming saddle (+5.74), not a measured barrier.
2. **The encounter complex `D_direct` did not converge** (156 geometry cycles, `MaxIter`) and has no
   frequencies or thermochemistry; it is used only for its geometry (NH₃ 3.524 Å out, cap 2.027 Å)
   and its electronic energy.
3. **Conformer spread.** Two closed minima (ΔG 5.03 kcal mol⁻¹ apart) and two open minima
   (0.54 kcal mol⁻¹ apart) exist; ΔG values involving the open form carry ≈1 kcal mol⁻¹ of conformer
   ambiguity. The saddle connects only to the `A_closed_bridge` family, which is why ΔG‡_open is
   quoted against that minimum (against `A_closed_s` the same saddle lies 4.2 kcal mol⁻¹ *below* the
   minimum, i.e. that conformer is not on the saddle's path).
4. **Small imaginary frequencies.** The verified saddle is only -20.9 cm⁻¹; numerical Hessian noise
   at this level is a few cm⁻¹, so the saddle's *existence* is solid (verified by the ±0.30 Å
   relaxation test) but its *height* is soft.
5. **No triplet reaction surface explored beyond the two closed/open minima**; the triplet is
   23.5 kcal mol⁻¹ uphill and loses the cap, which is sufficient to deprioritise it but is not a
   proof that no triplet path exists.
6. **The 0.50 V vs Fc⁺/⁰ and pH 15.1 conditions are not modelled.** No electron or proton reservoir
   is included; all steps are internal-charge-conserving. Any electrochemical step is outside this
   model.
7. **N₂ formation is not modelled.** The relayed product Ru-NH-NH is a plausible precursor but the
   N-N/N-H activation that would release N₂ was not computed.

---

## 8. Provenance of the numbers in this report

Consolidated derived values: `outputs/analysis/report_numbers.json` (job `job_5d59c052f7af4323961dba1f564e01af`,
produced by `code/report_table.py`) and `outputs/analysis/final_derived.json`
(job `job_a13f867de41c4b91ad02c0659c4b5233`, produced by `code/final_derived.py`).
Raw scans and charges: `outputs/analysis/final_numbers.json` (job `job_57bde0832ba94af1ab601e1867ee3d92`,
`code/final_analysis.py`). Mayer bond orders: the `calculate_bond_orders` ORCA action jobs
`job_a213e9343eed48299417d7ce2e307757` (closed form), `job_708cffd2cc714949bbc28d8c2fdb77de` (adduct),
`job_33e94cfd2ba14befa8433b37c7e1b468` (relayed product). Each quoted structure is linked to the job
directory holding its `stdout.log` and optimised `.xyz`.