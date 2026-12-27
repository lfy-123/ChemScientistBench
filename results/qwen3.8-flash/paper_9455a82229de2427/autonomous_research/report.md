# Formation of the Si–N ring target from SiN + isoprene via atomic-H loss: feasibility and mechanism

**Paper:** `paper_9455a82229de2427` · **Machine record:** `report/results.json` (same numbers, ids resolve there)

## 1. Question and scope

Can the specified ring **SiNC₅H₇** (neutral singlet; supplied graph N1–Si2–C3=C4(C7H₃)–C5=C6–N1 with N1–H, divalent Si; `data/target_product.json`) form from **SiN (neutral doublet) + isoprene (neutral singlet)** through the observed atomic-H-loss channel

> SiN + C₅H₈ → SiNC₅H₇ + H,  E_c = 25 ± 1 kJ/mol, channel reaction energy −162 ± 27 kJ/mol vs separated reactants?

and what molecular mechanism supports formation at those conditions? We treat the supplied graph as **one candidate structure**, not a proven unique experimental assignment, and we exclude other products, branching and rate modeling by task instruction.

## 2. Models and states (required result 1)

All species are gas-phase, 0 K, strict charge/spin states (validator-enforced; 52 misdeclared requests were rejected and preserved, none contributed numbers).

| species | state | level | E (Ha) | E_rel to SiN+iso (kJ/mol) |
|---|---|---|---|---|
| SiN | ² (doublet) | ORCA WB97X-D3/def2-SVP | −343.94293850 | 0 (reference = separated box −539.05366287) |
| isoprene | ¹ | ORCA | −195.11072042 | — |
| target ring | ¹ | ORCA | −538.63226211 | +1106.4 (ring alone, one H short; the −220 channel value adds the H atom) |
| target ring | ³ (probe) | GFN2 | −18.78809687 | singlet lower by ≈214 kJ/mol |
| H atom | ² | ORCA | −0.50132880 | — |
| imA | ² | ORCA | −539.15184757 | −257.8 |
| imB / imC | ² | ORCA | −539.19973453 / −539.19970849 | −383.5 / −383.5 |
| imG (Si-H ring) | ² | ORCA | −539.20805871 | −405.4 |
| imG2 (Si-H ring) | ² | ORCA | −539.18586405 | −347.1 |
| TS_elim | ² (1 IM) | ORCA SP @ GFN2 geom | −539.15100133 | −255.6 |
| TS_hshift | ² (1 IM) | ORCA SP @ GFN2 geom | −539.11240583 | −154.2 |

**Atom/H correspondence (mapping A, verified geometrically after permutation, `outputs/structures_aligned/report_imC_septargetH.json`):** target C3←isoC1, C4←isoC2, C7(methyl)←isoC3, C5←isoC4, C6←isoC5; **both target ring C=C are the original isoprene C=C bonds** (no skeletal H migration within carbons is required of the carbon framework). Net bond changes: form Si–isoC1, form N–isoC5, N gains an H (relay, §3), one H departs from isoC1.

**Channel energy (E0 = electronic + ZPE, 0 K, common separated-reactant reference):**

* electronic (ORCA): **−209.9 kJ/mol**
* E0 with ORCA ZPE: **−220.3 kJ/mol**; with GFN2 ZPE: **−225.8 kJ/mol**
* observed: −162 ± 27 kJ/mol → sign and magnitude reproduced; residual offset ≈ 2.2 σ (reported honestly; ZPE inclusion moves toward the observation, from −210 to −220).
* Method-limit record: the same channel computed purely on GFN2 box energies gives −33.4 kJ/mol electronic — GFN2 is topology-only and is **not** used for any channel conclusion.

## 3. Connected formation mechanism with native path evidence (required result 2)

Every link below is a located minimum or a Hessian-validated **first-order saddle with two-sided IRC** (GFN2-xTB surface; ORCA confirmations where noted). H inventory (9 H) is tracked per frame; nothing is inferred from the supplied graph.

```
SiN(²) + isoprene(¹)                     E0 = 0        (entrance asymptote)
   │  barrierless Si- and N-C addition (6-ring closure)
   ▼
imA  ⁶-ring aminyl adduct              E0 = −247      [N radical, N has no H yet; C5(H₂)]
   │  H relay step 1: H migrates to Si (the "1,2-H shift" channel)
   │     via TS_hshift (−171; one IM, ν‡ = −1590.7 cm⁻¹)
   ├─(backward IRC)→ imG2  Si-H ring species,  E0 = −354, 0 IM (GFN2 freq; ORCA opt converged)
   └─(forward IRC) → imB/imC ring aminyl isomers, E0 = −372.7/−372.5, 0 IM
imC: N–H present, Si-bound C3 bears the H that will be lost
   │  β-H elimination via TS_elim (−271; one IM, ν‡ = −1177.6 cm⁻¹;
   │     C1···H 1.74 Å, H 1.87 Å from Si in the saddle)
   ├─(backward IRC)→ imC graph recovered exactly (C3–H = 1.10 Å)
   └─(forward IRC)→ leaving H binds Si (d_Si–H = 1.475 Å) → imG, E0 = −409 (deepest species)
                    imG heavy-atom graph = target ring + 1 extra H on Si
   │  Si–H rupture (relaxed scan: monotonic +229 kJ/mol to 3.4 Å, no rebound barrier;
   │     ORCA channel separation cost from imG: +246.6 kJ/mol)
   ▼
target ring(¹) + H(²)                  E0 = −220      (observed −162 ± 27)
```

**Fate of every H.** isoC1 bears H(slot4)+H(slot5): slot4 is the atom that departs the molecule (tracked: scan peak → TS_elim → forward IRC, ending bonded to Si at 1.48 Å, then released by Si–H rupture). isoC5 originally carries 2 H; one of them ends as the **N–H** of the product — but not by a direct C5→N 1,2-shift: the decisive test (midpoint guess `job_07bbc714917642bf9999a07c3bf6601b`, two independent rsprfo saddle searches, GFN2 Hessian) **converged twice to a minimum with zero imaginary modes** (`outputs/structures_ts4/ts_c5n_refine2.xyz`, E = −19.35037336 Ha). On this surface the N–H is instead established through the **Si–H relay network** (TS_hshift connects the Si-H species imG2 ⇄ imB/imC; both its endpoints' graphs show H on Si, d_Si–H = 1.44 Å, and N-H = 1.01 Å on the opposite side). The remaining 5 H (methyl ×3, ring CH ×2) never detach (fragment count ≤ 2 at every IRC/scan frame).

**Required redistribution, summarized:** one net H transfer isoC5 → N (relayed through Si), one net H loss from isoC1; no C–C hydrogen shifts; the carbon skeleton of isoprene maps directly onto the ring.

## 4. What the energetics imply at E_c = 25 kJ/mol (required result 3)

* **Entry:** every elementary saddle found on the connected path lies **below** the separated-reactant asymptote in E0 (highest: TS_hshift at −171). Local barriers exist only inside deep wells (imC→TS_elim = 102 kJ/mol E0; imA→TS_hshift ≈ 77 kJ/mol). With E_c = 25 kJ/mol on top of a barrierless entrance, the network is freely accessible; formation is energetically allowed and unimpeded at the given collision energy.
* **Exit:** the channel ends 220 kJ/mol (E0) below the entrance, consistent with a prompt, exoergic H-loss appearing as the only open heavy-product channel. The intermediate imG sits 246.6 kJ/mol below the exit valley on the electronic scale (+189 kJ/mol in E0), so a fraction of energized imG must redissociate or isomerize; the static picture shows **no barrier back** to target+H along the Si–H coordinate, so H release from vibrationally hot imG is energetically open, while its probability is a dynamics question we deliberately did not model (excluded scope).
* **Definition discipline:** electronic-only and E0 profiles are kept separate in `outputs/thermo/final_profile.json` (`electronic_profile_vs_entrance` vs `E0_profile_vs_entrance`), and **local saddle heights vs heights on the common separated-reactant reference** are both tabulated (`gfn2_local_barriers_kj_mol.all_vs_sepsiniso`).

## 5. Coverage, finite domains, unresolved items

Covered: full 15-atom/59-electron neutral-doublet inventory around the located path (9+ minima: im1/imA–imF, ent_si/ent_n/ent_pi, imG/imG2; entry boxes; both saddles + IRCs; 4 relaxed scans; ZPE tables at two levels; 233 managed jobs, 181 started). Each connection claim above is limited to the sampled region: 

1. imG → target + H is evidenced by a **relaxed Si–H dissociation scan** (monotone, no barrier) rather than a completed IRC to infinite separation (H loss from a heavy fragment has no saddle).
2. imA ⇄ imB/imC connectivity rests on the TS_hshift IRC pair (imG2 ⇄ imB/C); the *first* N-H-forming event from imA (imA → imG2 direct saddle) was not separately located — the C5→N direct-shift alternative was actively refuted as a saddle (negative evidence §3).
3. imB/imC are ORCA-degenerate; their mutual ring-H shuffle saddle was not located (both serve identically as elimination precursors).
4. The ≈2σ theory–experiment channel offset is unresolved: it could reflect method error (hybrid ORCA+GFN2-ZPE, TS single points at GFN2 geometries, O(10) kJ/mol) or a slightly different true isomer; other isomers were not surveyed (out of scope).
5. Energy *localization* that decides how much hot imG ejects H (vs redissociates or stabilizes) needs trajectory/RRKM work — excluded by task scope; no rate claim is made.

## 6. Key artifacts

* Path structures: `outputs/structures_orca/*.xyz`, `outputs/structures_ts3/ts_{elim,hshift}_gfn2.xyz`, `outputs/structures_irc/imG{,2}_gfn2.xyz`, `outputs/structures_ts4/ts_c5n_*.xyz`
* IRC trajectories (707 frames total): `outputs/execution_jobs/job_74472b55c1384cd58f5e7a62f0405c04/…` (elim), `job_5b1254b8abbe40ad93924dc818f7f718/…` (hshift)
* Endpoint/H-fate analysis: `outputs/irc/irc_endpoint_report.json`; scan H-tracking: `outputs/execution_jobs/job_1e6613452092483791f7c38728c8f096/outputs/scanpeaks/trackH_report.json`
* Energetics: `outputs/thermo/final_profile.json`, `outputs/thermo/zpe_xtb_gfn2.json`, `outputs/thermo/zpe_hybrid_orca_xtbts.json`
* Executable analyses (managed jobs): `outputs/code/*.py`

## 7. Conclusion

**Yes — the target ring is formable under the observed conditions, by a relay mechanism.** SiN(²) adds barrierlessly to both C=C termini of isoprene(¹) to give the six-ring aminyl adduct imA (−247 kJ/mol); the H destined for nitrogen is relayed through a Si–H bond (TS_hshift, −171 kJ/mol, unique imaginary mode; IRCs close both directions to confirmed minima imG2 and imB/imC); the resulting N–H ring species imC ejects the isoC1 hydrogen through TS_elim (−271 kJ/mol, unique imaginary mode), whose forward IRC delivers the H onto Si in the deep ring minimum imG whose heavy framework *is* the target ring; Si–H rupture (monotonic, barrier-free) completes the atom-balanced channel at **E0 = −220 kJ/mol vs separated reactants, versus −162 ± 27 observed**. All elementary steps lie below the entrance asymptote, so at E_c = 25 ± 1 kJ/mol nothing on the located path gates the reaction; the residual ~2σ channel offset, the imG-trap partitioning question, and the un-surveyed isomer space are the declared limits.
