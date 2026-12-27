# Thiolate Addition to Electron-Deficient [3]Dendralene Enones PI1/PI2
## Computational Study Report — MeS⁻/MeSH, CHCl₃, 298.15 K, 1 M standard state

**Schema:** research-submission/v1-20261014 · **Date:** 2026-11-17
**Substrates:** PI1 = dimethyl (2Z,4E)-3-(5-oxocyclopent-1-en-1-yl)hexa-2,4-dienedioate (C₁₃H₁₄O₅); PI2 = 6-oxocyclohex-1-en-1-yl analog (C₁₄H₁₆O₅).

---

## Methods summary

1. **Seed construction** (`code/build_seeds.py`): full Lewis-structure enumeration of every plausible σ-adduct anion (A\*), cyclized anion (CyA\*), neutral monoaddition product (P\*), neutral cyclized product (CyN\*), and bis-thioether (P2\*) for both substrates, 2 conformers each (175 species), explicit charges/spins (all singlets).
2. **GFN2-xTB screening** (Action `optimize_geometry`, xtb 6.7.1, tight): all 175 species optimized; bond-order/connectivity validation via .wbo.
3. **DFT verification** (ORCA 6.1.1 native, 44 decks): wB97X-D3/def2-SVP, TightOpt + Freq, SMD(chloroform). 43/44 converged to true minima (0 imaginary frequencies); PI2_CyA_c4_21_O did not converge and is excluded. ORCA "Final Gibbs" (gas 1 atm, on SMD surfaces) converted to the 1 M solution standard state by +RT ln(24.46) = **+1.895 kcal/mol per solute** (cancels for Δn=0 reactions; −1.895 for bimolecular associations).
4. **Path searches** (Action `search_reaction_path`, pysisyphus + GFN2, 9 images, climb): 6 intramolecular ring-closure NEBs and 6 bimolecular addition NEBs. The addition NEBs are **discarded as unphysical** (restricted-open-shell variational collapse along the stretched S–C coordinate produces monotonically downhill ~200–280 kcal "profiles"); the ring-closure NEBs keep all σ-bonds intact and are reported as qualitative barrier evidence (electronic, no ZPE).

## Key results (ΔG, kcal/mol, DFT//SMD(Chloroform), 1 M, 298.15 K)

### (1) PI1 monoaddition site preference — unresolved among three exergonic pools
PI1 + MeS⁻ → σ-adduct anion: **β′-O-enolate S@C21 −18.6; β′-C S@C21 −15.6; α S@C2 −12.5; δ S@C5 −9.8** (1,2-addition to ring ketone −0.9; β S@C3 +7.1 excluded). The three leading manifolds (β′, α, δ) lie within ~9 kcal/mol and all interconvert with MeS⁻ through low-barrier reversible addition; no single site is uniquely selected. β′ attack is the thermodynamic thiolate sink **as an anion** but is kinetically reversible.

### (2) PI1: simple addition vs cyclization — cyclic endpoint, accessible route from the α-pool
- Neutral isomer ladder (C₁₄H₁₈O₅S): **CyN-c5_21k (5,5-fused cyclopentanone, SMe at C21… C5–C21 bond) = 0.0**, g45 +10.6, d54 +11.7, a23 +12.6, a25 +13.2, b32 +13.9, CyN-c4_21k +17.4, bp20 +18.6, CyN-c2_21k +19.2.
- Net PI1 + MeSH → product: cyclic **−17.5** vs best simple −6.9 (g45), −5.8 (d54), −4.9 (a23); simple β′-Michael product +1.1.
- Mechanism: after fast reversible α-addition (−12.5), the α-anion pool cyclizes across C5–C21 to the fused bicyclic alkoxide CyA_c5_21_O (**−3.6** from the α-pool) whose proton transfer from MeSH is mildly exergonic (**−1.4**). Alternative closures: 4-exo C4–C21 +10.0, 5-exo C2–C21 +12.7, retro-Claisen +7.8, β′-aldol +2.9 (all relative to their best open anions).
- **Endpoint vs route:** the cyclic product is the thermodynamic endpoint by 10–20 kcal/mol; the GFN2-NEB ring-closure barrier from the α-anion is ~+33 (electronic, upper-bound quality) with reaction energy −13. Cyclization therefore proceeds under thermodynamic control via reversible thiolate addition — the system samples pools until the C5–C21 closure + irreversible-enough PT drains it. The simple products are metastable (within reach of reversal: PT endergonicities for open α/δ anions +7.6/+4.0 keep them in exchange with their anions).

### (3) Second MeSH addition to a PI1 monoadduct — thermodynamically competitive, not dominant
P_mono + MeSH → P_bis (bis-thioether, C₁₅H₂₂O₅S₂ ladder: d54_a23 0.0, bp20_g45 +2.1, a23_g45 +3.8, a23_bp20 +12.5):
- ΔG₂ⁿᵈ from d54 **−10.7**, from a23 **−11.6**, from g45 −7.4/−5.8, from bp20 −15.5/+0.9.
- Competing against the mono-cyclic endpoint: (P2 − [CyN + MeS⁻/MeSH exchange]) = **+1.0 to +3.1 kcal/mol**. I.e. the bis-addition is ~isoergonic with stopping at the fused cyclic product; the incremental free energy (≈ −11 kcal/mol onto a simple monoadduct) is real but the cyclic well is equally deep, so the observed fraction of bis-product is governed by rates (which monoadduct pool is trapped, and how fast cyclization drains the α-pool), not by a large thermodynamic preference.

### (4) PI2: product-class stability including competing cyclic connectivities
Neutral isomer ladder (C₁₅H₂₀O₅S): **CyN-c5_21k = 0.0**, g45 +10.1, d54 +12.0, a23 +14.6, bp20 +17.7, **CyN-c2_21k +17.7, CyN-c4_21k +20.0**. Net PI2 + MeSH → cyclic **−19.4**, simple best −9.3 (g45). Both substrates put the C5–C21 closure far below the competing C2–C21 (~+18–20) and C4–C21 (~+17–20) cyclic connectivities; PI2's alternatives are slightly further above, and PI2's α-pool → cyclized-anion step is stronger (**−10.7** vs −3.6 in PI1; NEB ΔE −19.7/−21.6 vs −13.1).

### (5) Which PI2 connectivities are accessible; PI1/PI2 contrast
Anion manifolds: β′-C −17.1 (best), β′-O −14.0, α −13.0, δ −11.7 — all reversible. Accessibility of the cyclic class comes from the α-pool closure (−10.7; NEB barrier ~+42/+37 electronic, reaction −20/−22, converged path) followed by PT. The c4_21 closure is only +3.1 from the δ-pool in the anion but its neutral class sits +20 above the sink, and the DFT anion for it failed to converge — it is thermodynamically excluded; c2_21 similar (+17.7 neutral, anion +3.1). The **PI1/PI2 contrast** is quantitative, not qualitative: same global-minimum class (fused C5–C21), but PI2's cyclization driving force is 7–9 kcal/mol larger (anion ΔG, NEB ΔE, neutral net), PI2's ring-enolate geometry better preorganizes for 5-exo-trig-type closure onto the ring β′-carbon, and PI2's competing simple pools (PT endergonicities 4.3–8.2) stay in equilibrium longer, feeding the cyclic sink; PI1's shallower cyclic well (+3.6 from the pool, PT only −1.4) allows substantial product escape into the 10–12 kcal/mol-above simple/isomeric products, and leaves the door open for the second MeSH addition (Δ ≈ +1 kcal vs cyclic).

### (6) Robustness / sensitivity
- **xTB vs DFT (addition ladder):** ordering β′ > α/δ preserved; xTB overbinds thiolate addition by ~25–35 kcal/mol (β′-O −52.1 → −18.6; α −39.7 → −12.5; δ −41.6 → −9.8) and slightly inverts α/δ. All conclusions are drawn from DFT; xTB used for screening/conformers only.
- **Conformer spread** (xTB, per species): ≤ 0.7 kcal/mol for the cited species — site ordering robust.
- **Standard-state:** Δn≠0 steps shift by 1.895 kcal/mol; conclusions (site ordering, cyclic-vs-simple gaps ≥ 10, PT signs) are insensitive to ±2.
- **Path evidence:** 6 ring-closure NEBs converged/partial with smooth profiles; addition NEBs artifacted (restricted GFN2) and are excluded; no DFT TS refinements were affordable within the resource budget — barrier magnitudes carry ±10 kcal/mol method uncertainty, used only qualitatively (endpoint ≠ route distinction rests on thermodynamics).

## Deliverables
- `report/results.json` — structured claims with evidence links.
- Native evidence: `outputs/execution_jobs/` (ORCA, xTB, pysisyphus job trees), `outputs/xtb_screen_raw/`, analysis: `outputs/dft_thermo.json` (job_6d1446d8…), `outputs/dft_final_analysis.json` (job_14af335d…), `outputs/neb_summary.json` (job_6afccaa9…), `outputs/xtb_screen_analysis.json`; scripts in `code/`; log `research/research_log.md`.
