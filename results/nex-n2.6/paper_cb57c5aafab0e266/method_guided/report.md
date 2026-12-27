# Probe P: one charge-transfer band, three stimuli

## Direct answer

Probe P (the bromide salt of a singly charged, N-benzylated 4-substituted quinolinium dye: a xanthene-like core bearing a p-(diphenylamino)phenyl donor, an E-vinyl linker to the quinolinium acceptor, and an N-benzyl-p-boronate group) responds to bisulfite, peroxide and viscosity through **one common electronic feature: the donor(xanthene/diphenylamino) → quinolinium intramolecular charge-transfer (ICT) band at 535 nm (f = 1.67) in the parent**, whose energy and intensity are set by the π-conjugation that runs through the vinyl linker.

- **Bisulfite (green response).** HSO₃⁻ adds across the E-vinyl linker. The optimized adducts have a single C34–C35 bond (1.553–1.563 Å vs 1.383 Å in the parent), i.e. the conjugation path is chemically severed. The bright 535 nm band collapses (f 1.67 → 0.03–0.12) and blue-shifts to ~440 nm; the surviving S1 is nearly pure xanthene/donor → quinolinium charge transfer (particle 92–93 % on the quinolinium). The large blue shift of the emissive state relative to the parent accounts for the green fluorescence. The regioisomer with the sulfonate on C34 (BSA_B) is lower than BSA_A by 18.6 kJ/mol.
- **Peroxide (orange response).** Oxidizing the boronate to a phenol (PHE) or phenoxide (PHEO) leaves the conjugated scaffold intact: PHE keeps a bright parent-like ICT band at 542.1 nm (f = 0.97), and PHEO shows a 523.5 nm envelope that combines the parent-like ICT state (517.4 nm, f = 1.26) with a new 551.3 nm phenoxide → chromophore CT state (S1; hole 86 % on the phenoxide). The band system stays in the orange region. (The neutral N-debenzylated chromophore QNL would instead absorb at 440 nm, so full N-benzyl loss is not needed to explain the orange color.)
- **Viscosity (red response).** Ground-state torsional scans identify the core–vinyl torsion (C8–C11–C34–C35) as the stiff, spectroscopically decisive coordinate: the relaxed parent is planar there (−177.6°), 135° costs 27.0 kJ/mol and blue-shifts the band to 525 nm, and 90° costs 67.6 kJ/mol and quenches it (S1 466 nm, f = 0.023). The donor torsion is much softer (90° costs 17.7 kJ/mol) and the band stays bright. In viscous PBS–glycerol media, suppression of this torsional relaxation locks the planar, conjugated, red-most and brightest form.

**How far does the common explanation go?** Bisulfite and viscosity act on the *same* structural coordinate — saturation vs twisting of the vinyl-conjugation pathway; the 90°-twisted scan reproduces the bisulfite "conjugation-off" spectroscopic limit. Peroxide acts one bond away (boronate → phenol/phenoxide on the N-benzyl arm) but its spectral effect still channels through the same ICT band. The three colors are therefore three positions along one coordinate: conjugation-off (green/blue-shifted), oxidized-but-conjugated (orange), and locked-planar (red-most).

## Methods and parameters

- **Structures.** RDKit ETKDG+UFF from the mapped SMILES (`data/molecules.json`, Br⁻ counterion retained in the salt, dissociated in the isolated-dye calculations); xtb GFN2-xTB/ALPB(water) pre-optimization; ORCA 6.1.1 B3LYP-D3(BJ)/def2-SVP CPCM(water) TightSCF RIJCOSX optimization.
- **Charge/spin declaration (all singlets, uhf 0):** P_parent +1, BSA_A 0, BSA_B 0, PHE +1, PHEO 0, QNL 0, QM 0.
- **Excited states.** TD-CAM-B3LYP/def2-SVP CPCM(water), TDA, nroots 60, maxdim 3, PrintLevel 3 (full amplitudes), vertical excitations at the B3LYP-D3(BJ) geometries.
- **Torsion scans.** Relaxed constrained optimizations of the parent cation at 180/135/90° for the donor torsion C3–C4–C15–C16 (0-based indices 2-3-4-5) and the core–vinyl torsion C8–C11–C34–C35 (indices 26-27-28-29), using ORCA constraints `{D i j k l value C}`; achieved dihedrals verified (magnitudes match the targets; ± signs are mirror-image conformers). TD at each constrained geometry.
- **Analysis (single declared pipeline, `code/analyze_td.py`).** Main band = maximum of a Gaussian-broadened envelope (σ = 0.15 eV) within 400–750 nm, with contributing states within 0.30 eV; weak low states retained. State character = amplitude-weighted Mulliken hole/particle populations per fragment plus NTO (SVD) fragment distributions, from orca_2json MO coefficients, overlap matrix and AO labels. Fragments cover every non-hydrogen atom of every species (hard-asserted); the phenol/phenoxide oxygen, which carries no atom map, is included by atom index 39.

## Intermediate results

Main band (400–750 nm envelope, σ = 0.15 eV):

| species (charge) | λ_max / nm | E / eV | f (leading state) | leading state |
|---|---|---|---|---|
| P_parent (+1) | 534.9 | 2.318 | 1.667 | S1 (HOMO→LUMO) |
| BSA_A (0) | 439.7 | 2.820 | 0.117 | S1 |
| BSA_B (0) | 442.5 | 2.802 | 0.027 | S1 |
| PHE (+1) | 542.1 | 2.287 | 0.966 | S1 |
| PHEO (0) | 523.5 | 2.369 | 1.259 | S2 (S1 = 551.3 nm, f = 0.391) |
| QNL (0) | 440.4 | 2.815 | 1.475 | S1 |
| scanA180 / A135 / A90 | 541.7 / 527.1 / 511.5 | 2.289 / 2.352 / 2.424 | 1.65 / 1.70 / 1.76 | S1 |
| scanB180 / B135 | 535.1 / 525.4 | 2.317 / 2.360 | 1.67 / 1.35 | S1 |
| scanB90 | (S1 466.5; envelope peak at window edge from the UV tail) | 2.658 | 0.023 | S1, dark CT |

State character (amplitude-weighted hole → particle):

- Parent S1: hole xanthene 0.38 + donor 0.41 + vinyl 0.10 + quinolinium 0.10 → particle quinolinium 0.48 + xanthene 0.33 + vinyl 0.16 (delocalized ICT along the full conjugated path).
- BSA_A/BSA_B S1: hole xanthene 0.49–0.56 + donor 0.40–0.46 → particle 92–93 % quinolinium (localized CT, weak).
- PHE S1: essentially the parent character (particle 49 % quinolinium, 32 % xanthene, 16 % vinyl).
- PHEO S1: hole 86 % on the phenoxide → particle 48 % quinolinium + 32 % xanthene (new CT channel); S2 = parent-like ICT.
- scanA90 S1: donor electronically decoupled (hole < 0.5 % on donor; xanthene 0.60) → particle 50 % quinolinium, still bright.
- scanB90 S1: particle 82 % quinolinium, f = 0.023 (conjugation-off limit).

Ground-state scan energies above the relaxed parent: A180 +2.63, A135 +2.54, A90 +17.67; B180 +0.13, B135 +27.00, B90 +67.65 kJ/mol.

## Artifact paths

- Structures and manifest: `outputs/structures/build_manifest.json`, `outputs/structures/<species>_opt.xyz` (P_parent, BSA_A, BSA_B, PHE, PHEO, QNL, QM), `outputs/structures/P_parent_scan{A,B}{180,135,90}_opt.xyz`
- Summaries: `outputs/analysis/opt_summary.json`, `outputs/analysis/opt_summary_bsa_a.json`, `outputs/analysis/scan_summary.json`, `outputs/analysis/scan_summary_b.json`
- Unified TD analysis: `outputs/analysis/spectra_all.json`, `outputs/analysis/ct_analysis_all.json`, `outputs/analysis/spectra_table.csv`
- Raw TD logs: `outputs/analysis/logs/<target>_td.log` (12 targets); ORCA decks: `code/orca/*.inp`; analysis programs: `code/build_structures.py`, `code/analyze_td.py`, `code/parse_opt_geometries.py`, `code/parse_scan_geometries.py`; fragment definitions: `code/fragments_all.json`

Full index in `report/results.json` → `reproducibility.artifact_index`.

## Assumptions and limitations

- TDA-TD-CAM-B3LYP/def2-SVP with implicit CPCM water; no diffuse functions (CT energies carry ~0.1–0.3 eV uncertainty). Trends within the series are the reliable output.
- Emission colors are rationalized from absorption shifts and state character; no excited-state optimizations or radiative/non-radiative rates were computed.
- Bisulfite: two regioisomeric net-neutral adducts; acid–base equilibria, explicit ion pairing and kinetics not modeled.
- Peroxide: endpoint models (phenol, phenoxide, N-debenzylated quinoline, quinone methide) with charge bookkeeping PHE(+1) → QNL(0) + QM(0) + H⁺(+1); no reaction paths.
- Viscosity: ground-state torsional evidence only, as prescribed by the computational route (no transition states, frequencies, or excited-state surfaces).
- The main band depends mildly on the declared σ = 0.15 eV broadening; for scanB90 the visible envelope is tail-dominated, so its S1 is reported separately.
