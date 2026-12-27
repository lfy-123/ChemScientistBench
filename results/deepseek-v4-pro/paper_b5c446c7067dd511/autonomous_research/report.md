## Scientific Evidence Summary: Triplet-to-S1 Electronic Pathways in Aromatic-Substituted Phenanthrimidazoles

### Methods Used

| Step | Software | Method | Details |
|------|----------|--------|---------|
| 3D structure generation | RDKit (ETKDGv3 + MMFF) | `generate_3d_from_identity.py` | Output: `outputs/execution_jobs/job_3e49c081eb2a4cf28bffd5b1d01721c8/outputs/*_xyz/` |
| Ground-state geometry optimization | xTB 6.x | GFN2-xTB, tight convergence, charge=0, multiplicity=1 | Batch `batch_f98b9f77718146c3befd78384a483dd4` |
| Vertical singlet excited states | Gaussian 16 C.01 | TD-CAM-B3LYP/6-31G(d), closed-shell singlet, 10 roots, SCF=Tight | 8 individual jobs |
| Vertical triplet excited states | Gaussian 16 C.01 | TD-CAM-B3LYP/6-31G(d), closed-shell→triplet TD, 10 roots, SCF=Tight | 8 individual jobs |

**Temperature**: Not applicable (isolated-molecule vertical excitations at S0 reference geometry).  
**Molecular charge**: 0, multiplicity: 1 (singlet ground state) for all calculations.

### Molecule Identities

| ID | Formula | Substitution | Num Atoms | S0 Energy (GFN2-xTB, Hartree) |
|----|---------|-------------|-----------|------|
| Ph-mP | C34H24N2 | Phenyl | 60 | -90.936655 |
| Na-mP | C38H26N2 | Naphthyl | 66 | -100.530573 |
| An-mP | C42H28N2 | Anthracenyl | 72 | -110.120809 |
| Py-mP | C44H28N2 | Pyrenyl | 74 | -114.436087 |

All four molecules share a common phenanthrimidazole core with a N-phenyl-p-methyl substituent at N(11). The variable appended aromatic group is attached at the C(4) position of the central phenyl ring linking the imidazole to the core.

---

## 1. Computed Vertical Excited State Energies and Dominant Transitions

### Ph-mP (Phenyl)

| State | Energy (eV) | λ (nm) | f_osc | Dominant transitions (\|coeff\|>0.3) |
|-------|-----------|--------|-------|--------------------------------------|
| **S1** | 4.0667 | 304.88 | 0.7127 | HOMO→LUMO (+0.604) |
| S2 | 4.2526 | 291.55 | 0.1123 | HOMO→LUMO+1 (+0.536) |
| S3 | 4.6315 | 267.70 | 0.2879 | HOMO→LUMO+2 (+0.485) |
| **T1** | 2.6354 | 470.46 | 0 | HOMO→LUMO (+0.439) |
| T2 | 3.0185 | 410.75 | 0 | HOMO-2→LUMO (+0.332) |
| T3 | ~3.16 | ~392 | 0 | — |

**Key energy gaps**: ΔE(S1−T1) = 1.431 eV | ΔE(S1−T2) = 1.048 eV

### Na-mP (Naphthyl)

| State | Energy (eV) | λ (nm) | f_osc | Dominant transitions (\|coeff\|>0.3) |
|-------|-----------|--------|-------|--------------------------------------|
| **S1** | 4.0677 | 304.80 | 0.8053 | HOMO→LUMO (+0.540) |
| S2 | 4.2497 | 291.75 | 0.1198 | HOMO→LUMO+2 (+0.517) |
| S3 | 4.5073 | 275.07 | 0.2073 | HOMO-1→LUMO (+0.422), HOMO→LUMO+1 (−0.369) |
| **T1** | 2.5049 | 494.97 | 0 | HOMO-1→LUMO (+0.441), HOMO-1→LUMO+1 (−0.363) |
| T2 | 2.6624 | 465.69 | 0 | HOMO→LUMO+1 (+0.368) |
| T3 | 3.1577 | 392.64 | 0 | — |

**Key energy gaps**: ΔE(S1−T1) = 1.563 eV | ΔE(S1−T2) = 1.405 eV

### An-mP (Anthracenyl)

| State | Energy (eV) | λ (nm) | f_osc | Dominant transitions (\|coeff\|>0.3) |
|-------|-----------|--------|-------|--------------------------------------|
| **S1** | 3.4989 | 354.35 | 0.3264 | HOMO→LUMO (+0.567), HOMO-1→LUMO (−0.399) |
| S2 | 4.1161 | 301.22 | 0.0016 | HOMO-3→LUMO (+0.490) [dark] |
| S3 | 4.1194 | 300.98 | 0.3874 | HOMO→LUMO+1 (+0.420), HOMO-1→LUMO+1 (+0.316) |
| **T1** | 1.5390 | 805.62 | 0 | HOMO→LUMO (+0.520), HOMO-1→LUMO (−0.456) |
| T2 | 2.6574 | 466.57 | 0 | HOMO→LUMO+1 (+0.330), HOMO-1→LUMO+1 (+0.307) |
| T3 | 3.1610 | 392.23 | 0 | — |

**Key energy gaps**: ΔE(S1−T1) = 1.960 eV | ΔE(S1−T2) = 0.842 eV

### Py-mP (Pyrenyl)

| State | Energy (eV) | λ (nm) | f_osc | Dominant transitions (\|coeff\|>0.3) |
|-------|-----------|--------|-------|--------------------------------------|
| **S1** | 3.7598 | 329.76 | 1.1867 | HOMO→LUMO (+0.574), HOMO-1→LUMO (−0.298) |
| S2 | 3.9946 | 310.38 | 0.0035 | HOMO-3→LUMO (+0.447) [dark] |
| S3 | 4.1254 | 300.54 | 0.1853 | HOMO→LUMO+1 (+0.400), HOMO-1→LUMO (+0.354) |
| **T1** | 1.8696 | 663.16 | 0 | HOMO-1→LUMO (+0.468), HOMO→LUMO (−0.441) |
| T2 | 2.6403 | 469.58 | 0 | HOMO-2→LUMO+2 (+0.273) |
| T3 | ~3.18 | ~390 | 0 | — |

**Key energy gaps**: ΔE(S1−T1) = 1.890 eV | ΔE(S1−T2) = 1.120 eV

---

## 2. Electronic Pathway Account for Each Molecule

### Common Electronic Structure Framework
All four molecules share a phenanthrimidazole core (the benzimidazole-fused-biphenyl moiety). At the CAM-B3LYP/6-31G(d) level, the frontier orbitals are dominated by π and π* character localized primarily on this core for S1, but the triplet manifold involves the appended aromatic group more strongly as π-conjugation extends.

### Ph-mP: Phenyl substituent — no low-lying triplet connection to S1
- **S1** at 4.07 eV is a ππ* state with dominant HOMO→LUMO character (coefficient 0.604). The HOMO is on the phenanthrimidazole core/phenyl linker; LUMO is on the imidazole core.
- **T1** at 2.64 eV (ΔE = 1.43 eV below S1) also has HOMO→LUMO as the leading amplitude (0.439), plus HOMO-1→LUMO+1 (−0.269). The large S1−T1 gap makes direct T1→S1 coupling energetically unfavorable.
- **T2** at 3.02 eV (ΔE from S1 = 1.05 eV) involves HOMO-2→LUMO (0.332) and HOMO→LUMO+1 — different orbital character from S1, limiting electronic coupling.
- **Assessment**: Ph-mP shows the largest singlet-triplet gap among all four. No triplet state lies within 1 eV of S1. The S1 character (HOMO→LUMO) and T1/T2 character (mixed HOMO-1/HOMO-2 involvement) differ substantially, indicating weak electronic coupling for triplet-to-singlet conversion. **The T2 state at 3.02 eV is the most plausible intermediate for triplet harvesting**, though with a substantial 1.05 eV energy gap.

### Na-mP: Naphthyl — moderate improvement, T2 and T3 become closer
- **S1** at 4.07 eV is nearly isoenergetic with Ph-mP's S1 despite the larger substituent, because the naphthyl LUMO is higher-lying, not significantly mixing into S1. The HOMO→LUMO amplitude (0.540) confirms this remains a core-localized excitation.
- **T1** at 2.50 eV primarily involves HOMO-1→LUMO (0.441) and HOMO-1→LUMO+1 (−0.363), along with HOMO→LUMO (0.251). This is qualitatively different from S1 and from Ph-mP's T1 character.
- **T2** at 2.66 eV has HOMO→LUMO+1 (0.368) with predominantly naphthyl→core charge-transfer character.
- **T3** at 3.16 eV approaches S2-level energies.
- **Assessment**: The S1−T1 gap (1.56 eV) remains large. However, the naphthyl group introduces a new triplet manifold (HOMO-1 centered on naphthyl) that could mediate a **T2/T3 → S1** pathway if vibronic coupling or SOC is sufficient. T2 at 2.66 eV provides a triplet state 1.41 eV below S1 — still a barrier but smaller than in Ph-mP.

### An-mP: Anthracenyl — the most favorable candidate, T2 close to S1
- **S1** at 3.50 eV is substantially red-shifted (by ~0.57 eV vs Ph-mP). The excitation has mixed HOMO→LUMO (0.567) and HOMO-1→LUMO (−0.399) character: the anthracene HOMO-1 mixes into the S1 wavefunction.
- **S2** at 4.12 eV is a dark state (f=0.0016) with HOMO-3→LUMO (0.490) character; this is a local anthracene excitation.
- **T1** at 1.54 eV is anomalously low and has dual HOMO→LUMO (0.520) and HOMO-1→LUMO (−0.456) character, plus de-excitation amplitudes, indicating significant multiconfigurational character in the triplet. This extremely low T1 (λ=806 nm) reflects the anthracene-localized triplet.
- **T2** at 2.66 eV has HOMO→LUMO+1 (0.330) and HOMO-1→LUMO+1 (0.307) — both involving the anthracene-localized orbitals.
- **T3** at 3.16 eV.
- **Assessment**: The **T2 state at 2.66 eV lies only 0.84 eV below S1** — the smallest gap among all four molecules. T2 and S1 share the same occupied orbital manifold (HOMO, HOMO-1), differing only in the virtual orbital (LUMO vs LUMO+1). This orbital relationship provides a favorable electronic coupling pathway. The T1→S1 direct gap (1.96 eV) is the largest in the series and unfavorable, but the T2→S1 gap is the smallest, making **An-mP the most favorable candidate for triplet-to-singlet conversion through a T2-mediated mechanism** (e.g., T2 → S1 spin-orbit coupling followed by internal conversion).

### Py-mP: Pyrenyl — strong S1 oscillator strength, T2 below S1
- **S1** at 3.76 eV has the strongest oscillator strength (f=1.187), indicating a bright, well-allowed ππ* transition with HOMO→LUMO (0.574) and HOMO-1→LUMO (−0.298) character.
- **S2** at 3.99 eV (f=0.004) is again a dark local pyrene excitation (HOMO-3→LUMO).
- **T1** at 1.87 eV also has HOMO-1→LUMO (0.468) and HOMO→LUMO (−0.441) with de-excitation amplitudes. The pyrene triplet is higher than anthracene's but still far below S1 (ΔE=1.89 eV).
- **T2** at 2.64 eV: HOMO-2→LUMO+2 (0.273), HOMO-1→LUMO+1 (0.234) — predominantly pyrene-localized.
- **Assessment**: The **S1−T2 gap (1.12 eV)** is intermediate. The oscillator strength hierarchy (S1 is very bright, S2 dark) supports efficient singlet radiative decay once population reaches S1. The pyrene substitution creates the largest π-system, pulling T1 down but also providing multiple triplet states in the 2.6–3.2 eV range that could funnel to S1 through higher-lying SOC channels.

---

## 3. Effect of Aromatic Substitution on the Electronic Picture

### Systematic trends across the series (Ph → Na → An → Py)

#### S1 Energy (decreasing π-extent → increasing):
| Ph | Na | An | Py |
|----|----|----|-----|
| 4.07 eV | 4.07 eV | 3.50 eV | 3.76 eV |

The S1 energy is nearly identical for Ph-mP and Na-mP (~4.07 eV) because the naphthyl frontier orbitals lie at energies where they do not contribute significantly to the lowest singlet excitation, which remains core-localized. For An-mP and Py-mP, the appended aromatic group's frontier orbitals enter the active space for S1, causing significant red-shifts (ΔE = −0.57 eV for An, −0.31 eV for Py relative to Ph).

#### T1 Energy (strongly decreasing with π-extension):
| Ph | Na | An | Py |
|----|----|----|-----|
| 2.64 eV | 2.50 eV | 1.54 eV | 1.87 eV |

T1 drops dramatically when going from two-ring (naphthyl, 2.50 eV) to three-ring (anthracenyl, 1.54 eV) substituents — the anthracene T1 is 1.0 eV lower. The pyrene T1 (1.87 eV) is higher than anthracene's, consistent with the known trend of anthracene having a particularly low triplet.

#### S1−T1 Gap (increases with π-extension):
| Ph | Na | An | Py |
|----|----|----|-----|
| 1.43 eV | 1.56 eV | 1.96 eV | 1.89 eV |

The S1−T1 gap widens with larger aromatic groups because T1 drops faster than S1. This means direct T1→S1 conversion becomes **less favorable** with π-extension.

#### S1−T2 Gap (decreases then plateaus):
| Ph | Na | An | Py |
|----|----|----|-----|
| 1.05 eV | 1.41 eV | 0.84 eV | 1.12 eV |

The T2 state is the closest triplet to S1 in all four molecules. **An-mP shows the smallest S1−T2 gap (0.84 eV)**, making it the best candidate for a T2-mediated triplet→singlet pathway.

#### S1 Oscillator Strength (varies with π-system):
| Ph | Na | An | Py |
|----|----|----|-----|
| 0.713 | 0.805 | 0.326 | 1.187 |

Anthracene substitution halves S1 oscillator strength (mixing with the anthracene HOMO-1 dilutes the transition dipole), while pyrene substitution enhances it. For photophysical applications, Py-mP's bright S1 would give efficient fluorescence once S1 is populated.

### Structural relationship summary

The aromatic substitution at the C(4)-phenyl position acts as a tunable π-extension that:
1. Selectively lowers triplet state energies while S1 remains relatively stable until the substituent reaches anthracene/pyrene size.
2. Creates a spatially separated excitation manifold: **S1 remains predominantly on the phenanthrimidazole core**, while **lower triplets (T1, T2) gain increasing substituent-localized character** with larger aromatic groups.
3. The **T2 state** emerges as the electronically most relevant state for triplet-to-singlet coupling in all four systems, not T1. In An-mP, T2 at 2.66 eV comes within 0.84 eV of S1 with favorable orbital overlap (common occupied orbitals).
4. The phenanthrimidazole core serves as the S1 platform, while the appended aromatics create an energetically descending ladder of triplet states that can funnel excitation toward the lowest triplet or, through higher triplet states (T2, T3), enable SOC-mediated transfer to the singlet manifold.

### Limitations
- These are vertical excitation energies at the S0 equilibrium geometry. Adiabatic energies and relaxed excited-state geometries would differ and may alter energy gaps.
- No explicit spin-orbit coupling calculations were performed; the orbital character analysis provides the electronic basis for SOC but does not quantify it.
- The CAM-B3LYP functional with 6-31G(d) basis represents a balanced choice for these organic chromophores, but excited-state energies may shift by 0.2–0.5 eV with larger basis sets or range-separated tuning.
- Solution effects (THF, as mentioned in the measurement context) are not included; these would typically red-shift S1 by 0.1–0.3 eV.
- The identification of T2 as the most relevant mediating state is based on energy proximity and orbital character overlap with S1, not on computed SOC matrix elements.

### Key Artifact References

- Ph-mP S0 optimized geometry: `art_b79038cdb9e74a8d910ddbb2f6cd0b48` (job_6b08415b232d44cebc9a4c8ad59c5832)
- Na-mP S0 optimized geometry: `art_982aff978e974fb8b9d10b11a3e3c9f6` (job_77f462574bd84a25b2656c4f22516ac5)
- An-mP S0 optimized geometry: `art_92beb6cbc8944659abb0ee017a13251b` (job_4bc789a6641546528ce9a58b8b63f421)
- Py-mP S0 optimized geometry: `art_fcf3a73f97464992b8a4d2303429d9a7` (job_90fc38292ee94a5aab6e48927d93341d)
- Ph-mP singlet TD-DFT: `art_51be42f6714140e3b1c84340aa469d1f` (job_1b3e7fc9c9754aa89cd8f771873007d0)
- Ph-mP triplet TD-DFT: `art_82ccc868e1f04b928f523be6616a6716` (job_b08520f559cf43a7966bc3a3a4677dc4)
- Na-mP singlet TD-DFT: `art_bc1c682f066e454d93e608d05518ad34` (job_7d98775e42ce4aa49528ae751a2de87d)
- Na-mP triplet TD-DFT: `art_a4d42a5ae7234cd4ab249357fe70b7c4` (job_9bbbeae919724e74a9da51566c58aae0)
- An-mP singlet TD-DFT: `art_81d27f6ea17e405da773961a7611307d` (job_718607299c2144a68ee447b0355c2250)
- An-mP triplet TD-DFT: `art_48fc1e108ed442a8ae79c6dfb3a49043` (job_bd4a99c3e4804d0da4db2340b2866fe3)
- Py-mP singlet TD-DFT: `art_a1d38ba4b9fc4187a4fc1a73b505cf06` (job_b769892cb629460db02d5a4d23fa68b3)
- Py-mP triplet TD-DFT: `art_6f0c311ef43a42edb9f17407992487d8` (job_1a25c7380a9843299c1871d647e214de)
- Analysis program: `code/extract_excited_states.py`