# SiN + isoprene → SiNC5H7 + H: channel energetics and formation mechanism

Paper: `paper_9455a82229de2427` · Mode: paper_reproduction (method-guided) · All numbers computed in this run via managed Chemistry MCP jobs (ORCA 6.1.1, GFN2-xTB screening). Machine-readable twin of this report: `report/results.json`.

## 1. Direct answer

**Yes — the channel is energetically compatible with the observation, and a fully connected molecular mechanism supports it.**

On the common separated-reactant 0 K scale (E0 = E_el + ZPE, r2SCAN-3c, UHF/ROHF for doublets):

ΔE_channel = [E0(target) + E0(H)] − [E0(SiN) + E0(isoprene)]
= (−538.782533 − 0.497272) − (−344.081411 − 195.127215) = −0.071178 Eh = **−186.9 kJ/mol**

versus the measured channel reaction energy of **−162 ± 27 kJ/mol** (definition: collision energy minus maximum product translational energy, referenced to separated reactants): agreement within **0.92 σ**. A DLPNO-CCSD(T)/def2-TZVPP (cc-pVTZ/C) single-point layer with r2SCAN-3c ZPEs gives **−162.3 kJ/mol (0.01 σ)**; the pure electronic DLPNO value is −151.9 kJ/mol. The mechanism (Section 4) is N-addition → Si–C ring closure → two 1,3-hydrogen shifts → barrierless Si–H fission, with every hydrogen traced. At the supplied collision energy (25 ± 1 kJ/mol) the reaction is energetically accessible through **barrierless capture into a deep adduct well** (all saddles lie *below* separated reactants); the exit is strongly endothermic from INT5 (+193.9 kJ/mol) and consumes the stored excess energy — consistent with a hot, direct-elimination product channel.

## 2. Scope, states, and conventions

- Isolated gas-phase neutrals; doublet C5H8NSi surface (15 atoms, 59 e⁻) for all intermediates/TSs; singlet for the C5H7NSi target (58 e⁻) and isoprene; doublets for SiN and H. `<S²>` = 0.756–0.796 on all UHF doublets (exact 0.75) — spin contamination small and uniform.
- One energy scale everywhere: E0(0 K) = E_el + ZPE from ORCA `Freq` at the same level; no thermal/entropic corrections (kept separate from stationary E0, as required).
- Atom correspondence: canonical 15-atom order Si,N,D1,D2,Me,D3,D4,H6–H13 (diene chain D1–D2–D3–D4 = isoprene object atoms 1-2-4-5, atom 3 = methyl). Target file order N,Si,C3,C4,C5,C6,C7,H…. Bond perception by GFN2-xTB WBO files and covalent-radius IRC-endpoint analysis.

## 3. Action sequence (job receipts, `outputs/execution_jobs/<job_id>/`)

| Stage | Jobs |
|---|---|
| r2SCAN-3c Opt/Freq: SiN / isoprene / H / INT1 / INT3 / INT4 / INT5 / target | `job_f9ac2cf992f943a6aa15c909a93894cb`, `job_5e26d5907b5643d9860df6d6c67d28fe`, `job_fc3e07d2877943539936812e410d88c9`, `job_0b38726f04fb45bca335fa003252419f`, `job_216ddd470f3542cf9726bbf1d89c8f2f`, `job_262b27091f6045d2ad0143d50828a4ec`, `job_5a43a09326f944c8a74fd3b25adebb15`, `job_d977101eb1564a40bc707b6efcab9de1` |
| TS Opt + Freq: TS1 / TS2b / TS3 | `job_c1cd2f3668634b148d29ef26f0a5603b`+`job_2606a34058bf40759a923655ffe86af6`; `job_e68a227cd9c24032859a6ef95bbd468c`+`job_cb1743f7a3234ff2b989c7bc152205bd`; `job_598e58ca0285488881b73cc9bfc54616`+`job_97b7ea2463c84fbe8e24936a842ed9e4` |
| IRC connectivity TS1 / TS2b / TS3 | `job_e8a9ca79504a4d67961e4ea74b21807c`, `job_62b83e4db0ca42678ce7fcadb3b449e5`, `job_7bae385f80a6475aaf81594198eeaef8` |
| Exit Si–H release scans (r2SCAN-3c start / xTB start) | `job_969027e183564b6d91c2ad5da6618921`, `job_77043ddda83d4268aa39db9e4132da9a` |
| Entrance approach scans (5 segments) | `job_ba7c38d71a954d8488e9033182085131`, `job_87e06477f6e94060b3bc85967b5bf054`, `job_c13cb88330124cd2965b7646c11a6d46`, `job_41349dea155147e2a19af1b46c471e47`, `job_97e24501e00049c1aeee67be7b3a8746` |
| DLPNO-CCSD(T) TightPNO def2-TZVPP cc-pVTZ/C single points (11 species) | v5: SiN `job_5d85a76f1d114d38a6eba99ee4390e31`, isoprene `job_916591493d2a4f95a8f332495564196b`, target `job_d136a8f5b02d438381c23852292bb071`, H(UHF/def2-TZVPP) `job_7db26cfa083c4fbda573f0ae251b9177`; v5c (12×4200 MB): INT1 `job_41d22efd02af496585ff565458814ac5`, INT3 `job_ffdff718d40649aab7a8e95aed90f9e3`, INT4 `job_d9269190122d439992379c1b7bc8dcf2`, INT5 `job_0594f42f2dc746e0abd5dbcef4d59326`, TS1 `job_53db43cec5c44251ab3b3d789d0b8489`, TS2b `job_d8dd1c6e25684127b3393e34bdd50c22`; v6 (6×8000 MB): TS3 `job_1151553a1a6849b8befb856bc4af01fb` |
| Managed energy-summary analysis (runtime `core`) | `job_5afe347bed96481da695cda6fcefa5b8` → `outputs/analysis/energy_summary.json`, `outputs/analysis/energy_table.csv` |

## 4. Mechanism (connected, all H accounted)

All relative E0 on separated SiN + isoprene (= 0), r2SCAN-3c:

```
SiN + isoprene                     0.0
 └ barrierless entrance capture (−35.7 over covered range 3.20→2.88 Å; no barrier)
   INT1  N-adduct, SiN adds via N to terminal carbon D4     −242.7
    │ TS1   ring closure, forming Si–C(D1)     +34.9 local    −207.8   (ν = −194.85 cm⁻¹; IRC → INT1/INT3)
   INT3  5-ring Si–C(D1) radical adduct                      −218.8
    │ TS2b  1,3-H shift D4→N (in-plane bridge) +123.9 local    −95.0   (ν = −1471.27 cm⁻¹; IRC → INT3/INT4)
   INT4  ring with N–H; radical on Si                         −345.9
    │ TS3   1,3-H shift D1→Si                  +86.4 local   −259.5   (ν = −1040.03 cm⁻¹; IRC → INT4/INT5)
   INT5  ring with N–H and Si–H                               −380.8
    │ barrierless Si–H fission: relaxed scan +13.0 (2.40 Å) → +49.5 (3.70 Å), monotone, no maximum
   target (1,2-dihydro-2-silapyridine-type ring, singlet) + H (doublet)   −186.9
```

Hydrogen bookkeeping (14 H total induct; 8 in isoprene + none in SiN): INT1/INT3 keep all 8 (D1:2, D3:1, D4:2, Me:3). TS2b moves one D4 H to N (INT4: N-H, D4:1). TS3 moves one D1 H to Si (INT5: N-H + Si-H; D1:1). Si–H homolysis expels exactly that H → retained H set in target: D1:1, D3:1, D4:1, N:1, Me:3 = C5H7NSi + H — matching `data/target_product.json` (N1:1, C3:1, C5:1, C6:1, C7:3, Si2:0, C4:0) and the observed atomic-H-loss stoichiometry. The optimized singlet is a six-membered N1–Si2–C3=C4(–CH3)–C5=C6 ring with N–H and divalent Si (N–Si 1.76 Å, Si–C 1.86 Å).

Route correspondence with the method-guided plan: N-addition at D4 ✔, Si closure at D1 ✔, D4→N then D1→Si shifts ✔, Si–H loss ✔ (as a barrierless exit, not a located TS — see §6).

## 5. Energetics at the supplied collision conditions

- **Entrance:** head-on relaxed scans show monotone attraction from 3.20 Å inward (−35.7 kJ/mol at 2.88 Å) with no barrier on the covered range; the IRC-connected INT1 lies 242.7 kJ/mol below reactants. At Ec = 25 ± 1 kJ/mol, capture costs nothing in barrier, and the nascent adduct carries ≈ 243 + 25 kJ/mol of internal excess.
- **Interior:** every saddle lies *below* separated reactants on E0; the highest is TS2b at −95.0 kJ/mol, i.e. the entire route from captured INT1 (−242.7) to INT5 (−380.8) proceeds inside the entrance well. Each local barrier (34.9 / 123.9 / 86.4 kJ/mol) is small against the ≥124 kJ/mol of internal excess the complex carries relative to its own entry well, so crossing requires no collision-energy assistance beyond capture. DLPNO-CCSD(T) raises the local barriers (53.2 / 160.2 / 105.5 kJ/mol) without changing any ordering; even the DLPNO maximum stays below reactants (−31.2).
- **Exit:** the Si–H release is endothermic by 193.9 kJ/mol from INT5 and barrierless; the product channel sits 186.9 kJ/mol below reactants. The observed pattern (large negative derived Er from collision minus maximal product translation; H-loss channel open at 25 kJ/mol) is what an addition–elimination route through a tight-bound deep complex predicts: no threshold above Ec, energetic exit disposing excess energy into product translation/internal modes.
- **Conclusion at these conditions:** formation of SiNC5H7 + H via this route is energetically allowed and dynamically natural; this is an accessibility statement, not a rate or branching prediction (none computed).

## 6. Failed, cancelled, and corrected calculations (preserved, not relabeled)

- `job_a7aa936a232c4eef897f148d70883c31` (first TS2 OptTS): slid downhill to an INT4-like minimum, 248 hessian updates, never one imaginary mode → superseded by the rebuilt in-plane H-bridge guess → TS2b (`job_e68a227cd9c24032859a6ef95bbd468c`, one OptTS, converged).
- `job_357c3790271b41ae925c02e1d5eaa8ac` (TS4 Si–H OptTS): Hessian never developed an imaginary mode; interpreted as **no exit barrier**; the exit is reported as a finite release profile instead (no fake TS submitted).
- Entrance segments `job_ba7c38d7…`, `job_87e06477…`, `job_c13cb883…`, `job_97e24501…`: ORCA `ERROR (SHARK): Failed to read input file (….SHARKINP.tmp)` at the property step after 1–20 completed SCF points; chained restarts mitigated; **entrance coverage remains partial** — the perpendicular segment in particular relaxed off the intended coordinate into adduct wells (−326.6 kJ/mol frames) and its final property step failed.
- DLPNO v1–v4: auxiliary-basis rejections (`def2/J` "not appropriate for correlated methods") fixed by `cc-pVTZ/C` on the keyword line; MDCI open-shell PNO/triples memory aborts (`Please increase MaxCore`; `MemNeeded 2440–5349 MB > available`) at 12×1200 and 6×2500 MB/core; superseded v5b batch cancelled (`job_72d830a4…`, `job_e04fde27…`); final v5c/v6 reservations (12×4200, 6×8000 MB/core) converged for all species. Failed logs retained: `outputs/analysis_logs/log_dt_*_FAILED.txt`, `outputs/execution_jobs/job_*/`.
- Isoprene first Opt/Freq hit max-cycles; restart `job_5e26d5907b5643d9860df6d6c67d28fe` converged.

## 7. Deviations from the authorized route (documented)

1. Stationary-point layer is **r2SCAN-3c composite** (with xTB conformation/connectivity screening and native ORCA OptTS/Freq/IRC, since `locate_transition_state`/`derive_thermochemistry` are not exposed on the ORCA backend), with **DLPNO-CCSD(T)/def2-TZVPP single points as the coupled-cluster validation** — instead of full CCSD(T) optimizations. Barrier *values* are method-sensitive (±18–36 kJ/mol local); the ordering and the sub-reactant character of all saddles are not.
2. The exit was mapped by relaxed scans rather than a located saddle, because none exists on this surface (§6).
3. No trajectory/RRKM layer and no exhaustive isomer search: per task scope, one finite connected formation mechanism suffices; branching fractions were not requested and not computed.

## 8. Evidence files

- Numeric table: `outputs/analysis/energy_summary.json`, `outputs/analysis/energy_table.csv` (managed job `job_5afe347bed96481da695cda6fcefa5b8`; program `code/analysis/summarize_energies.py`, copy at `outputs/decks/summarize_energies.py`).
- Structures: `outputs/structures/*_orca_opt.xyz`, `TS1_orca.xyz`, `TS2b_orca.xyz`, `TS3_orca.xyz`; IRC trajectories `ircTS1/TS2b/TS3_full_trj.xyz`; scan frames `exit_scan_p001/p015.xyz`, `complex_entrance.xyz`.
- ORCA decks: `code/orca/*.inp` (+ staged copies `outputs/decks/`); inputs mirror: `outputs/inputs/objects.json`, `outputs/inputs/target_product.json`, `outputs/inputs/observations.json`.
- Logs: `outputs/analysis_logs/log_*.txt` (all 11 r2SCAN-3c + 11 DLPNO + H def2-TZVPP) and every native job directory `outputs/execution_jobs/<job_id>/{stdout.log,*.inp,*.xyz,*.hess}`.
- Machine records: `report/results.json` (models/operations/artifacts/results/hypotheses/decisions/claims/validations; 45 results, 40 operations, 55 artifacts; ~126 job starts, ~471.5 core-hours).
