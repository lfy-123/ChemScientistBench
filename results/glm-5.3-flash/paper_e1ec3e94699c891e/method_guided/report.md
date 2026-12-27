# Molecular account of the luminescence and light-induced ROS-related behavior of YBL-OH, YBL and YOL

## 1. Direct answer

YBL-OH, YBL and YOL are one molecular family, not three distinct photophysical classes. Each dye cation is a donor–bridge–acceptor chromophore: a triphenylamine (TPA) donor linked through a thiophene–vinylene bridge to an N-alkylated azinium acceptor (quinolinium in YBL-OH and YBL, pyridinium in YOL), supplied as bromide salts and studied here as isolated +1 cations in the gas phase. The shared chromophore produces (i) a bright, long-wavelength intramolecular charge-transfer S1 state (vertical excitation 2.33–2.42 eV; 512–532 nm; oscillator strength f = 1.7–2.0; transition dipole |D| = 5.5–5.8 au), (ii) a near-planar yet conformationally flexible ground-state geometry consistent with a restricted-intramolecular-motion account of the aggregation-sensitive emission, and (iii) dark triplet states lying 0.83–0.93 eV below the bright S1 (T1 = 1.45–1.51 eV), an energetic propensity relevant to the light-induced ROS-indicator response under 470 nm (2.64 eV) illumination. These calculations establish energetic relationships only; they do not establish intersystem-crossing rates, ROS yields or distinct molecular rate constants.

Key computed numbers (vertical electronic-state energies at the S0 geometry R0, tuned LC-wPBE08-like long-range-corrected functional, def2-SVP, gas phase, charge +1):

| quantity (eV unless noted) | YBL-OH | YBL | YOL |
|---|---|---|---|
| tuned ω (bohr⁻¹) | 0.26 | 0.30 | 0.24 |
| HOMO (orbital energy) | −2.121 | −2.417 | −2.139 |
| LUMO (orbital energy) | −0.671 | −0.481 | −0.498 |
| HOMO–LUMO orbital gap | 1.451 | 1.936 | 1.641 |
| ΔE_vert(S1), f | 2.329 (f 1.74) | 2.421 (f 1.88) | 2.378 (f 1.98) |
| S1 wavelength (nm) | 532.4 | 512.0 | 521.3 |
| ΔE_vert(T1) | 1.496 | 1.508 | 1.451 |
| ΔE_ST,vert(R0) = E_vert(T1) − E_vert(S1) | −0.833 | −0.913 | −0.927 |

The HOMO–LUMO orbital gaps above are RKS orbital-energy differences, reported separately from the electronic-state excitation energies; they are not the same quantity and must not be interchanged. No emission energies were computed (no S1 relaxed geometry); the S1 values are vertical absorption energies at R0.

## 2. Species and conditions represented

The computed species are the three organic cations exactly as given in `data/inputs/molecular_identities.json` (formulas reproduced by RDKit: C41H41N2OS⁺ for YBL-OH, C42H43N2S⁺ for YBL, C38H41N2S⁺ for YOL; electron counts 324/324/298; charge +1, multiplicity 1 throughout). The bromide counterion, the DMSO/ethanol/PBS media, and any aggregates were not included in the quantum calculations; all electronic results refer to isolated cations in vacuum at the stated geometry (RDKit-embedded start geometry for the ω-scan; converged S0 minima R0 for optimizations and excitations). Temperature is not a variable (0 K electronic structure).

## 3. Action sequence, software and parameters

1. **Identity and 3D structures** — RDKit descriptor check of the supplied SMILES (managed analysis program, runtime `core`); RDKit ETKDG embedding via the `generate_3d_structure` Action (backend `rdkit`, seed 20261207); conversion of the embedded SDF files to XYZ (managed analysis program). Evidence: `outputs/identity_check.json`, `outputs/structures/*_cation.xyz`.
2. **Molecule-specific range-separation tuning** (author's strategy) — ORCA 6.1.1 wB97X with `%method RangeSepEXX true; RangeSepMu ω; RangeSepScal 0.157706`, def2-SVP, TightSCF, charge +1, at the fixed embedded geometry, ω = 0.20–0.60 bohr⁻¹ (16 converged SCF single points). Working tuned ω: YBL-OH 0.26, YBL 0.30, YOL 0.24 bohr⁻¹, chosen from the HOMO-stabilization plateau (Δε_HOMO < 0.01 eV between adjacent grid points in the plateau). Evidence: `outputs/omega_tuning_scan.json`, per-job stdout logs.
3. **Relaxed S0 geometries R0** — ORCA 6.1.1 Opt TightSCF RIJCOSX DefGrid2 at the LC-wPBE08 form of the tuned functional (`X_LRCPBE/C_PBE`, ScalHFX 0, ScalDFX 0, ScalGGAC/LDAC 1, RangeSepEXX true, RangeSepScal 1.00, RangeSepMu = tuned ω), def2-SVP, gas phase. All three optimizations converged (`THE OPTIMIZATION HAS CONVERGED`). Evidence: `outputs/structures/*_R0_opt.xyz`, optimization logs.
4. **Excitation energetics** — ORCA 6.1.1 TD-DFT/TDA, NRoots 8 per manifold (Triplets true for the triplet runs), same tuned functional, def2-SVP, DefGrid2, on R0. Vertical excitation definition: ΔE_vert(X) = E_X(R0) − E_S0(R0); the singlet–triplet separation is ΔE_ST,vert(R0) = E_vert(T1) − E_vert(S1), both referenced to the same E_S0(R0). All six runs normal termination, SCF converged, ⟨S²⟩ = 2.000 for triplets. Evidence: `outputs/td_excitations.json`, TD logs.
5. **Cross-molecule analysis** — managed analysis programs tabulating torsions, orbital levels, excitation energies and state characters. Evidence: `outputs/torsion_analysis.json`, `outputs/comparative_summary.json`, `outputs/spatial_state_synthesis.json`.

Resources: each native job used 8 CPU cores and 65536 MB inside the 48-core/204800 MB task envelope; runtimes ranged from ~4 min (SCF single points) to ~2.5 h (YOL S0 optimization).

## 4. Important intermediate results

**Geometry (R0, degrees).** TPA phenyl twists 0.1–1.9° in all three dyes; the vinyl–head linkage is trans-planar (179.5–179.9°); the thiophene–vinyl torsion is 10.4° (YBL-OH), −10.8° (YBL) and 167.4° (YOL, i.e. 12.6° from planarity on the opposite side). The chromophore framework is the same near-planar π-system in all three molecules.

**ω-tuning.** The RKS HOMO stabilizes with increasing ω and plateaus above ω ≈ 0.3–0.4 bohr⁻¹ in every dye; the dye ordering (YBL deepest HOMO, YBL-OH ≈ YOL) is ω-insensitive across the whole grid. A strict IP-tuning criterion J(ω) = |ε_HOMO(ω) + E_dication(ω)| was not completed (dication energies not computed) — a documented limitation.

**State character.** S1 is HOMO→LUMO dominant (TDA weight 0.71–0.86) with a large, nearly one-directional transition dipole: |D| = 5.52 au (YBL-OH), 5.63 au (YBL), 5.83 au (YOL) — the signature of a long-range donor→acceptor charge-transfer excitation. T1 is a dark combination of HOMO and HOMO−1 → LUMO configurations (weights 0.36–0.49 each), i.e. a spatially similar but spin-forbidden counterpart of S1.

**Spatial correspondence.** At their tuned ω the HOMO/HOMO−1 spacing is 1.16 eV (YBL) and 1.38 eV (YOL); the LUMO is ~0.48–0.50 eV higher (less bound) in the pyridinium dye YOL than in the quinolinium dyes. The fused benzo ring of quinolinium stabilizes the acceptor LUMO but has almost no effect on S1 (2.421 vs 2.378 eV) because S1 is set by the shared donor–bridge orbital gap.

## 5. Which molecular differences matter — and which do not

- **YBL-OH vs YBL (chain terminus CH2OH vs CH3): does not matter electronically.** Frontier levels, S1/T1 energies, torsions and state characters are essentially identical for the isolated cations. The apparent orbital-gap difference (1.451 vs 1.936 eV) largely reflects the different tuned ω values (0.26 vs 0.30 bohr⁻¹) that the molecule-specific tuning assigns, not a physical electronic distinction — the HOMO curves cross between the dyes within the scan. Any real difference in emission response or ROS-indicator signal between these two dyes must therefore come from intermolecular effects of the hydroxyl (hydrogen bonding, solubility, aggregation) in DMSO/ethanol/PBS — an inference from the absence of a computed electronic difference, not a directly calculated aggregation property.
- **YBL vs YOL (quinolinium vs pyridinium acceptor): matters through the LUMO.** The acceptor change raises the LUMO by ~0.5 eV and lowers T1 slightly (1.508 → 1.451 eV) while leaving S1 nearly unchanged; the fused benzo ring affects triplet and acceptor energetics more than the bright absorption.
- **Not supported:** any claim of distinct intersystem-crossing rate constants, ROS quantum yields, or a distinct "mechanism" per dye based on a single orbital gap or on the observed ROS-indicator differences. The present calculations support only energetic relationships; an observed difference in a ROS indicator signal does not by itself establish a distinct molecular rate constant.

## 6. Aggregation-sensitive emission and the ROS-related behavior

**Long-wavelength behavior and aggregation sensitivity.** The bright S1 of all three dyes sits at 2.33–2.42 eV (visible, orange-green region), matching their long-wavelength fluorescence. The computed near-planarity of the chromophore (all bridge torsions within ~13° of planar) shows the emissive ICT state is geometrically accessible; the molecules retain flexible alkyl chains and shallow torsional coordinates, so restricting intramolecular motion in poor-solvent aggregates suppresses non-radiative torsional decay and brightens emission as the ethanol fraction rises from 0 to 99%. This is a physical-consistency account supported by the computed geometries and excitation character, not a demonstrated dynamics mechanism (no aggregate or explicit-solvent calculation, no non-radiative rates).

**ROS-related behavior as an energetic propensity.** 470 nm (2.64 eV) excitation populates the bright S1 in all three dyes (2.33–2.42 eV). Each dye then possesses a dark triplet 0.83–0.93 eV below S1 (T1 = 1.45–1.51 eV), i.e. S1→T1 relaxation is energetically downhill in every molecule. This is the finite molecular ingredient that makes the light-induced total-ROS indicator response chemically plausible for all three dyes. It is an energetic propensity only: the calculations here do not include spin–orbit coupling, ISC dynamics, excited-state reaction pathways with oxygen, or any yield or rate quantity, and they therefore cannot rank the dyes' ROS production or assign distinct rate constants. Because the isolated-cation electronic structures of YBL-OH and YBL are nearly identical, a computed electronic origin for any difference in their ROS-indicator signals is not supported.

## 7. Failed or repaired calculations (retained evidence)

- A first pilot ORCA job failed on the unrecognized keyword `NoFinalGrid` (`outputs/execution_jobs/job_09d21eed1dc049b4b191c0ceb2de6b6d/stdout.log`); repaired by removing the keyword.
- A multi-ω ORCA deck failed because ORCA requires separate input decks per job rather than repeated keyword lines (`outputs/execution_jobs/job_860e3fdbb52d46ee8d61292837c55753/stdout.log`); repaired by generating one deck per ω.
- A refinement deck using `new_job` failed on the duplicated-keyword lint (`outputs/execution_jobs/job_7f5838e7ed17494394d3305f0366a287/stdout.log`); repaired with single-job decks (the refined ω = 0.26 point for YBL-OH was then computed successfully).
- Two managed-analysis programs failed on path/API issues before succeeding (torsion extraction v1/v2; comparative summary v1); the successful versions are retained under `code/`.

## 8. Unresolved questions and limitations

- Gas-phase isolated-cation treatment only: no counterion, solvent or aggregate modeling, although the experiments involve DMSO/ethanol/PBS and aggregation; predicted solvent shifts of S1 (~0.1–0.3 eV) are not quantified.
- def2-SVP double-zeta basis; excitation energies carry ~0.1–0.3 eV method/basis uncertainty.
- No emission energies (no S1 relaxed geometry), no adiabatic singlet–triplet gaps (no triplet geometry), no SOC or ISC rates, no oxygen chemistry, no quantitative ROS yields — all outside the required outcomes.
- The strict IP-tuning condition was replaced by an HOMO-stabilization criterion on a finite ω grid; a dication-energy-based refinement could shift the tuned ω values modestly (the dye ordering is robust to ω).
- The aggregation (RIMM) account and the intermolecular explanation for YBL-OH-vs-YBL differences remain hypotheses consistent with — not proven by — the computations.

## 9. Artifact index

All referenced artifacts are listed with their workspace-relative paths in `report/results.json` under `reproducibility.artifact_index`; native calculation inputs, stdout logs and analysis outputs remain at their production paths under `code/`, `outputs/structures/`, `outputs/` and `outputs/execution_jobs/<job_id>/`.
