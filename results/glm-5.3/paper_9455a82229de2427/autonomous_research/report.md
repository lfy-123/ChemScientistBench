# Formation mechanism of the C5H7NSi ring from SiN + isoprene with atomic H loss

## 1. Direct answer

**Yes — the specified ring target can be formed from SiN + isoprene through the observed H-loss channel on the computed potential-energy surface, and a connected, atom-conserving formation route exists whose every sampled point lies below the separated-reactant energy, so the supplied 25 kJ/mol collision energy is more than sufficient along this route.**

Key quantitative results (all B3LYP, ORCA 6.1.1, isolated gas phase, 0 K, reference = separated SiN(X doublet) + isoprene(X singlet)):

| quantity | value | source |
|---|---|---|
| E0(target + H) − E0(SiN + isoprene), def2-SVP | **−190.5 kJ/mol** | opt+freq of all four species |
| same, def2-TZVP single points | **−157.0 kJ/mol** | TZVP//SVP |
| measured channel reaction energy | −162 ± 27 kJ/mol | supplied observation |
| entrance: vdW complex depth | −34.1 kJ/mol (electronic) | free optimization |
| entrance: covalent Si–C adduct I1, E0 | −15.7 kJ/mol | opt+freq, 0 imaginary modes |
| three-membered-ring intermediate I2, E0 | −193.4 kJ/mol | opt+freq, 0 imaginary modes |
| Si–H six-ring well (target skeleton + Si–H) | −368.1 kJ/mol (electronic) | constrained optimization |
| H-ejection asymptote (target + free H) | −180.9 kJ/mol (electronic) | constrained optimization |
| highest sampled point on entrance/rearrangement/exit coordinates | −15.3 kJ/mol (entrance scan) | relaxed scan |

The def2-TZVP channel energy (−157.0 kJ/mol) is 5 kJ/mol from the measured −162 kJ/mol — inside the ±27 kJ/mol experimental uncertainty; the def2-SVP value (−190.5) is at the edge of that band. The target graph is therefore energetically compatible with the observed channel, **but this compatibility alone does not prove that the measured product is this specific isomer** (see limitations).

## 2. Action sequence, software, methods, parameters

- **Software:** ORCA 6.1.1 through the chemistry toolbox native-job layer (`submit_native_job`); one managed analysis program (`submit_analysis_program`, runtime `core`); discovery via `search_actions`/`inspect_action`/`inspect_software`.
- **Electronic-structure method:** unrestricted B3LYP/def2-SVP for all geometry optimizations and frequencies (doublet for the combined 59-electron system, singlet for the isolated target); `TightSCF`, `InHess XTB2`; def2-TZVP single points on the four channel endpoints.
- **Electronic states (strict mode):** SiN: charge 0, multiplicity 2; isoprene: charge 0, multiplicity 1; H: charge 0, multiplicity 2; target: charge 0, multiplicity 1; all combined-system calculations: charge 0, multiplicity 2.
- **Temperature:** 0 K (E0 = electronic energy + harmonic zero-point energy). No thermochemistry beyond ZPE was used.
- **Path evidence:** relaxed surface scan (Si–C1 3.30→1.90 Å, 5 points), a series of constrained optimizations (`%geom Constraints { B i j R C }`) along N–C5, N–H and Si–H coordinates, and two full-system NEB attempts (both preserved as failed/partial).

Operation sequence (job IDs):
1. `job_fa9d536d…` target opt+freq → 0 imaginary, E = −538.515654 Eh, ZPE = 0.111237 Eh
2. `job_bd13cfbe…` SiN opt+freq → E = −343.917812 Eh, ZPE = 0.002679 Eh
3. `job_3d6cefd…` isoprene opt+freq (first attempt `job_414e9ad2…` failed: 14-atom input error, preserved) → E = −195.026888 Eh, ZPE = 0.112312 Eh
4. `job_8b6f8097…` H atom → E = −0.497860 Eh, ZPE = 0
5. `job_aec35892…` entrance relaxed scan (first attempt failed in PROPERTIES, preserved); `job_912ee537…` serial retry succeeded
6. `job_a4fab7c2…` vdW complex I0 free optimization (−34.1 kJ/mol)
7. `job_c8705886…` covalent adduct I1 opt+freq (E0 −15.7 kJ/mol)
8. `job_774a86af…` N–C3 constrained probe → discovered the 3-ring intermediate
9. `job_09328cd3…` I2 free opt+freq (E0 −193.4 kJ/mol)
10. `job_c83d3b31…`, `job_d45d2748…`, `job_53bebddf…`, `job_f85f91f5…` ring-closure series (N–C5 2.40/2.00/1.70/1.50 Å)
11. `job_cc4e0d00…`, `job_1bed10a7…`, `job_af032618…`, `job_5156cab9…`, `job_70130a75…` N–H series (H migrates N→Si, not dissociation)
12. `job_e5c07b98…`, `job_3d286714…`, `job_a1c826e8…`, `job_eaddca1c…`, `job_95a132e6…` Si–H ejection series → target + free H
13. `job_7b154c29…`, `job_fd3d2c71…`, `job_cce02259…`, `job_17bd1fac…` def2-TZVP single points
14. `job_03613640…` (NEB-TS, failed) and `job_b646f82e…` (NEB-CI, ran to completion but path not converged) — both preserved
15. `job_8f5e3e07…` managed analysis program that tabulated all energies from the ORCA logs

## 3. Mechanism with atom/H correspondence

Atom mapping (reactant isoprene atoms in objects.json order; SiN rows 1–2):

| reactant atom | target role |
|---|---|
| Si (SiN) | Si2 (ring, no H) |
| N (SiN) | N1 (ring, 1 H) |
| C1 (terminal =CH2) | C3 (ring, 1 H) |
| C2 (central) | C4 (ring, no H) |
| C3 (methyl) | C7 (exocyclic CH3, 3 H) |
| C4 (=CH–) | C5 (ring, 1 H) |
| C5 (terminal =CH2) | C6 (ring, 1 H) |
| H6 | C3–H (stays) |
| **H7** | **transfers C1 → N during the rearrangement; becomes the target N–H** |
| H8, H9, H10 | methyl H's (stay) |
| H11 | C5–H (stays) |
| H12, H13 | one stays as C6–H; the other shuttles C5 → N → Si and **departs as the free H** |

Elementary sequence established by calculation:

1. **Entrance:** SiN approaches isoprene with the Si end toward C1. Relaxed scan: 3.30 Å −11.9, 2.95 Å −23.6, 2.60 Å −31.1, 2.25 Å −34.1, 1.90 Å −15.3 kJ/mol — barrierless descent into the vdW complex, then a small internal hump (≤ 19 kJ/mol above the complex, still below the reactant reference) into the covalent adduct I1 (Si–C1 1.934 Å, allylic radical, E0 −15.7 kJ/mol).
2. **First rearrangement (I1 → I2):** relaxation transfers H7 from C1 to N and closes a three-membered Si–N–C1 ring (azasiliridine-like; Si–N 1.688, Si–C1 2.038, N–C1 1.450, N–H7 1.017 Å). I2 is a true minimum with 0 imaginary frequencies, E0 = −193.4 kJ/mol.
3. **Ring closure (I2 → six-ring):** bringing N toward the terminal carbon C5 closes the six-membered ring. The relaxed constrained points (N–C5 = 2.00, 1.70, 1.50 Å) lie at −163.9, −184.2 and −245.2 kJ/mol; at 1.50 Å the ring is closed with the exact target skeleton and an extra H on N (NH2-type).
4. **H shuttle:** under N–H elongation the extra H migrates from N to Si, producing a six-ring with the target bond graph plus one Si–H (Si–H 1.49 Å), the deepest computed point at −368.1 kJ/mol.
5. **Exit (H ejection):** stretching Si–H (1.80 → 4.50 Å) gives a monotonic profile −333.7 → −180.9 kJ/mol. At 4.50 Å the structure is **exactly the independently optimized target ring plus a free H** (bond distances equal to 0.001 Å; energy equal to E(target)+E(H) within 0.2 kJ/mol). The departing H carries the unpaired electron (system doublet throughout; the ring itself is a closed-shell singlet).

**Fate of every hydrogen** (8 in, 7 retained + 1 lost): H7 → N–H of the target; H6 → ring CH; H11 → ring CH; one of H12/H13 → ring CH, the other departs; H8–H10 → methyl CH3. Because hydrogens are indistinguishable, only the count (7 retained, 1 free) is physically fixed; the specific identity is a model choice of the computed route. The observed H loss is reproduced by construction of the exit step, not by an a priori assumption.

## 4. Stoichiometry and arithmetic for the reaction energy

Channel (15 atoms, 59 electrons, neutral, total doublet):

  SiN (X²) + C₅H₈ (X¹) → C₅H₇NSi (X¹) + H (²)

E0 values (hartree, B3LYP/def2-SVP optima):

| species | E_elec | ZPE | E0 |
|---|---|---|---|
| SiN | −343.917811730671 | 0.00267882 | −343.915132911 |
| C5H8 | −195.026888195887 | 0.11231236 | −194.914575836 |
| C5H7NSi | −538.515653560227 | 0.11123672 | −538.404416840 |
| H | −0.497859858805 | 0.00000000 | −0.497859859 |

ΔE0 = [E0(target) + E0(H)] − [E0(SiN) + E0(isoprene)]
    = (−538.404416840 − 0.497859859) − (−343.915132911 − 194.914575836)
    = −538.902276699 − (−538.829708747)
    = −0.072567952 Eh × 2625.4996 kJ/mol/Eh
    = **−190.5 kJ/mol**

def2-TZVP single points: ΔE_elec = (−538.891013492 − 0.498764293) − (−344.088500667 − 195.245247491) = −0.056046951 Eh = −147.1 kJ/mol; adding the def2-SVP ΔZPE (−9.9 kJ/mol) gives **−157.0 kJ/mol**.

Both are compared against the measured −162 ± 27 kJ/mol (which is a beam-derived channel energy referenced to separated reactants, not a solution Gibbs energy and not a computational tolerance).

## 5. What the path energies imply at 25 kJ/mol collision energy

- The entrance is barrierless on the scanned orientation: the system descends −34 kJ/mol into the vdW complex before any barrier appears; even the highest sampled point on the whole route (entrance scan at Si–C1 = 1.90 Å, −15.3 kJ/mol) is below the reactant reference, hence trivially reachable at 25 kJ/mol collision energy.
- The rearrangement and exit coordinates likewise never rise above the reactant reference (maximum −131.8 kJ/mol along the N–H/N–C5 constrained profiles). The deepest point (Si–H six-ring well, −368.1 kJ/mol) has more internal energy than the ~187 kJ/mol needed to eject H, so the exit is energetically open — but the deep well means the complex is long-lived and the exit competes with redissociation and any collisional stabilization (not analyzed; out of scope).

## 6. Limitations and unresolved items (stated honestly)

1. **No validated inter-step transition states.** The I1→I2, ring-closure, H-shuttle and H-ejection connections rest on constrained relaxed optimizations — explicitly identified, finite, coordinate-specific electronic-energy profiles — not on converged first-order saddle points or IRC traces. The reported maxima are bounds along chosen coordinates, not TS heights.
2. **Full NEB attempts failed and are preserved.** `job_03613640…` (NEB-TS, 21 h, error return after 500 iterations) and `job_b646f82e…` (NEB-CI, 10.5 h, normal termination but path forces not converged, CI barrier 0.51 Eh ≈ 1350 kJ/mol — an artifact of linear-interpolation-induced simultaneous H motion). Both are kept as failed/partial calculations, not relabeled as routes.
3. **The 2.40 Å ring-closure point** came from a strained rotated seed and did not fully converge; it is reported only as an unconverged upper bound.
4. **Single functional and basis.** The SVP→TZVP shift (+33.5 kJ/mol) is the only internal consistency measure; no DLPNO-CCSD(T), no D3 dispersion, no anharmonic or spin–orbit corrections.
5. **Energetic compatibility is not product identification.** The target graph is one of several C5H7NSi constitutions; the measured channel composition does not uniquely identify it, and one feasible route does not establish a branching fraction. Alternative orientations of the entrance (N-end first, attack on C4=C5) and other product isomers were not exhaustively searched (out of scope).
6. **Conformers.** Only the lowest found conformer of each species was used; degeneracy of the vdW complex and adduct orientations was not sampled.

## 7. File paths

- Final structured results: `report/results.json`
- This report: `report/report.md`
- Energy table (managed analysis): `outputs/analysis/mechanism_energy_table.csv`, `outputs/analysis/mechanism_energy_table.json`
- Channel summary: `outputs/channel_energies.json`
- Full mechanism record (steps, scans, H correspondence, unresolved): `outputs/mechanism_record.json`
- Structures: `outputs/structures/target_optimized.xyz` (target), `outputs/structures/isoprene_optimized.xyz`, `outputs/structures/isoprene_opt_objects_order.xyz`, `outputs/structures/vdw_complex_I0.xyz`, `outputs/structures/target_ring.xyz` (seed), `outputs/structures/reactant_complex_neb_v2.xyz`, `outputs/structures/product_complex_neb_v2.xyz`; intermediate geometries under `outputs/execution_jobs/<job_id>/inputs/*.xyz` (e.g. `job_09328cd3…/inputs/I2_free.xyz`, `job_5156cab9…/inputs/hloss_2.50.xyz`)
- Input decks (schema-linked copies): `outputs/input_decks/inputs/*.inp`, `outputs/input_decks/steps/*.inp`, `outputs/input_decks/neb/*.inp`, `outputs/input_decks/refine/*.inp` (originals under `code/`)
- Execution logs: `outputs/execution_jobs/<job_id>/stdout.log` (all job IDs listed in §2)
- Analysis program: `code/collect_energies.py`
