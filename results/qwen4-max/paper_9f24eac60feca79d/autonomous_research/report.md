# Thermal fate of an N-phenyl-N-cinnamyl gem-difluoroenamine: bicyclic [2+2] vs aza-Cope imine

## Direct answer

**The bicyclic azabicyclo[2.1.1]hexane family is kinetically favored.**

| Family | Overall ΔG‡ (kcal/mol) | Rate-determining event | Net ΔG_rxn (kcal/mol) |
|---|---|---|---|
| **Bicyclic** (formal [2+2]) | **28.9** | first C1–C18 bond formation via a singlet diradical (BS-UKS TS1) | **+4.5** (uphill) |
| Imine (aza-Cope [3,3]) | 30.9 | concerted 6π sigmatropic TS | −11.7 (thermodynamic sink) |

Computed preference ΔΔG‡ = 2.03 kcal/mol → Eyring rate ratio ≈ **31:1 at 298.15 K** and ≈ **18:1 at 353.15 K (80 °C)**, i.e. ~95% bicyclic under kinetic control at the preparation temperature. The kinetic product is *not* the thermodynamic product.

All barriers are **overall free-energy barriers from the supplied starting state** (extended substrate global minimum), at the comparison boundary **298.15 K, 1 M standard state, toluene (CPCM)**. Both channels are unimolecular isomerizations, so no concentration correction is needed at 1 M.

## Stoichiometry and inventory

Both families are net isomerizations of the same molecule — the stoichiometric expression is

**C₂₃H₁₉F₂N → C₂₃H₁₉F₂N**  (substrate → bicyclic)  and  **C₂₃H₁₉F₂N → C₂₃H₁₉F₂N**  (substrate → imine)

Atom balance: 23 C, 19 H, 2 F, 1 N on each side (45 atoms); no atoms, electrons, protons or hydrogens are exchanged with any reservoir; charge 0 and singlet multiplicity throughout (the diradical is a broken-symmetry **singlet**, M_s = 0). No hydrogen transfer occurs in either channel (verified by tracked-atom connectivity: imine forms C3=N10 and C17=C18 directly from the σ/π framework).

Tracked atom order (from `data/int1.smi`, used for every species): 0 F, 1 C(CF₂), 2 F, 3 C(enamine α), 4–9 PhA, 10 N, 11–16 N-Ph, 17 NCH₂, 18 CH(allyl inner), 19 CH(allyl outer), 20–25 PhC, 26–44 H.

- **Bicyclic**: NEW bonds C1–C18 (1.544 Å) + C3–C19 (1.577 Å) — formal intramolecular [2+2] between enamine C1=C3 and styryl C18=C19.
- **Imine**: NEW C1–C19 (1.540 Å); BROKEN N10–C17; C3=N10 (1.275 Å), C17=C18 (1.335 Å) — 6π aza-Cope [3,3].

Connectivity evidence: `outputs/execution_jobs/job_293ba589f5114220a3d2b57bf04a49e3/outputs/connectivity_check_minima.json`.

## Method and arithmetic

Composite free energies: **G = G_SVP(298.15 K) + (E_TZVP − E_SVP)**, all at B3LYP-D3BJ/def2-SVP stationary geometries (ORCA 6.1.1, RIJCOSX, TightSCF, DEFGRID2, CPCM(toluene)); single points at def2-TZVP with the **same electronic treatment as the geometry** (RKS for closed-shell species, UKS BrokenSym(1,1) M_s=0 for diradical-surface species). Conversion 1 E_h = 627.5094740631 kcal/mol.

Zero of energy: extended substrate G_comp = **−1141.836056383138 E_h**.

| Species | G_comp (E_h) | rel. G (kcal/mol) | treatment |
|---|---|---|---|
| substrate (extended) | −1141.836056 | 0.00 | RKS |
| substrate (folded conformer) | −1141.833927 | +1.34 | RKS |
| **TS1 BS (C1–C18 formation)** | **−1141.789999** | **+28.90** | UKS-BS |
| TS1 RKS (upper bound) | −1141.787157 | +30.69 | RKS |
| diradical intermediate | −1141.812835 | +14.57 | UKS-BS |
| TS2 BS (C3–C19 closure) | −1141.798511 | +23.56 | UKS-BS |
| bicyclic product | −1141.828843 | +4.53 | RKS |
| **aza-Cope TS** | **−1141.786766** | **+30.93** | RKS |
| aza-Cope TS (flip variant) | −1141.786597 | +31.04 | RKS |
| imine product | −1141.854765 | −11.74 | RKS |

Barrier arithmetic (from `outputs/execution_jobs/job_4158a99a810041fe9f9b1c80d90b712e/outputs/thermo_full_v3.json`):

- Bicyclic overall = (−1141.789999118180 + 1141.836056383138) × 627.5094740631 = **28.901 kcal/mol** (TS1 is the highest necessary point: 0 → 28.90 → 14.57 → 23.56 → 4.53).
- Imine overall = (−1141.786765833750 + 1141.836056383138) × 627.5094740631 = **30.930 kcal/mol** (single elementary step; from the folded conformer the local barrier is 29.59, but the overall height from the supplied state is unchanged).
- TS2 local barrier from the diradical = 23.560 − 14.571 = **8.99 kcal/mol** (not rate-determining).
- ΔΔG‡ = 30.930 − 28.901 = **2.029 kcal/mol**; Eyring ratio exp(ΔΔG‡/RT) = 30.7 (298.15 K), 18.0 (353.15 K). Half-life of the bicyclic channel at 80 °C: ln2/k with k = (k_BT/h)·exp(−28.901/RT) = 9.58×10⁻⁶ s⁻¹ → **20.1 h** (overnight preparation timescale); imine channel 362 h. (`outputs/execution_jobs/job_5a921e6065fa4d90b68984b6831c0ebe/outputs/eyring_kinetics.json`)

## Stationarity and connectivity evidence (per claimed saddle)

**Aza-Cope TS** (`job_ff1deedef28e4348930109caf911dd58`): converged OptTS+Freq, exactly one imaginary frequency **−461.79 cm⁻¹** with the normal mode on C1/C17/C19/N10. **IRC converged in both directions** (`job_23d0d33c94cb41cb882b0bb35811d4b8`): forward endpoint has imine connectivity (C1–C19 1.563, N10–C17 2.948, C3=N10 1.273, C17=C18 1.333), backward endpoint has substrate connectivity; endpoint relaxations reproduce the imine conformer and the folded substrate minimum. Mayer at TS: C1–C19 0.394 forming, N10–C17 0.399 breaking; HOMO–LUMO gap 3.43 eV (clean closed shell).

**TS1 BS** (`job_a79c6d48a1a34cb09460a05c901b0268`): converged BS OptTS+Freq, one imaginary **−883.42 cm⁻¹**, mode = pure C1–C18 stretch (top atoms C1 0.663, C18 0.527). ⟨S²⟩ = 0.372 (SVP) / 0.344 (TZVP): partial diradical character already at the saddle. Connectivity by ±0.35 Å displacement along the imaginary mode followed by full BS relaxation (justified IRC-equivalent): **PLUS → closed-shell folded substrate basin** (S²=0, C1–C18 3.069, C1=C3 1.345; `job_6e39e88644a74c9e8b052b94ecd2bb7b`), **MINUS → the diradical minimum within 0.001 kcal/mol** (`job_562809b0818f420ab86d2d00b4bae27d`). A 3-point forward IRC descends monotonically toward the intermediate (C1–C18 1.89→1.59) before the run was cancelled for cost (~1 h/point). The RKS counterpart TS (+30.69) has a **fully converged two-direction IRC** (`job_29f3bb64c1e24cc78cb2328d38b59621`) with the same connectivity.

**Diradical intermediate** (`job_538f2b0b38eb41948a5a2c6d6c8dba25`): genuine minimum — converged BS Opt+Freq, **0 imaginary frequencies** (lowest 18.26 cm⁻¹), ⟨S²⟩ = 1.045. C1–C18 formed (1.549 Å), C3–C19 open (3.177 Å).

**TS2 BS** (`job_d5778e6e97de4ac4910899dcc31b8ef9`): located from the maximum of a BS relaxed scan along C3–C19 (3.0→2.2 Å; scan profile `outputs/execution_jobs/job_f783b7ceed0844a8b1a546d04f678466/outputs/bs_scan_profile.json`). Converged OptTS+Freq, one imaginary **−395.71 cm⁻¹** = pure C3–C19 stretch (C3 0.587, C19 0.547). **PLUS mode relaxation → diradical minimum** (within 0.009 kcal/mol; `job_b85dddbf195442e686f96f2f8977bc35`); **MINUS → bicyclic product basin** (S²=0, C1–C18 1.544 / C3–C19 1.595; `job_4ddc49107bf04112aa6d684581d79650`); scan-step-5 downhill relaxation independently reaches the same bicyclic basin (`job_50760e4f672d40abb98945e7bb7c931d`).

## Electronic / bonding basis of thermal bicyclic formation

1. **The prohibition applies only to the concerted path.** A suprafacial–suprafacial thermal [2+2] (4π) is Woodward–Hoffmann forbidden as a closed-shell pericyclic process; the computed concerted NEB region is indeed prohibitive (~106 kcal/mol electronic, screening). The molecule avoids it **stepwise**.
2. **Homolytic first-bond formation is cheap because both resulting radicals are stabilized.** Forming C1–C18 generates (i) a **benzylic radical at C19**, delocalized into the styryl phenyl PhC (Loewdin spin −0.62 at C19, −0.14 to −0.16 on ortho/para PhC carbons), and (ii) an **α-amino + benzylic radical at C3** (spin +0.45), stabilized by the nitrogen lone pair (spin +0.15 on N at TZVP) and PhA. This dual stabilization makes the diradical **14.6 kcal/mol more stable than the closed-shell (zwitterion-like) RKS solution** at the same geometry — the intermediate is a diradical, not a zwitterion.
3. **The stabilization is felt already at TS1**: ⟨S²⟩ rises from 0 (substrate) to 0.37 at TS1 (C1–C18 1.96 Å), and the BS saddle lies 1.8 kcal/mol below the RKS saddle. The substrate's frontier orbitals pre-dispose this coupling: enamine Mayer C1=C3 1.645 with N conjugation (C3–N10 1.038), styryl C18=C19 1.803, HOMO −5.39 eV, gap 4.28 eV, q(C1) +0.34 (gem-F polarization).
4. **Ring closure is a spin-recoupling event, not a pericyclic one.** The scan shows ⟨S²⟩ collapsing 1.05 → 0.87 → 0.45 → 0 as C3–C19 shortens 3.0 → 2.2 Å; the closure TS (2.375 Å, −396 cm⁻¹) sits only 9.0 kcal/mol above the diradical and 5.3 kcal/mol *below* TS1, so the first bond is rate-determining.
5. **The imine channel is allowed but more expensive.** Its single 6π aza-Cope TS requires simultaneous N10–C17 breaking/C1–C19 forming in an organized six-membered ring (Mayer 0.40/0.39 at the TS), costing 30.93 kcal/mol — above the diradical route despite being "allowed".

## Prediction and limits of extrapolation to experiment (80 °C, toluene, N₂)

- **Prediction:** kinetic control delivers the **bicyclic azabicyclo[2.1.1]hexane** as the major product (~95% at 80 °C by the computed ratio), on a ~20 h half-life timescale consistent with overnight heating. The imine is the thermodynamic sink (−11.7 kcal/mol) and would dominate only if the system equilibrates through reversible pathways (retro-[2+2]/diradical re-opening), which were not modeled.
- **Temperature extrapolation:** barriers were computed with 298.15 K RRHO corrections; the 80 °C estimate uses Eyring with T-independent ΔG‡. Recomputing entropy at 353 K would shift both barriers similarly (both are unimolecular, conformationally similar TSs), so the *ratio* is more reliable than the absolute half-life.
- **Method uncertainty:** the 2.0 kcal/mol preference is within typical B3LYP error (±2–3 kcal/mol). Crucially, the ordering is robust to the diradical treatment: even the closed-shell RKS upper bound for TS1 (30.69) is at/below the imine barrier (30.93). BS-UKS without spin projection may overstabilize the diradical surface by ~1–2 kcal/mol; a multireference calibration is the main missing check.
- **Environment:** CPCM toluene, no explicit solvent; N₂ atmosphere is consistent with (and protects) the singlet diradical — O₂ trapping of the diradical would be a competing bimolecular channel outside this model. 1 M standard state; unimolecular steps need no concentration correction.
- **Conformers:** sampled via IRC endpoints, mode relaxations and scan points, not exhaustively; both channels were treated equally.

## Evidence index (auditable paths)

- Final composite table: `outputs/execution_jobs/job_4158a99a810041fe9f9b1c80d90b712e/outputs/thermo_full_v3.json`
- Eyring kinetics: `outputs/execution_jobs/job_5a921e6065fa4d90b68984b6831c0ebe/outputs/eyring_kinetics.json`
- Full ledger with every job id (including failed/cancelled searches): `research/findings_ledger.md`
- Machine-readable results with per-artifact sha256: `report/results.json`
- Key ORCA logs/geometries under `outputs/execution_jobs/<job_id>/` (stdout.log, input.xyz, input.hess, IRC trajectories), all hashed in `report/results.json`.
