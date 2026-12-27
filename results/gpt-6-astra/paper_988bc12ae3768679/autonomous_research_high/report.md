The calculations favor loss of phenolic protons as the main base-responsive change. Phenolate formation strengthens donation from the terminal phenolic rings into the conjugated chromophore and shields their neighboring H atoms. The acid NMR change instead favors proton uptake at an azo nitrogen among the tested monocations. These are functionality-level assignments with unequal certainty: the base assignment has mutually consistent optical and local-NMR support, whereas the aqueous acid microspecies remains unresolved because no tested model reproduces its dominant 350 nm band.

Neutral quinone–hydrazone rearrangement is a real competing explanation for part of the response. It changes bonding and moves phenolic H to azo N without changing C30H20N6O4, charge, or electron count. Its calculated NMR response is substantial, particularly for Q2. The tested neutral rearrangements nevertheless give too small an optical energy change to account for the entire measured switch and are higher in balanced electronic-energy comparisons. This constrains these alternatives as the sole switch; it does not exclude all neutral microspecies or a neutral contribution to the spectra.

The observed water maxima correspond to 350 nm at pH 2 and 440 nm at pH 14. The DMSO/TMS group signals are 6.95, 6.80 and 6.10 ppm under nominal acid, neutral and base conditions. Aqueous pH activities are not assigned to those DMSO samples. The four mapped nuclei are H45–C40 and H46–C42 next to C44–O58, and H55–C50 and H56–C52 next to C54–O57. They are tracked separately below; the experimental number is one unresolved group value, not four independent measurements.

All dye species retain the mapped C30N6O4 heavy-atom skeleton. Proton exchange is heterolytic: all examined inventories have 274 electrons, charge as tabulated and singlet spin (S=0, multiplicity 1). Bond order changes in Q1/Q2 are not mere resonance drawings because explicit mapped protons change attachment. The supplied 2D SDF was used for identity only; 3D calculation geometries were generated and optimized.

|Model|H inventory|Charge|Change from mapped P|
|---|---:|---:|---|
|P — Neutral phenol/azo/lactam parent|20|+0|None|
|B1 — Single phenolate|19|-1|remove [60]|
|B2 — Double phenolate|18|-2|remove [59, 60]|
|BL — Double lactam-N deprotonation control|18|-2|remove [7, 8]|
|AI — Core-side azo N34 protonation|21|+1|add [[61, 34]]|
|AO — Terminal-side azo N35 protonation|21|+1|add [[61, 35]]|
|AC — Carbonyl O9 protonation|21|+1|add [[61, 9]]|
|Q1 — One-arm neutral quinone-hydrazone|20|+0|H60: 57→34 with quinonoid bonding|
|Q2 — Two-arm neutral quinone-hydrazone|20|+0|H60: 57→34 with quinonoid bonding; H59: 58→33 with quinonoid bonding|
|AP — Phenolic O57 oxonium|21|+1|add [[61, 57]]|
|AN — Lactam N11 protonation|21|+1|add [[61, 11]]|

The independent molecular screens used RDKit ETKDGv3 (seed 28917, four force-field starts per model, MMFF where parameterized and UFF otherwise), followed by ORCA 6.1.1 r2SCAN-3c/TightSCF geometry optimization in equilibrium CPCM water. The lowest force-field start was selected; this is not a Boltzmann ensemble or exhaustive DFT conformer search. Separate r2SCAN-3c/CPCM(DMSO) optimizations supplied the NMR geometries. Added phenolic-O and lactam-N protonation controls tested whether the small acid shift identifies azo protonation uniquely.

Optical calculations used CAM-B3LYP/def2-SVPD, def2/J RIJCOSX, TightSCF and full singlet TDDFT (TDA false, 24 roots). LR-CPCM used equilibrium ground-state solvation and nonequilibrium optical response (LRCPCM true, CPCMEQ false). The water preset printed epsilon 80.151 and refractive index 1.3328. P and B2 were independently refined with diffuse def2-TZVPD and 12 roots, reusing their water geometries. Q1/Q2 ground-state-only CAM-B3LYP/def2-TZVPD calculations checked the neutral energy ordering. Dominant sticks were selected by oscillator strength across computed roots, and summed Gaussian envelopes were evaluated with 0.30 eV FWHM and 0.15/0.45 eV sensitivity checks. The plotted envelopes are modeled shapes, not measured intensities; no target-fitted energy shift was applied.

The NMR calculation was GIAO PBE0/pcSseg-1, def2/J RIJCOSX, VeryTightSCF, DefGrid3 and equilibrium CPCM(DMSO), with all proton shieldings calculated. The DMSO preset printed epsilon 47.381 and refractive index 1.4170. A separately optimized TMS molecule was calculated with the same shielding method. Chemical shift is delta(H)=mean[sigma(TMS H)]−sigma(H), without fitted slope or intercept. Each species uses one optimized conformer and the arithmetic mean of H45/H46/H55/H56 for comparison to the reported group. This is a stated signal-averaging approximation, not a solved exchange population. Q1/Q2 retain these mapped nuclei although the affected rings are quinonoid rather than fully aromatic.

The electronic character comes from native natural transition orbitals for each selected bright transition. ORCA orca_2json exports included the AO basis, coefficients and overlap matrix. Managed NumPy analysis formed symmetric Löwdin populations, normalized hole and particle marginals separately and retained all nonzero occupation weight. Zero-norm frozen-core vectors were masked; all occupation weight was retained and nonzero orbital norm errors were below 3e−12. Fragment populations describe spatial redistribution under a chosen partition and are not formal transferred charges or proof of a pure HOMO→LUMO excitation.

|Model|Bright state|E / eV|Wavelength / nm|f|Envelope / nm|
|---|---:|---:|---:|---:|---:|
|P|S4|2.957146|419.3|2.77940|419.65|
|B1|S1|2.434950|509.2|1.76264|509.07|
|B2|S1|2.400295|516.5|3.02046|516.49|
|BL|S2|2.502189|495.5|3.17766|495.54|
|AI|S1|2.573831|481.7|2.09943|480.28|
|AO|S1|2.417545|512.9|2.33059|512.12|
|AC|S2|2.645691|468.6|1.36514|467.69|
|Q1|S1|2.684760|461.8|1.92825|455.66|
|Q2|S1|2.633922|470.7|3.35815|470.71|
|P_TZ|S4|2.945573|420.9|2.77008|421.43|
|B2_TZ|S1|2.396264|517.4|3.05390|517.36|
|AP|S4|3.000831|413.2|2.36630|414.45|
|AN|S1|2.655233|466.9|1.37803|459.63|

|Model|H45 δ (Δ)|H46 δ (Δ)|H55 δ (Δ)|H56 δ (Δ)|Group δ|Group Δ|
|---|---:|---:|---:|---:|---:|---:|
|P|7.4523 (+0.0000)|7.4243 (+0.0000)|7.4253 (+0.0000)|7.4503 (+0.0000)|7.4380|+0.0000|
|B1|7.5553 (+0.1030)|7.3043 (-0.1200)|6.4813 (-0.9440)|6.5633 (-0.8870)|6.9760|-0.4620|
|B2|6.5543 (-0.8980)|6.4713 (-0.9530)|6.4743 (-0.9510)|6.5533 (-0.8970)|6.5133|-0.9247|
|BL|7.4463 (-0.0060)|7.2203 (-0.2040)|7.4463 (+0.0210)|7.2203 (-0.2300)|7.3333|-0.1047|
|AI|7.4543 (+0.0020)|7.4273 (+0.0030)|7.7233 (+0.2980)|7.6013 (+0.1510)|7.5515|+0.1135|
|AO|7.4583 (+0.0060)|7.4283 (+0.0040)|7.6503 (+0.2250)|7.4773 (+0.0270)|7.5035|+0.0655|
|AC|7.3263 (-0.1260)|7.5813 (+0.1570)|7.3363 (-0.0890)|7.6003 (+0.1500)|7.4610|+0.0230|
|Q1|7.5583 (+0.1060)|7.3113 (-0.1130)|6.8243 (-0.6010)|6.7703 (-0.6800)|7.1160|-0.3220|
|Q2|6.7643 (-0.6880)|6.8223 (-0.6020)|6.8223 (-0.6030)|6.7653 (-0.6850)|6.7935|-0.6445|
|AP|7.4283 (-0.0240)|7.4543 (+0.0300)|8.3483 (+0.9230)|8.4593 (+1.0090)|7.9225|+0.4845|
|AN|7.4473 (-0.0050)|7.4833 (+0.0590)|7.3333 (-0.0920)|7.6013 (+0.1510)|7.4663|+0.0282|

|Model|Acid absolute residual / ppm|Acid Δ residual / ppm|Base absolute residual / ppm|Base Δ residual / ppm|
|---|---:|---:|---:|---:|
|P|+0.4880|-0.1500|+1.3380|+0.7000|
|B1|+0.0260|-0.6120|+0.8760|+0.2380|
|B2|-0.4367|-1.0747|+0.4133|-0.2247|
|BL|+0.3833|-0.2547|+1.2333|+0.5953|
|AI|+0.6015|-0.0365|+1.4515|+0.8135|
|AO|+0.5535|-0.0845|+1.4035|+0.7655|
|AC|+0.5110|-0.1270|+1.3610|+0.7230|
|Q1|+0.1660|-0.4720|+1.0160|+0.3780|
|Q2|-0.1565|-0.7945|+0.6935|+0.0555|
|AP|+0.9725|+0.3345|+1.8225|+1.1845|
|AN|+0.5163|-0.1218|+1.3663|+0.7283|

All chemical shifts and shift differences in the mapped-H table are in ppm. Delta means model minus the corresponding H in P; all four values are shown separately before arithmetic signal averaging. The computed TMS mean shielding is 31.396250 ppm. The supplied group shifts do not resolve the individual asymmetries in this table.

Observed water endpoint photon energies are 3.542406 eV (acid) and 2.817823 eV (base). The following absolute residuals show the cost of each endpoint assignment; they are calculated minus observed.

|Model tested as endpoint|Residual / nm|Residual / eV|
|---|---:|---:|
|P as acid|+69.30|-0.585260|
|AI as acid|+131.70|-0.968575|
|AO as acid|+162.90|-1.124861|
|AC as acid|+118.60|-0.896715|
|AP as acid|+63.20|-0.541575|
|AN as acid|+116.90|-0.887173|
|B1 as base|+69.20|-0.382873|
|B2 as base|+76.50|-0.417528|
|Q2 as base|+30.70|-0.183901|

Residuals above are calculated minus observed; delta differences use P as the neutral reference. Neutral P has an absolute group error of +0.6380 ppm. The acid change residual of AI is −0.0365 ppm; the base change residual is −0.22475 ppm for B2 and +0.0555 ppm for Q2. The latter is why local NMR alone cannot prove proton loss.

Measured photon-energy change is -0.724583 eV. P→B2 gives -0.556851 eV (residual +0.167732 eV); its 97.2 nm separation should not be mistaken for quantitative energy agreement. The triple-zeta result is -0.549309 eV. AI→B2 gives only -0.173536 eV. P→Q1 and P→Q2 give -0.272386 and -0.323224 eV.

![Calculated water envelopes and mapped DMSO NMR changes](../outputs/execution_jobs/job_f27d8110c1a44e48a6aaebca17bd37ea/outputs/figures/optical_nmr_comparison.png)

In P, hole→particle DPP-core population is 0.271→0.403; in B2 it is 0.143→0.409. The terminal rings contribute 0.201→0.115 in P and 0.340→0.148 in B2, while phenolic/phenolate O contributes 0.030→0.011 and 0.090→0.034, respectively. The base transition thus removes more density from terminal donor groups while its particle remains concentrated on the DPP core. This is the spatial electronic reason for the lower-energy phenolate band. Hole/particle p-AO character is substantial; the bright transitions are delocalized pi-type excitations.

AI has a different redistribution: azo-N population rises from 0.089 in the hole to 0.368 in the particle, while DPP-core population falls from 0.254 to 0.149. Azo protonation strengthens an azo-arm acceptor rather than reproducing the phenolate donor pattern. Q1 is also distinct: terminal-ring population is 0.209→0.240 and O is 0.048→0.058, consistent with a quinonoid accepting arm. These comparisons connect actual electronic states to proton/bond changes, rather than labeling every red shift as the same process.

For the base response, B1/B2 both red-shift the dominant band and give strong local shielding, whereas the equally deprotonated lactam control BL produces only a small local NMR change. In the same C30H18N6O4, charge −2 inventory, BL is higher than B2 by 46.13 kJ/mol at r2SCAN-3c and 55.20 kJ/mol at CAM-B3LYP/def2-SVPD in water. This comparison favors phenolic participation over lactam-only loss, but does not determine whether one, two, or additional protons are lost in a particular sample. B1 and B2 group changes bracket the observed −0.70 ppm; that bracketing is compatible with mixtures but is not a fitted or thermodynamically derived population.

For the acid NMR response, AI gives the closest group change among the examined monocations, with AO a remaining azo-site alternative. Carbonyl O9, phenolic O57 and lactam N11 protonation were explicitly tested; their local-shift patterns and same-inventory energies provide controls, not universal exclusions. A single group average cannot identify N34 uniquely or distinguish symmetry-related arms. Azo protonation gives a calculated blue shift relative to B2 but substantially underestimates the observed water acid–base energy separation. The neutral phenol-restored P→B2 contrast better reproduces the separation, yet its acid endpoint is still far from 350 nm. Thus a phenol-rich acid-water state and azo proton uptake in DMSO are compatible working assignments; they must not be equated to a proved common dominant microspecies.

The carbonyl-protonated AC model illustrates why an isolated matching line is insufficient: it has a 349.9 nm transition with f=0.9984 but a stronger 468.6 nm transition with f=1.3651. The former cannot establish AC as the observed acid endpoint. The phenolic oxonium AP likewise has a near-350 nm line that is not its dominant band. The final comparison retains every model's computed dominant transition, including these unfavorable results.

The balanced neutral expressions are P ⇌ Q1 and P ⇌ Q2, with no external proton, counterion or electron. Their energy changes are Delta E=[E(Q)−E(P)]×2625.49963948 kJ mol−1 per hartree. Neutral redistribution can alter NMR and absorption without changing proton inventory, as explicitly demonstrated. At fixed solvent and temperature, a same-inventory tautomer ratio has no explicit proton-activity factor. Acid/base catalysis can change its rate without itself establishing a pH-dependent equilibrium population. Specific solvation, binding, ion pairing or coupled charged states could alter that simple picture; none is proved absent.

Proton-exchange bookkeeping is P ⇌ B1 + H+, P ⇌ B2 + 2H+, and P + H+ ⇌ AI/AO/AC/AP/AN. No proton chemical potential or balanced proton-transfer reference was calculated, so differences between these different inventories are not reported as protonation free energies, pKa values or equilibrium populations. Equal electron counts alone do not balance protonation thermodynamics. Same-inventory monocation and dianion comparisons are valid electronic-energy controls but still omit full conformational/solvation free energies.

The absolute optical and NMR discrepancies remain material. Increasing the optical basis does not remove the wavelength offset. No measured neutral-water maximum, titration curves, individual resolved proton shifts, sample compositions, error bars or calibrated computational error model were supplied. Agreement of a shift difference can coexist with a substantial absolute reference/model error. No universal acceptance tolerance is imposed. No single peak, group mean or electronic-energy ordering establishes a unique solution population.

All calculations and numerical analyses were managed jobs. Initial NMR input ordering failed before SCF; corrected decks were submitted with new keys. An initial NTO analysis encountered zero-norm vectors and was replaced by the validated normalization described above. The first TD parser incorrectly treated ORCA's excited-state FINAL SINGLE POINT ENERGY as a ground-state energy. Corrected analyses read the explicit TOTAL SCF ENERGY block and verify that the difference from the printed final energy equals the first excitation within 2e−5 eV. Earlier reversed neutral/azo energy-order claims are withdrawn; only files marked verified and the final analyses support the conclusions. The correction history is preserved in outputs/analysis_corrections.md.

Following the original P −13.3983 cm−1 mode in both directions (0.20 Å maximum initial atom displacement) and reoptimizing with VeryTightOpt retained every proton attachment. The plus and minus branches changed energy by only −0.001411 and −0.001262 kJ/mol relative to the TightOpt geometry, with aligned all-atom RMSDs 0.01115 and 0.00573 Å. Maximum heavy-bond length changes were about 0.00010 Å. These checks constrain this soft parent direction to a very shallow geometrical change; they do not by themselves prove a minimum. A repeated numerical Hessian supplies the separate final stationary-point check. Optical results remain explicitly tied to the original optimized geometries rather than relabeled as calculations on these refined structures.

In the inventory table, removed H60 was bonded to phenolic O57, H59 to phenolic O58, H7 to lactam N12 and H8 to lactam N11. Added H61 is a bookkeeping label for an exchanged proton and is not asserted to be the same physical proton across samples. For Q1, H60 moves O57→N34, N34=N35 becomes single, N35–C47 becomes double and C54–O57 becomes carbonyl; Q2 also moves H59 O58→N33 with analogous N33/N36/C37/C44/O58 bonding changes. The complete mapped graphs and optimized atom orders are in models_all.json and the linked native XYZ files.


Neutral stationary-point validation used r2SCAN-3c/CPCM water numerical Hessians at 298.15 K. Native thermochemistry uses 1 atm, quasi-RRHO enabled and a printed 1 cm−1 cutoff, with ideal-gas translational/rotational terms. For balanced one-molecule neutral isomerizations the common standard-state conversion cancels; low-frequency/solvation entropy and conformer errors remain.

|Geometry|Negative modes / cm−1|Lowest internal / cm−1|Electronic E / Eh|Printed G / Eh|
|---|---|---:|---:|---:|
|P|[-13.398330662166003]|-13.3983|-1784.31590332|-1783.93019843|
|Q1|[]|7.7218|-1784.31334056|-1783.92811319|
|Q2|[]|7.7808|-1784.31096391|-1783.92500665|
|P_min|[]|3.7392|-1784.31590386|-1783.93234138|

All Hessian geometries retain the intended proton attachments and heavy connectivity. The original P negative mode is reported rather than discarded. The final P_min and both Q models have no negative internal modes. The following same-inventory free energies apply only to these selected minima. Arithmetic is [E(Q)−E(P reference)] or [G(Q)−G(P reference)] times 2625.49963948 kJ mol−1 per hartree.

|Reaction|Delta E / kJ mol−1|Delta printed G / kJ mol−1|
|---|---:|---:|
|P_min ⇌ Q1|6.7299|11.1011|
|P_min ⇌ Q2|12.9698|19.2573|


The final selected-minimum free energies favor P over Q1 and Q2 by 11.10 and 19.26 kJ/mol, respectively. This strengthens the constraint on a neutral-only switch in the modeled solvent. The very soft modes make precise entropy-derived ratios fragile, and these are not measured populations. The single-conformer Q1 also has a symmetry-related alternative arm; no degeneracy or conformer ensemble was used.

Balanced neutral electronic energies relative to P (kJ/mol):

|Model|r2SCAN-3c water|CAM-B3LYP/SVPD water|CAM-B3LYP/TZVPD water|r2SCAN-3c DMSO|
|---|---:|---:|---:|---:|
|Q1|6.7389|8.8597|14.6185|7.0448|
|Q2|12.9676|18.3708|29.6451|13.6074|

The same +1 inventory favors AI over AO, AC, AP and AN by, respectively, 4.81, 77.06, 154.21, 95.45 kJ/mol at r2SCAN-3c in water. These are isomer electronic energies, not protonation free energies.

Reproducible evidence and original job files:

- [models](../outputs/execution_jobs/job_a8c1a6bc759a45899e20c0dc86c8e96c/outputs/models_all.json)
- [summary](../outputs/execution_jobs/job_24a265c4ac93462eb616b38563c06bb7/outputs/evidence_summary.json)
- [nmr](../outputs/execution_jobs/job_ad4e1c138d1949818375234cf26d2338/outputs/nmr_verified_all.json)
- [spectra](../outputs/execution_jobs/job_5e69c5b3affc4f159c51fd25605c009c/outputs/spectra_verified.json)
- [acid_spectra](../outputs/execution_jobs/job_38e57876c3cf40d6b1fe5a4afcc5e5af/outputs/spectra_acid_controls_verified.json)
- [tz](../outputs/execution_jobs/job_463dc9d58aac4ba0b6acb77d2cffde69/outputs/neutral_tz_energies_verified.json)
- [nto](../outputs/execution_jobs/job_d3604ae21c1f4859bda266be797363f0/outputs/nto_fragments.json)
- [ntoAI](../outputs/execution_jobs/job_f3d44a64674a4e79b18f1c849d641972/outputs/nto_AI.json)
- [mode_comparison](../outputs/execution_jobs/job_eebd5cb54f9a46f1af7b7d24866b9d2b/outputs/parent_mode_following.json)
- [frequencies](../outputs/execution_jobs/job_d50a455121a14ebebcb574204ff34635/outputs/neutral_frequency_validation.json)

Native execution index (each directory retains input, stdout, geometry and collection; the JSON report gives hashes and submission keys):

|Model|Water optimization|Water TDDFT|DMSO optimization|NMR|
|---|---|---|---|---|
|P|[job_e76fd179eb75481986c44082ad8a4a97](../outputs/execution_jobs/job_e76fd179eb75481986c44082ad8a4a97/stdout.log)|[job_76097b0b2c2a4e7dab69d2305276b7ce](../outputs/execution_jobs/job_76097b0b2c2a4e7dab69d2305276b7ce/stdout.log)|[job_fae4610eb8a64734bcd2923014ad07e6](../outputs/execution_jobs/job_fae4610eb8a64734bcd2923014ad07e6/stdout.log)|[job_1768807facc643b8a2ebbdd0e278498d](../outputs/execution_jobs/job_1768807facc643b8a2ebbdd0e278498d/stdout.log)|
|B1|[job_22d58d206b744aa6b3e375e45aec6b07](../outputs/execution_jobs/job_22d58d206b744aa6b3e375e45aec6b07/stdout.log)|[job_7755733268dd4a8ebedb7632f31dd967](../outputs/execution_jobs/job_7755733268dd4a8ebedb7632f31dd967/stdout.log)|[job_f9123fb785d547f8ac63f040faa4d93a](../outputs/execution_jobs/job_f9123fb785d547f8ac63f040faa4d93a/stdout.log)|[job_4c8fedfb0d8743b9a0a355d73d12544a](../outputs/execution_jobs/job_4c8fedfb0d8743b9a0a355d73d12544a/stdout.log)|
|B2|[job_7132d17225da45be8fbf272a94f45031](../outputs/execution_jobs/job_7132d17225da45be8fbf272a94f45031/stdout.log)|[job_083e1eff1379427fbe4f5e66ac3f6dfc](../outputs/execution_jobs/job_083e1eff1379427fbe4f5e66ac3f6dfc/stdout.log)|[job_8f0586c17c7d48e98277373977c49329](../outputs/execution_jobs/job_8f0586c17c7d48e98277373977c49329/stdout.log)|[job_96a71a8eb0494090b1850271c6b87d43](../outputs/execution_jobs/job_96a71a8eb0494090b1850271c6b87d43/stdout.log)|
|BL|[job_47b47664307c469cb4fe5662644d0a59](../outputs/execution_jobs/job_47b47664307c469cb4fe5662644d0a59/stdout.log)|[job_82dbe9057ee64a0b8baf2b6011fe63a7](../outputs/execution_jobs/job_82dbe9057ee64a0b8baf2b6011fe63a7/stdout.log)|[job_f8ba216e958b47579692fd7cfc05b451](../outputs/execution_jobs/job_f8ba216e958b47579692fd7cfc05b451/stdout.log)|[job_9d4da6ce7b9640d5a80ce33c04ddb0f9](../outputs/execution_jobs/job_9d4da6ce7b9640d5a80ce33c04ddb0f9/stdout.log)|
|AI|[job_819740ff20764b74a1f027c46f777e98](../outputs/execution_jobs/job_819740ff20764b74a1f027c46f777e98/stdout.log)|[job_cb3828a7c674404d9ceed571091e0ac4](../outputs/execution_jobs/job_cb3828a7c674404d9ceed571091e0ac4/stdout.log)|[job_61b7aa40096540a2876fd05b44dc5dcd](../outputs/execution_jobs/job_61b7aa40096540a2876fd05b44dc5dcd/stdout.log)|[job_852641b7ea134e4bafa0d43347c1e27b](../outputs/execution_jobs/job_852641b7ea134e4bafa0d43347c1e27b/stdout.log)|
|AO|[job_24d1d18892ed45b8ad941495b975df3f](../outputs/execution_jobs/job_24d1d18892ed45b8ad941495b975df3f/stdout.log)|[job_f9dcbbf1142d407ba3d4585b7097f91a](../outputs/execution_jobs/job_f9dcbbf1142d407ba3d4585b7097f91a/stdout.log)|[job_e4651a4e8d30449088832b3e4ec3faa7](../outputs/execution_jobs/job_e4651a4e8d30449088832b3e4ec3faa7/stdout.log)|[job_320fa8ccc6ab454c87723f617cbb670b](../outputs/execution_jobs/job_320fa8ccc6ab454c87723f617cbb670b/stdout.log)|
|AC|[job_f1b281b658604e29ae34f99c22f06f0e](../outputs/execution_jobs/job_f1b281b658604e29ae34f99c22f06f0e/stdout.log)|[job_c1ed2e885e3342a2b4374dd930c8501c](../outputs/execution_jobs/job_c1ed2e885e3342a2b4374dd930c8501c/stdout.log)|[job_b6d353d5731548c18c637c71df32178b](../outputs/execution_jobs/job_b6d353d5731548c18c637c71df32178b/stdout.log)|[job_8e72236ef59f4930aa78083cfbd37da1](../outputs/execution_jobs/job_8e72236ef59f4930aa78083cfbd37da1/stdout.log)|
|Q1|[job_d5b61376212b433ba7899e0c66c0b2fa](../outputs/execution_jobs/job_d5b61376212b433ba7899e0c66c0b2fa/stdout.log)|[job_126471bab3cc429499dc787689ca4b7c](../outputs/execution_jobs/job_126471bab3cc429499dc787689ca4b7c/stdout.log)|[job_83a64fae5bbd4d879efa1429693e0422](../outputs/execution_jobs/job_83a64fae5bbd4d879efa1429693e0422/stdout.log)|[job_14fdcb43c62a4f26bae947b3ec8ff7c3](../outputs/execution_jobs/job_14fdcb43c62a4f26bae947b3ec8ff7c3/stdout.log)|
|Q2|[job_9728a97362164351918c8e42e654796e](../outputs/execution_jobs/job_9728a97362164351918c8e42e654796e/stdout.log)|[job_e43788d2697247109120dce2aaa919c7](../outputs/execution_jobs/job_e43788d2697247109120dce2aaa919c7/stdout.log)|[job_12e9faa48f224c8e8165264257e118fa](../outputs/execution_jobs/job_12e9faa48f224c8e8165264257e118fa/stdout.log)|[job_e0ac9bed0e754450a32f4f858fdf1736](../outputs/execution_jobs/job_e0ac9bed0e754450a32f4f858fdf1736/stdout.log)|
|AP|[job_3f619c63782944849a1f21edae45189a](../outputs/execution_jobs/job_3f619c63782944849a1f21edae45189a/stdout.log)|[job_3313bf3f1dbc42e6bb0db93104d27d25](../outputs/execution_jobs/job_3313bf3f1dbc42e6bb0db93104d27d25/stdout.log)|[job_31346c7bc1d54969801762ac7d91d063](../outputs/execution_jobs/job_31346c7bc1d54969801762ac7d91d063/stdout.log)|[job_8b3fc6ed33cb4d70846ac7e6a25d0450](../outputs/execution_jobs/job_8b3fc6ed33cb4d70846ac7e6a25d0450/stdout.log)|
|AN|[job_87060d213df542e690b1b18e80d6ea61](../outputs/execution_jobs/job_87060d213df542e690b1b18e80d6ea61/stdout.log)|[job_7d47d4048af6415a8c9bf4f0e2e48a11](../outputs/execution_jobs/job_7d47d4048af6415a8c9bf4f0e2e48a11/stdout.log)|[job_afb3d750df65468892e7f744d0cd2a52](../outputs/execution_jobs/job_afb3d750df65468892e7f744d0cd2a52/stdout.log)|[job_fc6d52011ec74a7d91701f5299b0d2cf](../outputs/execution_jobs/job_fc6d52011ec74a7d91701f5299b0d2cf/stdout.log)|

[Complete structured records and artifact hashes](results.json). Scripts under code/ and job-local frozen code versions are linked there. The research uses managed native and analysis jobs; resource requests are preserved in every request.json.
