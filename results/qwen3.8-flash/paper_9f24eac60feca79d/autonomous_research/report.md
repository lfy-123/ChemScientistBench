# Kinetically favored product family: bicyclic vs imine

**Answer: the bicyclic azabicyclo[2.1.1]hexane family is kinetically favored** under the
fixed comparison model (298.15 K, 1 mol/L, toluene, neutral singlet surface). The overall
free-energy bottleneck is **16.98 kcal/mol** (bicyclic, via TS22_stepA) versus **22.96
kcal/mol** (imine, via TS33_a), i.e. dΔG‡ = **5.98 kcal/mol** in favor of the bicyclic
connectivity (Eyring ratio ≈ 2.4×10⁴ at 298.15 K; qualitative). A composite
r2SCAN-3c/SMD(toluene) single-point check reproduces the ordering (20.0 vs 22.8 kcal/mol).

## 1. Overall barrier — bicyclic family (result 1)

Route (IRC-validated, common 45-atom substrate order):

```
SUB  --(+16.98)-->  TS22_stepA  -->  Z (+11.86)  --(+1.71 upper bound, barrierless)-->  BICYCLIC (−17.89)
```

| station | G (GFN2/ALPB-toluene, Eh) | ΔG vs SUB (kcal/mol) | curvature evidence |
|---|---|---|---|
| SUB | −71.000201541 | 0.00 | 0 imaginary |
| TS22_stepA | −70.973141580 | **+16.98** | 1 imaginary, −396.20 cm⁻¹ (C2···C19 closure) |
| Z (zwitterion) | −70.981299241 | +11.86 | 0 imaginary |
| BICYCLIC | −71.028709932 | −17.89 | 0 imaginary |

Overall barrier arithmetic: ΔG‡ = G(TS22_stepA) − G(SUB) = (−70.973141580 + 71.000201541)
Eh × 627.509474 = **+16.98 kcal/mol**. Unimolecular isomerization, so the 1 mol/L
standard-state translational terms cancel; same zero (charge 0, multiplicity 1), same
solute inventory (C23H19F2N, 45 atoms), same conditions on both branches.

**Route-to-connectivity evidence.** TS22_stepA forms only C2–C19 (Wiberg–Mayer BO 0.42,
distance 1.94 Å) while N11–C18 stays intact (BO 0.97); the IRC backward terminus relaxes
(gnorm 8.5×10⁻⁵) to Z at 0.024 Å bond-pattern distance and 0.011 kcal/mol from the
independently optimized zwitterion (C2–C19 = 1.52–1.56 Å formed, C4···C20 = 2.9–3.2 Å open).
From Z the constrained C4–C20 closure scan (3.08→1.55 Å) rises at most +1.71 kcal/mol and
then falls monotonically to the BICYCLIC minimum (C2–C19 = 1.534 Å, C4–C20 = 1.574 Å;
graph assertion: SUB + {C2–C19, C4–C20}). The branch therefore lands on the supplied
bicyclic connectivity, and the maximum necessary station is TS22_stepA. The fully
**concerted [2+2] 2D scan is +52.3 kcal/mol** above SUB, so the stepwise path is the
defining low route.

## 2. Lowest supported barrier — imine family (result 2)

```
SUB  --(+22.96)-->  TS33_a  -->  IMINE (−0.06)
```

ΔG‡ = G(TS33_a) − G(SUB) = (−70.963615460 + 71.000201541) × 627.509474 = **+22.96 kcal/mol**
(E-basis +20.97). TS33_a has exactly one imaginary mode (−422.06 cm⁻¹) and connects, via
bidirectional IRC + endpoint re-optimization, SUB (backward terminus relaxes to SUB within
−0.0002 Eh) and the **imine connectivity** forward (C2–C20 = 1.546 Å formed, N11–C18 =
3.82 Å broken, C4=N11 = 1.259 Å imine, C18=C19 = 1.32 Å — the supplied aza-Claisen
inventory, one conformer 2.2 kcal above the CREST lowest IMINE minimum).

Same zero/inventory/conditions as the bicyclic branch. Higher alternatives were located
and rejected as rate-defining: concerted [3,3] 2D scan max +47.9 kcal/mol; direct
NEB(SUB→imine) max +106.2 kcal/mol. TS33_a is the lowest supported imine saddle.

## 3. Electronic/bonding basis of thermal bicyclic formation (result 3)

From the actual GFN2 calculations (`outputs/electronic_structure.json`):

- **Polar, asynchronous step-A closure.** The gem-difluoroenamine makes C2 strongly
electrophilic (+0.266 |e| in SUB, flanked by F at −0.225/−0.222); at TS22_stepA the
  C2···C19 partial bond (BO 0.42) forms between this carbon and the electron-poor allyl
tip (C18 ≈ −0.003, C19 −0.040), i.e. it does **not** require bringing two nucleophilic
centers together. The CF2 unit disperses the developing carbanion at C2 (BO(C2–F) falls,
CF2 group charge stays negative through the saddle).
- **Enamine → iminium stabilization of the intermediate.** In SUB the N11 lone pair is
delocalized into the CF2-enamine (C4–N11 BO 1.106, C2=C4 BO 1.641). Along SUB→TS22→Z,
C4–N11 π develops (BO 1.125 → 1.218, distance 1.388 → 1.35 Å) while C2=C4 breaks (1.641 →
1.003), so the incipient carbanion at C4/C2 is captured as a **C4=N11 iminium**, and N11–C18
never breaks (BO 0.97→0.995). The zwitterion Z is a genuine minimum (+11.86 kcal/mol,
below TS22) instead of an ion pair cliff, and its remaining C4⁻···C20⁺ contact closes
barrierlessly into the strained bicyclic — a −17.89 kcal/mol well that makes the branch
irreversible.
- **Why the imine channel is worse.** The [3,3] saddle TS33_a must keep the amine N11
  pyramidal-poor geometry while N11–C18 is already half-broken (BO 0.455, 1.85 Å) and C2–C20
  76 % formed (BO 0.760, 1.66 Å): cleavage of a C–N bond to a phenyl-substituted, now-neutral
  amine in a crowded chair, without the CF2-stabilized polar shortcut. Hence +6 kcal/mol.

## 4. Prediction, molecular origin, limits (result 4)

**Prediction:** under the thermal model, heating the supplied enamine selects the
**bicyclic family** kinetically (ΔΔG‡ = 5.98 kcal/mol ⇒ k_bicyclic/k_imine ≈ 2.4×10⁴ at
298.15 K; even the composite-DFT gap 2.8 kcal/mol ⇒ ≳ 100:1). The molecular origin: the
difluoromethylene group converts what would be a forbidden-ish concerted [2+2] into a
**polar stepwise cycloaddition** — electrophilic C2, carbanion stabilization by (F,F)C=,
and iminium capture of the nitrogen lone pair — while the only route to the imine is a
neutral pericyclic aza-Claisen chair with advanced C–N cleavage.

**Limits of extrapolation to experiment.** (i) The numbers are GFN2-xTB/ALPB semiempirical
barriers; the r2SCAN-3c single-point composite preserves the *ordering* but full DFT
Opt/Freq from both saddles rolls downhill (to SUB from the TS22 seed, to IMINE from the
TS33 seed), so the absolute gaps carry ±2–3 kcal/mol method uncertainty; (ii) the task
boundary is 298.15 K while the preparative observation is 80 °C — no identity-matched rate
constants were supplied, so selectivity is *predicted*, not fitted; (iii) RRHO harmonicity,
neglected tunneling, and CREST top-8 conformer truncation affect both branches similarly
but not identically; (iv) the supplied E-allyl substrate geometry was fixed (Z-allyl,
alternative N-aryl hinges not mapped); (v) the IRC forward endpoint of TS33_a is a higher
imine conformer (+2.2 kcal/mol), and IRCs terminate before full gradient decay — endpoint
identity therefore rests on bond-pattern classification of re-optimized termini. The
qualitative conclusion — thermally irreversible formation of the bicyclic via a
CF2/iminium-stabilized stepwise [2+2], with the aza-Claisen shut off — is robust across
every level tested.

## Methods and evidence paths

- GFN2-xTB (xtb 6.7.1), ALPB toluene, `--chrg 0 --uhf 0`; optimizations, `--hess`
  thermochemistry (298.15 K RRHO; TOTAL FREE ENERGY = E_elec + G), verbatim $constrain/$scan
  scans; CREST conformers; pysisyphus TS location (rsprfo) and IRC (dvv, xTB hessian init).
- ORCA 6.1.1 r2SCAN-3c + SMD(toluene) single points on all six GFN2 stationary geometries;
  Opt Freq descent checks on both saddles.
- Key artifacts (all hashes in `report/results.json`):
  `outputs/energy_summary.json`, `outputs/electronic_structure.json`,
  `outputs/irc_connectivity_v2.json`, `outputs/alignment_validation.json`,
  geometries `outputs/geom/{substrate,half_int_Z,bicyclic,imine}_gfn2opt.xyz`,
  saddles `outputs/ts/{TS22_stepA,TS33_a}.xyz`, IRC trajectories `outputs/irc/*.trj`,
  station logs `outputs/execution_jobs/<job>/stdout.log|vibspectrum|xtbscan.log`.

Full machine-readable claims, records, networks and limitations: `report/results.json`.
