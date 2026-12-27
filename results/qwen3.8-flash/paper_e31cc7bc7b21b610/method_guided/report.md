# Short Ir–Ir Contact in the Ir₂(Hap)₄ Model Dimer: Structure, Bonding Account, and the Orientation Test

**Paper:** `paper_e31cc7bc7b21b610` · **Mode:** paper reproduction (method-guided; `computational_route.md` routes executed as plans to test) · **Question:** what structural and electronic features account for the short Ir–Ir contact, and how do the metal–ligand environment and the relative arrangement of the coordination units constrain that account?

All numbers below come from managed jobs recorded in `report/results.json` (objects / methods / hypotheses / decisions / calculation_records / quantities / claims / artifacts with paths + SHA-256). Electronic energies use matched **TightSCF** r2SCAN-3c single points; thermal quantities (RRHO, 298.15 K, gas 1 atm) are reported separately from electronic ones.

---

## 1. Supported stable structure and the Ir–Ir distance

The supplied `data/Hap_core_identity.json` gives connectivity only (C₂₄H₂₀Ir₂N₄O₄, 54 atoms: two Ir, four bidentate ortho-O/NH‑C₆H₄ "Hap" chelates, N₂O₂ per Ir). Both orientation isomers were built geometrically (managed build job `job_98f11ec7…`, no interatomic distance < 0.5 Å), pre-refined with GFN2‑xTB, then optimized with r2SCAN‑3c (ORCA 6.1.1), charge 0 / multiplicity 1 throughout.

| Quantity | Staggered "S4-type" | Eclipsed "C2h-type" |
|---|---|---|
| Ir–Ir (DFT) | **2.5004 Å** (2.5005 Å from an independent start) | 2.6532 Å |
| ΔE(TightSCF) vs S4 | 0.0 | **+43.19 kJ/mol** |
| ΔG(298.15 K, RRHO) vs S4 | 0.0 | **+29.01 kJ/mol** |
| Imaginary modes (analytic Hessian) | **0** → true minimum | **1** (−35.5 cm⁻¹, ligand NH/CH flapping) → saddle |
| Occupation after full optimization | two equivalent minima families, twist 90.0° | inversion center retained, twist 0.00° |

**Metal–ligand environment** (identical language for both isomers, from the managed digest `job_544d1305…`): each Ir sits in a nearly square-planar N₂O₂ chelate pocket — Ir–N 1.952 Å, Ir–O 2.023 Å, five-membered bite angles 79.9°, cis N–Ir–O near 90°, the nominally trans N···Ir–O spans opened to ~99°; the N₂O₂ planes deviate from planarity by only 0.08 Å RMS. The chelate bite (≈80° instead of 90°) pries the two donor sets apart around each metal and leaves the axial (dz²) face of each square-planar-like Ir(N₂O₂) unit exposed to the other — a geometry built for a short axial metal–metal approach.

The supported structure is therefore the **staggered S4-type minimum, Ir–Ir = 2.500 Å**, closed-shell singlet, HOMO–LUMO gap 1.39 eV (KS eigenvalues; consistent with the reported diamagnetism). We make no global-minimum claim: search was restricted to the twist coordinate plus a handful of starts (§3, §6).

## 2. The net metal–metal bonding account (tested, not asserted)

NBO analysis was not available in this ORCA build (`NBOEXE not set` warning), so the bonding test was run directly on the TightSCF density: MO coefficients + overlap matrix exported via `orca_2json` (`job_5fce4f45…`, `job_df0ee927…`), and the density matrix **P = C·occ·Cᵀ** was decomposed into Mulliken-type overlap populations OP(A,B) = Σ P_μν S_μν resolved into d-channels (σ = dz²–dz², π = dxz/dyz, δ = dx²⁻ʸ²/xy) — managed numpy program `job_2f9dbb0d…`, code sha `8916b99a…`.

**S4 (staggered minimum):**
- Total **occupied** d(Ir1)–d(Ir2) overlap population **+0.103**, channel sum σ 0.033 + π (0.029+0.029) + δ (0.010+0.002) = 0.1026 ✓ trace-consistent.
- Per-MO frontier pattern: the metal-rich bonding pair at −6.97 eV contributes +0.037 each; a higher d-d **antibonding** pair (idx 127/128, HOMO−1/HOMO region, −4.97 eV) contributes −0.009 each. Both metals contribute symmetrically (w_d1 ≈ w_d2 in every frontier MO), and every frontier MO carries substantial ligand weight (w_lig 0.1–0.4) — the Ir 5d band is strongly mixed with N/O/aryl orbitals, so both metals **and** ligands participate.
- The formally empty σ*-type combination (LUMO+4, ddov +0.031) and the π*-pair (idx 129/130/131, ddov −0.025…−0.032) are **unoccupied** — their only role is polarization/near-degeneracy; they do not cancel the net bonding. The net account survives the occupied+unoccupied audit because the *sum over all occupied MOs* remains positive and channel-resolved.
- QTAIM on the S4 WFN (critic2, `job_9c1ea694…`): a **bond critical point at the exact midpoint**, ρ = 0.0946 au, ∇²ρ = +0.125 au, (−0.079, −0.079, +0.283) — an elliptically-degenerate shared interaction typical of d-block metal–metal contacts (secondary evidence; CP enumeration truncated at 500, flagged).
- Corroboration: Mayer 1.13 (final hess frame), GFN2‑xTB WBO 0.68 — scalar indices agree in magnitude ~1 and in the ordering vs eclipsed; deliberately used only as corroboration, since one scalar (or one orbital) is not an account.

**Verdict:** a **net single Ir–Ir bond** dominated by σ(dz²–dz²) with reinforced, symmetry-degenerate π(dxz/dyz) components, ligand-mediated (iminoxolene N₂O₂ orbitals mixed through the d-band), closed-shell and non-magnetic.

## 3. Relative arrangement of the coordination units: the actual orientation test

Per `computational_route.md`, the S4 vs C2h comparison was executed with a finite rigid-twist probe **plus** real stationary-character checks:

1. **Free optimizations** of both starts: C2h retained inversion symmetry (all bisector twists 0.00°, `hap_digest`) — so it is a genuine symmetry-constrained stationary structure, not an artifact of frozen input; yet it lands 0.153 Å longer and +43.2 kJ/mol higher.
2. **Analytic Hessians:** S4 = 0 imaginary; C2h = **one** imaginary (−35.50 cm⁻¹), of ligand NH/CH-flapping rather than twist character → the eclipsed structure is a saddle, not an equilibrium form.
3. **Rigid-twist ladder** (unit B rotated ±4/±8/±16° about the Ir–Ir axis at fixed DFT geometries, TightSCF): around **S4** a clean quadratic well (+0.13/0.19 → +0.65/0.76 → +2.75/2.78 kJ/mol; m/p symmetric to ≤0.03); around **C2h** the *maximum* along the twist coordinate: twisting away *lowers* the energy (+42.4 at ±4° → +34.8 at ±16°), i.e., the eclipsed point is unstable toward rotation exactly as its saddle character requires. Twist well depth ~11 kJ/mol to the ±16° point; the barrier across the full 90° is 43 kJ/mol.
4. **Electronic cause** (channel OPs at both minima): staggered → π channels survive (0.029+0.029) and σ ≈ 0.033; eclipsed → **π collapses** (0.007 and −0.004, δ turns antibonding −0.019), leaving only σ ≈ 0.025. Total occupied d-d OP drops 0.103 → 0.020 (×5). QTAIM midpoint density 0.095 → 0.073 au. The orientation control is therefore specifically the **π matching** of the two square-planar units; σ alone cannot hold the short contact.
5. **Fragment decomposition** (frozen-at-dimer-geometry vs relaxed doublet Ir(Hap)₂ fragments, `batch_0cb84f67…`): E_int(S4) = −218.7 kJ/mol, E_int(C2h) = −185.3 kJ/mol → the direct interaction is **33.4 kJ/mol weaker** when eclipsed; deformation penalties 38.8 vs 48.6 kJ/mol → 9.8 kJ/mol harder to bend the units into the eclipsed dimer. ~78% of the gap is direct-interaction, ~22% deformation.

So the relative arrangement is a first-order constraint on the account: the short contact exists at an equilibrium (staggered) arrangement where σ+π matching gives net bond order ≈ 1; the eclipsed alternative is a *non-stationary, electronically disfavored, overlap-crippled* structure. The local metal–ligand environment (rigid anionic N₂O₂ chelates, ~80° bite, near-planar donor sets) fixes each IrN₂O₂ plane and thereby makes the twist angle the dominant variable.

## 4. Relating to the experiment — with model boundaries

The measured Egan dimer (2.5584(4) Å, diamagnetic, unsupported Ir–Ir) is **explained qualitatively**: an unsupported short contact arises naturally in staggered square-planar-like Ir(N₂O₂) cores from net σ+π metal–metal bonding within a closed-shell singlet; our model's 2.500 Å is 0.058 Å shorter than experiment. That residual is within the size of the omitted effects — the Egan straps (which sterically enforce a slightly different twist and add dispersion), crystal packing, the composite DFT level with SARC-ECP scalar relativity but **no explicit SOC**, and the truncated Hap vs full-ligand electronic structure. We transfer the *mechanism* (staggered σ+π net-single-bond, ligand-participating, closed-shell), not a quantitative bond-order or distance prediction. The route's implicit hope that an eclipsed arrangement might rationalize the short bond is refuted at model level (§3): the observed shortness is evidence *for* a staggered-leaning arrangement, not against it.

## 5. Hypotheses and decisions (audit trail)

- **H1** (route): staggered maximizes metal–metal overlap → **retained/supported** (records rec_dft_opt_*, rec_hess, rec_tight_sp, rec_orb_analysis).
- **H2** (route): NBO σ/π occupancy decomposition → **revised**: NBO unavailable; replaced by density-matrix channel overlap populations answering the same question (decision d3).
- **H3**: one bonding-looking orbital / one bond-index scalar suffices → **rejected** (the HOMO pair is d-d *antibonding* in S4; only occupied-summed channel decomposition + independent QTAIM/Mayer/WBO triangulation supports the net account).
- **H4**: singlet consistent with diamagnetism → retained (1.39 eV gap, no symmetry breaking; not a spin survey — out of scope).
- **H5**: QTAIM confirms shared interaction → retained with truncation caveat.
- **Key decision d2:** default-convergence Action-layer energies were found ~70 kJ/mol unreliable on C2h (small-gap warning); all reported energies recomputed with matched TightSCF decks (failed/inconclusive attempt retained as rec_hess_loose, not used).

## 6. Limitations

- Truncated Hap model (no straps/substituents); gas phase vs solid state — quantitative transfer not claimed.
- r2SCAN-3c composite: def2-SVP-quality basis, ECP scalar relativity, **no SOC**; no benchmark of functional error on 5d–5d bonding.
- Orientation sampling: finite twist grids (±4–16° ladders; 0–90° xTB scan; two DFT starts + one 90° re-entry) — not a complete conformational or global search.
- No spin-state survey; charge 0 / multiplicity 1 imposed per problem statement.
- Mulliken OPs and Mayer/WBO are basis-dependent; interpreted through consistent patterns (channel sums, m/p symmetry, independent indices), not absolute values.
- Critic2 enumeration truncated (500 CPs); global topological-sum check fails accordingly; no basin integration.
- RRHO thermochemistry, single T = 298.15 K, gas_1atm standard state; symmetry numbers from ORCA (S4 detected C1); the lone 35 cm⁻¹-scale imaginary mode inverted per the recorded policy — quasi-RRHO variants retained in the same artifacts.
- Fragment deformation partition depends on the chosen (open-site) fragment definition; used only for the 78/22 split, not absolute binding.

## 7. Conclusion

A supported staggered S4-type singlet minimum with Ir–Ir = 2.500 Å exhibits a **net, channel-resolved single metal–metal bond** — σ(dz²) + degenerate π(dxz/dyz) occupied overlap (+0.103 d-d OP), symmetric two-metal participation, heavy ligand mixing, a midpoint bond critical point (ρ = 0.095 au) — while the eclipsed C2h alternative is a saddle (+43 kJ/mol electronic, +29 kJ/mol free; π channels destroyed, OP 0.020; Ir–Ir 2.653 Å). The metal–ligand environment (rigid near-planar N₂O₂ chelates) fixes the local geometry and makes the twist angle the decisive variable; the account therefore transfers qualitatively, not numerically, to the 2.5584(4) Å experimental short contact.

*Artifact index, record cross-references and uncertainties: `report/results.json`.*
