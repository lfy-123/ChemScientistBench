# SiN + Isoprene → SiNC₄H₇ Ring + H: Mechanism Investigation

## Direct Answer

The six-membered SiNC₄ ring target (C₅H₇NSi, neutral singlet) is **energetically compatible** with the observed H-loss channel: the computed 0 K reaction energy is **−167.3 kJ/mol** (B3LYP-D3(BJ)/def2-TZVP), within 1-sigma of the measured −162 ± 27 kJ/mol. A formation route through a barrierless entrance, a ring-closure transition state, and thermodynamically deep intermediates is structurally plausible. However, the final H-loss step from the last ring intermediate (INT3) to target + atomic H has **not been established as a continuous pathway**: relaxed scans produce a Si–H capture isomer rather than free H + target. The mechanism is partially supported but its exit step remains an unresolved connection at this level of theory.

---

## 1. Reactant and Target States

### Reactants

| Species | Charge | Mult | E (Eh) | ZPE (Eh) | E0 (Eh) |
|---|---|---|---|---|---|
| SiN | 0 | 2 | −344.090343 | 0.002684 | −344.087659 |
| isoprene (s-trans) | 0 | 1 | −195.267690 | 0.113232 | −195.154458 |
| H atom | 0 | 2 | −0.498764 | — | −0.498764 |

SiN: r(Si–N) = 1.571 Å, one real frequency at 1178 cm⁻¹, ⟨S²⟩ = 0.772 (slight spin contamination, expected for DFT doublet). Isoprene: s-trans rotamer, no imaginary frequencies. H atom: ⟨S²⟩ = 0.750.

**Reference E0** (separated SiN + isoprene) = −539.242117 Eh.

### Target

The target graph (from `data/target_product.json`) specifies a six-membered ring: N–Si–C3=C4(CH₃)–C5=C6–N, with N–H and no Si–H. Optimized at RKS B3LYP-D3(BJ)/def2-TZVP as a closed-shell singlet:

- E = −538.918459 Eh, ZPE = 0.111378 Eh, E0 = −538.807081 Eh
- No imaginary frequencies; lowest real mode at 90 cm⁻¹
- Bonds: Si–N = 1.78 Å, Si–C3 = 1.88 Å, C3=C4 = 1.49 Å, C5=C6 = 1.36 Å, N–C6 = 1.37 Å
- Atom correspondence: N1(target) = atom1, Si2 = atom0, C3 = atom2, C4 = atom3, C5 = atom5, C6 = atom6, C7(methyl) = atom4

### Channel E0 Arithmetic

```
E0(target) + E0(H) = −538.807081 + (−0.498764) = −539.305845 Eh
E0(SiN) + E0(isoprene) = −344.087659 + (−195.154458) = −539.242117 Eh
ΔE0 = −539.305845 − (−539.242117) = −0.063728 Eh × 2625.50 kJ/mol/Eh = −167.3 kJ/mol
```

Deviation from measurement: 5.3 kJ/mol < 27 kJ/mol (1-sigma). **Compatible.**

Note: the channel energy alone does not uniquely identify the target. Other C₅H₇NSi isomers could have similar energetics; the target graph is consistent, not uniquely determined.

---

## 2. Formation Mechanism

### Method

All calculations: B3LYP-D3(BJ)/def2-TZVP with def2/J RIJCOSX auxiliary fitting, TightSCF, DefGrid2, ORCA 6.1.1. Geometry optimization (Opt) + harmonic frequencies (Freq) for all stationary points. Doublet intermediates: UKS; singlet target and isoprene: RKS. Transition states located by NEB-TS (10 images). Relaxed coordinate scans used for path and exit evidence.

Global atom order (15 atoms, preserved across all models): atom0=Si, atom1=N, atoms2–6=C(iso1–5), atoms7–14=H.

### Mechanism Overview

```
SiN(²Σ) + isoprene(¹A) → [pi-complex]‡ → TS_ring → INT2 → INT3 → target(¹A) + H(²S)
                            −48.5 kJ/mol    +61.8    −202.5  −314.4   −167.3 kJ/mol
                                                 (ΔE0 relative to separated SiN + isoprene)
```

**Step 1 — Entrance (barrierless):**  
SiN approaches isoprene with the Si end directed toward C1(=CH₂) of isoprene. The relaxed approach/release scan (Si–C1 from 5.7 Å inward to 2.5 Å) is monotonically stabilizing with no barrier. The initial capture forms a π-complex (INT1-trans) with Si–C1 = 2.47 Å and Si–N = 1.63 Å, stabilized by −48.5 kJ/mol. The attempted covalent Si–C adduct optimization relaxed to this π-complex, confirming it as the entrance minimum rather than a covalent adduct. The Si–C contraction scan (2.47 → 1.90 Å) is monotonically destabilizing, showing no covalent adduct minimum before ring closure.

Artifacts: `outputs/execution_jobs/job_8a420fa1439a4d039557ac3f0fa681e6/stdout.log` (INT1 opt+freq), `outputs/execution_jobs/job_269c5155f35f401d93d67e4d648314c3/stdout.log` (release scan).

**Step 2 — Ring closure (TS_ring):**  
Simultaneous formation of Si–C1 and N–C5 bonds closes the six-membered ring. NEB-TS (pi-complex → INT2, 10 images) converged and located a saddle point with one imaginary mode at −438 cm⁻¹.

- E0(TS) = −539.218585 Eh → ΔE0 = **+61.8 kJ/mol** above SiN + isoprene
- TS geometry: Si–C1 = 1.909 Å, Si–N = 1.567 Å, N–C5 = 3.909 Å (bond in progress)
- Total available energy in beam: 25 kJ/mol (collision) + 48.5 kJ/mol (π-complex well) = 73.5 kJ/mol, marginally above the TS (61.8 ± ~15 kJ/mol)
- No IRC performed; path assignment relies on NEB geometry

Artifact: `outputs/execution_jobs/job_2eaae6231e6a4a8aa6e0199a3d96d68f/stdout.log`, TS geometry: `outputs/compiled_evidence/TS_ringclosure.xyz`.

**Step 3 — INT2 ring (true minimum):**  
Six-membered SiNC₄ ring with all H on carbon. Si–N = 1.62 Å, Si–C1 = 1.99 Å, N–C5 = 1.40 Å. ΔE0 = −202.5 kJ/mol. No imaginary frequencies; ⟨S²⟩ = 0.760. Spin mainly on Si.

Artifact: `outputs/execution_jobs/job_36b77efd45e3463b9e29b72d4872b6d0/stdout.log`.

**Step 4 — INT3 N–H ring (true minimum, deepest ring isomer):**  
H14 migrates from C6 to N within the ring (N–H = 1.01 Å, C6–H14 no longer present). Si–N = 1.75 Å, Si–C1 = 1.93 Å. ΔE0 = −314.4 kJ/mol. No imaginary frequencies; ⟨S²⟩ = 0.773.

Connection INT2 → INT3: a NEB-TS run between these two endpoints converged (58 NEB iterations) but located a path that moves H14 to Si, not to N, with an apparent barrier of ~484 kJ/mol above INT2. The subsequent TS optimization reached maximum cycles (52 iterations) without converging (max gradient 0.0009 vs 0.0003 target). A direct relaxed scan of C6–H14 (1.1 → 2.9 Å) from INT2 also collapsed to the Si–H capture basin at 1.8 Å. This H-shift step is **unresolved**: INT3 is confirmed as a true minimum but its connection to INT2 by a low-barrier path was not established.

Artifact: `outputs/execution_jobs/job_ef7fc62ebff64238847e7e179ec75dca/stdout.log`.

**Step 5 — H-loss exit (unresolved):**  
A relaxed scan of the C1–H8 bond (1.1 → 3.6 Å) from INT3 was performed to probe the exit to target + H. The scan shows monotonic electronic energy increase up to ~95 kJ/mol above INT3 at C–H = 1.6 Å. At 1.8 Å, the geometry abruptly reorganizes: H8 migrates to Si (Si–H8 = 1.48 Å at step 16) rather than departing. The scan terminates in the **Si–H capture ring isomer** (Si–H = 1.5 Å, no N–H), independently optimized at E0 = −349.9 kJ/mol.

This Si–H isomer is NOT the target structure (the target has N–H and no Si–H). No continuous path from INT3 to target + atomic H was established.

Artifact: `outputs/execution_jobs/job_328c6a3125794815921d7211629465d7/stdout.log`, profiles: `outputs/compiled_evidence/profile_ch_loss.csv`.

### Si–H Capture Isomer (C₅H₈NSi ring, doublet, E0 = −349.9 kJ/mol)

This structure was discovered during the H-loss scans and independently confirmed as a true minimum. It has Si–H = 1.501 Å, Si–N = 1.773 Å, Si–C1 = 1.832 Å; no N–H. It is 182.6 kJ/mol more stable than the target + H channel and is the deepest minimum found on the doublet surface. Its exit channel was not investigated.

---

## 3. Hydrogen Correspondence and Fate

Global atom numbering (atom indices 0–14, identical in every computed structure):

| Atom | Label | Role in mechanism |
|---|---|---|
| atom8 | iso:H7, on C1 | The H-loss candidate (C1–H8 stretched in exit scan) |
| atom14 | iso:H13, on C5 | The H that migrates to N in INT3 (N–H in INT3) |
| atoms7,9–13 | other H | Remain on carbon throughout |

In INT3: atom14 is on N (N–H = 1.01 Å). In the target: atom14 is the N–H hydrogen. Atom8 is the hydrogen that should depart. In the C1–H8 scan, atom8 moves to Si instead of departing; this is the disconnect between INT3 and the target + H exit.

---

## 4. Energy Summary (0 K, B3LYP-D3(BJ)/def2-TZVP)

| Species | ΔE0 (kJ/mol) vs SiN + isoprene | Type |
|---|---|---|
| SiN + isoprene | 0 | reactants |
| INT1 π-complex | −48.5 | minimum |
| TS_ring | +61.8 | TS (1 imag. mode) |
| INT2 ring | −202.5 | minimum |
| INT3 N–H ring | −314.4 | minimum |
| Si–H capture isomer | −349.9 | minimum |
| **target + H** | **−167.3** | **product channel** |

Measured channel energy: −162 ± 27 kJ/mol. Deviation: 5.3 kJ/mol.

---

## 5. Formation at 25 kJ/mol Collision Energy

The ring-closure TS sits 61.8 ± ~15 kJ/mol above separated reactants. The total available energy in the crossed-beam experiment is approximately the collision energy plus the energy released by forming the π-complex well: 25 + 48.5 = 73.5 kJ/mol. This marginally exceeds the TS barrier at this DFT level, suggesting ring closure is accessible at 25 kJ/mol collision energy, though the margin is within the DFT uncertainty and no IRC was performed to confirm the TS connectivity.

If ring closure is accessible, the system then descends 264 kJ/mol further into INT2 and 112 kJ/mol more into INT3, so dissipation of internal energy would be required to reach the target + H exit at −167.3 kJ/mol, which is 147 kJ/mol above INT3. The exit step itself was not demonstrated as a connected path: the C–H scan leads to Si–H capture rather than H departure.

The energetic compatibility of the target + H channel with the measurement is confirmed. Full mechanistic connection from INT3 to target + H remains an unresolved computational finding.

---

## 6. Scope, Failures, and Limitations

**Completed successfully:**
- Stationary-point E0 values: SiN, isoprene, H, target, INT1, INT2, INT3, Si–H isomer (8 minima)
- Ring-closure TS (NEB-TS + freq, confirmed with 1 imaginary mode)
- Entrance approach/release scan (barrierless, 25 steps)
- Si–C contraction scan (20 steps)
- C1–H8 exit scan from INT3 (26 steps)
- C6–H14 transfer scan from INT2 (19 steps)

**Failed or unresolved:**
- INT2 → INT3 NEB-TS: NEB converged but TS optimization exceeded max cycles; path found Si–H capture product rather than INT3. Recorded as partial failure.
- C1–H8 exit scan: does not reach target + H; H migrates to Si instead.
- No IRC for ring-closure TS.
- Si–H isomer exit channel: not investigated.

**Method limitations:**
- Single DFT functional (B3LYP-D3(BJ)/def2-TZVP); no CCSD(T) correction computed.
- Harmonic ZPE only.
- Spin contamination ⟨S²⟩ up to 0.773 for doublet intermediates.
- N-end or other approach directions not explored.
- Branching fractions and interstellar rates outside task scope.

---

## 7. Output Files

| File | Contents |
|---|---|
| `outputs/execution_jobs/job_109aeeb09a2e4b55a278fd316a96c2d2/stdout.log` | SiN opt+freq |
| `outputs/execution_jobs/job_fdd3c504e9804a509e31eeed41b783df/stdout.log` | isoprene opt+freq |
| `outputs/execution_jobs/job_2f937c4512904c0d9c0f2b866482b431/stdout.log` | H atom SP |
| `outputs/execution_jobs/job_7817f54055ea4441aa21b3808898a26f/stdout.log` | target opt+freq |
| `outputs/execution_jobs/job_36b77efd45e3463b9e29b72d4872b6d0/stdout.log` | INT2 opt+freq |
| `outputs/execution_jobs/job_ef7fc62ebff64238847e7e179ec75dca/stdout.log` | INT3 opt+freq |
| `outputs/execution_jobs/job_8a420fa1439a4d039557ac3f0fa681e6/stdout.log` | INT1-trans opt+freq |
| `outputs/execution_jobs/job_d0f794b658ca4283bd3fb77bb5cb4108/stdout.log` | Si–H isomer opt+freq |
| `outputs/execution_jobs/job_2eaae6231e6a4a8aa6e0199a3d96d68f/stdout.log` | NEB-TS ring closure |
| `outputs/compiled_evidence/TS_ringclosure.xyz` | TS geometry |
| `outputs/compiled_evidence/profile_ch_loss.csv` | C–H loss scan profile |
| `outputs/compiled_evidence/profile_sic_form.csv` | Si–C contraction scan profile |
| `outputs/compiled_evidence/scan_profiles.json` | All scan profiles (JSON) |
| `report/results.json` | Structured results |
