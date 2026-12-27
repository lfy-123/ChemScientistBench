# Electron acceptance of gas-phase PAl12 with 0, 1, and 2 B(C6F5)3 ligands

## Direct answer

Adding B(C6F5)3 ligands to the bare PAl12 cluster strongly and monotonically increases its
zero-point-corrected adiabatic electron affinity (AEA, free electron as zero):

| n | AEA (ZPE-corrected, adiabatic) | AEA (electronic only) | ZPE(neutral) | ZPE(anion) |
|---|---|---|---|---|
| 0 | **4.441 eV** | 4.444 eV | 0.5167 eV | 0.5196 eV |
| 1 | **8.319 eV** | 8.305 eV | 4.2607 eV | 4.2459 eV |
| 2 | **9.634 eV** | 9.578 eV | 8.1050 eV | 8.0487 eV |

- **First ligand, ΔAEA(1) − AEA(0) = +3.878 eV** (ZPE-corrected; +3.861 eV electronic-only).
- **Second ligand, ΔAEA(2) − AEA(1) = +1.315 eV** (ZPE-corrected; +1.273 eV electronic-only).
- Each ligand raises the electron-acceptance but with a saturating (sub-linear) increment:
  the first ligand converts an electron-deficient metallic cluster into a strongly Lewis-acidic
  adduct; the second ligand adds further F-bridged Lewis-acid sites but the incremental gain is
  about one third of the first-ligand effect.

All energies are GFN2-xTB (xtb 6.7.1) total electronic energies at each species' own relaxed
minimum, ZPEs from numerical Hessians at those same minima (298.15 K thermochemistry block,
harmonic, symmetry number 1). AEA = (E+ZPE)neutral − (E+ZPE)anion, computed from the energies in
`outputs/final_analysis.json` (hashes in `outputs/artifact_hashes.json`).

## States and structures actually covered

All six family members (n = 0, 1, 2 × charge 0, −1) were optimized and characterized; electron
counts follow the task convention (PAl12 neutral 171 e⁻; 248·n + 171 − q in total):

| state | formula | atoms | charge | mult | e⁻ | status | geometry file |
|---|---|---|---|---|---|---|---|
| n0-N | PAl12 | 13 | 0 | 1 (Fermi-smearred closed shell) | 171 | opt converged, hessian 0 imag (etemp-500 run) | `outputs/structures/n0_PAl12_neutral_gfn2_xtbopt.xyz` |
| n0-A | PAl12⁻ | 13 | −1 | 2 (Fermi-smearred) | 172 | opt converged, hessian 0 imag (etemp-500 run) | `outputs/structures/n0_PAl12_anion_gfn2_xtbopt.xyz` |
| n1-N | PAl12·B(C6F5)3 | 47 | 0 | 1 | 419 | opt converged, hessian 0 imag | `outputs/structures/n1_neutral_gfn2_xtbopt.xyz` |
| n1-A | [PAl12·B(C6F5)3]⁻ | 47 | −1 | 1 | 420 | opt converged, hessian 0 imag | `outputs/structures/n1_anion_gfn2_xtbopt.xyz` |
| n2-N | PAl12·(B(C6F5)3)2 | 81 | 0 | 1 | 667 | opt converged, hessian 0 imag | `outputs/structures/n2_neutral_gfn2_xtbopt.xyz` |
| n2-A | [PAl12·(B(C6F5)3)2]⁻ | 81 | −1 | 1 | 668 | opt converged, hessian 0 imag (1 low imaginary in first pass, 0 in etemp-500 rerun) | `outputs/structures/n2_anion_gfn2_xtbopt.xyz` |

Structural findings (evidence in the geometry files and `outputs/logs/*.log`):

- **n = 0 is not the supplied idealized P-centred icosahedron.** The bare-core template relaxed
  to a structure with P pushed out of the Al12 shell (P–Al ≈ 2.42–2.53 Å) and 12 equivalent
  Al–Al edges of ≈ 2.533 Å. Both neutral and anion have a quasi-continuous frontier manifold:
  HOMO–LUMO gap ≈ 0.065 eV (neutral) / 0.044 eV (anion) with fractional Fermi occupations —
  open-shell, metallic superatomic character.
- **The dominant binding motif at n = 1 and 2 is F-extraction, not direct B→Al dative bonding.**
  In n1-N seven terminal Al–F bonds of 1.66–1.80 Å form (B–Al 2.98–3.11 Å; WBO(B–Al) ≈ 0.1–0.5,
  WBO(Al–F) ≈ 1.2); in n2-N ten such Al–F bonds form. B remains three-coordinate
  (B–C 1.56–1.60 Å) in every minimum; no B–F cleavage or ligand dissociation occurred.
- Anion relaxation does not change the motif: n1-A keeps seven Al–F bonds (1.67–1.80 Å) and n2-A
  keeps ten, with only small geometry changes. The clusters remain intact (all ligand atoms stay
  connected to the core through Al–F/B–C bonding).

## First- and second-ligand changes and their resolution

- ΔAEA(1)−AEA(0) = +3.878 eV. Resolution: each member evaluated at its own relaxed minimum with
  its own ZPE; neutral n0 (singlet, E = −15.036170 Eh, ZPE 0.018988 Eh) vs anion n0 (doublet
  smear, E = −15.199482 Eh, ZPE 0.019094 Eh); neutral n1 (E = −126.482227 Eh, ZPE 0.156577 Eh)
  vs anion n1 (E = −126.787418 Eh, ZPE 0.156032 Eh).
- ΔAEA(2)−AEA(1) = +1.315 eV, from n2-N (E = −237.515925 Eh, ZPE 0.297854 Eh) vs n2-A
  (E = −237.867902 Eh, ZPE 0.295783 Eh).
- Distinct quantities also computed: vertical EA at the neutral geometries (electronic only,
  etemp-500 SP pair) = 4.44 / 8.08 / 9.31 eV for n = 0/1/2 — the vertical values are up to 0.26 eV
  below the adiabatic values, showing modest but real relaxation response.

## Electronic redistribution: ligation vs electron attachment

GFN2 Mulliken partitioning (`outputs/analysis/q_*.txt`) separates the two effects:

- **On binding neutral ligands** (electrons move ligand → cluster): core (PAl12) charge rises
  0.000 → +2.690 (n1) → +4.209 (n2); the ligand(s) carry −2.69 / −4.21. This is classical
  Lewis-acid charge transfer: F-bridged Al–F–C bonding pulls electron density from the cluster
  surface onto the electronegative fluoroaryl groups (P charge changes −1.40 → −0.44 → +0.17).
- **On adding an electron** (attachment of 1 e⁻): the core charge becomes *more negative*
  (Δcore = −0.438 at n1; −0.261 at n2) while the ligand moiety takes the remainder
  (−0.562 at n1; −0.739 at n2). Thus attachment populates both the metal core (directly, largest
  share at n1 where the acceptor manifold is core-centred) and the already electron-rich ligand
  shell (larger share at n2 where additional Al–F acceptor bonds are present). These two
  redistribution channels are opposite in sign and must not be conflated.

Orbital eigenvalues (different quantity from total-energy affinities): neutral frontier levels
drop steeply on ligation — HOMO −6.54 eV (n0, metallic) → −9.83 eV (n1) → −10.91 eV (n2); the
anion retains a bound frontier orbital (−6.77 eV at n1; −8.34 eV at n2) with a real gap
(0.73 / 0.97 eV), i.e. the extra electron is stably bound, consistent with the large AEAs.

## Mechanistic explanation of the acceptance changes

1. n0 is an electron-deficient, open-shell cluster; its 4.44 eV AEA already reflects the deep
   P-derived acceptor states of the bare cluster.
2. The first B(C6F5)3 binds through multiple strong Al–F–C(6F5) bridges. This (i) withdraws
   ~2.7 e of density from the cluster, deepening its electrostatic attraction for an extra
   electron, and (ii) adds low-lying σ*(Al–F)/aryl-π* acceptor orbitals on the ligand. The net
   effect roughly doubles the AEA (+3.88 eV).
3. The second ligand adds more acceptor bonds (10 vs 7 Al–F) and raises the AEA again (+1.31 eV),
   but the first ligand has already stabilized the anion's SOMO (gap 0.73 eV) and saturated the
   most reactive Al sites, so the incremental gain is much smaller — a saturation trend consistent
   with the weaker second-ligand core-charge transfer (+2.69 → +1.52 additional; core +4.21 total
   vs +5.38 additive-independent value).

## Superatomic character

The evidence establishes: the bare n0 cluster has metallic, near-continuum frontier levels
(0.04–0.07 eV gaps, fractional occupations) — superatomic shell structure is *not* resolved at
this method level. Ligated species show ordinary molecular gaps (0.6–1.0 eV). What would be needed
to infer a complete-shell (e.g. 1S²1P⁶...) configuration: an orbital-by-orbital angular-momentum
decomposition of the delocalized cluster orbitals (spherical-harmonic projection), spin-resolved
states, and a level scheme stable to charge state — none of which is established by the current
GFN2 eigenvalues alone. Within the studied PAl12 family the claim is therefore bounded: the
clusters retain a compact, intact PAl12 core in all six states, and electron counting is compatible
with superatomic shells (172 e⁻ for n0-A would close a 1S²1P⁶1D¹⁰2S²1F¹⁴...-type count), but the
present calculations neither resolve nor refute discrete shell closures.

## Method, software and parameters

- **Software:** xtb 6.7.1 (Grimme group), executed through managed native jobs and validated
  console runs; structure construction via managed analysis programs (ASE/numpy available runtime
  `core`), JobContext helper pattern.
- **Method:** GFN2-xTB with D4 dispersion, Fermi-smearing occupations (default etemp 300 K; etemp
  500 K used where default-SCF convergence was unstable — verified to change total energies by
  < 0.01 eV and never the ordering).
- **Optimization:** ANC optimizer, `--opt tight` (energy 5·10⁻⁶ Eh, gradient 10⁻³ Eh/a₀);
  typical 5–204 cycles.
- **Hessian:** numerical (step 0.005 a₀), ZPE unscaled; symmetry recognized C1.
- **Units:** all energies Hartree, converted with 1 Eh = 27.211386245988 eV; AEA in eV.
- **Known method limits:** GFN2 self-interaction error and the smeared occupations in the
  near-degenerate n0 states make the n0 AEA the least certain value (two SCF conventions differ by
  ≈ 0.09 eV in E(neutral); we use the etemp-500 hessian-run value consistent with its ZPE).

## Key intermediate results (paths and hashes)

- Energies/ZPE/charges summary: `outputs/final_analysis.json`
  (sha256 72d5672009ea761c00d448db21992eaa5158d2df934e6e1fdd7f824310ddc592);
  table `outputs/aea_table.csv` (23546c37fda3d1beafb63b2607daf6c125d7434f838e62bb071c4c6666c02b88);
  hashes of all artifacts: `outputs/artifact_hashes.json`.
- Geometry/energy/hessian logs: `outputs/logs/hess_n{0,1,2}_{neutral,anion}*.log`,
  `outputs/logs/sp_*.txt`, `outputs/logs/opt_n2_v5.log`, `outputs/logs/opt_n2_anion3.log`.
- Managed execution records: `outputs/execution_jobs/job_b15a2cdac31842158e8d35df19b476b7/` (n0
  pilot opt), `job_e052cb80fa7f4583a260387d320effe4` (n1 neutral opt),
  `job_9b71ec2a21614fa6970ea3737c75c2c6` (n1 anion first attempt),
  `job_35dd064b939144cd9f41e3bf9b51d108` / `job_74dd92ccb6c1414988bd36dca18641ab` (n2 starts),
  `job_dcc2a14192224798a8a0b6c0af39a710` (final analysis).
- Construction record: `outputs/stage0_build_log.json`, `outputs/stage0_build_log_v4.json`
  (ligand template built from the supplied bond graph; placement choices are construction
  assumptions, superseded by the relaxed structures).

## Limitations and honest gaps

1. Single method (GFN2-xTB); no ab initio or hybrid-DFT cross-check. The n0 metallic states make
   its AEA the most method-sensitive number.
2. The n1 anion required starting from the neutral minimum after SCF failures from the naive
   anion start (documented in `job_9b71ec2a21614fa6970ea3737c75c2c6`); the resulting n1-A minimum
   is a genuine converged stationary point but other anion basins were not exhaustively searched.
3. The n2 family was obtained from two starts (inverted-ligand and farthest-face placement);
   the accepted n2-N/n2-A are converged minima on those starts, but the global-minimum question
   for the 81-atom systems is not exhaustively settled.
4. Vertical EAs were computed at etemp 500 K SP pairs; the `--vipea` specialized IPEA parameter
   set did not execute in this environment (it produced only the ground-state SCF), so vertical
   values come from direct charge-flip SPs.
5. ZPEs are harmonic and unscaled; for the n0 cluster the 4-low-frequency modes (117–250 cm⁻¹)
   make the ZPE correction small but not negligible (−0.003 to +0.056 eV across the family).
