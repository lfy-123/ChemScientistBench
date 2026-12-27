# SiN + isoprene → C5H7NSi (divalent-Si six-membered ring) + H: formation mechanism at 25 kJ/mol

**Paper:** paper_9455a82229de2427 · **Schema:** open_research.batch3.v2
**Companion machine-readable record:** `report/results.json` (models, operations, artifacts, results, hypotheses, decisions, claims, validations, conclusion).

## 1. Question and answer

**Question.** Can the specified silicon–nitrogen ring target — C5H7NSi, neutral singlet, divalent Si, six-membered ring Si–N–C=C–C=C with a 4-methyl — form from SiN (neutral doublet) + isoprene (neutral singlet) through the observed atomic-H-loss channel, and what molecular mechanism supports formation at a collision energy of 25 ± 1 kJ/mol? The crossed-beams channel reaction energy is −162 ± 27 kJ/mol (collision energy minus maximum product translational energy; **not** a solution Gibbs energy).

**Answer (supported).** Yes. The atom-balanced target + H E0 channel is **−187.9 kJ/mol**, inside the observed −162 ± 27 kJ/mol error bar (computed − observed = −25.9 kJ/mol). A connected, spin-conserving **doublet** mechanism links reactants to products with continuous atom/H correspondence, and **every saddle on the route lies below 25 kJ/mol on the common separated-reactant reference** (highest = ring-closure TS, +9.3 kJ/mol electronic / +9.1 E0). The pathway is therefore energetically open at the experimental collision energy. This establishes *compatibility and a viable mechanism*, not unique product identification or a branching fraction.

## 2. Inventory, states, and atom correspondence

15 atoms / 59 electrons throughout (Si 14 + N 7 + 5×C 30 + 8×H 8 = 59), including the departing H. Canonical atom order (all species files): Si(0), N(1), C1(2), C2(3), C4(4), C5(5), C3me(6), H6(7), H7(8), H11(9), H12(10), H13(11), H8(12), H9(13), H10(14).

- **Reactants:** SiN doublet (Si1–N1) + isoprene singlet (C1=C2(–CH3)–C4=C5).
- **Target:** neutral singlet, divalent Si (two σ bonds + lone pair), ring Si–C1=C2(–Me)–C4=C5–N, N–H. Skeleton mapping Si2→Si, N1→N, C3→C1, C4→C2, C5→C4, C6→C5, C7→methyl preserves every isoprene C–C bond and both C=C; Si bonds terminal C1, N bonds terminal C5.
- **Hydrogen fate (decided by the computed path, not assumed):** H13 (from C5) migrates to N via a 1,2-H shift; **H7 (from C1) is the ejected atom**, leaving through a transient Si–H hydride; H6 (C1), H11 (C4), H12 (C5) and the three methyl H are retained. (The initial guess had H7→N / H13 ejected; the path reversed this.)

Full mapping: `outputs/execution_jobs/job_c2d1ba351ebe4d7daf0211fde976f803/outputs/prep/atom_map.json`.

## 3. Method

All electronic-structure work used **ORCA 6.1.1, wB97X-D3/def2-TZVP, RIJCOSX, def2/J, defgrid3, TightSCF**, gas phase, through managed native jobs (`submit_native_job`); GFN2-xTB (xtb 6.7.1) was used only for initial complex orientation. Analyses ran as managed programmable jobs (`submit_analysis_program`, runtime "core"). E0 = electronic energy + ZPE at 0 K; path/CI/scan energies are **electronic-only** (no ZPE) and are kept separate from stationary E0 values. Common reference: separated SiN(doublet) + isoprene(singlet), E_el = −539.434462513276 Eh, E0 = −539.317396783276 Eh; 1 Eh = 2625.4996 kJ/mol.

## 4. Channel energetics (Required result 1)

| Quantity | Value (kJ/mol) | Source |
|---|---|---|
| target + H electronic, rel. reactants | −176.6 | channel_e0.json |
| ZPE correction | −11.2 | channel_e0.json |
| **target + H E0 channel** | **−187.9** | channel_e0.json |
| observed channel | −162 ± 27 | observations.json |
| computed − observed | −25.9 (within bar) | — |

Species E_el/E0 (Eh): SiN −344.1131033/0.0027689 ZPE; isoprene −195.3213592/0.1142968; target −538.9996304/0.1127827; H −0.5021127/0. The target graph was rebuilt bond-by-bond from `data/target_product.json` (divalent Si, N–H) and verified to match.

## 5. Connected mechanism (Required result 2)

Common-reference heights (electronic, kJ/mol; E0 in parentheses where available). Minima are converged OptFreq; TS are first-order saddles unless noted.

| Step | Species / saddle | rel. E_el | rel. E0 | Evidence |
|---|---|---|---|---|
| reference | SiN + isoprene | 0 | 0 | OptFreq/SP |
| vdW complex | vdW | −43.2 | −40.1 | OptFreq |
| entrance (1,2 across C1=C2) | seg1 CI | **+2.6** | — | NEB CI (OptTS gave 4 imag → higher-order; limitation) |
| 1,2-adduct | entranceA | −142.6 | −135.5 | OptFreq |
| Si–C1 σ adduct (allyl radical) | entranceC | −12.5 | −12.4 | OptFreq |
| **N–C5 ring closure TS** | ringTS | **+9.3** | **+9.1** | OptTS, 1 imag (−138.7 cm⁻¹); IRC |
| 1,4-adduct (six-membered ring) | interV2 | −221.2 | −209.7 | OptFreq |
| 1,2-H13 shift C5→N TS | hshiftTS | −77.4 | — | OptTS, 1 imag; IRC both ways converged |
| N–H amine, C5 radical | inter3 | −349.2 | −338.9 | OptFreq |
| H7 C1→Si transfer TS | scissionTS | −245.5 | −246.1 | OptTS, 1 imag (−1027.3 cm⁻¹); NEB band |
| hydrido-Si(III) ring, Si–H7 | inter4 | −378.2 | −370.6 | OptFreq, 0 imag; Si–H7 = 1.499 Å |
| Si–H7 homolysis (exit) | scan max | −174.6 | — | relaxed scan; asymptote = target+H (within 0.19) |
| products | target + H | −176.6 | −187.9 | OptFreq/SP |

**Route narrative.** SiN adds at the terminal C1 (Si–C1 σ bond, allyl-delocalized radical; entranceC/entranceA region). The N then closes onto the far terminal C5 (N–C5 ring-closure TS, +9.3) to give the six-membered 1,4-adduct interV2. A submerged 1,2-H shift moves H13 from C5 to N (inter3). H7 then transfers from C1 to Si through a three-center TS (scissionTS) to give the hydrido-Si(III) conjugated ring inter4. Finally the weak Si–H7 bond undergoes loose, essentially barrierless homolysis, releasing H7 and leaving the aromatic-like divalent-Si target ring. The Si–H7 relaxed scan rises monotonically to the target+H asymptote (max −174.6, only 2.2 kJ/mol above the asymptote), confirming a loose exit.

**Connectivity evidence.** H-shift IRC converged both directions (interV2 ↔ inter3). Ring-closure TS has a single imaginary mode along N–C5 formation; the reverse N–C5 ring-opening scan from interV2 reaches an open-chain Si–C1 adduct, and the ring-closure IRC descends from the TS toward that adduct (forward IRC still descending at report time; endpoint inferred from scan + TS geometry). The scission NEB band and the C1–H7 / Si–H7 scans show H7 moving C1→Si→free with the ring conjugation developing (C1=C2 and C4=C5 shorten to ~1.35 Å).

## 6. What the path energies imply at 25 kJ/mol (Required result 3)

On the **common separated-reactant reference**, the highest point of the connected route is the ring-closure TS at **+9.3 kJ/mol (electronic) / +9.1 (E0)**; the entrance CI is +2.6, and all later saddles are submerged (−77 to −246). All are ≤ 25 kJ/mol, so the route is energetically accessible at the experimental collision energy. The deep exothermicity (channel −187.9 E0) drives the later steps.

**Local vs common-reference heights.** The *local* barrier above each intermediate well is much larger (e.g. ring closure ≈ 219 kJ/mol above interV2; H7 transfer ≈ 104 above inter3; Si–H7 exit ≈ 204 above inter4). These local heights are **not** compared to the collision energy; only the common-reference height matters for whether a thermal/collision-driven trajectory can traverse the whole route from separated reactants. Electronic-energy path profiles (CI/scan maxima) are reported separately from stationary E0 values throughout.

## 7. Coverage, unresolved items, and limits

**Covered:** reactant/target states and atom-balanced E0 channel; full 15-atom/59-electron inventory and H correspondence; entrance, ring-closure, H-shift, H7-transfer and exit steps with minima, first-order saddles, IRC/scan connectivity; common-reference barrier comparison to 25 kJ/mol.

**Unresolved / limitations (honest record):**
- The **direct 1,4-entrance NEB** from a loose SiN···isoprene complex did not converge (cancelled after stalling); the entrance is supported by the seg1 climbing image and the reverse ring-opening TS/IRC instead.
- The **seg1 entrance CI** is a higher-order saddle (4 imaginary modes on OptTS); a clean first-order entrance TS was not isolated. Its electronic height (+2.6) is used as an entrance estimate.
- The earlier **concerted interV2→target+H** NEB climbing image was +108.9 kJ/mol (far above 25) and was **withdrawn** in favor of the stepwise route.
- The **entranceA(1,2)→interV2 rearrangement** NEB stalled at ~650 kJ/mol and was cancelled; the 1,4 route bypasses it.
- The **ring-closure IRC** was still descending at report time; endpoint connectivity is inferred from the scan + TS geometry.
- Single DFT level; no systematic functional/basis error bar, no higher-level benchmark, no dynamics/cross-sections/branching fractions, no solvation or finite-T free energies. Other C5H7NSi isomers and H-loss sites were not exhaustively excluded.

Failed/cancelled jobs and their retained partial files are preserved under `outputs/execution_jobs/` and referenced in `results.json` (operations carry status and failure_diagnosis where applicable).

## 8. Key execution records

Reactants/target: job_346885ab… (SiN), job_88e6090d… (isoprene), job_8fe24649… (H), job_a3c09564… (target). Channel: job_c9095571…. Intermediates: job_210ff98b… (interV2), job_c92f4d48… (inter3), job_188373c0… (inter4), job_bdb4aadb… (entranceC). Saddles: job_bd2ba573… (ringTS), job_47e14900… (hshiftTS), job_f3d6bfe3… (scissionTS). Paths/scans: job_4e52961c… (seg1), job_dc6a9c9e… (scission NEB), job_4ba7f42e… (Si–H7 scan), job_d16e576d… (C1–H7 scan), job_af1908bd… (ring-opening scan), job_3b87dcf7… (ring IRC), job_8b849cad… (H-shift IRC). Ladder: job_727a94d7…. Full SHA256-linked artifact list in `results.json`.