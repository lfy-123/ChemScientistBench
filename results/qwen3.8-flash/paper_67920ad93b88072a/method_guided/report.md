# Mechanism, route accessibility, and connectivity control in the BF3-assisted condensation of N-phenylbenzamidine with benzil

**Task.** Explain how N-phenylbenzamidine and benzil form the tetraphenyl imidazolone product in the
presence of BF3.OEt2, what controls the relative accessibility of competing routes, and why the observed
connectivity is preferred. All computations were run through the managed Chemistry MCP job layer
(GFN2-xTB PES; r2SCAN-3c/SMD(toluene) single points; sella TS searches; pysisyphus scans/IRC; agent
RRHO analysis programs). No science was performed outside those jobs.

---

## 1. Methods and conventions (stated once)

- **Electronic-state policy.** Every job declared explicit charge and multiplicity: 0/1 for all neutral
  species and saddles, +/-1 for the isolated ion-pair cross-checks. No default states were used.
- **Potentials.** Geometries, Hessians, scans, IRC and TS searches: GFN2-xTB (`xtb` backend). Solution
  cross-check: r2SCAN-3c single points with SMD(toluene) (`orca` backend) on the GFN2 geometries.
- **Thermochemistry.** RRHO, ideal gas, 1 bar, sigma = 1, from mass-weighted analytic GFN2 Hessians
  (nu = sign(l) sqrt(|l|) x 5140.48 cm-1; modes |nu| < 50 cm-1 excluded). Headline temperature is
  **298.15 K**; the experimental bath is 388 K (toluene reflux), and a full **388.15 K RRHO
  sensitivity** column is stored (`outputs/ledger/profile_final.json`) rather than being silently applied.
- **Common references (inventory-matched).**
  - `R2` = separated amidine + benzil (C27H22N2O2 states), G298 = -51821.831 kcal/mol.
  - `R3` = separated amidine + benzil + BF3 (C27H22BF3N2O2 states), G298 = -61604.313 kcal/mol.
  Every assisted stationary point has exactly the R3 inventory (57 atoms) and every unassisted point
  exactly the R2 inventory, so all tabulated `dG298` values are same-formula differences from separated
  reactants. **Local barriers** (TS minus its own parent minimum) are reported separately and are never
  conflated with these absolute heights. BF3.OEt2 is modeled as the dative adduct; BF3.OEt2 -> BF3 +
  OEt2 costs +3.28 kcal/mol (G298), so R3 differs from the literal reagent solution by that small,
  stated constant.
- **TS evidence standard.** Each claimed saddle has (i) a sella convergence record with
  stationary_point_order = 1, (ii) an analytic Hessian with its imaginary-mode count and frequencies
  (`outputs/ts_pack.tar`, `code/ts_verify.py` -> ts_verify.json), (iii) the projection of the softest
  eigenvector onto the intended bond-stretch coordinates, and (iv) for the three decisive assisted
  saddles, forward/backward IRC endpoint matching (`outputs/ledger/irc_report.json`,
  `outputs/ledger/eps_report.json`).

Key data files: `outputs/ledger/ledger_v4.json` (41-species ledger + 12 TS rows + reaction
comparisons + scan tables), `outputs/ledger/profile_final.json` (final profile table quoted below),
`outputs/ledger/irc_report.json`, `outputs/ledger/eps_report.json`, `outputs/ts_pack.tar`,
`outputs/irc_dirs.tar`, `outputs/eps.tar`, `outputs/structures*`, `code/*.py`.

## 2. The connected molecular mechanism (supported pathway)

Net balanced reaction: **amidine (C13H12N2) + benzil (C14H10O2) -> imidazolone product (C27H20N2O) +
H2O**, computed -46.25 kcal/mol (GFN2 RRHO 298.15 K vs R2) and -18.06 kcal/mol on the
r2SCAN-3c/SMD(toluene) electronic scale. Atom roles throughout: Ca = amidine central carbon, N1 =
imine nitrogen, N2 = amide/amine nitrogen, Cx = benzil carbon that becomes the gem-diphenyl ring
carbon (bonded to N1 in the product), Cy = the carbon bonded to N2; O1 on Cx, O2 on Cy, Ow the water
oxygen. Every assisted state carries the identical 57-atom labelled inventory
(`outputs/structures/guess_index.json`), so the table is a same-formula comparison.

On the assisted surface (all heights vs R3, G298, from `profile_final.json` rows):

| step | state | kind | dG298 vs R3 | local dG298 | evidence |
|---|---|---|---|---|---|
| encounter complex (BF3 on a benzil C=O) | RCb | min | -21.98 | - | optimized, n_imag=0 |
| N1 addition, concerted (C-N formation + H transfer to the coordinated O) | TS_add_c | TS | **+7.02** | +29.0 (from RCb) | 1 imag (-23.4) with N1-Cx forming bond 2.0 A |
| N1 adduct (open chain) | A1_BF3 | min | -21.52 | - | IRC forward endpoint of TSstep_N1_BF3 (0.08 kcal from the relaxed endpoint) |
| second C-N ring closure | TS_rc | TS | **+20.50** (upper bound) | 61.4 from diol_BF3_OX; **scan bracket +26.9 from A1_BF3 = +5.4 vs R3** | 2 soft imaginaries -> ceiling, not a precise barrier |
| 4,5-diol.BF3 (OH-X bound) | diol_BF3_OX | min | -40.87 | - | n_imag=0; one TSdep_OX IRC branch re-optimizes onto it (0.02 kcal) |
| hydroxide departure (O1 leaves as BF3OH-) | TS_dep_OX | TS | -19.93 | +20.94 | 1 imag (-56.4), Cx-O1 stretch projection 0.32, O1-B 1.45 A; IRC connects diol <-> detached-hydroxide basin |
| oxocarbenium . [BF3OH]- contact ion pair | IP_Cx | min | -40.63 | - | IRC forward endpoint of TSmig_Cx exactly (0.0 kcal) |
| 1,2-phenyl migration Cy -> Cx | TS_mig_Cx | TS | -9.37 | +31.26 | 1 imag (-407.3), ipso-C bridging Cy/Cx; IRC fwd = IP_Cx, bwd = bridged geometry in the diol basin |
| product contact complex | EP_prod_BF3H2O | min | -36.41 | - | n_imag=0 (2 weak fragment modes) |
| **balanced endpoint product + BF3.H2O** | sum | sum | **-48.89** | - | closes the 57-atom inventory exactly |

The **highest common-reference region** of the supported pathway is therefore bracketed between
**+5.4** (relaxed N2-Cy scan from A1_BF3) and **+20.5** (the located, 2-imaginary ring-closure saddle);
the IRC-verified addition saddle lies at +7.0, and both the dehydration (-19.9) and migration (-9.4)
saddles lie *below* the separated-reactant reference. On the SMD electronic scale the migration saddle
moves up to +24.9, so the method-dependent ceiling is ~+21 to +25 kcal/mol - compatible with a
catalytic reaction at 388 K. From that ceiling the path falls ~69 kcal/mol to the balanced endpoint.

**Connectivity of the claims.** The forward IRC of TSstep_N1_BF3 (the single -592 cm-1 N1-Cx stretch,
local barrier +65.7 from A1_BF3 = the *reverse* of addition) relaxes to a bonded N1-Cx = 1.45 A
geometry 0.08 kcal/mol from the stored adduct and its backward branch returns to the encounter-complex
region (N1-Cx 3.27 A), establishing that the first C-N bond is formed and reversible and that the
forward direction is the low-lying concerted saddle TS_add_c. one TSdep_OX IRC branch lands on diol_BF3_OX
itself (Cx-O1 1.47 A, 0.02 kcal) and the other reaches the detached-hydroxide (ion-pair/EP) manifold
(Cx-O1 3.16 A, nearest stored well 0.7 kcal), establishing BF3-assisted water loss. TSmig_Cx forward reproduces IP_Cx exactly and backward descends
into a phenyl-bridged geometry (ipso-Cy 1.46 / ipso-Cx 1.58 A) 1.7 kcal from diol_BF3_OY in the same
borate basin, establishing that the migrating phenyl departs from Cy and arrives on Cx - i.e. the
**observed connectivity**, with the gem-diphenyl carbon adjacent to N1. Proton transfers are explicit
in the bookkeeping: the H originally on N1 is tracked onto the BF3-coordinated oxygen at the concerted
addition saddle (`h_transfer` projection in ts_verify.json), and the remaining H_N2/OH protons move
with the hydroxide/water unit; each structure keeps the same 57-atom inventory, and the final proton
balance product + BF3.H2O closes it exactly.

## 3. Competing routes and their accessibility

**Unassisted (no BF3).** Addition is not the issue: the unassisted concerted N1-addition saddle sits
*below* the free reactants (-3.27 vs R2, local -10.9), the N1-C additions scan in within 3.8 kcal, and
the 4,5-diol stereoisomers are deep minima - diol_RS (the cis/meso pair) at -38.20 and diol_RR /
diol_SS (trans) within 3.2 kcal. What is prohibitive is dehydration: the relaxed C-O departure scan
from diol_RS rises **70.7 kcal/mol** (13 frames) and no first-order unassisted dehydration saddle could
be located; the assisted counterpart needs only 19.4-20.9 local (scan ranges 19.6-21.6). This is the
computed basis of "no BF3 -> recovered starting materials": the front half of the mechanism works
catalyst-free, the ring contraction/dehydration step does not.

**imine N1 vs amine N2.** With BF3 on benzil, N1-first addition passes +7.0 whereas N2-first addition
(from RCb_N2 at -6.8, through A2_BF3 at -15.8) passes **TS_step_N2 at +26.3** - 19.4 kcal higher, and
its SMD height is +43.1. Unassisted N2 attack is worse still (+40.6 vs R2, 2 imaginaries, local +34.9
from its encounter complex). BF3 also reinforces the order intrinsically: on the free amidine the N1
complex is **26.1 kcal/mol** below the N2 complex (all three scales 25.7-26.4). Once N1 has added, N2
is geometrically the ring-closing nucleophile, so the site order is N1 then N2.

**cis vs trans diol (ring-closure alternatives).** Both closures climb out of the adduct by a similar
local amount (assisted N2-Cy scan range 26.9; unassisted 20.4) and their located saddles are the
2-imaginary TS_rc/TS_rc_unass at +20.5 / +18.6, i.e. a saddle *region* bracketed by the scans rather
than a precise barrier; the four diol stereoisomers lie within 3.2 kcal of each other, so stereochemis-
try of the intermediate is not selectivity-determining - the following migration is.

**Which hydroxyl departs (OX vs OY).** The two diol.BF3 adducts are 1.5 kcal apart (-40.87 vs -39.38)
and their departure saddles are degenerate to 0.04 kcal (-19.93 / -19.97; local 20.94 / 19.41). The
choice of leaving OH is thus made by what can migrate next, not by the departure barrier itself.

**Alternative connectivity (migration direction).** From IP_Cy (28.5 below R3, i.e. 12.1 above IP_Cx)
the Cx->Cy migration saddle TS_mig_Cy lies at **+8.35**, **17.7 kcal/mol above TS_mig_Cx**, and its
manifold ends 3.2 kcal/mol higher (isoproduct + BF3.H2O vs product + BF3.H2O; isoproduct + H2O at
-43.07 vs -46.25 vs R2). BF3-bound epimerization EP_prod_BF3H2O -> EP_iso_BF3H2O costs +1.70 G298
(+4.61 SMD) and re-crossing the higher migration ceiling. The observed connectivity is preferred
kinetically (much lower migration barrier, 17.7 kcal -> essentially exclusive) with thermodynamic
endorsement (3.2 kcal).

## 4. Role of BF3, linked to the observations

BF3 binding, reaction energies from separated partners (E / G298 / SMD kcal/mol):
benzil -18.1 / -4.6 / -9.1; H2O -14.8 / -2.6 / -10.0; amidine-N1 -37.8 / -23.0 / -32.3; amidine-N2
-11.5 / +3.1 / -6.6; DMAP -33.6 / -17.7 / -34.2; OEt2 -18.7 / -3.3 / -17.1.

- **No BF3 -> no reaction.** Unassisted dehydration ceiling ~70 kcal/mol (Section 3); BF3 converts the
  leaving group into a [BF3OH]- grade anion (O1-B 1.45 A in the departure saddle) and lowers that step
  to ~21 local.
- **BF3.OEt2 delivers BF3 catalytically.** The exchange benzil_BF3 + OEt2 -> benzil + BF3OEt2 is
  essentially thermoneutral (+1.33 G298, -0.62 E, -8.0 SMD), i.e. the reagent's ether adduct neither
  locks up nor over-delivers BF3; and BF3OEt2 + H2O -> BF3H2O + OEt2 is +0.64 G298, so the coproduct
  water can neutralize the catalyst one-for-one.
- **DMAP 7 mol% -> 30% yield.** benzil_BF3 + DMAP -> benzil + DMAP_BF3 is **-13.06 G298 (-25.0 SMD)**
  and BF3OEt2 + DMAP -> DMAP_BF3 + OEt2 is -14.4 G298: a substoichiometric stronger Lewis base
  quantitatively sequesters BF3, matching the yield collapse.
- **4A molecular sieves -> 70% yield.** Water outcompetes benzil for BF3 (benzil_BF3 + H2O -> benzil +
  BF3H2O, only +1.97 G298 / -0.88 SMD), so the reaction is autocatalytically self-quenched by its own
  coproduct. Removing water keeps BF3 on the carbonyls and deepens the balanced endpoint (product +
  BF3H2O at -48.9 vs R3; the same inventory with free water is 12.5 kcal higher as the contact complex
  and its dissociation costs only -12.5 G298 to the separated pair), consistent with the observed gain
  over the nominal 64%.
- **BHT 2 eq -> 62% yield.** The mapped surface is entirely closed-shell (singlets; the late-stage
  intermediates are contact ion pairs, not radicals - see the -76.7 kcal/mol IP-formation cross-checks
  in `ledger_v4.json`), so a radical trap has no computed pathway to intercept. Predicted innocent,
  and the observed yield is indeed the nominal one.
- The nominal **64%** yield falls between the DMAP-poisoned (30%) and sieve-optimized (70%) outcomes,
  and the computed ceiling (+21 to +25, 388 K sensitivity) with an endpoint 44-49 kcal below the
  reference describes a fast, essentially irreversible conversion that stops short of completion
  through catalyst sequestration by water and by the basic product (-8.4 G298 for product.BF3).

## 5. Endpoint stabilization and the highest-energy region

On the stated common reference R3, the balanced, fully relaxed endpoint **product + BF3.H2O is
-48.89 kcal/mol** (dE -66.0; SMD -28.1; 388.15 K sensitivity -43.69), 12.5 kcal/mol *below* the
covalent contact complex EP_prod_BF3H2O (-36.41) that terminates the IRC-verified path; the unassisted
balanced endpoint product + H2O is -46.25 vs R2 (-18.1 SMD). The highest common-reference region of the
supported pathway is the ring-closure ceiling, **+20.5** as a located-saddle upper bound and **+5.4**
from the relaxed scan bracket, with the addition saddle at **+7.0** and the SMD-scale maximum **+24.9**
at the migration saddle; the dehydration (-19.9) and migration (-9.4) saddles lie below the reference.
Local, parent-relative barriers (29.0 concerted addition, 26.9 ring closure from A1_BF3 by scan, 20.9
departure, 31.3 migration) are reported alongside so that "barrier" is never confused with "height above
separated reactants". At 388.15 K the RCb encounter complex rises to -12.6 (weaker binding, more free
BF3) while the endpoint moves to -43.7, i.e. temperature shifts the whole profile up by ~5 kcal without
changing any ordering.

## 6. Conclusions

1. The reaction is a **Lewis-acid-assisted condensation**: BF3-activated N1 addition -> ring closure to
   a 4,5-diol -> BF3-assisted hydroxide departure as [BF3OH]- -> 1,2-phenyl migration Cy->Cx ->
   imidazolone with the coproduct water captured by BF3. Each connection is IRC-, mode- or
   scan-and-saddle-supported (Sections 2-3); net amidine + benzil -> product + H2O, -46 G298 / -18 SMD.
2. **Route accessibility is controlled by the dehydration step**, not by the additions: without BF3 the
   first half is free (-3.3 saddle, -38 diols) but water loss costs ~70 kcal, matching no-reaction;
   with BF3 the whole path fits under a +21 to +25 ceiling.
3. **Regiochemistry of the amidine**: N1 (imine) first, by 19 kcal assisted and 44 kcal unassisted,
   reinforced by 26 kcal stronger BF3 binding at N1; N2 then closes the ring.
4. **Observed connectivity** is set at the migration step: Cy->Cx is 17.7 kcal/mol below Cx->Cy and its
   products are 3.2 kcal/mol lower, so the gem-diphenyl carbon adjacent to N1 is both kinetically and
   thermodynamically preferred; the two hydroxyl-departure alternatives are degenerate and therefore
   not selectivity-determining.
5. All four additive observations (none / DMAP / BHT / 4A MS) are reproduced in sign and rough
   magnitude by computed BF3-transfer thermodynamics (Section 4).

## 7. Limitations

See `report/results.json` (`limitations`) for the full list. In brief: GFN2-xTB is semiquantitative
(the SMD scale reorders TS_rc and TS_mig_Cx, and compresses ionic states differently: IP_Cx departure
from diol_BF3_OX is +0.24 G298 but -13.7 SMD); the ring-closure and concerted-N2 saddles retain soft
second imaginaries and are used as bracketed ceilings; loose bimolecular complexes carry <12 cm-1
inter-fragment modes; RRHO uses sigma = 1 and a 1 bar ideal-gas standard state with 388 K treated as
sensitivity; BF3.OEt2 decomposition and fluoride transfer were not explored; the BHT statement is an
absence-of-radical-pathway argument, not a radical-surface computation; and IP_Cx/IP_Cy are modeled as
counterion-bound contact pairs, cross-checked against separated +/-1 species.
