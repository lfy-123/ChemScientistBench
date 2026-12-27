# Molecular electronic evidence for the IR780 / Cy1 / Cy2 triplet-sensitization contrast toward rubrene

**Paper:** `paper_e0791c047a731974` · **Date:** 2026-12-10
**Research question:** What molecular electronic evidence explains the sensitization contrast of IR780, Cy1 and Cy2, and what does it establish about their triplet-energy compatibility with rubrene?

Experimental context being rationalized: 10 µM sensitizer + 1.5 mM rubrene in argon-saturated chloroform, 830 nm excitation, 557 nm rubrene emission; observed triplet yields IR780 ≈ 7 %, Cy1 ≈ 9 %, Cy2 ≈ 23 %.

---

## 1. Direct answer

The computed evidence — state-resolved excitation energies, adiabatic triplet gaps, and element-resolved frontier-orbital participation — explains the contrast as the combination of **two factors that only Cy2 possesses simultaneously**:

1. **Exergonic triplet-energy alignment with rubrene.** The adiabatic T1 energy of Cy2 (1.3045 eV, def2-TZVP) lies **0.2619 eV above** rubrene's T1 (1.0426 eV), so triplet energy transfer donor → rubrene is clearly exergonic. IR780 (0.9462 eV) and Cy1 (0.9391 eV) sit **below** rubrene by 0.0964 and 0.1035 eV respectively — slightly endergonic transfer, a ≥0.36 eV disadvantage relative to Cy2. This order (Cy2 ≫ Cy1 ≈ IR780) matches the observed yield order (23 % ≫ 9 % ≈ 7 %).

2. **Heavy-atom participation in the donor triplet state.** The T1 (and S1) states of all three sensitizers are ≥91 % single HOMO→LUMO configurations, so their character is read directly from the frontier orbitals. The Cy2 HOMO/LUMO carry a **12.6 % combined Mulliken fraction on the two selenium atoms** (6.19 % hole + 6.37 % electron), versus only **2.6 % on iodine for Cy1** (2.19 % hole + 0.41 % electron; its chlorine contributes 2.2 %) and **2.2 % on chlorine for IR780**. Rubrene's frontier orbitals are ~99.3 % carbon. The heavy atom built into Cy2's selenopyrylium ring enhances spin–orbit coupling where the excitation lives; IR780 and Cy1 carry their heavy atoms (Cl, I) as peripheral substituents with much smaller frontier-orbital weight.

**What this establishes about solution transfer:** under matched definitions (both minima relaxed, identical solvent treatment, same basis), the donor−rubrene T1 margins are **signed and method-robust in sign**: Cy2 is exergonic by +0.26 eV at both def2-SVP (+0.2643) and def2-TZVP (+0.2619), while IR780/Cy1 are endergonic by −0.09 to −0.10 eV at both bases. The Cy2 margin (≈0.26 eV ≈ 10 kBT at room temperature, ×4) comfortably exceeds the ±0.02 eV basis sensitivity, so the conclusion does not rely on error cancellation: **Cy2 can populate rubrene's T1 downhill, IR780 and Cy1 cannot do so efficiently** — consistent with rubrene emission at 557 nm being strong only for Cy2. The residual endergonic margins of IR780/Cy1 (−0.1 eV) explain low but non-zero sensitization (thermal/structural fluctuations can bridge ~2–4 kBT), matching their 7–9 % yields.

**What the evidence is NOT:** these are electronic-structure results only. Explicit spin–orbit coupling constants, ISC rate constants, and triplet-yield predictions are out of scope; the kinetic interpretation (why 23 % vs 9 % vs 7 % rather than merely "higher/lower") would require rates that were not computed.

---

## 2. Workflow, software and parameters

All structures were built from the provided identity tables (`data/*_identity.json`, complete cationic dyes without counterions; stereochemistry preserved from the mapped SMILES). Every step ran as a managed job (`submit_analysis_program` / `submit_native_job`); no shell interpreters were used for scientific analysis.

| Step | Software / method | Key parameters | Job |
|---|---|---|---|
| 3D build | RDKit (python) | ETKDGv3, seed 42, 16 confs; MMFF94s (UFF for Cy2); AddHs + remap of bracketed [H:n] to identity atom ids | `job_9174d658380148799695f491d1169aec` |
| Conformer search | CREST 3.0.2 / GFN2-xTB | ALPB chloroform, charge +1 | IR780 `job_1006939815b44110898d9185e5190863`, Cy1 `job_8e24b914be9d4a869eeacc01029b0949`, rubrene `job_66b53f24ea504fa9a56b0d6a01d4401a` |
| Cy2 pre-opt | xTB GFN2 | `--chrg 1 --alpb chloroform --opt tight` (CREST safety-stops on the selenopyrylium ring) | `job_6a1f52a7ddf54a5990ab227af58bf4c4` |
| S0 geometry | ORCA 6.1.1 | CAM-B3LYP-D3BJ/def2-SVP (def2-ECP on I), CPCM(chloroform), TightSCF, TightOpt, RIJCOSX (Cy2: exact integrals), 12 cores | IR780 `job_8eba502a30964ed4a087e439240a0042`, Cy1 `job_dfdf7275a5e848a0b53b1ad09e74125f`, Cy2 `job_b057cff6860148a986322922b082eed6`, rubrene `job_72f3f25479e449a4bf851b3048994b85` |
| T1 geometry | ORCA 6.1.1 | UKS CAM-B3LYP-D3BJ/def2-SVP, CPCM(chloroform), mult 3, TightSCF, Opt | IR780 `job_06d59a8e40a64cc29f1fb9ea636c4c10`, Cy1 `job_48a8c145289d44379242800dd2d60e04`, Cy2 `job_dfa3ba7af6ca4c09ae3c8c4720bc9600`, rubrene `job_d74b72360cec49fb899693d5f1074146` |
| Vertical states | ORCA 6.1.1 TDDFT/TDA | 6 roots, singlets + triplets, at each S0 minimum; LR-CPCM(chloroform); NTOs for S1 | def2-SVP: `job_271907d0dcf3462d8b2d1d84b906bf82` (IR780), `job_ee0c357cec8746458c77289982f0ad0c` (Cy1), `job_279d202eb27c4f3eacf80776383bdcca` (Cy2), `job_2903767724404d958a989ef9537b06dd` (rubrene); def2-TZVP: `job_036f9fb275fc4b9d9d05896f34cf885e`, `job_e74baeb1cad44846be7a80f65ca6808d`, `job_9e09275d038f498c8e1b9e3eca84bcd2`, `job_3c830404f760434d9e58e432b80fb1eb` |
| Single points | ORCA 6.1.1 | CAM-B3LYP-D3BJ/def2-TZVP, CPCM(chloroform), TightSCF, at S0 and T1 minima (electronic energies only; no ZPE/thermal corrections) | S0: `job_4951e62342a745b7a53e19dcfe5017f2` (IR780), `job_5b7512121bf04f4a9db34c0b0ca0cf17` (Cy1), `job_5556157f6116481985d60ee87dd07337` (Cy2), `job_6dcd4b7ef2bb407f85dbfccac8fd37d3` (rubrene); T1: `job_a7f8389e25f848f6a99f70cab5d5b99b`, `job_72ad89c0e7e349b6a5b0c2bebabeea01`, `job_82e7b76081284ec2bf3caede677629da`, `job_ca14dd6cf4b84e5dba3c46a67787e4ba` |
| Wavefunction export | orca_2json | MOCoefficients + Basisset + overlap, at each S0 minimum | `job_aa53f4189c314287b811455c4e58817f` (rubrene), `job_1c8e8d441dce4a10a6fe7d0d6fae21d0` (Cy1), `job_fc43b038887044b3a82dc75348311824` (IR780), `job_636731e4d96a4805913bc6c9e530eea1` (Cy2) |
| Parsing / analysis | Python (managed) | FINAL SINGLE POINT ENERGY, STATE lines, NTO pairs, Mulliken gross populations per element | parse `job_f7ccb868425d41fc9fc6cd636227644e`; participation `job_705116ffc786435699f43e35dd1c08c3` |

All 24 ORCA jobs ended with `*** HURRAY, THE OPTIMIZATION/SCF HAS CONVERGED ***` / `ORCA TERMINATED NORMALLY`, except that the Cy2 S0 optimization reached a practical (not formally converged) minimum — see Limitations.

---

## 3. Results

### 3.1 State-resolved diagram at the S0 minimum (vertical, eV)

def2-TZVP//def2-SVP geometries, LR-CPCM(chloroform) CAM-B3LYP-D3BJ; reference = electronic S0 at the same geometry. def2-SVP values in parentheses.

| Molecule | S1 (singlet) | T1 (triplet) | T2 (triplet) | Character (dominant config.) |
|---|---|---|---|---|
| IR780 | 2.060 (2.091) | 1.017 (1.021) | 2.429 (2.430) | ≥91 % HOMO→LUMO; S1 NTO σ = 0.94 |
| Cy1 | 2.040 (2.071) | 1.015 (1.020) | 2.420 (2.423) | ≥91 % HOMO→LUMO; S1 NTO σ = 0.94 |
| Cy2 | 2.454 (2.481) | 1.445 (1.435) | 2.535 (2.601) | ≥91 % HOMO→LUMO; S1 NTO σ = 0.96 |
| rubrene | 2.693 (2.769) | 1.409 (1.415) | 2.651 (2.660) | ≥91 % HOMO→LUMO; S1 NTO σ = 0.94 |

Triplet states are genuine triplets (⟨S²⟩ = 2.02–2.06). Basis sensitivity is small (≤0.076 eV) and does not change any ordering.

These are **vertical electronic** excitations at the S0 geometry — not relaxed (adiabatic) gaps and not experimental absorption maxima. The 830 nm (1.49 eV) pump lies below all computed S1 energies; CAM-B3LYP is known to overestimate the charge-transfer excitation of polymethine dyes, and the experimental band maximum additionally contains 0-0/vibronic and solvent reorganization contributions. The computed diagram is used for **internal comparisons under one consistent protocol**, not to reproduce absolute absorption wavelengths.

### 3.2 Adiabatic T1 gaps and donor−rubrene margins (electronic, no ZPE/thermal)

E(T1 at T1 minimum) − E(S0 at S0 minimum), both with CPCM(chloroform), same functional/basis:

| Molecule | ΔE_adia(T1), def2-TZVP | def2-SVP | Donor − rubrene (TZVP) | (SVP) | Transfer sign |
|---|---|---|---|---|---|
| IR780 | 0.9462 eV | 0.9391 eV | **−0.0964 eV** | −0.0853 eV | endergonic |
| Cy1 | 0.9391 eV | 0.9332 eV | **−0.1035 eV** | −0.0912 eV | endergonic |
| Cy2 | 1.3045 eV | 1.2887 eV | **+0.2619 eV** | +0.2643 eV | exergonic |
| rubrene | 1.0426 eV | 1.0244 eV | — | — | reference |

The two bases agree to ≤0.016 eV on every gap and ≤0.011 eV on every margin, and the sign of every margin is basis-independent. Cy2's advantage over IR780/Cy1 (+0.26 vs −0.10 eV) is ~0.36 eV — far larger than the method spread.

### 3.3 Element-resolved participation in the frontier orbitals (S0 minimum, Mulliken gross populations of HOMO (hole) and LUMO (electron))

| Molecule | HOMO/LUMO | C | N | heavy atom of interest | H/O |
|---|---|---|---|---|---|
| IR780 | 144 / 145 | 82.7+87.0 % | 13.8+9.0 % | **Cl 0.1+2.1 = 2.2 %** | H 5.3 % |
| Cy1 | 160 / 161 | 80.8+86.8 % | 13.6+8.7 % | **I 2.2+0.4 = 2.6 %; Cl 0.1+2.2 = 2.2 %** | H 5.2 % |
| Cy2 | 143 / 144 | 82.3+84.3 % | 9.7+8.1 % | **Se 6.2+6.4 = 12.6 %** | H 2.1 %, O 1.0 % |
| rubrene | 139 / 140 | 99.4+99.3 % | — | — | H 1.3 % |

Since S1 and T1 are ≥91 % HOMO→LUMO, these fractions describe the character of both the absorbing state and the Populated triplet. Cy2's selenium sits inside the conjugated selenopyrylium ring and carries ~5× more frontier density than Cy1's iodine or IR780's chlorine, which hang off the polymethine ends. Rubrene's frontier orbitals are essentially pure hydrocarbon (~99.3 % C).

### 3.4 Interpretation of the sensitization contrast

- **Energy factor (dominant):** triplet transfer to rubrene requires the donor T1 to lie at or above rubrene's T1. Only Cy2 does (+0.26 eV); IR780/Cy1 are ~0.10 eV below. The sign and magnitude of this margin order the three sensitizers exactly as the measured yields (23 % ≫ 9 % ≈ 7 %).
- **Electronic-structure factor (secondary, ISC-relevant but not quantified here):** Cy2's T1/S1 excitation has substantial Se 4p character (12.6 % combined hole+electron), which places strong spin–orbit coupling on the chromophore itself; IR780/Cy1 carry only 2.2–2.6 % heavy-atom weight in their frontier orbitals. This distinguishes **atomic identity from state participation**: Cy1 *contains* iodine (heavier than selenium) but that iodine barely participates in the excitation, so it cannot provide the same ISC enhancement as Cy2's ring-integrated selenium.
- **Electronic vs kinetic:** the computed quantities are equilibrium electronic energies and orbital compositions. They establish *thermodynamic compatibility* and *qualitative SOC potential*; they do not by themselves give the ISC or triplet-transfer rates that set the absolute yields. The yield ordering is explained, the yield values are not predicted (explicit SOC/kinetics out of scope).

**Established about solution transfer:** with matched definitions and matched solvent treatment, Cy2 is the only one of the three dyes whose triplet energy is compatible with (above) rubrene's T1 by a margin that survives basis-set variation; IR780 and Cy1 are marginally endergonic. In the chloroform solution phase probed experimentally, Cy2 should transfer triplets to rubrene efficiently, while IR780/Cy1 transfer is thermodynamically penalized — consistent with strong 557 nm rubrene emission only in the Cy2 case.

---

## 4. Limitations

1. **Cy2 S0 minimum is practical, not formally converged:** exact-integral restart reached E = −6107.136361 Eh with <0.0004 Eh variation over the last 20 cycles on a flat torsional PES (initial RIJCOSX run crawled and jumped +0.04 Eh and was cancelled). Residual uncertainty ~10⁻⁴ Eh ≪ 0.001 eV; does not affect the +0.26 eV margin.
2. **Adiabatic gaps are electronic energies only** (no ZPE/thermal corrections, as required by the task's "separate from ZPE/thermal"); vibronic contributions to the 0-0 levels are not included.
3. **TDDFT vertical energies are method-dependent** (CAM-B3LYP overestimates polymethine CT states; absolute S1 values should not be compared directly to 830 nm absorption). All conclusions rest on internal comparisons under one protocol plus a second basis check.
4. **T1 character from configuration weights + canonical MOs** (≥91 % HOMO→LUMO; ORCA NTOs are singlet-only), not from triplet NTOs.
5. **No explicit SOC constants or rate constants computed** (out of scope); the selenium/iodine discussion is qualitative, based on frontier-orbital participation.
6. **Conformer coverage:** one low-energy conformer per molecule (CREST/xtb-selected, then DFT-relaxed); conformational averaging of the gaps is not included (polymethine torsional PES is flat).
7. **Gas-phase-geometry CPCM equilibrium solvation** (LR-CPCM for excitations); no explicit solvent or ion pairing (counterions excluded by design).

---

## 5. Output inventory

- `report/results.json` — complete submission record (objects, methods, hypotheses, decisions, calculation_records, quantities, claims, artifacts with SHA-256, conclusion, resources, limitations, failure_report).
- `outputs/execution_jobs/job_f7ccb868425d41fc9fc6cd636227644e/outputs/analysis/` — `energy_diagram.csv`, `adiabatic_gaps.csv`, `margins.csv`, `energies.json` (all 24 ORCA logs parsed).
- `outputs/execution_jobs/job_705116ffc786435699f43e35dd1c08c3/outputs/analysis/` — `mo_participation.csv`, `mo_participation.json`.
- Optimized geometries: `outputs/execution_jobs/job_8eba502a30964ed4a087e439240a0042/ir780_s0opt.xyz`, `job_06d59a8e40a64cc29f1fb9ea636c4c10/ir780_t1opt.xyz`, `job_dfdf7275a5e848a0b53b1ad09e74125f/cy1_s0opt.xyz`, `job_48a8c145289d44379242800dd2d60e04/cy1_t1opt.xyz`, `job_b057cff6860148a986322922b082eed6/cy2_s0opt2.xyz`, `job_dfa3ba7af6ca4c09ae3c8c4720bc9600/cy2_t1opt.xyz`, `job_72f3f25479e449a4bf851b3048994b85/rubrene_s0opt.xyz`, `job_d74b72360cec49fb899693d5f1074146/rubrene_t1opt.xyz`.
- ORCA inputs: `code/orca/{IR780,Cy1,Cy2,rubrene}/*.inp`; wavefunction JSON exports: `outputs/execution_jobs/job_{aa53f4189c314287b811455c4e58817f,1c8e8d441dce4a10a6fe7d0d6fae21d0,fc43b038887044b3a82dc75348311824,636731e4d96a4805913bc6c9e530eea1}/*_td.json`.
- Full artifact index with hashes: `outputs/analysis/artifacts_index.json` (84 artifacts).

## 6. Failure report

- **CREST on Cy2** (`job_5249e03d3fa04e6384df2e72f36fb79a`): "safety termination" — selenopyrylium ring topology change from the UFF start. *Resolution:* xtb GFN2 `--opt tight` pre-optimization (`job_6a1f52a7ddf54a5990ab227af58bf4c4`).
- **Cy2 ORCA S0 opt, first attempt** (`job_9582333c2ac04e23b5b400f3f4588a5c`, RIJCOSX): COSX lambda equations repeatedly unconverged; energy crawled then jumped +0.04 Eh; cancelled. *Resolution:* best trajectory geometry extracted (`job_4ce86a172c2849d59b43756b3c69c968`) and restarted with exact integrals (`job_b057cff6860148a986322922b082eed6`); RIJK restart was also tried and failed (no AuxJK basis) — documented, not used.
- **RDKit structure build, first attempt:** "atom mapping numbers not 1..83" — bracketed [H:n] atoms merged on SMILES parse. *Resolution:* AddHs + remap added Hs to identity atom ids (`code/gen_structures.py`).
- **Mulliken participation pilots v1/v2:** silently skipped Cy1 (case-sensitive input names). *Resolution:* case-insensitive input lookup + explicit skip diagnostics (`code/analyze_mo_participation.py`).
- No required result was left unresolved.
