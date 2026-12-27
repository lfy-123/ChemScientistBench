# Molecular account of the bisulfite, hydrogen peroxide and viscosity responses of probe P

## Direct answer

Probe P is a bromide salt of a cationic dye that couples an electron-rich
xanthene/diphenylamino donor through a conjugated vinylene linker to a
quinolinium acceptor, with an ancillary *p*-benzyl-B(pin) reporter on the
quinolinium nitrogen. All three stimuli act on this one framework, but each
perturbs a different element of it, which is why the optical responses are
distinguishable:

1. **Bisulfite (green channel).** HSO3⁻ adds nucleophilically across the
   cationic C11=C34–C35=C36 vinylene bridge. The product is a charge-balanced
   zwitterion (quinolinium +1, sulfonate −1, net 0, C55H51BN2O6S) in which the
   donor–acceptor π-conjugation is covalently saturated. Calculated main-band
   maximum moves **541 nm → 449 nm (regioisomer a) / ~400 nm (regioisomer b)**
   and the total 400–750 nm oscillator strength collapses (**1.97 → 1.00 /
   0.04**); low-lying weak dark states appear at 782–843 nm and the LUMO loses
   its quinolinium character (Mulliken weight **0.132 → 0.038**). The parent's
   dominant 541 nm absorption is therefore destroyed and the remaining
   transitions are weak, blue-shifted and fragmented — consistent with the
   green fluorescence channel.
2. **Hydrogen peroxide (orange channel).** H2O2 oxidizes aryl-B(pin) to a
   phenol whose calculated spectrum is essentially the parent's (main band
   **536 nm**, frontier character unchanged) — this is an intermediate. The
   phenoxide then drives 1,6-elimination of the self-immolative benzylic
   linker, releasing the **neutral quinoline hemicyanine (C42H32N2O)**, a clean
   donor-π-acceptor chromophore (HOMO on diphenylamino 0.53, LUMO on quinoline
   0.28) whose **main band is the bright S1 itself: 476 nm, f = 0.862** — a
   blue-shifted but intense band consistent with the orange channel.
3. **Viscosity (red channel).** No covalent chemistry is involved. The intact
   probe's optimized minimum is structurally asymmetric: the central phenyl
   (177°) and the E-vinylene linker (155°) are conjugated and planar, while the
   donor N-phenyl (**−152°**), boronate phenyl (**−151°**) and benzyl CH2
   (**−92°**) are strongly twisted. Combined with a dark low-lying S1
   (**987 nm, f = 0.30**) well separated from the bright S2 main band
   (**542 nm, f = 1.13**), this twisted intramolecular charge-transfer
   topology is the static precondition for conformationally gated
   nonradiative decay: torsional relaxation of the twisted rings in fluid
   media quenches emission, and immobilizing them (high glycerol fraction)
   restores it. The static account is computed here; the viscosity-dependent
   dynamics themselves are outside the required scope.

**How far the common explanation extends.** A single molecular framework —
donor–linker–acceptor with a boronate reporter — underlies all three
responses, and the calculated electronic relationships are systematic: main
band positions order as parent/phenol-intermediate (541/536 nm) > hemicyanine
(476 nm) > bisulfite adducts (449/~400 nm), and bright-state oscillator
strengths order 1.13/1.08/0.86 vs 0.27/0.03. The common explanation covers
these electronic relationships and relative band positions across states and
species. It does **not** extend to a common reaction mechanism: bisulfite
saturates the bridge covalently, H2O2 unmasks a shorter conjugated chromophore
by redox/elimination, and viscosity gates conformational decay without any
chemical change.

---

## Methods and parameters

| Stage | Software / backend | Method | Key settings |
|---|---|---|---|
| Species construction | RDKit (core runtime, managed analysis jobs) | graph editing of mapped SMILES | E linker preserved; Br⁻ omitted (dissociated salt); adduct = zwitterion |
| Geometry optimization | xTB 6.7.1 via `optimize_geometry` (xTB backend) | GFN2-xTB | vacuum, normal convergence; charge +1 (parent/phenol), 0 (adducts, hemicyanine), −1 (HSO3⁻); multiplicity 1 |
| Vertical excitations | PySCF 2.13.1 via `calculate_excited_states` (pyscf backend) | TDA, RKS B3LYP/def2-SVP | 30 singlet states; gas phase; per-species charge declared in `method_spec` |
| Frontier-orbital character | PySCF RKS (managed analysis job, quantum runtime) | B3LYP/def2-SVP Mulliken fragment populations | `aoslice_by_atom` partitioning; fragments from map numbers |
| Spectra / comparison | numpy analysis jobs | Gaussian envelope, FWHM 0.30 eV, 0.002 eV grid | main band = envelope max within 1.6526–3.1003 eV (750–400 nm), identical for all species |
| Torsion analysis | numpy analysis job | dihedrals in GFN2-optimized parent | see artifacts |

All calculations are managed jobs under `outputs/execution_jobs/<job_id>/` and
`outputs/execution_results/`; temperatures are not applicable (pure electronic
structure).

## Main-band comparison (the requested 400–750 nm observable)

Definition (identical for all five species): maximum of the Gaussian-broadened
(FWHM 0.30 eV) envelope of TDA vertical excitations restricted to 400–750 nm;
30 states per species reach 3.9–4.9 eV, so coverage through the 400 nm
boundary is complete; all low-energy weak states are retained.

| Species | Main band (eV / nm) | Brightest in-window state (nm, f) | Total window f | S1 (eV / nm, f) |
|---|---|---|---|---|
| P_parent | 2.290 / 541 | 542, 1.126 | 1.965 | 1.256 / 987, 0.300 |
| P_hso3_a | 2.762 / 449 | 661, 0.268 | 1.002 | 1.586 / 782, 0.213 |
| P_hso3_b | 3.100 / ~400 | 685, 0.032 | 0.035 | 1.470 / 843, 0.137 |
| P_h2o2_phenol | 2.312 / 536 | 537, 1.081 | 2.075 | 1.262 / 983, 0.298 |
| P_h2o2_dye | 2.606 / 476 | 477, 0.862 | 1.165 | 2.600 / 477, 0.862 |

Note that S1 is **not** the main band in the parent, the phenol intermediate,
or the bisulfite adducts (dark low-lying charge-transfer states at 782–987 nm);
only in the hemicyanine is S1 itself the bright main band.

## Spatial electronic character (frontier-orbital Mulliken fragment weights)

| Species | HOMO location (weights) | LUMO location (weights) | HOMO–LUMO gap |
|---|---|---|---|
| P_parent | xanthene 0.60, diphenylamino 0.37 | diphenylamino 0.58, quinoline 0.13, B(pin) 0.12 | 1.42 eV |
| P_hso3_a | diphenylamino 0.45, xanthene 0.26, sulfonate 0.07 | diphenylamino 0.53, benzyl-B(pin) 0.25, quinoline 0.04 | 1.64 eV |
| P_hso3_b | same as a | same as a | 1.78 eV |
| P_h2o2_phenol | xanthene 0.61, diphenylamino 0.36 | diphenylamino 0.58, quinoline 0.14, phenol ring 0.12 | 1.43 eV |
| P_h2o2_dye | diphenylamino 0.53, xanthene 0.27 | quinoline 0.28, diphenylamino 0.50 | 2.78 eV |

Reading: the parent and the phenol intermediate share the same mixed
donor–acceptor manifold (hence nearly identical spectra); saturating the
linker with bisulfite relocates acceptor character away from the quinolinium
ring and fragments the band structure; N-dealkylation restores a textbook
D-π-A pair on a shorter conjugated core with a bright S1.

## Reaction stoichiometry and arithmetic

- Bisulfite: `[P]⁺ + HSO3⁻ → P_hso3_a/b (net 0)`.
  Regioisomer electronic-energy difference (identical composition, GFN2-xTB
  vacuum): ΔE = E(a) − E(b) = (−178.649009) − (−178.655947) Ha = +0.006939 Ha
  = **+4.35 kcal/mol** (isomer b, sulfonate at C35, lower). Both regioisomers
  share the blue-shifted, weakened spectral signature.
- H2O2: `[P]⁺ + H2O2 → [P-phenol]⁺` (B(pin) → OH, C49H39N2O2⁺) `→ P_dye(0) +
  benzyl/benzoquinone-methide-type fragment + H⁺` (charge bookkeeping: the
  released dye is neutral after N-dealkylation).
- Viscosity: no stoichiometric change; the response is conformational.

## Important intermediate results

- GFN2-xTB converged optimization energies (Ha): parent −162.318318, HSO3⁻
  −16.180316, adduct a −178.649009, adduct b −178.655947, phenol −138.453093,
  hemicyanine −116.170853. All gnorm < 7×10⁻⁴.
- Parent torsions (deg): N-phenyl −151.9, central phenyl −177.1, linker
  155.2 (E retained; C34=C35 = 1.458 Å in parent), boronate phenyl −151.1,
  benzyl −92.1; donor–acceptor end-to-end C15…C35 = 17.31 Å.
- Adduct structural consequence: C34=C35 becomes a 1.46 Å single bond bearing
  S(=O)2O⁻ and the bisulfite H, breaking the conjugated bridge.

## Assumptions

- Br⁻ is a spectator counterion; the dye was computed as a bare ion (or
  neutral zwitterion/product) in vacuum (dissociated-salt approximation).
- PBS/DMSO and PBS/glycerol solvent environments were not modeled explicitly
  or with a continuum; relative band orderings, not absolute wavelengths, are
  the supported claims.
- The bisulfite product is the direct anti/syn addition zwitterion across the
  activated C=C; regioselectivity was bracketed by computing both regioisomers.
- The H2O2 sequence (B(pin) → phenol → phenoxide-triggered 1,6-elimination) is
  the standard self-immolative design; endpoints were computed, kinetics were not.

## Limitations

- Gas-phase TDA/B3LYP/def2-SVP at GFN2 geometries; B3LYP tends to
  underestimate CT excitation energies of extended dyes, so S1 values below
  ~1.6 eV may be biased low. The envelope definition is identical across
  species, keeping comparisons internally consistent.
- Excited-state character assigned from transition dipoles, energies and
  frontier-orbital fragment populations; NTOs were not computed.
- No transition-state searches, vibrational analyses, excited-state surfaces,
  trajectories, fluorescence yields, electron-transfer rates or viscosity-law
  parameters (excluded by scope).
- Two bisulfite-adduct TDA jobs ran ~4.4 h each on 16 cores (the longest
  calculations of this study); all completed converged.

## Resource use

Managed jobs: 6 GFN2-xTB optimizations, 5 TDA excited-state jobs (16 cores,
48–64 GB each; 2.5–4.5 h each for the larger species), 5 calculate_orbitals
jobs, and 9 managed analysis programs (RDKit construction, spectrum
comparison, frontier populations, torsion analysis, energy bookkeeping).
Full provenance is in `outputs/execution_jobs/<job_id>/` and
`outputs/execution_results/`; artifact list in `report/results.json`
(`reproducibility.artifact_index`).
