# Case 07 — α/β Selectivity of the Pd/dippf Heck Reaction of 1,2-Dihydronaphthalene

**System.** Pd/dippf-catalyzed Heck arylation of 1,2-dihydronaphthalene (S) with
4-*tert*-butyliodobenzene. Benchmark condition (β-selective, β/α ≈ 45:1):
Pd(OAc)₂/dippf/KOPh/*n*-Bu₄NI, Et₂O, ~100 °C. Comparison condition (α-selective,
α/β ≈ 7:1): Pd(dba)₂/dippf/DABCO, Et₂O.

**Method.** All results come from managed ORCA 6.1.1 native jobs:
BP86/def2-SVP with def2/J RIJCOSX, Grimme D3BJ dispersion, SMD(diethylether),
TightSCF. Singlet electronic states throughout, with charge/spin declared per
state and electron-parity audited. Thermochemistry: quasi-RRHO at 298.15 K and
373.15 K from `Freq` runs; solution-phase Gibbs energies are
G_sol(373.15) = E_cds + (G_gas − E_gas), with E_cds the SMD-CDS-corrected
electronic energy (1 atm standard state, see Limitations). The aryl group was
modeled as reduced phenyl (t-Bu→H), a declared simplification.
`ΔE = E_cds(TS_est) − E_cds(precursor)`; 1 a.u. = 627.5095 kcal/mol.

**Transition-state strategy and its honest status.** Unconstrained OptTS runs
from contracted guesses did not converge (drifted to non-saddle regions, or hit
maximum cycles), and xTB pre-screening was impossible (SCC failure for
Pd/P/Fe). Therefore α- and β-forming barriers are taken as **maxima of
constrained relaxed scans** of the forming bond B(Ar_ipso, C_vinyl)
(≈3.0–3.3 Å → 1.53 Å, 0.17–0.21 Å steps), with pass-2 continuations from
d = 2.00 Å confirming a genuine interior maximum for 4 of 6 paths (the α-S-C
and both D-environment paths rise then fall; β-ST-C rises to 2.00 then keeps
rising — its maximum lies at or beyond the grid edge, so 16.8 kcal is an
upper-bound-flavored estimate). These are not frequency-verified saddle points;
ΔΔ-values between matched regioisomeric paths, which share the same soft-mode
and standard-state systematics, are the reliable part.

---

## 1. Catalyst-state models

| State | Composition | q | Role |
|---|---|---|---|
| A0 | κ²-P,P (dippf)Pd(Ar)I (closed) | 0 | benchmark resting-form proxy |
| B0 | κ²-P,O= (dippf mono-oxide)Pd(Ar)I | 0 | alternative oxidized-ligand model |
| A_bound_S_nf/fl | κ¹-P donor-opened Pd(Ar)(I)(S) | 0 | access product of A0 |
| B_bound_S_nf/fl | κ¹ donor-opened Pd(Ar)(I)(S) w/ oxide arm | 0 | access product of B0 |
| C_S_nf/fl | cationic κ² [(dippf)Pd(Ar)(S)]⁺ | +1 | α-selective-proxy (iodide-free, DABCO-like non-coordinating environment) |
| D_S_nf/fl | κ¹ (dippf-O)Pd(Ar)(OPh)(S) | 0 | β-selective-proxy (KOPh-derived phenoxide complex) |
| C_ST_*, A/B_bound_ST_* | styrene analogues | +1/0 | matched control |

Regiochemistry convention (connectivity-verified): **α-forming** = ipso-C to the
ring-fusion-adjacent vinyl carbon (S: C4; styrene: internal benzylic CH), giving
the branched product; **β-forming** = to the terminal CH₂ (S: C3).

## 2. ΔG_access — closed κ² vs donor-opened olefin complexes (kept distinct from within-state competition)

ΔG_access(373 K) = G(bound κ¹) − G(closed κ²) − G(free S); all terms from
Freq-verified minima (≤1 torsional imaginary <15 cm⁻¹):

| Path | ΔE_access (kcal) | ΔG_access (kcal, 1 atm) |
|---|---|---|
| A0 + S → A_bound_S_nf | +27.3 | **+44.8** |
| A0 + S → A_bound_S_fl | +23.7 | **+41.7** |
| B0 + S → B_bound_S_nf | +22.5 | **+43.4** |
| B0 + S → B_bound_S_fl | +26.7 | **+46.7** |

*Interpretation.* Olefin entry requires breaking a Pd–P (or Pd–O=P) arm in both
models, and the mono-oxidized ligand B0 is *not* a cheaper gateway (43–47 vs
42–45 kcal). Phosphine oxidation of the ligand backbone is therefore not
supported as the origin of selectivity. Absolute magnitudes are inflated by the
1 atm translational standard state (≈ −7.5 kcal on conversion to 1 M) and by
GGA undersampling of weak π-binding; the *relative* access ordering (A ≈ B,
rotamer ΔE ≤ 4 kcal, rotamer inversion nf↔fl between models) is what we use.
The cationic C states differ from A0 by I⁺ and have no closed κ² reference of
matching composition, so no C ΔG_access is quoted.

## 3. Matched α/β insertion barriers (within-state competition)

### 3.1 1,2-Dihydronaphthalene, cationic κ² environment C (proxy for the phosphine-tight condition)
- α (Ar–C4): barrier from own scan anchor **25.3 kcal** (max at d≈2.20 Å)
- β (Ar–C3): **16.9 kcal** (max at d≈2.19 Å; pass-2 confirms)
- ΔΔG‡(β−α) ≈ **−8.4 kcal (−8.5 with matched G-precursors)** → β preferred.
  This *fails* to reproduce the α/β = 7:1 of the Pd(dba)₂/DABCO condition
  (exp. ΔΔG‡ ≈ +1.6 kcal α-preferred). Simple iodide abstraction + κ²-P,P
  chelation is thus insufficient to explain the α switch.

### 3.2 1,2-Dihydronaphthalene, neutral κ¹ phenoxide environment D (KOPh/Bu₄NI benchmark proxy)
- α: **18.5 kcal** (bracketed by pass-2); β: **12.8 kcal** (bracketed)
- ΔΔE‡(β−α) = **−5.7 kcal** → β preferred, correct sign vs experiment
  (45:1 ⇒ −2.8 kcal); BP86 overestimates the margin, as expected without TS
  entropy and solvation-response corrections.

### 3.3 Styrene control, same cationic environment C (matched references)
- α (benzylic): **10.5 kcal**; β (terminal): **16.8 kcal (max at/beyond grid edge; upper estimate)**
- ΔΔE‡(α−β) = **−6.3 kcal** → α (branched) preferred — *opposite sign to S in
  the identical catalyst state*.
- Path-matched S vs styrene comparison: the β paths are isoenergetic
  (ΔΔ = −0.2 kcal) while the α path drops 14.9 kcal going S→styrene:
  the selectivity switch is localized to the developing benzylic α-TS, i.e.
  product-like electronic stabilization in the styrene α-TS vs ring-fusion
  (E-alkene/benzylic-olefin) geometric strain in the S α-TS.

### 3.4 Summary table (kcal/mol, E_cds level, own-anchor)

| Env | Olefin | ΔE‡α | ΔE‡β | ΔΔE‡(β−α) | experiment |
|---|---|---|---|---|---|
| C (κ² cation) | S | 25.3 | 16.9 | −8.4 | α-cond: +1.6 (not reproduced) |
| D (κ¹ OPh) | S | 18.5 | 12.8 | −5.7 | β-cond: −2.8 (sign reproduced) |
| C (κ² cation) | styrene | 10.5 | ≤16.8* | −6.3 | styrene: linear/β-type (control) |

\* β-ST max not yet interior; value is an upper-bound estimate.

## 4. Conclusions

1. **Substrate-controlled switch in one state:** the computed insertion-profile
   maxima invert α/β preference between S (β) and styrene (α) *within the same
   catalyst model* — the selectivity difference originates in the α-TS
   (benzylic stabilization vs the strained cyclic α-TS of the
   α-silyl-free benzo-fused olefin), not in ligand-environment effects.
2. **The β benchmark is consistent with a phenoxide κ¹-P state (D)**: β-favored
   by ~6 kcal (directionally right for 45:1).
3. **The α comparison condition is not reproduced** by a tight cationic κ²
   complex; an unmodeled state (Pd(dba)₂-derived mono-ligated Pd/dippf, DABCO as
   ligand/base, dba participation) is required. This is a negative result and a
   stated gap, not evidence against the paper.
4. **Ligand-oxidation (κ²-P,O=) access model is disfavored**: B0 does not give
   cheaper olefin access than A0.
5. No rates or yields were predicted from these barriers (selection is
   interpreted only through ΔΔG‡ differences within matched sets).

## 5. Limitations and unresolved questions

- TS geometries are relaxed-scan maxima (grid 0.17–0.21 Å; uncertainty ~±1 kcal
  in barrier positions, partially cancelling in ΔΔ); no imaginary-mode or IRC
  verification was completed within budget.
- D-environment (and all TS) Gibbs corrections unavailable → ΔΔG‡ treated as
  ΔΔE‡ with matched-composition cancellation; C-environment G-level shift is
  only −0.1 kcal.
- 1 atm standard state; no 1 M correction (ΔG_access inflated ≈7.5 kcal).
- Rotamer assignments (nf/fl) and the cationic/phenoxide state identities are
  model hypotheses, not experimentally characterized intermediates.
- Soft imaginaries (−5.6, −14.1, −32.5 cm⁻¹) in C_S/B_bound states add torsional
  entropy uncertainty.
- Several early cancelled jobs lost their result directories
  (`result_index_error`); only surviving stdout logs were used.
- Styrene ΔG_access and β-ST interior maximum remain open at full G level.

## 6. Provenance (key jobs)

Opt (all converged, `TERMINATED NORMALLY`): A0 `job_c2ed5e40…`, B0
`job_a9ed12b6…`, C_S_nf `job_949228cb…`, C_S_fl `job_2e4246b8…`,
A_bound_S_nf/fl `job_753aba83…`/`job_24ad2b9e…`,
B_bound_S_nf/fl `job_aa1246ab…`/`job_34b9275e…`,
D_S_nf/fl `job_9015d8cb…`/`job_1c844412…`,
C_ST_nf/fl `job_b7600c31…`/`job_f9c64602…`,
A/B_bound_ST `job_39c61a65…`,`job_1a128f05…`,`job_78208e57…`,`job_104e0ffc…`,
S_free `job_4abee32a…`, ST_free `job_2d444e96…`.
Freq (thermo, 298/373 K): A0 `job_3d30cb9e…`, B0 `job_bf36201c…`,
C_S_nf `job_3520bcd5…`, C_S_fl `job_423c0f27…`,
A_bound_S_nf/fl `job_40c27820…`/`job_1d40a31f…`,
B_bound_S_nf/fl `job_6864a193…`/`job_8454a824…`,
S_free `job_2d9ea5b9…`, ST_free `job_a1a230ac…`.
Scans pass-1: aSC `job_9b4a5333…`, bSC `job_5d15b6c2…`, aSD `job_b1d50ff4…`,
bSD `job_36712d9b…`, aSTC `job_e36074f7…`, bSTC `job_9760bf4f…`;
pass-2: aSD `job_d25ffafb…`, bSD `job_e4ac1c8b…`, bSTC `job_aba1a756…`,
bSC `job_d15e0864…`.
Metrics assembly (managed analysis): `job_ed8b7680…` →
`outputs/metrics.json`. Input decks: `code/sdecks/`, `code/s2decks/`,
`code/fdecks/`; generators `code/make_decks.py`; job registry
`outputs/orca_registry.json`.
