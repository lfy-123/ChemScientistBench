# Zn/Proline-Promoted Cadiot–Chodkiewicz Coupling: A Computational Mechanistic Study

**System:** p-tolylacetylene (R1, `Cc1ccc(cc1)C#C`) + bromo(phenyl)acetylene (R2, `BrC#Cc1ccccc1`)
with Et2Zn, L-proline, Cs2CO3 in ethanol; experimental temperature 125 °C.
**Product:** unsymmetrical 1,3-diyne Ph–C≡C–C≡C–C6H4-4-Me.
**Method:** ORCA 6.1.1, B3LYP-D3BJ/def2-SVP, def2/J RIJCOSX, TightSCF, DEFGRID3,
CPCM(ethanol); RRHO thermochemistry at 298.15 K / 1 atm (report convention).
All calculations were run as managed native jobs; all analysis as managed Python jobs.
Machine-readable evidence: `report/results.json` (50 models, 51 operations, 98 artifacts,
32 numerical results, 6 claims, 6 validations).

---

## 1. Active catalyst and balanced accessibility

**Supported active catalyst: Zn(II) bis(L-prolinate), ZnPro2_std** — the chemically
correct NH/COO⁻ prolinate tautomer (secondary amine N + carboxylate O, N,O-chelate;
Zn–N 2.06 Å, Zn–O 1.96 Å). L-Proline's COOH (pKa ≈ 2) deprotonates before the N–H;
the original builder's zwitterionic/zincacycle and the N-amide/COOH ("fix") alternatives
lie **26–144 kcal/mol higher** at every stoichiometry (tautomer comparison in
`outputs/profile/profile_summary_v4.json`).

Balanced formation from the precatalyst inventory (kcal/mol, 298.15 K, 1 atm):

| Step | ΔG |
|---|---|
| Et2Zn + LProH → EtZnPro_std + C2H6 | −45.14 |
| EtZnPro_std + LProH → ZnPro2_std + C2H6 | −46.98 |
| **Et2Zn + 2 LProH → ZnPro2_std + 2 C2H6** | **−92.12** |
| LProH + Cs2CO3 → CsPro_std + CsHCO3 (base exchange) | −14.20 |

The first protonolysis proceeds through **TS1**, a four-center O–H/C–H saddle with a
single imaginary mode (−1201.09 cm⁻¹); its local barrier from the encounter complex
EC1 is only **3.32 kcal/mol** (2.91 from separated reactants). TS1 was validated by
±mode displacement: the minus endpoint relaxes to EC1-like geometry, the plus endpoint
falls below EtZnPro+ethane (product side). Catalyst formation is therefore both
thermodynamically strongly favorable and kinetically facile. EtZnPro_std's small
−18.47 cm⁻¹ rotor was resolved by mode displacement + reoptimization (m6plus, clean
minimum, +16.59 cm⁻¹ lowest mode).

## 2. Bond changes, diyne connectivity, and Zn oxidation state

Atom mapping from the reactants fixes the product connectivity: R1's terminal
C≡C–H provides the tolyl–C≡C fragment (its terminal H is removed), R2's Br–C≡C–Ph
provides the Ph–C≡C fragment (Br is removed); the **new C(sp)–C(sp) bond joins the
two α-carbons**, giving Ph–C≡C–C≡C–C6H4-4-Me (central bond 1.365 Å in the optimized
diyne). The L-proline (S) stereocenter is retained in every prolinate ligand.

Bond-change sequence (std pathway, bond audit in `outputs/analysis/bond_audit.json`):

1. **Terminal C–H activation** on ZnPro2: the alkyne C–H breaks, a prolinate
   carboxylate O–H forms, a Zn–C(alkynyl) bond forms, and one LProH is released
   (ZnProTolyl_std). *This step's saddle was not cleanly resolved (see §4).*
2. **C–C coupling (TS3, validated):** four-center transition state in which the
   tolyl-acetylide α-carbon attacks the R2 α-carbon while Br transfers toward Zn.
   At the TS: C–C 1.905 Å (forming), C–Br 1.888 Å (breaking), Zn–Br 3.673 Å.
   One large imaginary mode **−462.30 cm⁻¹** on the coupling coordinate (plus one
   −10.86 cm⁻¹ floppy torsion, treated as a shallow-minimum artifact).
3. **Diyne release:** the ADD4 adduct (BrZn(prolinate)·diyne, Zn–Br 2.336 Å,
   Zn–C 2.77–2.88 Å) dissociates **essentially barrierlessly** (constrained Zn–C
   scans at 3.3/3.8 Å are monotonically downhill; ΔG ≈ −3.5 kcal/mol), leaving
   **ZnProBr_std** (Br–Zn(prolinate), Zn–Br 2.327 Å) as the retained Zn species.

**Zn oxidation state:** Zn remains formally **+2 (d¹⁰, closed-shell singlet)**
throughout — assigned by X-type ligand counting (prolinate, alkynyl, Br are all
X-type), not by atomic charges. The formal Zn(II)→Zn(0) reductive-elimination
alternative from the bis-alkynyl zincate ([Zn(Pro)(C2Tol)(C2Ph)]⁻ → diyne +
[ZnPro]⁻) is **thermodynamically disfavored by +38.28 kcal/mol** relative to the
Zn(II)-retaining path. It is recorded as an unresolved alternative, not an
established exclusion (no RE transition state was located).

## 3. Balanced numerical free-energy profile (ethanol, 298.15 K, 1 atm)

Common balanced reference **REF = ZnPro2_std + R1 + R2 + Cs2CO3** (all separated).
Every state below conserves atoms and charge against REF (H removed from R1 ends
on LProH then CsHCO3; Br ends on Zn then CsBr; two prolinate ligands are always
accounted for).

| State | ΔG vs REF (kcal/mol) |
|---|---|
| REF: ZnPro2 + R1 + R2 + Cs2CO3 | 0.00 |
| EC2: ZnPro2···R1 + R2 + Cs2CO3 | +6.04 |
| TS2: C–H activation (estimate, unresolved) + R2 + Cs2CO3 | +32.68 |
| ZnProTolyl + LProH + R2 + Cs2CO3 | +28.95 |
| ZnProTolyl + R2 + CsPro + CsHCO3 (base scavenges LProH) | +14.75 |
| **TS3: C–C coupling + CsPro + CsHCO3** | **+45.47** |
| ADD4: ZnProBr(diyne) + CsPro + CsHCO3 | −34.47 |
| TS4: diyne release | barrierless (no saddle) |
| **ZnProBr + diyne + CsPro + CsHCO3** | **−37.98** |

- **Retained Zn species:** ZnProBr_std (bromozinc prolinate).
- **Ligand/base/ion reservoirs:** LProH/CsPro (prolinate), Cs2CO3/CsHCO3
  (carbonate/bicarbonate), CsBr (bromide sink). Full catalyst regeneration is
  *not* required and was not computed.
- **Net molecular reaction (no Zn):** R1 + R2 + Cs2CO3 → diyne + CsBr + CsHCO3,
  **ΔG = −59.28 kcal/mol**.
- **Finite-path net (Zn retained):** ZnPro2 + R1 + R2 + Cs2CO3 → ZnProBr + diyne
  + CsPro + CsHCO3, **ΔG = −37.98 kcal/mol**.

EC2 and ADD4 each retain one small (<20 cm⁻¹) floppy imaginary mode after
displacement + reoptimization; they are treated as approximate shallow minima
(G uncertainty ≲0.5 kcal/mol). All other minima are frequency-validated with no
imaginary modes.

## 4. Principal activation demand: local barrier vs common-reference height

The **principal (highest) transition state is TS3, the C–C coupling step**:

| Quantity | Value (kcal/mol) |
|---|---|
| TS3 local barrier (from ZnProTolyl + R2 + CsPro + CsHCO3) | **30.72** |
| TS3 height on REF | **45.47** |
| Difference (thermodynamic cost of precursor state above REF) | 14.75 |
| TS2 local barrier (from EC2) — *estimate, unresolved* | ~26.64 |
| TS2 height on REF — *estimate, unresolved* | ~32.68 |
| TS4 release | barrierless |

**Why local barrier ≠ height:** the local barrier is measured from the immediate
precursor (ZnProTolyl+R2, which sits +14.75 above REF after C–H activation and base
scavenging); the height is measured from the common reference. The 14.75 kcal/mol
difference is exactly the thermodynamic depth of the precursor state relative to
REF. This is a finite-path comparison, **not** a full-cycle energy span.

**TS2 status (unresolved):** six saddle searches (constrained preopt; OptTS2/3;
Zn-fixed OptTS4/6; dual-constrained Opt then OptTS5; relaxed C–H scans) all failed
to isolate a clean first-order saddle. The C–H activation region is a **flat
plateau ~25–27 kcal/mol above EC2**: the Zn–C approach, carboxylate decoordination,
and H-transfer coordinates are strongly coupled, and unconstrained optimizations
slide to the H-transferred (product-like) side. The constrained candidate energy
is reported as an **estimate/upper bound**, not a validated barrier. This is the
main unresolved element of the mechanism.

## 5. Conditional temperature effect (Eyring-type, not TOF)

k = (kBT/h)·exp(−ΔG/RT), transmission coefficient κ = 1, unit activities.
Two variants are reported separately for the principal TS3 local barrier:

| Variant | ΔG(298) | ΔG(398) | k(298) s⁻¹ | k(398) s⁻¹ | Acceleration |
|---|---|---|---|---|---|
| Constant-ΔG illustration | 30.72 | 30.72 (held) | 1.9×10⁻¹⁰ | 1.1×10⁻⁴ | ~6×10⁵ |
| Computed ΔG(398)=ΔH(298)−398·ΔS(298) | 30.72 | 36.21 | 1.9×10⁻¹⁰ | 1.1×10⁻⁷ | ~590 |

(kcal/mol; 398.15 K = 125 °C.) The constant-ΔG illustration holds the barrier fixed
and changes only the prefactor/Boltzmann exponent; the computed variant re-evaluates
ΔG at 398.15 K using constant H/S (ΔCp neglected). Because C–C coupling is
**associative** (large negative ΔS), the computed barrier *rises* with T, so the
constant-ΔG illustration **overstates** the acceleration. Both are conditional
timescale estimates, **not** measured rates or TOF; bimolecular steps would need
concentration/standard-state corrections (1 atm → 1 M adds +1.894 kcal/mol per
species at 298.15 K). Heating to 125 °C is nonetheless rationalized: even the
conservative computed variant accelerates the principal step ~590-fold, and the
C–H activation plateau (~27 kcal/mol) accelerates ~2×10⁴-fold (computed ΔG(398)
27.96 kcal/mol, k(398) ≈ 3.7×10⁻³ s⁻¹).

---

## Validation summary (proportional to claims)

- **Minima:** ZnPro2_std, ZnProBr_std, ZnProTolyl_std, CsPro_std, ZnPro_anion_std,
  zincate_std, EtZnPro_std (rotor-relaxed) — no imaginary modes. EC2/ADD4 —
  approximate shallow minima (one <20 cm⁻¹ floppy mode each).
- **TS1 (protonolysis):** validated, one imaginary mode −1201.09 cm⁻¹, displacement
  endpoints connect EC1 and product side.
- **TS3 (C–C coupling):** validated, one large imaginary mode −462.30 cm⁻¹ on the
  coupling coordinate (+ one −10.86 cm⁻¹ floppy torsion).
- **TS2 (C–H activation):** UNRESOLVED flat plateau; estimate only.
- **TS4 (release):** barrierless dissociation (scans downhill).
- **Balance:** every profile state atom/charge-balanced against REF.

## Limitations and unresolved alternatives

- RRHO low-frequency entropies uncertain by a few cal/mol/K; 1 atm convention.
- CPCM continuum ethanol; no explicit ethanol coordination/microsolvation.
- Cs salts as contact ion pairs; aggregation/free-ion equilibria not sampled.
- fix/orig tautomer families and Zn(0) RE remain unresolved alternatives, not exclusions.
- No catalyst regeneration / full-cycle energy span (out of scope).
- Eyring estimates are conditional illustrations (κ=1, unit activities), not TOF.
- TS2 is an unresolved plateau; its barrier values are estimates/upper bounds.

## Evidence and reproducibility

- Numerical results, models, operations, artifacts (with SHA-256), claims, and
  validations: `report/results.json`.
- Thermochemistry: `outputs/thermo/thermo_merged_v3.json`, `thermo_table_v2.csv`.
- Profile/kinetics: `outputs/profile/profile_summary_v4.json`, `profile_table_v4.csv`.
- Bond/Zn-coordination audit: `outputs/analysis/bond_audit.json`.
- Evidence SHA-256 manifest: `outputs/analysis/evidence_manifest.json`.
- Analysis code: `code/profile_analysis.py`, `code/extract_thermo.py`,
  `code/bond_audit.py`, `code/assemble_report.py`.
- All ORCA inputs/outputs retained under `outputs/execution_jobs/<job_id>/`.
- Research log: `outputs/logs/research_log.md`.
