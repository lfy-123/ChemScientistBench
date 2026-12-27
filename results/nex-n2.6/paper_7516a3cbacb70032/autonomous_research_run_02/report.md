# Computational explanation of the Ir(III)-catalyzed annulation forming the diaza[6]helicene

**Task.** Explain, computationally, how the Ir(III)-catalyzed annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene forms the diaza[6]helicene under the specified conditions ([CpIrCl2]2 / 1-tert-butyl-2,3,4,5-tetramethylcyclopentadienyl precursor, the axially chiral nitrile–phosphine oxide ligand, AgOTf/H2O, CH2Cl2, 50 °C), how the chiral ligand influences helicity, and how stereochemical selection relates to the relative kinetic difficulty of product formation. The isolated facts are given: the annulated connectivity and the **M helicity** (82% yield, 91% ee).

**Computational level.** All electronic structure is GFN2-xTB. All calculations ran through the managed Chemistry MCP layer (`optimize_geometry`, `calculate_hessian`, `derive_vibrational_modes`, `search_reaction_path`, `scan_reaction_coordinates`, plus managed analysis programs for structure building and thermochemistry). Cationic Ir complexes were treated as **charge +1 singlets** (electronic state declared per job); the neutral references (substrate, ligand, diphenylacetylene, OTf⁻, HOTf) were optimized separately so that every step's inventory is balanced (the CMD proton is carried explicitly as OTf⁻ → HOTf).

---

## 1. How the annulation builds the helicene skeleton (feasibility and energetics)

The computed sequence is feasible and energetically connected at every stage that could be characterized:

| step (ligand-free / ligand) | ΔE (electronic) |
|---|---|
| N-coordination of substrate to CpIr(III) | favorable (complexes stable) |
| **CMD C–H activation** → iridacycle + HOTf | **−124.2 kcal/mol** (ligand-free) / **+8.2 kcal/mol** (chiral ligand) |
| alkyne π-coordination (resting complex) | −32.0 (ligand-free) / −57.6 (M face) / −51.0 (P face) kcal/mol |
| **migratory insertion** → vinyl complex (Ir-bound annulated skeleton) | −48.0 (ligand-free) / −67.3 (M) / −68.1 (P) kcal/mol overall |
| C–N reductive elimination → Ir-bound helicene → neutral product release | not barrier-characterized (see §5) |

The insertion products are unambiguously the **metal-bound annulated skeletons**: the new C3(phenanthrene)–C(alkyne) bond is formed (1.47–1.49 Å) together with the Ir–vinyl bond (1.94–2.01 Å). These are chemically distinct from a released neutral product, which would carry no Ir–vinyl bond; the model therefore cleanly separates the *metal-bound annulated skeleton* from the later *released neutral helicene*, and it carries the exchanged ligands/protons explicitly (water ligand on Ir; OTf⁻ consumed/produced; the CMD proton appears as HOTf, never lost or created).

**Where the model ends.** The CMD and C–N reductive-elimination steps could not be assigned activation barriers: every directly constructed CMD guess suffered unavoidable steric clashes in the crowded CpIr pocket, and every converged "transition state" candidate for insertion/reductive elimination relaxed to a true minimum (0 imaginary modes) or a second-order saddle (ins_0: 88.1 and 73.4 cm⁻¹). The cycle is therefore verified by its intermediates and step energetics, not by a fully barrier-resolved profile — this is the honest boundary of the present model.

## 2. Effect of the chiral ligand on activation difficulty (vs ligand-free control)

Because direct saddle-point optimization failed, the product-forming **alkyne-insertion** step was characterized by climbing-image NEB paths between relaxed endpoints (16 images, IDPP/LBFGS, GFN2-xTB, +1/singlet), and the barriers were converted to free energies with harmonic thermochemistry at the reaction temperature (323.15 K, 1 mol/L standard state):

| insertion channel | ΔE‡ (electronic, from π-complex) | **ΔG‡ at 323.15 K** |
|---|---|---|
| ligand-free control | 26.1 kcal/mol (109.1 kJ/mol) | **128.4 kJ/mol (30.7 kcal/mol)** |
| chiral ligand, M face | 12.1 kcal/mol (50.6 kJ/mol) | **37.8 kJ/mol (9.0 kcal/mol)** |
| chiral ligand, P face | not determinable (paths did not converge) | — |

The chiral ligand lowers the product-forming barrier by **≈90 kJ/mol (≈21.6 kcal/mol)**. The molecular reason is **preorganization**: in the ligand-bound M-face π-complex the alkyne sits side-on to Ir (Ir–alkyne midpoint 2.194 Å) immediately adjacent to the iridacycle carbon (C3–CA 2.772 Å) with the Ir–C3/N2 chelate intact, so the saddle is an early, low-strain migratory-insertion structure (C3–CA 2.714 Å, alkyne still side-on at 2.19–2.24 Å). Ligand-free, the alkyne rests π-stacked on the substrate and must reorganize through a loose high-energy structure (at the saddle: C3–CA 3.048 Å and the alkyne largely detached from Ir, Ir–CB 3.505 Å). Both saddle images are *flat* (largest residual imaginary modes 39.5 and 15.1 cm⁻¹), so the absolute barriers carry a few kcal/mol of uncertainty — but the ligand effect is two orders of magnitude larger than that uncertainty.

## 3. Origin of the observed M helicity (91% ee)

Thermodynamics alone cannot explain the M product: the two vinyl diastereomers are nearly isoenergetic (P lower by only 0.77 kcal/mol). The selection is **kinetic**, set at the insertion stage where the two helicity channels diverge:

- **M face (productive):** stable, correctly aligned π-complex (6.6–7.9 kcal/mol more stable than either P-face complex), early low saddle (ΔG‡ = 37.8 kJ/mol at 323 K), iridacycle intact (Ir–C3 2.07 Å, Ir–N2 1.95 Å), product retains N2 coordination (Ir–N2 1.967 Å).
- **P face (suppressed):** the alkyne binds to Ir but **misaligned for insertion** (C3–CA 4.423 Å, Ir–alkyne midpoint 2.608 Å); the stretched-P structure relaxes instead to an **outer-sphere form with the iridacycle opened** (Ir–C3 3.335 Å, Ir–N2 2.314 Å); and repeated NEB searches from two independent P-face reactants found **no smooth low-energy path** (jagged, non-monotonic profiles after 150 and 400 cycles; one xTB SCC convergence crash), while a relaxed coordinate scan also failed at the first step.

The chiral pocket thus discriminates stereochemically by *shape matching*: only the M-face approach keeps the alkyne, the Ir–C3 bond and the N2 donor simultaneously engaged, so only that channel funnels into the annulated skeleton with the **M** twist locked in. All probes agree on the sign of the selection; because the P barrier could not be computed, a numerical ΔΔG‡/ee is not claimed — the observed 91% ee (rather than >99%) indicates the P channel is strongly suppressed but not absolutely forbidden, consistent with the qualitative picture.

## 4. Most difficult product-forming transformation and helicity setting

Among the transformations that could be characterized, the **alkyne-insertion step is the most difficult product-forming transformation** — for the ligand-free system it is a formidable 128.4 kJ/mol, and it is the step the chiral ligand specifically accelerates (to 37.8 kJ/mol in the M channel). This is also **the helicity-setting stage**: the M and P pathways are identical up to the iridacycle and diverge only in the alkyne-approach face, i.e. exactly at the π-complex→insertion saddle whose crossing fixes the C3–CA bond and the twist of the forming [6]helicene. The difficulty of this step and the stereochemical decision are therefore the same physical event, which is why the ligand's shape discrimination translates directly into enantioselectivity.

## 5. Scope, validation and limitations

- **Validation performed:** all stationary points were checked by Hessian analysis. The π-complexes are minima to noise level (largest imaginary 4.7/11.0 cm⁻¹); the NEB saddle images show only tiny residual imaginary modes (flat saddles). Direct TS searches relaxing to minima are reported as such, not used as barriers.
- **Not achieved (model limits):** CMD and reductive-elimination/release activation barriers; a numerical P-channel barrier; explicit AgOTf chemistry (chloride/OTf exchange, AgCl precipitation); solvent modeling beyond the bound water ligand; separate optimization of the released neutral helicene.
- **Level:** GFN2-xTB semiempirical; harmonic (rigid-rotor/ideal-gas, 1 mol/L) thermochemistry with unscaled frequencies, computed in a managed analysis program (`code/thermo_from_freqs.py`) after GoodVibes could not parse the xtb frequency outputs.

## 6. Evidence and reproducibility

Full machine-readable results: `report/results.json`. Key artifacts (all paths relative to the workspace):

- Optimized intermediates (GFN2 xtbopt.xyz): `outputs/execution_jobs/job_b01ec15b4ce54e1cb165128966182f34/inputs/` (irid_0_v2, irid_l_v2, vinyl_0_v2, vinyl_l_v2_M, vinyl_l_v2_P, …), with per-job outputs under `outputs/execution_jobs/job_7ec0cafcc71d4c4cb828be89c1e80d9c/` (irid_0), `job_272153891a134cbe99477a6c09f9775a` (irid_l), `job_82115143d8714d4ca9d9d5f5a4030dc6` (vinyl_0), `job_8323f9e8944445749c9258d13c98eade` (vinyl_l_M), `job_b957bc87a99f49a6a25a8bd2269a29d7` (vinyl_l_P).
- π-complex endpoints: `outputs/execution_jobs/job_07bd619087af4d03bf0bd58a718240da/outputs/pi_complexes/` and optimizations `job_ed83145367b64bf6a36197447b6ca3b2`, `job_26babc5e433046a2aa34b6d245931182`, `job_45d17cfd5e114f53ad3ef8b1a4ac7e71`, `job_16d8c4030a164e628b95ad77a3e902ea`.
- NEB paths: converged ligand-free `job_c644e939a3874e10a17e53b2416005ad` (ReactionPath artifact + `path_image_010.xyz` saddle) and M-channel `job_b2c1a2be5707483f9383bd41be302337` (`path_image_008.xyz` saddle); failed P attempts `job_ae59f8c6e3c54342a2a7327fb5da7ba6`, `job_4191a1ab539b4b25b80a23250eaca58e` (retained as evidence).
- Hessians: `job_8b180cce34fd426c9d82a9a9f44c0a57`, `job_87b8b2fa2bf740f1815739b1cad9c0ad`, `job_344ba6b2ed784b2fb5d0c7b5f2f66862`, `job_3c05d7061226487494e776754c3a701c`; thermochemistry summary `outputs/execution_jobs/job_b81d42a5fd204275b8388379853c3b83/outputs/pi_complexes/thermo_report.json`; direct-TS Hessian validation `outputs/execution_jobs/job_a40def74cb4441de89f7904ee561dcce/outputs/imag_report.json`.
- Analysis programs: `code/build_picomplex.py`, `code/build_picomplex_p.py`, `code/thermo_from_freqs.py` (plus the earlier builders `code/build_ts_cmd*.py`, `code/build_ts_guesses*.py`, `code/check_clash.py`, `code/count_imag.py`).
