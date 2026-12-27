# Sensitization contrast of IR780, Cy1, Cy2 and their triplet-energy compatibility with rubrene

**Paper:** `paper_e0791c047a731974` · **Research question:** *What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?*

All numbers below are computed electronic energies from managed ORCA 6.1.1 jobs in this run (81 managed jobs: 68 succeeded, 8 failed, 5 cancelled — none left pending). The experimental triplet yields (Φ_T = 7% IR780, 9% Cy1, 23% Cy2, from `data/problem_context.json`) are observations to explain, not targets that were fitted.

---

## 1. Direct answer

**State-resolved vertical diagram** (wB97X-D3/def2-SVP/SMD(CHCl3), TD-DFT, at each molecule's own S0 minimum, eV relative to that S0 electronic energy):

| molecule | S1 (vert) | S2 (vert) | T1 (vert) | T2 (vert) | λ(S1 vert) |
|---|---|---|---|---|---|
| IR780 (C36H44ClN2+) | 2.094 | 3.881 | 1.105 | 2.516 | 592.1 nm |
| Cy1 (C34H38ClI2N2+) | 2.092 | 3.841 | 1.120 | 2.520 | 592.8 nm |
| Cy2 (C27H29N2O2Se2+) | 3.003 | 3.681 | 1.901 | 3.034 | 412.9 nm |
| rubrene (C42H28) | 2.911 | 3.652 | 1.509 | 2.742 | 425.9 nm |

These vertical values are *not* the relaxed gaps of §2 and *not* experimental absorption maxima (no 0-0 data were supplied; the vertical S1 wavelengths above are computed one-electron excitations without vibronic structure).

**Electronic adiabatic T1 gaps** (separately relaxed T1 and S0 minima, same SMD(CHCl3) treatment, pure electronic energies — ZPE/thermal corrections deliberately excluded, see §5):

| molecule | RKS SVP (primary) | UKS SVP | TZVP | CAM-B3LYP |
|---|---|---|---|---|
| IR780 | 1.0917 | 0.9935 | 1.1098 | 1.0481 |
| Cy1 | 1.0968 | 1.0106 | 1.1081 | 1.0620 |
| Cy2 | 1.5701 | 1.4158 | 1.6063 | 1.4921 |
| rubrene | 1.1574 | 1.0513 | 1.1753 | 1.0813 |

**Signed donor−rubrene adiabatic triplet differences** (gap(donor) − gap(rubrene), eV; positive = transfer exothermic):

| convention | IR780 | Cy1 | Cy2 |
|---|---|---|---|
| SVP RKS (primary) | **−0.066** | **−0.061** | **+0.413** |
| SVP UKS | −0.058 | −0.041 | +0.365 |
| def2-TZVP | −0.066 | −0.067 | +0.431 |
| CAM-B3LYP | −0.033 | −0.019 | +0.411 |
| (vertical-T1, different convention) | −0.404 | −0.389 | +0.392 |

**What this establishes.** Cy2's triplet ladder sits ~0.4 eV *above* rubrene's under every convention → resolved exothermic T1→T1 transfer, consistent with its high Φ_T (23%). IR780 and Cy1 sit *below* rubrene's adiabatic T1 by 0.02–0.07 eV in every adiabatic convention → near-resonant, weakly endothermic transfer: **conditionally compatible**, not resolved. The ordering the yields demand (Cy2 ≫ IR780 ≈ Cy1) is reproduced by the computed ladder, and the sign of every margin is robust to the energy convention.

**The molecular-electronic explanation.** The contrast is *not* heavy-atom identity. The state-participation evidence (CI-weighted Mulliken analysis of the matched vertical runs) shows:

- Cy1 contains two iodines, yet its T1 is a nearly pure carbon ππ\* state — iodine carries only **2.1%** of the T1 density (it appears, 12–16%, only in higher S2/T2 states). Its Φ_T is low (9%).
- IR780's single chlorine contributes **≤1%** to its T1; Φ_T = 7%.
- Cy2's selenium carries **11.6%** of the T1 density (10.9% of S1, 42.7% of S2, 25.1% of T2) — the heteroatom is *inside* the frontier orbitals that carry the transfer — and its T1 is 0.4 eV higher than rubrene's. Φ_T = 23%.
- Rubrene's states are 100% carbon (reference).

So the two effects that track the observation are (i) **where the donor T1 sits relative to rubrene's** and (ii) **whether the heavy atom participates in the transferring states** — a property of the wavefunction, not of the periodic table. Atomic identity ≠ participation in an electronic state. This is molecular electronic evidence for a necessary condition on efficient sensitization; it is **not** a kinetic rate: no SOC integrals or ISC/transfer rates were computed (out of scope), so the model cannot predict the absolute values 7/9/23%.

---

## 2. Action sequence and methods

Pipeline (all via Chemistry MCP managed jobs; no unmanaged scientific computation):

1. **Structure construction** — RDKit/ETKDG from the four identity graphs (`data/*_identity.json`), explicit charge/spin; managed jobs `structbuild-003/004/005` → `outputs/structures/*_init.xyz`.
2. **S0 relaxation** — `! wB97X-D3 def2-SVP def2/J RIJCOSX SMD(chloroform) Opt TightSCF`, keys `s0opt-{ir780,cy1,rubrene}-001`, `s0opt-cy2-009` (constrained, see 4).
3. **Vertical diagrams** — single points at each S0 minimum, `%tddft Nroots 8 Triplets true DoNTO true; end` plus `%output Print[P_AtPopMO_M] 1` (per-MO Mulliken tables), keys `vert-*-002` (`vert-cy2-003`).
4. **Cy2 rescue chain** — unconstrained Cy2 S0 broke the selenophenium ring (`s0opt-cy2-002`, exited 0 but topology-invalid); Se34 re-placed on the C12/C18 bisector circle at 1.930 Å (`cy2-se-repair-001` → `Cy2_init3.xyz`); five ring bonds then frozen (`%geom Constraints { B i j value C } end`, zero-based indices) — the ethyl then detached (`s0opt-cy2-006`); final from-scratch sp3 ethyl rebuild (`cy2-ethyl-rebuild-001` → `Cy2_s0g5.xyz`) and accepted constrained S0 minimum `s0opt-cy2-009` → `Cy2_s0g5opt.xyz`.
5. **Adiabatic T1, two routes** — (a) spin-adapted RKS TD-DFT ES-opt: `%tddft Nroots 8 Triplets true IRoot 1 IROOTMULT TRIPLET; end`, keys `t1opt-*-rks-001` (`t1opt-cy2-rks-002` with ring constraints); (b) UKS `! UKS wB97X-D3 … * xyzfile <q> 3`, keys `t1opt-ir780-uks-001`, `t1opt-cy1-003`, `t1opt-rubrene-002`, `t1opt-cy2-uks-002`.
6. **Relaxation decomposition** — S0 single points at the T1 geometries (`sp-*-t1geom-001`, `sp-cy2-t1geom-001`).
7. **Validation** — S0 harmonic frequencies (`s0freq-*`; Cy2 needed the `%pal 8 / %maxcore 2800` recipe after two OOM kills); identity bond-window QC of all 14 final structures (`bond-check-001`); consolidated parse of 38 logs (`parse-005`); independent endpoint ledger (`final-ledger-001`); TZVP/CAM sensitivity (16 SPs); ZPE extraction (`thermal-gaps-001`).

Failed/cancelled routes are recorded as `failed`/`inconclusive` in `results.json` with their job ids (e.g. `%scf MaxDim` input errors, xTB SCF failure, OOM freq kills, the topology-broken Cy2 optimizations) — none of their numbers entered the tables.

## 3. Key intermediate results

- Final Hartree ledger (S0 minima): IR780 −1966.338608083, Cy1 −2482.125974948, Cy2 −6107.275433399, rubrene −1615.811384841 Ha (see `outputs/execution_jobs/job_8283b2c3e9c8456f98721841fec9daf6/outputs/ledger/final_energy_ledger.json`).
- Gap arithmetic (the "reaction" expression used everywhere):
  `ΔE_adiabatic(T1) = [E_T1(relaxed min) − E_S0(relaxed min)] × 27.21138624545 eV/Ha`, and
  `margin(donor) = ΔE(donor) − ΔE(rubrene)` (same convention both sides; no error-cancellation assumed — each gap is individually converged before subtraction).
  TZVP/CAM variants use `E(SCF at T1 geom) + ΔE_ex(TD-DFT root) + E_disp − E(S0, same method)`.
- Relaxation penalties E(S0@S0min) − E(S0@T1geom): IR780 0.043, Cy1 0.039, **Cy2 0.323**, **rubrene 0.362** eV. The rigid cyanines lose almost nothing going to their T1 geometry; rubrene and Cy2 distort strongly — which is exactly why the vertical-T1 margin (−0.40/−0.39 eV) exaggerates IR780/Cy1 endothermicity and must not be read as the transfer driving force.
- UKS `<S²>` after optimization ≈ 2.03–2.07; UKS gaps lie 0.09–0.16 eV below RKS (spin-symmetry breaking), yet **every margin sign is preserved** — the conclusions do not depend on the RKS/UKS choice.
- Frequency validation: IR780 and rubrene are true minima (0 imaginary); Cy1 has one flat mode (−6.43 cm⁻¹, N-ethyl torsion); Cy2 has 3 soft imaginary modes (−92.4/−51.3/−44.7 cm⁻¹) that are artifacts of the frozen ring coordinates.

## 4. Output locations

- Structures: `outputs/structures/` (init/S0/T1 per molecule; Cy2 rescue chain preserved)
- ORCA decks: `outputs/decks/*.inp`; complete logs per job: `outputs/execution_jobs/<job_id>/`
- Consolidated parse: `outputs/execution_jobs/job_4984573d12f14b25929a75f5ff64a729/outputs/final_parse/orca_parse_summary_final.json`
- Ledger / numbers / ZPE / QC: `outputs/execution_jobs/job_8283b2c3…/outputs/ledger/final_energy_ledger.json`, `job_18ca3875…/outputs/ledger/reported_numbers.json`, `job_fb44338c…/outputs/zpe/thermal_gaps.json`, `job_c9e5a09e…/outputs/zpe/cy2_tzvp_t1.json`, `job_59a48a1f…/outputs/qc/bond_check.json`, `job_3ba461c9…/outputs/qc/osc_strengths.json`
- Run ledger snapshot: `outputs/job_ledger.json`; artifact hashes: `outputs/artifact_hashes.json`

## 5. Energy conventions kept distinct (as required)

1. **Vertical** excitations at the S0 minimum (§1 table 1) — what TD-DFT reports at fixed geometry.
2. **Relaxed (adiabatic) electronic gaps** (§1 table 2) — the quantity that governs donor→acceptor triplet energetics; reported *separately from ZPE/thermal corrections*: S0 ZPEs are 19.68/17.54/13.81/15.50 eV (IR780/Cy1/Cy2/rubrene) but no T1 frequencies were computed, so no zero-point-corrected gap is claimed anywhere.
3. **Experimental absorption maxima** — none supplied in machine-readable form; the computed vertical S1 wavelengths (592/592/413/426 nm) are labeled as such and not equated to 0-0 bands.

## 6. What solution transfer can and cannot be concluded

Can: the *sign and ordering* of the triplet-energy driving force for isolated-molecule T1(donor)→T1(rubrene) transfer in implicit chloroform — exothermic only from Cy2 (≥0.36 eV, ≈14 kT or more at 298 K), near-resonant/weakly endothermic for IR780 and Cy1 (0.02–0.07 eV ≈ 1–3 kT, thermally accessible in both directions, and within the method spread, so their compatibility is *conditional*). This maps onto Φ_T = 23% vs 7–9%.

Cannot: absolute transfer rates (Dexter coupling, diffusion, encounter statistics), the 7-vs-9% split inside the IR780/Cy1 pair (their computed adiabatic T1 separation is 0.005 eV, smaller than any method spread, with sign even flipping between SVP and TZVP), aggregation/counterion effects at 10 µM, or any prediction of the upconversion efficiency. The mixture observations (557 nm emission under 830 nm) constrain the mechanism but are not reproduced by quotation.

## 7. Limitations (condensed; full list in `results.json`)

No SOC/ISC kinetics (out of scope — the participation evidence is electronic, not a rate); electronic-only gaps; Cy2 on a partly constrained surface; def2-ECP rather than ZORA; SVP geometries reused for sensitivity passes; Mulliken (not NBO) populations; SMD continuum without counterions; vertical energies carry no vibronic structure.
