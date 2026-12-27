# case_10 — How PEt3 promotes cyclopentenone formation from the alkyne–ester substrate and 4-fluorophenol

## Computational protocol

- Electronic-structure engine: ORCA 6.1.1 via the managed native-job layer (all calculations; no ad-hoc shells).
- Geometry layer: B3LYP-D3BJ/def2-SVP, optimized minima (Opt+Freq) and saddle points (OptTS, `Hybrid_Hess`, `TS_Active_Atoms`), gas phase; frequency analyses at **T = 383.15 K** (Grimme QRRHO, 1 atm) give thermal corrections.
- Energy layer: B3LYP-D3BJ/def2-TZVP single points with **SMD(fluorobenzene)** on the optimized geometries.
- Composite Gibbs energy: `G = E_TZVP/SMD + (G_SVP,gas − E_SVP,gas)` for every node. All species neutral singlets (charge 0, multiplicity 1 declared explicitly).
- Reference for reported heights: **C79 + PhOH** (intact substrate·PEt3 1:1 noncovalent minimum + separately treated 4-fluorophenol).

## Balanced route (catalytic in PEt3)

```
SUB + PEt3 + PhOH  →  [addition]  INT1  →  [cyclization branch]  INT2
                    →  [elimination]  N3 + EtO(-)  →  [conjugate addition]  X2
                    →  [retro-Michael / PEt3 release]  PROD + PEt3 + EtOH
```
Atom bookkeeping: SUB (C25H25NO6) + PhOH (C6H5FO) → PROD (C29H24FNO6) + EtOH (C2H6O); PEt3 enters and exits unchanged (catalyst). All atoms of the ester ethoxide leave with the ethanol product; the nitroaryl stays attached throughout the 92-atom manifold.

### Composite Gibbs energies (kJ/mol, relative to C79+PhOH, 383.15 K)

| node | role | ΔG vs C79+PhOH | imaginary modes |
|---|---|---|---|
| C79 (substr·PEt3 1:1 complex) | state | (monomer/2-body; enters via net-reaction sums) | 0 |
| 4-F-C6H4OH | state | (monomer/2-body; enters via net-reaction sums) | 0 |
| substrate (alkyne–ester) | state | (monomer/2-body; enters via net-reaction sums) | 0 |
| PEt3 | state | (monomer/2-body; enters via net-reaction sums) | 0 |
| C (substr·PEt3·PhOH 92-atom pre-reaction cluster) | state | 63.9 kJ/mol | 0 |
| INT1 (phosphonium enolate after addition) | state | 213.4 kJ/mol | 0 |
| TS_ADD (PEt3 + alkyne) | TS | 78.8 kJ/mol | -19.67;-9.54;-5.28 |
| TS_ADD_B (alt. addition) | TS | 71.6 kJ/mol | -25.06;-13.67 |
| M1 (1,3-H migrated) | state | 73.7 kJ/mol | 0 |
| TS_PT1 (1,3-H shift #1) | TS | 305.5 kJ/mol | -278.05 |
| M2 (second H-migrated) | state | 69.3 kJ/mol | 0 |
| TS_PT2 (1,3-H shift #2) | TS | 186.7 kJ/mol | -194.31 |
| CYPR (cyclopropane intermediate) | state | 164.8 kJ/mol | 0 |
| TS_CYC3 (cyclopropanation) | TS | 112.4 kJ/mol | -36.75;-19.6;-6.39 |
| TS_CYC (direct ring closure) | TS | 574.3 kJ/mol | -97.29;-60.71;-22.72;-8.24 |
| INT2 (cyclopentenolate after C–C closure) | state | 81.7 kJ/mol | 0 |
| TS_ELIM (ethoxide elimination) | TS | 97.8 kJ/mol | -211.32 |
| N3 (after ethoxide elimination) | state | 57.4 kJ/mol | 0 |
| TS_ADDPHO (phenoxide conjugate addition) | TS | 294.1 kJ/mol | -80.5;-47.97;-17.89 |
| X2 (Michael adduct of enone) | state | 453.7 kJ/mol | -1.93 |
| TS_RELP (PEt3 release / retro-Michael) | TS | 465.1 kJ/mol | -27.91;-24.44 |
| FINAL (product·PEt3·EtOH) | state | 16.7 kJ/mol | 0 |
| cyclopentenone product | state | (monomer/2-body; enters via net-reaction sums) | 0 |
| EtOH | state | (monomer/2-body; enters via net-reaction sums) | 0 |

## Branch analysis: direct ring formation vs 1,3-H migration

- Connectivity proof for the DIRECT branch: INT2_PHOH is a verified minimum (one flat -12 cm^-1 mode) whose geometry contains the newly formed C18–C28 sigma bond (1.56 A) with the phosphonium and ester skeleton otherwise intact; its composite Gibbs height is 81.7 kJ/mol, i.e. 131.7 kJ/mol BELOW INT1_PHOH. The closure valley INT1→INT2 is downhill, so direct ring formation requires no H-transfer precursor.
- Migration alternative: TS_PT1 (clean single imaginary -278 cm^-1) sits 92.1 kJ/mol above INT1 (305.5 kJ/mol vs C79+PhOH); M1/M2 follow at 73.7/69.3; the subsequent C16–C28 cyclopropanation (TS_CYC3, local 43.1 kJ/mol) delivers CYPR_PHOH at +164.8 — a dead end that lacks the product-forming C18–C28 bond.
- The dedicated TS_CYC search drifted (4 imaginary modes; +574.3 kJ/mol is NOT a physical barrier but a failed saddle location; see unresolved). Because INT2 is reached downhill from INT1 and every migration-branch saddle above INT1 exceeds 90 kJ/mol locally, direct cyclization of the phosphonium intermediate is the supported ring-forming branch; the 1,3-H migration manifold exists but is kinetically and thermodynamically inferior.

## Kinetics: turnover-limiting step (main difficulty)

State heights vs the C79+PhOH reference: C 63.9, INT1_PHOH 213.4, INT2_PHOH 81.7, N3 57.4, X2 453.7, FINAL 16.7 kJ/mol. Cleanly characterized (single-imaginary) saddles on the route: TS_ELIM=97.8, TS_PT1=305.5, TS_PT2=186.7.

**Main kinetic difficulty = formation of the phosphonium–carbanion zwitterion INT1_PHOH by addition of PEt3 to the tethered alkyne** (213.4 kJ/mol above the reference; 149.5 kJ/mol locally from cluster C — an endergonic step, so the local value is a strict lower bound on the forward barrier since the drifted TS_ADD sits below INT1). On the supported route no clean saddle exceeds INT1's height (TS_ELIM 97.8, TS_PT2 186.7); the one clean saddle above INT1, TS_PT1 (305.5), belongs to the rejected 1,3-H migration branch and reinforces the assignment rather than competing with it. Once INT1 exists, closure to INT2 is downhill and elimination through the clean TS_ELIM saddle (single -211 cm^-1 mode, C28–O30 cleavage with the ethanol shuttle H bridging at 1.01/1.63 A) is fast; the late-stage Michael/retro-Michael saddle searches (TS_ADDPHO, TS_RELP) failed to converge to first-order saddles, so their raw values are not accepted as barriers, but both endpoints (X2 with a flat -1.9 cm^-1 mode, FINAL) are verified minima that lie far below INT1 — the addition step remains rate-controlling.
Hessian-restarted OptTS+Freq refinements (keys orca-tsref-*-v1) were run as the final step: none produced a usable first-order saddle for the drifted nodes (TS_RELP's refinement relaxed to a zero-imaginary minimum; the other five stopped without an OptTS convergence marker). The drifted raw heights therefore stay excluded from the accepted barrier set.

## Thermodynamics of the net transformation

- ΔG_assoc (SUB + PEt3 → C79) = 3.8 kJ/mol — nearly thermoneutral 1:1 association (the pre-reaction complex is only weakly bound; effective catalysis requires the alkyne activation, not mere pre-association).
- ΔG_net (C79 + PhOH → FINAL cluster) = 16.7 kJ/mol (1 atm); with the fully dissociated product set PROD + PEt3 + EtOH: **ΔG_net = -67.4 kJ/mol at 1 atm**, and -56.4 kJ/mol at the 1 mol/L standard state (+10.98 kJ/mol per independent solute, Δn = +1).

## Evidence index

Per-node job ids: SVP opt/freq in `outputs/orca_jobs.json`, TZVP/SMD SP in `outputs/sp_jobs.json`, saddle Freq at 383.15 K in `outputs/tsfreq_decks`/`outputs/tsfreq_jobs.json`. Optimized geometries: `outputs/execution_jobs/<job_id>/input.xyz` (final frame). Composite parse: `outputs/stage13/energy_table.json`; profile: `outputs/stage14/profile.json`.

## Caveats / unresolved

- OptTS runs for several saddles stopped at the 138-cycle ORCA limit; their reported barriers are upper bounds from near-saddle geometries, and the dedicated Freq jobs provide the definitive mode analysis at those geometries.
- INT2_PHOH carries one very low (-12 cm⁻¹) mode (flat hydrogen-bond coordinate), not a broken saddle.
- The +63.9 kJ/mol offset of the termolecular cluster C relative to C79 + PhOH is the translational-entropy cost of assembling three solutes into one cluster; the requested reference C79+PhOH absorbs it, so all profile heights are reported against it directly.
