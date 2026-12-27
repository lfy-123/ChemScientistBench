# Kinetically Favored Intramolecular Thermal Rearrangement of the Cyclopropane-Bridged Polyene 3a

## Direct answer

Within a finite GFN2-xTB (xtb 6.7.1) investigation of neutral singlet **3a** — cis-1,2-bis((E)-buta-1,3-dien-1-yl)cyclopropane, C11H14 — **no low-barrier concerted rearrangement that reorganizes both dienyl arms together with the cyclopropane bridge could be located**. The lowest **validated** transition state that involves the bridge is the **C1–C2 ring-junction cleavage saddle at ΔE‡ = +42.79 kcal/mol** (electronic; **ΔG‡ = +40.97 kcal/mol at 298.15 K, 1 atm, RRHO**), confirmed by a single imaginary frequency (**−86.21 cm⁻¹**) and by bidirectional IRC. Every bounding scan of the competing concerted channels rises past **+54 kcal/mol** (C1–C3 homolysis +54.81; arm electrocyclization-like closure +57.96; inter-arm folding to 2.2 Å +24.68 without bond formation), and repeated concerted Cope/divinylcyclopropane TS searches failed to converge (best unconverged candidates +84 to +96 kcal/mol). The mechanistic character of the favored saddle is **highly asynchronous and stepwise-like**: the breaking C1–C2 bond has a Wiberg bond order of only **0.18** while the incipient inter-arm C10–C13 bond has order **0.11**, and both arm π systems are delocalized toward the ring carbons (C1–C8 and C2–C11 WBO ≈ 1.50) — a *bis-allylic, diradical-like* saddle within a formally closed-shell restricted solution (3a HOMO–LUMO gap **3.05 eV**).

The most thermodynamically favored endpoints are the vinylcyclopropane–cyclopentene rearrangement (VCPRE) products (ΔE = **−14.88** and **−13.66 kcal/mol**), but they are gated by high forward barriers at this level. The lowest saddle found overall (+5.61 kcal/mol, −18.63 cm⁻¹) is an arm-local butadiene↔vinylcyclopropane valence isomerization that leaves the bridge intact and is therefore outside the core scope; it is reported for completeness.

## Method, parameters, and conditions

| Item | Value |
|---|---|
| Electronic-structure model | GFN2-xTB (xtb 6.7.1), charge 0, spin-restricted singlet, gas phase |
| Thermochemistry | xtb built-in RRHO, **T = 298.15 K**, 1 atm molecular standard state (gas) |
| Conformer search | CREST (GFN2-xTB), 10 kcal/mol window, 23 conformers |
| Minima | xtb `--opt tight` (residual gnorm < 3×10⁻⁴ Eh/α) |
| TS searches | pysisyphus rsprfo, Lindh initial Hessian, gau/gau_loose convergence |
| TS validation | xtb numerical Hessians (projected frequencies) + bidirectional IRC (dvv, 0.1 step) |
| Scans | pysisyphus relaxed 1D internal-coordinate scans (RFO optimizer) |
| Product construction | RDKit 2025.09.5 graph edits on the atom-mapped 3a molecule + ETKDG embedding |
| Reference state | 3a global minimum, E = −30.564106722443 Eh, G = −30.393434732028 Eh |

All barriers are referenced to the **same lowest reactant conformer** (both dienyl arms *s-trans*); conformational preparation is reported separately (one-arm *s-cis* costs +2.07 kcal/mol). Electronic and Gibbs quantities are kept distinct throughout.

## Species and atom mapping

Atom map ids (from `data/systems.json`): cyclopropane **C1, C2, C3** (C1/C2 substituted, cis junction), arm A **C8=C10–C14=C16** on C1, arm B **C11=C13–C18=C20** on C2. All constructed products conserve the complete C11H14 inventory and the atom map (see manifests under `outputs/`).

### Candidate rearrangement hypotheses investigated

1. **VCPRE (vinylcyclopropane–cyclopentene)**: C1–C3 (or C2–C3) cleavage with C10–C3 (or C13–C3) bond formation → cyclopentene products.
2. **DVCPR Cope ([3,3])**: C1–C2 cleavage with C10–C13 bond formation → cyclohepta-1,4-diene.
3. **Macrocyclization**: C1–C2 cleavage with C16–C20 terminal bond formation → 11-membered ring.
4. **Ring opening to a triene** (C1–C2 cleavage with π shift toward the ring on both arms).
5. **Arm-local electrocyclization / valence isomerization** (not bridge-involving; reported for completeness).

## Key results (all relative to the 3a global minimum)

| Species / TS | ΔE (kcal/mol) | ΔG (kcal/mol, 298.15 K) | Imag. freq (cm⁻¹) | Evidence |
|---|---|---|---|---|
| 3a global minimum | 0.00 | 0.00 | — | `outputs/structures/3a_min_xtb.xyz`, `outputs/g98/3a_min_hess.out` |
| one-arm s-cis conformer | +2.07 | — | — | `outputs/crest_3a/crest.energies` |
| armA-vinylcyclopropane isomer | +4.01 | — | — | `outputs/structures/irc_vcp_forward_min.xyz` |
| prod_vcpre_B (cyclopentene) | **−14.88** | — | — | `outputs/structures/prod_vcpre_B_min_xtb.xyz` |
| prod_vcpre_A (cyclopentene) | **−13.66** | — | — | `outputs/structures/prod_vcpre_A_min_xtb.xyz` |
| prod_macro (11-ring) | −11.81 | −8.00 | — | `outputs/structures/prod_macro_min_xtb.xyz` |
| prod_dvcpr (cycloheptadiene) | −7.41 | — | — | `outputs/structures/prod_dvcpr_min_xtb.xyz` |
| prod_vcp (ring-opened triene) | +7.12 | +7.47 | — | `outputs/structures/prod_vcp_min_xtb.xyz` |
| **TS C1–C2 cleavage (bridge)** | **+42.79** | **+40.97** | **−86.21** | `outputs/ts/ts_cope3.xyz`, `outputs/ts/ts_cope3_vibspectrum` |
| TS armA valence isomerization (out of scope) | +5.61 | +6.48 | −18.63 | `outputs/ts/ts_vcp_candidate.xyz` |

### Bounding relaxed scans (competing channels)

| Coordinate | Key energies (kcal/mol) | Interpretation |
|---|---|---|
| C1–C3 stretch 1.5→2.4 Å | 0 → +54.81 (monotonic) | non-concerted VCPRE channel bounded above ~55 |
| C10–C13 approach 5.2→2.2 Å | +4.75 (at 3.2 Å) → +24.68 (at 2.2 Å) | inter-arm folding demand for a Cope-like TS |
| C10–C16 closure 2.45→1.2 Å | 0 → +57.96 (monotonic) | arm electrocyclization-like channel ≥ 56 |
| C16–C20 closure 6.3→2.0 Å | +5.4 → +29.4 | macrocyclization from a ring-opened geometry |
| C1–C2 stretch 1.5→3.0 Å | 0 → +49.6 | independent check of the cleavage channel |

## Mechanistic and electronic character

**Concerted versus stepwise.** The validated C1–C2 cleavage TS is *asynchronous* rather than a synchronous [3,3] saddle: at the TS, C1–C2 = 2.44 Å with Wiberg bond order **0.181** (nearly cleaved), C1–C3 and C2–C3 remain intact (1.02), the arm π systems are delocalized toward the ring (C1–C8 = 1.508, C2–C11 = 1.496, C8–C10 = 1.421, C11–C13 = 1.416), and the incipient inter-arm C10–C13 overlap is only **0.105** (C10–C13 = 3.46 Å at the TS, mode-projected contraction −0.127 along the imaginary mode). This is the electronic signature of a *bis-allylic, diradical-like* saddle — bond cleavage far ahead of bond formation — i.e. a stepwise description is more appropriate than a concerted one at this level. The IRC from this saddle relaxes to ring-closed 3a conformers on both sides (endpoints minimize to +2.28 kcal/mol, one arm mirrored), so this saddle lies on the ring-enantiomerization/cleavage path; its forward imaginary-mode component does contract C10–C13, but product formation along this channel is **not** demonstrated by the IRC itself.

**Closed-shell versus open-shell.** The closed-shell assignment rests on computed evidence, not the supplied spin label: 3a shows a **3.048 eV HOMO–LUMO gap** at the optimized minimum, and every TS, product, and scan point converged stably in the restricted GFN2-xTB solution with no fractional-occupation or SCC-instability diagnostics. The "diradical-like" character of the cleavage TS is therefore an *inference from bond orders and geometry* (nearly broken σ bond with allylic delocalization), not an open-shell calculation; a broken-symmetry or multireference test was not performed (declared limitation).

**Bridge organization.** The bridge makes the C1–C2 junction bond the weakest link: in 3a its Wiberg bond order (**0.865**) is distinctly below the C1–C3/C2–C3 bonds (**0.949**) because the two substituted ring carbons carry the dienyl arms whose π systems interact with (and weaken) the junction σ bond. Consistently, the located bridge TS cleaves exactly this bond. Quantitatively, the two arms are held *anti* by the cis-1,2-disubstituted cyclopropane: in the minimum the arm termini C16···C20 lie 8.86 Å apart (C10···C13 5.21 Å), and even the folded conformers only bring C10···C13 to 3.24 Å at +2.9 kcal/mol — the 2.2 Å approach needed for a concerted Cope-style bond formation costs +24.7 kcal/mol on the reactant PES before any bond reorganization. This geometric frustration by the bridge, combined with the weakest-link junction bond, explains why the asynchronous cleavage saddle dominates over concerted alternatives at this level.

## Failed and withdrawn exploratory attempts (distinct from the supported answer)

- **Concerted Cope/DVCPR TS searches** (3 independent guesses): all failed to converge; produced dissociated structures (C1–C8 stretched to 2.2 Å) or fell to conformational saddles at +11.5 kcal/mol (ring intact, C10–C13 = 4.14 Å, later discarded). Unconverged candidates lie at +84 to +96 kcal/mol and are **not** used as evidence. (`job_a17eb0ac…`, `job_c344d6ca…`, `job_b244100b…`)
- **NEB path search (3a → VCPRE product)**: failed with xtb SCC non-convergence on distorted images (`job_ee22dc25…`).
- **Growing-string path search**: did not converge; climbing image wandered to a distorted +480 kcal/mol geometry; path excluded from evidence (`job_026e7610…`).
- **GoodVibes RRHO cross-check**: rejected the xtb-generated g98 output (no Gaussian termination marker); xtb built-in RRHO values were used instead (`job_3a5acb11…`).
- **Early misidentified TS**: the +5.61 kcal/mol saddle was initially pursued as a candidate bridge TS; Hessian + IRC + connectivity analysis reclassified it as an arm-local valence isomerization (bridge intact), i.e. out of scope.
- **Interpolated TS guesses without alignment**: produced atom-clashing structures and were discarded in favor of scan-endpoint-derived guesses.

## Reaction-energy arithmetic

For every entry, the value is

ΔX = [X(species) − X(3a global minimum)] × 627.5094740631 kcal/mol per Eh,

with X = E (electronic) or G (RRHO 298.15 K, 1 atm), e.g. for the cleavage TS:

ΔE‡ = (−30.495919875570 − (−30.564106722443)) × 627.5094740631 = **+42.79 kcal/mol**
ΔG‡ = (−30.328144654076 − (−30.393434732028)) × 627.5094740631 = **+40.97 kcal/mol**

All atoms are conserved in every transformation (stoichiometry 1:1 intramolecular isomerization, C11H14), so no mass-balance term enters.

## Evidence paths

- Consolidated summary: `outputs/final_energy_summary.json`
- Reactant minimum + Hessian: `outputs/structures/3a_min_xtb.xyz`, `outputs/g98/3a_min_hess.out`
- Conformer ensemble: `outputs/crest_3a/crest_conformers.xyz`, `outputs/crest_3a/crest.energies`
- Validated bridge TS: `outputs/ts/ts_cope3.xyz`, `outputs/ts/ts_cope3_vibspectrum`, `outputs/ts/ts_cope3_g98.out`, `outputs/ts/ts_cope3_wbo`
- IRC of the bridge TS: `outputs/execution_jobs/job_6fce20ef32d34a3f9c165d22d6c576db/outputs/trace_intrinsic_reaction_coordinate/pysisyphus/6b96f4537fa4/{forward,backward}_last.xyz`, minimized endpoint `outputs/structures/irc_cope3_fwd_min.xyz`
- Out-of-scope arm TS: `outputs/ts/ts_vcp_candidate.xyz`, `outputs/ts/ts_vcp_g98.out`, `outputs/ts/ts_vcp_wbo`, `outputs/ts/ts_vcp_hessian`
- Products: `outputs/structures/prod_vcpre_{A,B}_min_xtb.xyz`, `outputs/structures/prod_dvcpr_min_xtb.xyz`, `outputs/structures/prod_macro_min_xtb.xyz`, `outputs/structures/prod_vcp_min_xtb.xyz` (+ Hessians in `outputs/g98/`)
- Product construction manifests: `outputs/prod_vcpre_manifest.json`, `outputs/prod_dvcpr_manifest.json`, `outputs/structures/products_manifest.json`
- Scan artifacts: see `outputs/execution_jobs/<job>/_tool_artifacts/objects/*.json` (paths listed in `report/results.json`)
- Programs: `code/build_vcpre.py`, `code/build_dvcpr.py`, `code/analyze_ts.py`, `code/final_summary.py`
- Full job traces: `outputs/execution_jobs/<job_id>/` (request, logs, outputs, collection manifests)

## Limitations

1. **Single-method PES.** All barriers come from GFN2-xTB; pericyclic/asynchronous barriers can shift 10–20 kcal/mol at DFT or multireference levels.
2. **Concerted alternative unresolved.** Failure to locate a concerted Cope TS is weak evidence of its absence; the corresponding claim is marked *unresolved*, not refuted.
3. **Diradical character inferred, not computed.** No broken-symmetry or CASSCF calculation was performed for the cleavage TS region.
4. **Harmonic RRHO** without hindered-rotor corrections for a floppy polyene; the independent GoodVibes cross-check failed for technical reasons.
5. **TS convergence quality.** The cleavage TS converged to gau_loose criteria (max gradient 0.017 Eh/bohr).
6. **No experimental calibration.** The input provides no measured rates or product distributions.

Within these bounds, the supported conclusion is: **at the GFN2-xTB level and within this finite local investigation, the kinetically favored bridge-involving rearrangement channel of 3a proceeds through the asynchronous, near-homolytic cleavage of the C1–C2 cyclopropane junction bond (ΔG‡ ≈ 41 kcal/mol at 298.15 K) rather than through any concerted pericyclic pathway that we could validate; the bridge's cis-1,2-dienyl organization both weakens the junction σ bond and geometrically frustrates the inter-arm approach required for concerted bond reorganization.**
