# Cp′Ir(III)/chiral-ligand annulation of 3-(phenanthren-4-yl)-1H-indazole with diphenylacetylene to the (M)-diaza[6]helicene — computational mechanism study

**Bottom line (model level: r2SCAN-3c/CPCM(CH2Cl2)//GFN2-xTB/ALPB(CH2Cl2), G at 323.15 K, 1 M):**

1. **Pathway:**
   - Steps: N2-bound [Cp′Ir]2+ → C3′–H activation (CMD) → alkyne π-complex → 1,2-alkyne insertion into Ir–C (7-membered iridacycle, int7) → C(vinyl)–N2 reductive elimination (RE).
   - **The model ends at the post-RE, metal-bound complex**, [Cp′Ir(I)(κN-L)(η-productH+)]+.
   - Product release, N1–H deprotonation and Ir(I)→Ir(III) reoxidation were **not** modelled.
2. **Ligand effect (controlled comparison, same atoms, same reference, M channel):**
   - The ligand lowers the CMD barrier. Its P=O acts as the internal base: the CMD product is at −4.8 with L vs +26.6 kcal/mol with OTf⁻.
   - It modestly lowers insertion: local ΔG‡ 10.8 vs 13.1 kcal/mol.
   - It lowers the RE barrier strongly: 28.7 vs 35.2 kcal/mol local. The post-RE Ir(I) complex is at +7.3 vs +30.0 kcal/mol.
   - The RE effect comes from κN(nitrile) coordination to Ir.
3. **M helicity:**
   - M is decided at the **alkyne-insertion TS**, which is irreversible.
     - Lowest insertion TSs: Mm 1.8; Pm 6.4; Pp 6.7; Mp 10.1 kcal/mol.
     - Boltzmann-summed ΔΔG‡(P−M) = **4.3 kcal/mol** predicts M. Experiment, 91 % ee, corresponds to ≈2.0 kcal/mol.
   - **Molecular account:**
     - The (Sa)-ligand docks outer-sphere through a P=O···H–N1(indazole) hydrogen bond.
     - In the M-helical TS that bond is short and linear (1.97 Å, 159°).
     - In the P-helical TS it is long and bent (2.70 Å, 149°).
     - Ligand–core interaction energy: Mm −18.4 vs Pp −12.0 kcal/mol, with near-identical (enantiomeric) cores, ΔE_core 0.6.
   - CMD alone would favour P by 1.0 kcal/mol, so CMD cannot be the helicity-setting step if experiment is M.
4. **Most difficult product-forming step:**
   - **C–N reductive elimination**: local ΔG‡ = 28.7 (M channel) / 31.2 (P channel) kcal/mol, from the κN-ligated int7 to the RE TS.
   - Composite post-RE energies (e.g. +35.3 kcal/mol over int7) are **not reliable**. DFT re-optimisation of the ligand-free pair (§12) lowers the RE reaction energy from +48.5 to +22.3 kcal/mol because the xTB Ir(I) geometry is poor. The DFT constrained scan, however, confirms an RE barrier of about 37.6 kcal/mol (electronic, ligand-free), matching the composite 38.0. The RE barrier is therefore genuinely the highest one.
   - **It is not the helicity-setting stage**: insertion sets the helicity, and RE occurs after the helix is fixed.
   - The RE barrier is too high for turnover in hours at 50 °C, which points to a missing (e.g. Ag⁺-oxidative) RE pathway; see §8 and §12.

![profile](images/profile_composite.png)

---

## 1. Chemical model, definitions and conventions

| item | definition used |
|---|---|
| Cp′ | 1-tBu-2,3,4,5-Me4C5⁻ (explicit) |
| chiral ligand L | (Sa)-2′-(diphenylphosphoryl)-[1,1′-binaphthalene]-2-carbonitrile, explicit, neutral, 58 atoms |
| substrate | 3-(phenanthren-4-yl)-1H-indazole; Ir binds N2; N1–H is retained throughout the modelled steps |
| alkyne | PhC≡CPh, explicit |
| AgOTf/H2O | Ag is not modelled (assumed halide abstraction only). OTf⁻ is explicit as counter-ion or base. H2O is explicit as ligand or base in the ligand-free channel. |
| electronic state | every species is closed-shell singlet. Total charges are declared in every input: e.g. +1 for [Cp′Ir(int7)(L)]⁺ with the N1–H proton retained, and 0 for OTf-bound species. |
| balanced inventory | every point on every profile corresponds to [Cp′Ir(substrate)]2+ + 2 OTf⁻ + L + PhC≡CPh + H2O. Free fragments are added as separate 1 M particles. |
| proton bookkeeping | after CMD the C3′–H proton sits on the base: L-P=O–H⁺ or HOTf. It is then carried as neutral HOTf (CH2Cl2 continuum). The N1–H proton is never removed. |
| reference (0.0) | pre_CMD_OTf_Mm: N2-bound [Cp′Ir(substrate)(OTf)]⁺ ion pair, plus free OTf⁻, L, PhC≡CPh and H2O |
| T, standard state | 323.15 K. 1 M: +RT ln(0.0820574·T) = +2.105 kcal/mol per particle |
| composite G | G = E[r2SCAN-3c/CPCM(CH2Cl2)] + (G − E)[GFN2-xTB/ALPB(CH2Cl2), RRHO at 323.15 K] + standard-state term |
| helicity label | first letter M/P is the sign of the helicene rim dihedral sum. It is set at CMD (biaryl axis locked in the iridacycle) and preserved to product. |
| metal label | second letter m/p is the Ir-centred configuration sign (pseudo-tetrahedral Cp′Ir(N,C,X)). M,m / P,p and M,p / P,m are diastereomer pairs with the chiral L. Without L, Mm ≡ mirror(Pp). |
| local ΔG‡ | G(TS) − G(immediately preceding minimum on the same channel) |
| ΔΔG‡(P−M) | Boltzmann-summed over the metal configurations m/p for each helicity at the same composition; ee = tanh(ΔΔG‡/2RT) |

**Where the model ends.** The last modelled species is the post-RE minimum (IRCB_RE_L7_Mm, etc.).

- **Metal-bound annulated skeleton:** the C–N bond is formed (C1–N30 1.45 Å) and the helicene skeleton is complete. It is still coordinated to Cp′Ir(I), the ligand is still κN-bound (Ir–N 1.90 Å), and N1 is still protonated.
- **Released, neutral (M)-diaza[6]helicene:** its formation (decomplexation, N1–H deprotonation by OTf⁻/H2O, Ir(I)→Ir(III) reoxidation and catalyst regeneration) **was not modelled**. No energy is reported for it.
- **Product configurational stability:** an indicative xTB NEB-TS for helix inversion of the free product gives a saddle at about +28 kcal/mol (rugged band, only indicative). The released product should therefore keep its helicity at 323 K.

## 2. Methods actually used

- **Structure generation** (code/build/*.py, tblite GFN2-xTB/ALPB(CH2Cl2) via ASE, programmable jobs):
  - complexes from fragments (s1, s2);
  - CMD products (s4);
  - outer-sphere H-bonded ligand placements (s5);
  - **strict docking of L** onto frozen ligand-free TS cores (s7), with hard clearance screens and a covalent-topology integrity check after relaxation.
- **Stationary points:**
  - ORCA 6.1.1 with external `XTB2 ALPB(CH2Cl2)` (xtb 6.7.1).
  - Opt or OptTS (exact Hessian, recalculated every 10 steps), then Freq at 323.15 K.
  - Every TS has exactly one significant imaginary mode, except TS_RE_L7_Pm_r0, which has an extra −6 cm⁻¹ soft mode (numerical noise).
  - Every TS used for a mechanistic claim was followed by an **IRC in both directions**, and each endpoint was re-optimised as a minimum (IRCF_/IRCB_ species).
- **Energies:** r2SCAN-3c CPCM(CH2Cl2) TightSCF single points on every xTB geometry (ORCA, 8 cores).
- **Analysis:** all through submitted analysis programs (JobContext):
  - code/analysis/a1_energies.py — composite G, balanced profiles, local barriers, Curtin–Hammett stereo analysis, geometry descriptors, covalent-integrity screen;
  - a2_eda.py — ligand/core interaction–distortion decomposition;
  - a3_plot.py — figure.
- **Integrity screen:** 11 earlier structures whose ligand had become spuriously bonded to the complex (see §9) were automatically excluded from all energetics. The list is in outputs/execution_jobs/job_9b8ee77560df451b933782b398fe747a/outputs/integrity.json.

## 3. Connected free-energy pathway (composite G, kcal/mol, relative to reference)

| stage | L, (M,m) | L, (P,p) | L, (M,p) | L, (P,m) | no L, M (OTf/H2O) |
|---|---|---|---|---|---|
| N2-bound pre-CMD complex | −5.3 | −7.0 | +1.0 | −0.8 | 0.0 (κO-OTf) |
| **TS CMD** (base) | **4.2** (P=O) | 3.2 | 7.4 | 7.7 | **9.7** (OTf) |
| CMD product (base–H⁺) | −4.8 | −8.3 | −3.2 | −5.8 | **+26.6** (HOTf bound) |
| int5 (iridacycle; L κN, or H2O) | −10.2 | −8.7 | −6.8 | −7.0 | +1.3 (H2O) |
| alkyne π-complex (L outer-sphere, P=O···H–N1) | −9.1 | −5.6 | −8.5 | −6.2 | −10.8 |
| **TS insertion** | **1.8** | 6.7 | 10.1 | 6.4 | **2.2** |
| int7 (L outer-sphere H-bonded, from IRC) | −17.8 | −13.3 | −1.5 | −17.8 | — |
| int7 (L κN-nitrile) | **−28.0** | **−33.2** | −18.1 | −17.9 | −20.0 (H2O) |
| **TS C–N RE** (L κN) | **0.7** | −1.9 | 10.7 | 6.9 | **15.1** (H2O-assisted) |
| post-RE Ir(I)·productH⁺ complex (**model end**) | **7.3** | 5.3 | 14.5 | 11.3 | **30.0** |

Source: outputs/execution_jobs/job_9b8ee77560df451b933782b398fe747a/outputs/paths.json and tables/energetics.md. For each stage the lowest validated conformer/assisting group is used.

- **Ligand switch.** After insertion the ligand moves from outer-sphere H-bonded to κN on the 16-electron int7. This is strongly downhill (−17.8 → −28.0 for Mm). No TS was located for the switch; it is treated as a barrierless association at the vacant site.
- **int7 in the Mm and Pp diastereomers** can hold both κN(nitrile)–Ir *and* P=O···H–N1 (1.8–1.9 Å). This is why their int7 are 10–15 kcal/mol below Mp/Pm, where the H-bond is geometrically impossible (O···H > 2.7 Å).
- **Pp RE IRC endpoint.** The Pp RE IRC relaxed into a non-H-bonded int7 conformer (IRCF_RE_L7_Pp, −21.3 kcal/mol). The H-bonded conformer reached by the IRC of the same TS (int7_LkN_Pp / IRCF_RE_LkN_Pp, −33.2/−33.5) is the correct reactant.

**Connectivity (native IRC evidence, xTB surface, all converged in both directions):**

| IRC | connects |
|---|---|
| INS_L7_Mm, Pm, Pp, Mp | π-complex (C1···C78 2.2–2.7 Å) ↔ inserted int7 (1.56–1.63 Å) |
| RE_L7_Mm, Mp, Pm, Pp; RE_LkN_Pp | κN-int7 (C1···N30 2.0–2.1 Å) ↔ C–N product (1.51–1.55 Å), ligand κN throughout |
| INS_none_Mm, INS_none_Mp, RE_none_Mm, RE_OTf_Mm | ligand-free equivalents |
| CMD_OTf_Mm, CMD_LPO_Pp | agostic/arene pre-complex ↔ iridacycle·base-H⁺ |
| inv_int5_LkN | M,m ↔ P,m helix inversion of int5 |

The IRC jobs are listed in the evidence section of results.json and research/job_index.md.

## 4. Effect of the chiral ligand on ΔG‡ (controlled comparison)

Both channels have the same atoms and reference, the same M helicity, the same level of theory and 323.15 K. The ligand-free channel uses the best ligand-free assisting group found: OTf for CMD, none for insertion, H2O for RE.

| step | ligand-free local ΔG‡ | with L, (M,m) | Δ(L − none) | what L does |
|---|---|---|---|---|
| CMD | 9.7 (TS); product +26.6 ⇒ effective ≥ 26.6 | 9.4 (TS); product −4.8 | ≈ −17 (effective) | P=O is a far better internal base than OTf⁻; protonated phosphine oxide is stable |
| insertion | 13.1 | 10.8 | −2.3 | outer-sphere H-bond P=O···H–N1 stabilises the TS (E_int −18.4 kcal/mol) |
| C–N RE (TS vs int7) | 35.2 (H2O); 38.0 (bare); 53.3 (OTf) | 28.7 | −6.5 | κN-nitrile (π-acceptor) coordination stabilises the developing Ir(I) |
| int7 → post-RE complex (xTB geometries; overestimated, see §12) | +50.1 | +35.3 | −14.8 | same; Ir(I) product much more stable with κN-L. DFT-optimised ligand-free value: +22.3 (electronic). |
| highest point after the first minimum (absolute) | +30.0 (post-RE) | +7.3 (post-RE) | −22.7 | — |

For the TS-only "energetic span" metric (TDTS − TDI): ligand-free 35.2 (TS_RE_water/int7_water) vs L(M,m) 28.7 (TS_RE/int7 κN).

At the GFN2-xTB level alone, the ordering of steps differs: insertion is the highest TS and RE is lower. So the conclusion that RE is the hardest step **depends on the DFT single points** (see §8).

## 5. Origin of M helicity

**Where it is set.** The helix of the biaryl is locked once C3′ is metallated (int5).

- Two routes interconvert int5 helices: direct inversion via TSinv_int5_LkN (ΔG‡ 25.8 kcal/mol, slow), or reversal of the low-barrier CMD (product → TS 9–14 kcal/mol) followed by rotation in the N-bound complex.
- So the M/P int5 pool is treated as pre-equilibrated.
- Insertion is irreversible: int7 lies 20–40 kcal/mol below the insertion TS.
- Relaxed dihedral scans of int7 rise by more than 46 kcal/mol without inverting, so the int7 helix is locked.
- Hence the **insertion TS is the first irreversible, helicity-discriminating TS** (Curtin–Hammett).

| stage (same composition) | M,m | M,p | P,p | P,m | ΔΔG(P−M), Boltzmann | predicted ee(M) |
|---|---|---|---|---|---|---|
| CMD TS (comp) | 1.0 | 4.3 | **0.0** | 4.6 | −1.0 | −66 % (P) |
| int5 κN (comp) | **0.0** | 3.4 | 1.6 | 3.2 | +1.5 | — (ground state) |
| alkyne π-complex (comp) | **0.0** | 0.6 | 3.5 | 3.3 | +3.2 | — (ground state) |
| **insertion TS (comp)** | **0.0** | 8.4 | 4.9 | 4.7 | **+4.3** | **> 99 % (M)** |
| insertion TS (xTB only) | 0.0 | 5.3 | 3.8 | 6.2 | +4.1 | > 99 % (M) |
| RE TS (comp, lowest per configuration; after the helix is locked) | 2.6 | 12.6 | 0.0 | 8.8 | — | not selectivity-relevant |

Experiment: 91 % ee (M) corresponds to ΔΔG‡ = 2RT·artanh(0.91) = 1.96 kcal/mol at 323.15 K. The computed 4.3 kcal/mol has the right sign and stage. It overestimates the magnitude by about 2.3 kcal/mol, which is within the typical ±2–3 kcal/mol error of this composite scheme for diastereomeric TSs containing a 58-atom flexible ligand with limited conformer sampling.

**How the ligand discriminates (a2 decomposition, r2SCAN-3c single points on the frozen TS geometries).**

| insertion TS | ΔE_tot | ΔE_core (rel.) | E_dist(L) | E_int(L···core) | O(P=O)···H–N1 | ∠N–H···O | heavy-atom contacts < 3.5 Å |
|---|---|---|---|---|---|---|---|
| M,m | 0.0 | 0.6 | −0.1 | **−18.4** | **1.97 Å** | **159°** | 5 |
| P,p | 5.8 | 0.0 | −0.1 | −12.0 | 2.70 Å | 149° | 1 |
| P,m | 6.2 | 4.4 | 0.1 | −16.3 | 2.26 Å | 148° | 3 |
| M,p | 9.5 | 10.4 | 1.1 | −20.0 | 1.87 Å | 159° | 4 |

- **M,m vs P,p:** the cores are near-mirror images (ΔE_core 0.6), so the 5.8 kcal/mol preference for M comes **entirely from the ligand–substrate interaction** (6.4 kcal/mol).
  - In the M helix, the N1–H of the indazole points into the pocket of the (Sa)-binaphthyl. The P=O can make a short, linear hydrogen bond while the Ph2P(O)/binaphthyl faces stack against the phenanthrene.
  - In the P helix, the N1–H vector points away. The ligand can keep only a long, bent H-bond and one close contact.
- **M,p:** binds the ligand best (−20.0) but pays 10.4 kcal/mol of core distortion. It is the intrinsically disfavoured metal configuration (alkyne/Cp′ orientation), so it does not compete.
- **CMD gives the opposite sign.** At the CMD TS the P=O is engaged as the internal base, not as the N1–H anchor, so helix recognition by the H-bond is absent and the P,p TS is 1.0 kcal/mol lower. Helicity is therefore not controlled at C–H activation in this model.

## 6. Most difficult product-forming step vs helicity-setting stage

- **Hardest step:**
  - With L (M channel), local ΔG‡: CMD 9.4 < insertion 10.8 (12.0 from int5) < **C–N RE 28.7** kcal/mol. For the P,p channel RE is 31.2.
  - In both channels int7 is the turnover-determining intermediate and the RE TS the turnover-determining TS.
  - The composite post-RE complex (+35.3 over int7) lies above the RE TS. §12 shows this is an artefact of the xTB product geometry: the DFT-optimised RE is endergonic by about 22 kcal/mol, not about 48. So the **TS-based** RE barrier (28.7) is the relevant number. A DFT constrained scan of the ligand-free RE peaks at 37.6 kcal/mol, against 38.0 composite, which supports the composite RE barriers.
- **Helicity-setting stage:** alkyne insertion (local ΔG‡ 10.8 for M,m; ΔΔG‡ 4.3 kcal/mol).
- **Coincidence: no.** The step that sets the helix (insertion, C–C) is earlier, much lower and irreversible. The hardest step (C–N RE) acts on configurationally locked int7 diastereomers and only scales the rate. RE TS energies would by themselves favour P,p (by 2.6 kcal/mol), but this is irrelevant because the int7 diastereomers do not interconvert.

## 7. Validation of the RE thermodynamics (DFT re-optimisation)

See §12. Summary:

- **Barrier confirmed.** The composite RE barrier is reproduced by a DFT-level constrained scan: 37.6 vs 38.0 kcal/mol for the ligand-free Mm path.
- **Post-RE energies corrected.** The endergonic post-RE energies are largely an xTB-geometry artefact: +22.3 vs +48.5 kcal/mol.
- **Consequence:** the RE *TS* remains the most difficult point, but the energies of the model endpoint (post-RE complex) in §3 are overestimated by roughly 25 kcal/mol.

## 8. Uncertainties and limitations

- **Method:**
  - r2SCAN-3c//GFN2-xTB composite with xTB RRHO thermal corrections at 323.15 K, no quasi-harmonic treatment, and implicit CH2Cl2 only.
  - Typical errors are ±2–3 kcal/mol for relative barriers and larger (±5 kcal/mol) when oxidation state or coordination number changes, as in Ir(III)→Ir(I) RE.
  - GFN2-xTB and r2SCAN-3c disagree strongly on the RE energetics: xTB puts the post-RE complex about 3 kcal/mol above int7, DFT about 35. All TS geometries are xTB saddles, and the DFT barrier top for RE is not located.
- **Turnover consistency:**
  - A 28.7–35 kcal/mol RE barrier is incompatible with 82 % yield at 50 °C on a laboratory time scale, which needs ≤ ≈ 25 kcal/mol.
  - Either the xTB-geometry/DFT mismatch inflates the RE energetics, or the real RE is oxidatively induced (e.g. Ag(I)-mediated Ir(III)→Ir(IV), or coupled to N1–H deprotonation). Neither alternative was computed.
  - The helicity conclusion does not depend on this, because RE follows the irreversible, helix-locking insertion.
- **Ligand conformational sampling:** 3 ligand conformers × strict docking orientations (≤12 relaxed per TS core), then OptTS from the best 1–2. The space of ligand placements is not exhaustively sampled. The overestimated ΔΔG‡ (4.3 vs 1.96) may partly reflect a missing low-lying P-helix TS conformer.
- **Ligand binding modes:**
  - Explored: κN(nitrile), κO(P=O) (int5 only; those structures failed integrity), outer-sphere H-bonded, and P=O as CMD base.
  - Not explored: bidentate κN,κO chelation (sterically implausible across the binaphthyl) and Ag-bound ligand.
- **Not modelled:** the role of Ag⁺ beyond halide abstraction; product release/deprotonation/reoxidation; H2O as CMD base; dimeric Ir species; explicit solvent.
- **Standard state:** 1 M for all species, including H2O (not its actual concentration). Concentration corrections would shift the ligand-free H2O-containing points by at most about 1–2 kcal/mol.
- **Integrity:** the excluded corrupted structures (§9) mean the ligand channel at insertion/RE rests on the s7 re-docked species plus three older, intact s2-derived species (int5_LkN_*, int7_LkN_Mp/Pm/Pp, TS_RE_LkN_Mp/Pm/Pp). All passed the topology screen.

## 9. Failed, abandoned or superseded work (inputs and logs retained)

| item | job(s) | what happened | decision |
|---|---|---|---|
| native ORCA xTB numerical Hessian / OptTS | job_79894f17…, job_adb56329… (inputs code/orca/tests) | segfault (exit 139) | switched all stationary points to external `XTB2` (test job_55b59a5d… OK) |
| first OptTS+IRC (native xTB) | job_e9f2b80d…, job_d275ff68…, job_f44a3f9e…, job_26bb9d3c…, job_d28253e9… | ORCA input error, exit 25 (NumHess unsupported for native XTB) | resubmitted with external XTB2 (Stage 6 v3) |
| helix-inversion NEB N1 (int5 none) | job_6a7d60ee… | path length ≈ 200 Å, images +200–490 kcal/mol, caused by atom-permutation mismatch between separately built M/P endpoints | abandoned; N2/N4/N5 cancelled (job_3b3a6aab…, job_bd99c388…, job_36d471a0…); N3 (int5 κN) succeeded and gave TSinv_int5_LkN |
| N6 free-product racemisation NEB | job_d6588d8c… | converged but rugged band (CI +43, saddle +28.3) | used only as indicative |
| s2 pilot, s5 insL_Mm | job_9033d37b…, job_55c52bd4… | tblite SCF non-convergence | retried with SCF-robust settings |
| reverse CMD scans (native xTB) | job_d74b89b6…, job_de80f4e9…, job_f2184a3c…, job_eeb607e3… | about 80× slower than external xTB | cancelled, rerun with external XTB2 |
| **corrupted ligand placements** | s2/s5/s6 structures: TS_INS_LH_Mm/Pp, insL_Mm/Pp, int7_LkN_Mm(+scanlow), TS_RE_LkN_Mm(_hb), int5_LkO_Mp/Pm/Pp | starting placements with overlaps of 0.35–0.6 Å produced spurious ligand–complex covalent bonds after xTB relaxation. An early composite RE barrier of 45 kcal/mol for Mm was an artefact of this. | detected by the a1 bond-topology screen; excluded; replaced by s7 strict docking (L7 species); R8 scan and TS_RE_LkN_Mm_hb discarded |
| s7 v1 docking | job_b447b0f1… (INS Pp), RE docks | 0 candidates passed the clearance screen at crowded κN sites | v2 added looser clearance levels plus top-24 fallback. Fallback docks on the ligand-free RE core relaxed outer-sphere, so redocked on the κN-compatible TS_RE_LkN_Pp core (mirrored for Mm). |
| redundant OptTS | job_1e77df61… (TS_RE_L7os_Mm), job_8b0af984… (TS_INS_L7_Mp_r1) | > 50 min, equivalent TS already found | cancelled |
| TS_RE_L7_Pm_r1 | job_0ae3f434… | converged, 0.65 kcal/mol (xTB G) above r0 | not used, no SP |
| fragment SPs, first submission | — | rejected at submission (maxcore × nprocs > memory limit) | resubmitted with 14 000 MB |
| IRC direction naming | — | ORCA F/B direction differs between jobs. In the ligand-free RE, the product side is IRCF_RE_none_Mm (C–N 1.44 Å) but IRCB_RE_OTf_Mm. | verified by C–N distance; mapping fixed in a1_energies.py before the final run |

## 10. Resource use (actual)

- **Job counts:** 360 managed jobs.
  - 285 native ORCA jobs and 75 programmable analysis/structure-building jobs.
  - 341 succeeded, 10 failed, 9 were cancelled.
- **CPU time** (sampled process-tree accounting): ≈ 495 CPU-h native, including ≈ 250 CPU-h for the DFT validation optimisations, and ≈ 45 CPU-h programmable.
- **Wall time:** summed job wall time ≈ 79 h native.
- **Budget:** 48 cores / 204.8 GB, with up to 6 concurrent 8-core jobs.
- **Typical costs:**

  | job | cores | wall time | memory |
  |---|---|---|---|
  | r2SCAN-3c CPCM SP, 153 atoms | 8 | 14–18 min | max RSS ≈ 3.4 GB per process (≈ 34 GB process group) |
  | r2SCAN-3c CPCM SP, 95-atom core | 8 | ≈ 6.5 min | — |
  | r2SCAN-3c CPCM SP, 58-atom ligand | 8 | ≈ 2.5 min | — |
  | xTB OptTS+Freq, 153 atoms | 4 | 10–60 min (TS_RE_L7_Pm_r1: 33 min, 1.7 CPU-h) | — |
  | xTB IRC | 4 | 5–30 min | — |
  | a1 analysis | 1 | about 10 s | — |
  | r2SCAN-3c optimisation, 95 atoms (validation) | 16 | 1.6 h (int7, 18 cycles), 5.9 h (post-RE, 75 cycles) | ≈ 24 GB RSS |
| r2SCAN-3c constrained optimisations (6 points) | 12 | 1.5–3.5 h each | — |

## 11. Reproducibility map

- **Analysis:**
  - DFT RE validation: job_01932b5da8bc4136943eda877f9a6d4d (inputs code/orca/dft_opt/).
  - Final composite analysis: outputs/execution_jobs/job_9b8ee77560df451b933782b398fe747a/outputs/ (species, profile, paths, local_barriers, stereo, geometry, integrity JSON, tables/energetics.md).
  - Inputs: research/energy_map.tsv (species → xTB job → SP job) and research/analysis_bundle.tar (regenerate with `bash code/analysis/make_map.sh`).
  - Decomposition: outputs/execution_jobs/job_6557d630c74a4edda03d24dab860a9fa/outputs/ (eda.json, tables/eda.md).
  - Figure: job_311c81c69d5d49d4a603ab46109994b5.
- **ORCA inputs:** code/orca/{xtb_ts, xtb_irc, xtb_min, dft_sp, dft_opt, xtb_scans, xtb_neb, tests}/<name>/input.inp and geom.xyz.
- **Builders:** code/build/s1–s7; library code/rcblib.py.
- **Job log:** research/job_index.md lists every job id by stage with outcome notes. research/orca_job_manifest.tsv maps input directory → job → status.

## 12. Addendum — DFT-level validation of the ligand-free RE (int7_none_Mm → post-RE)

**Method.**
- Full r2SCAN-3c/CPCM(CH2Cl2) optimisations, charge +1 singlet:
  - int7_none_Mm: job_59e65ec3…, 18 cycles;
  - post-RE IRCF_RE_none_Mm: job_1d18e831…, 75 cycles, 5.9 h on 16 cores.
- Constrained optimisations at fixed C1–N30 (1.60, 1.67, 1.75, 1.85, 1.95, 2.10 Å): 12 cores each, 1.5–3.5 h, all converged.
  - Started from the xTB TS_RE_none_Mm geometry; the 1.60 and 1.67 Å points started from the 1.85 Å result.
- Analysis: code/analysis/a4_re_dft.py (job_01932b5da8bc4136943eda877f9a6d4d).
- Energies are electronic only (no thermal corrections) and relative to DFT-optimised int7.

| point | ΔE (kcal/mol) | C1–N30 (Å) | Ir–C1 | Ir–N30 |
|---|---|---|---|---|
| int7 (opt) | 0.0 | 2.68 | 2.02 | 2.08 |
| C1–N30 = 2.10 | 16.8 | 2.10 | 1.99 | 2.05 |
| C1–N30 = 1.95 | 27.4 | 1.95 | 2.02 | 2.07 |
| C1–N30 = 1.85 | 33.0 | 1.85 | 2.03 | 2.08 |
| C1–N30 = 1.75 | 36.6 | 1.75 | 2.06 | 2.09 |
| C1–N30 = 1.67 | 37.6 | 1.67 | 2.07 | 2.10 |
| C1–N30 = 1.60 | 37.6 | 1.60 | 2.09 | 2.10 |
| post-RE complex (opt) | 22.3 | 1.49 | 2.15 | 2.11 |

**Comparison with the composite surface.**

| quantity | composite (xTB geometries) | DFT-optimised |
|---|---|---|
| ΔE(post-RE − int7), electronic | +48.5 kcal/mol | +22.3 kcal/mol |

- **Relaxation on re-optimisation:** the post-RE complex relaxes by 31.5 kcal/mol, int7 by only 5.3.
- **Barrier location:** the DFT barrier is late, with C–N ≈ 1.6–1.7 Å; the xTB TS sits at 1.81–1.86 Å.
- **Barrier height:** the scan maximum (37.6, electronic) agrees with the composite local barrier of the bare ligand-free RE (38.0, free energy).

**Consequences for the conclusions.**

1. **RE barrier:** the composite RE barriers are supported at the DFT level, so C–N reductive elimination is confirmed as the most difficult product-forming step.
2. **Endpoint energies:** the composite energies of the post-RE complexes in §3 (and the "max rise" values in energetics.md) are overestimated by about 25 kcal/mol. They should be read only qualitatively: RE is endergonic in the model, driven forward only by the subsequent, unmodelled product release and reoxidation.
3. **Unaffected conclusions:** the helicity and ligand-effect conclusions do not depend on the post-RE energies.
4. **Remaining puzzle:** a 29–38 kcal/mol RE barrier is still too high for 50 °C. An oxidatively induced (Ag⁺) RE remains the most plausible missing ingredient.

**Scope.**
- This check was done only for the ligand-free Mm system. Repeating it for the 153-atom ligand complexes was not attempted, because each DFT optimisation of the 95-atom system took 1.5–6 h.
- The constrained scan maximum is an upper bound to the electronic barrier along this coordinate; no DFT TS was optimised.

