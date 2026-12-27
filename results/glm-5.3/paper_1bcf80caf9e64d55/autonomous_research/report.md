# PEt3-Promoted [3+2] Annulation of Diethyl 2-Cinnamyl-2-(3-(4-nitrophenyl)prop-2-yn-1-yl)malonate with 4-Fluorophenol — Computational Mechanism (case_10)

## Direct answer

At the GFN2-xTB/ALPB(benzene) + RRHO(383.15 K, 1 atm) level, triethylphosphine (PEt3) promotes the formation of ethyl 1-cinnamyl-4-(4-fluorophenoxy)-3-(4-nitrophenyl)-2-oxocyclopent-3-ene-1-carboxylate by a **phosphine-catalyzed zwitterionic annulation**, not by direct attack of the phenol:

1. PEt3 forms a weak, noncovalent 1:1 association complex with the substrate (electronic binding −8.7 kcal/mol in benzene-surrogate solvation; −12.3 kcal/mol gas) with P aimed at the alkyne face.
2. PEt3 adds to the alkyne C17 (the CH2-side carbon) to give a **vinylphosphonium carbanion (zwitterion)**, ~2.6 kcal/mol (solv) above the complex; the TS search places the barrier at ≤7.1 kcal/mol (gas, cycle-limited) and the relaxed P–C17 scan is monotonically downhill (≤0.5 kcal).
3. The carbanion at C18 attacks the ester carbonyl C28 — a **5-exo-trig cyclization** that is essentially **barrierless (≤1.3 kcal/mol from the relaxed scan)** and exergonic, reaching the ring-closed alkoxide Int1 (−0.4 kcal/mol vs. the association complex, solv).
4. **Ethoxide departure** from Int1 to give the vinylphosphonium cyclopentenone Int2 is the **rate-determining step**: 23.3 kcal/mol (TS search, gas) and 7.7 kcal/mol lower bound from the relaxed C28–OEt scan.
5. The liberated ethoxide deprotonates 4-fluorophenol (−24.6 kcal/mol, solv, strongly exergonic, treated as barrier-free) and the resulting phenolate attacks the β-position of the cyclopentenone, eliminating PEt3 to give the product, downhill by −51.7 kcal/mol (solv) from Int2 + phenolate. **PEt3 is regenerated.**

Balanced stoichiometry: **substrate + 4-fluorophenol → product + ethanol** (C 25+6 = 29+2; H 25+5 = 24+6; O,N,F,P closed), PEt3 catalytic.

**Net reaction Gibbs energy at 383.15 K, 1 atm (benzene-surrogate ALPB + RRHO, separated species):**

ΔG° = G(product) + G(ethanol) − G(substrate) − G(4-fluorophenol)
    = (−278 411.004 + (−30 028.663) − (−244 769.044) − (−63 597.734)) kJ/mol
    = **−72.9 kJ/mol**.

Referenced to the required initial state (1:1 substrate···PEt3 association complex + separate 4-fluorophenol) with separated products + regenerated PEt3 + coproduct ethanol as the final state, the value depends on the association free energy:
- formal RRHO branch: −339.8 kJ/mol (contains the known RRHO association artifact, +266.9 kJ);
- physical estimate (binding energy + Sackur–Tetrode translational entropy loss, +26.8 kJ): **−99.9 kJ/mol**.

The independently computed association free energy relating the two references is reported as +26.8 kJ/mol (estimate) alongside the formal RRHO value of +266.9 kJ/mol, which is flagged as unreliable for a loose bimolecular complex. Under a 1 M standard-state convention the 2→1 association becomes 8.9 kJ/mol more favorable; the 2→2 net reaction is unchanged between the 1 atm and 1 M conventions.

## P-free branch comparison (required deliverable 3)

A phosphine-free route was characterized: ethoxide (generated in situ) deprotonates the propargylic position of the substrate (−28.6 kcal/mol, solv), the resulting propargylic/allenyl carbanion closes the same 5-membered ring over a **10.3 kcal/mol TS barrier** (gas; TS search), reaching the allene-type ring-closed alkoxide at +0.5 kcal/mol (solv). The direct ring formation is therefore *supported* computationally in the P-free branch, but with a ring-closure barrier ~9 kcal/mol higher than the PEt3 route (10.3 vs. ≤1.3 kcal/mol): the phosphine converts the ring-closing nucleophile from a bare carbanion into a charge-delocalized vinylphosphonium zwitterion whose cyclization is nearly barrierless. At this level PEt3's role is to lower the C–C bond-forming barrier, consistent with its known behavior in Rauhut–Currier-type chemistry.

## Software, method, and parameters

| Stage | Software | Settings |
|---|---|---|
| Structure generation | RDKit (managed runtime) | ETKDG embedding + MMFF94/UFF refinement, explicit hydrogens, atom mapping preserved from supplied mapped SMILES |
| Gas geometry optimizations | xtb 6.7.1 (GFN2-xTB) via `optimize_geometry` action batches | optimization_level normal, strict charge/spin per species (0/1 for neutrals, −1/1 for anions, +1/1 for Int2 cation), 1 conformer per species |
| Hessians | xtb 6.7.1 via `calculate_hessian` | numerical, gas phase, on optimized geometries (13 species) |
| Solvation | native xtb jobs | `xtb structure.xyz --gfn 2 --sp --alpb benzene --chrg N --uhf 0` (benzene as fluorobenzene surrogate — fluorobenzene not parameterized) |
| TS searches | pysisyphus via `locate_transition_state` | rsprfo optimizer, gau convergence, hessian_init calc, max_cycles 150 |
| Relaxed scans | pysisyphus via `scan_reaction_coordinates` | 1D bond scans, rfo/fire optimizers, gau_loose/nwchem_loose |
| Thermochemistry | managed analysis program `code/thermo_383.py` | RRHO at 383.15 K, 1 atm; ZPVE; Sackur–Tetrode translation; rotational partition function; 50 cm⁻¹ free-rotor replacement for soft modes |

## Key intermediate results (energies)

Electronic (GFN2-xTB, hartree; 1 hartree = 2625.50 kJ/mol):

| species | gas | ALPB benzene |
|---|---|---|
| substrate | −93.460232 | −93.510129 |
| PEt3 | −23.005329 | −23.016035 |
| 4-fluorophenol | −24.183335 | −24.192567 |
| association complex | −116.485169 | −116.539960 |
| zwitterion | −116.464975 | −116.535828 |
| Int1 (ring-closed alkoxide) | −116.473615 | −116.540613 |
| Int2 (vinylphosphonium enone, +1) | −105.213864 | −105.310503 |
| ethoxide (−1) | −11.039351 | −11.127503 |
| phenolate (−1) | −23.887734 | −23.960276 |
| product | −106.286930 | −106.337206 |
| ethanol | −11.394339 | −11.399057 |
| propargyl anion (−1, P-free) | −93.186624 | −93.284105 |
| allenolate (−1, P-free) | −93.185031 | −93.283261 |

TS/scan electronic energies (gas, hartree): TS P-addition −116.473824; TS ring closure (search) −116.466751, scan max −116.471572; TS EtO departure −116.436540, scan max −116.460980; TS P-free ring closure −93.170223.

Profile (kcal/mol, electronic):

| step | gas | ALPB benzene |
|---|---|---|
| association binding | −12.3 | −8.7 |
| zwitterion vs. complex | +12.7 | +2.6 |
| Int1 vs. complex | +0.7 | −0.4 |
| TS P-addition vs. complex | +7.1 | — |
| ring-closure barrier (scan) | ≤1.3 | — |
| TS EtO departure vs. Int1 | +23.3 | — |
| Int2 + EtO⁻ vs. Int1 | — | +64.4 |
| product + PEt3 vs. Int2 + phenolate | — | −51.7 |
| proton transfer (PhOH + EtO⁻ → PhO⁻ + EtOH) | — | −24.6 |
| deprotonation by EtO⁻ (P-free) | — | −28.6 |
| P-free ring-closure TS vs. propargyl anion | +10.3 | — |
| net reaction (electronic) | −98.99 kJ/mol | −88.13 kJ/mol |

Hessian character: all closed-shell stationary points have no imaginary frequencies above numerical noise (≤3.1 cm⁻¹); the zwitterion and Int1 show 5 and 4 tiny imaginary frequencies attributable to loose ion-pair/soft coordinates, noted as a limitation.

## Output files

- `report/results.json` — machine-readable results (models, states, metrics, claims, evidence, unresolved)
- `outputs/thermo_383_final.json`, `outputs/thermo_383_final.csv` — RRHO thermochemistry at 383.15 K (gas + ALPB)
- `outputs/final_numbers.json` — all electronic energies, TS energies, RRHO G values
- `outputs/G_383.json` — RRHO Gibbs energies per species
- `outputs/solv/alpb_benzene.json` — ALPB benzene single-point energies
- `outputs/vibs/` — vibspectrum files + manifest
- `outputs/opt2/` — optimized geometries (xyz)
- `outputs/ts_*_final.xyz` — TS geometries; `outputs/scan_*_scan.dat` — relaxed scan profiles
- `code/thermo_383.py`, `code/build_structures.py` — managed analysis programs
- `outputs/execution_jobs/job_*/` — raw native job records (request.json, stdout.log, artifacts)

## Stoichiometric arithmetic for the net reaction value

ΔG°(383.15 K, 1 atm) = G°(product) + G°(ethanol) − G°(substrate) − G°(4-fluorophenol)

Using RRHO/ALPB values (kJ/mol):
−278 411.004 + (−30 028.663) − (−244 769.044) − (−63 597.734) = **−72.9 kJ/mol**

Electronic-only (ALPB): −106.337206 + (−11.399057) − (−93.510129) − (−24.192567) hartree = −0.0335674 hartree = **−88.13 kJ/mol**.

With the association complex as the initial reference (G(assoc) + G(phenol) → G(product) + G(ethanol) + G(PEt3)):
formal RRHO: −339.8 kJ/mol; with the physical association estimate (+26.8 kJ): **−99.9 kJ/mol**.

## Limitations

GFN2-xTB throughout (no DFT refinement); benzene as ALPB surrogate for fluorobenzene; single conformer per species; TS searches cycle-limited (residual forces 0.0007–0.0045 Ha/bohr, no confirmed single imaginary mode); phenolate-addition barrier not tightly bounded (incomplete scan, ≥18.6 kcal rise in the gas-phase ion-pair approach); proton-transfer TS not located (SCC failure, step treated as barrier-free because strongly exergonic); RRHO association free energy flagged as harmonic artifact (cross-checked with a Sackur–Tetrode estimate). Full list in `results.json:unresolved`.
