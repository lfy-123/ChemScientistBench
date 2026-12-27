# Acid–base response of dye 2a: net proton exchange vs internal redistribution

**Question.** Which molecular changes explain the combined acid–base optical and NMR observations of dye 2a, and what evidence distinguishes net changes in proton inventory from internal proton or bonding rearrangements within the same inventory?

**Answer (partial).** The base response is a net proton-inventory change: loss of the phenolic protons gives phenolate species whose bright state is phenolate-to-DPP charge transfer, red-shifting the band (computed N0->D2 0.59 eV vs observed 0.725 eV acid/base shift) and shifting all four ortho aromatic H upfield (D2 mean -0.77 vs observed -0.70 ppm), so the bis-phenolate best fits jointly. Internal redistribution within the unchanged neutral inventory (hydrazone and lactim tautomers) is higher in energy, pH-independent and lacks the CT shift, so it does not account for the switch within the computed alternatives. On the acid side, no modeled net-protonated species reproduces the pH 2 band (azo- and carbonyl-protonated cations are red-shifted); acid NMR is directionally consistent with azo protonation, but the acid site remains unresolved.

## Models and proton bookkeeping

| ID | Description | Charge | Mult | nH | Electrons | Inventory change vs N0 | E rel. same inventory (kcal/mol) |
|---|---|---|---|---|---|---|---|
| A2_N34N33 | Bis-azonium dication: H+ added at azo N34 and N33 (net +2 H+) | +2 | 1 | 22 | 274 | net proton gain: net dH = +2; H present vs N0 added at: H on N33, H on N34; H removed from: none | 0.0 |
| A_N34 | Azonium cation: H+ added at azo N34 (net +1 H+) | +1 | 1 | 21 | 274 | net proton gain: net dH = +1; H present vs N0 added at: H on N34; H removed from: none | 0.0 |
| A_N35 | Azonium cation: H+ added at azo N35 (net +1 H+) | +1 | 1 | 21 | 274 | net proton gain: net dH = +1; H present vs N0 added at: H on N35; H removed from: none | 1.2 |
| A_O10 | Carbonyl-protonated cation: H+ added at lactam carbonyl O10 (net +1 H+) | +1 | 1 | 21 | 274 | net proton gain: net dH = +1; H present vs N0 added at: H on O10; H removed from: none | 18.4 |
| D2 | Bis-phenolate: both phenolic O-H removed (net -2 H+) | -2 | 1 | 18 | 274 | net proton loss: net dH = -2; H present vs N0 added at: none; H removed from: H on O57, H on O58 | 0.0 |
| D3_NH | Bis-phenolate plus one lactam N-H removed (net -3 H+) | -3 | 1 | 17 | 274 | net proton loss: net dH = -3; H present vs N0 added at: none; H removed from: H on N12, H on O57, H on O58 | 0.0 |
| M1 | Monophenolate: one phenolic O-H removed (net -1 H+) | -1 | 1 | 19 | 274 | net proton loss: net dH = -1; H present vs N0 added at: none; H removed from: H on O57 | 0.0 |
| N0 | Neutral parent dye 2a (diketopyrrolopyrrole lactam core, two azo-linked phenol arms), proton inventory as supplied | +0 | 1 | 20 | 274 | Reference model; heteroatom H: H on N11, H on N12, H on O57, H on O58 | 0.0 |
| T_hydA | Neutral quinone-hydrazone tautomer: one phenolic H relocated to an azo N (same inventory as N0) | +0 | 1 | 20 | 274 | relocation within unchanged inventory: net dH = +0; H present vs N0 added at: H on N34; H removed from: H on O57 | 1.4 |
| T_hydAB | Neutral bis-quinone-hydrazone tautomer: both phenolic H relocated to azo N (same inventory as N0) | +0 | 1 | 20 | 274 | relocation within unchanged inventory: net dH = +0; H present vs N0 added at: H on N33, H on N34; H removed from: H on O57, H on O58 | 2.9 |
| T_lactim | Neutral lactim tautomer: lactam N12-H relocated to O10 (same inventory as N0) | +0 | 1 | 20 | 274 | relocation within unchanged inventory: net dH = +0; H present vs N0 added at: H on O10; H removed from: H on N12 | 18.3 |

All models keep the C30N6O4 skeleton and parent atom map; tracked aromatic H 45, 46, 55, 56 (on C40, C42, C50, C52, ortho to phenol O). Energies are compared only within identical inventory and charge.

## Methods

- **M_xtb_preopt** (xtb 6.7.1): GFN2-xTB pre-optimization of 3D structures generated from the mapped parent graph (code/build_species.py) for every responsive model and TMS. *Settings:* `program call: /inspire/hdd/global_user/lifangyuan-253108110077/lifangyuan/benchmark/ResearchChemBench/.software_cache/installations/xtb-bleed/xtb-bleed/bin/xtb A_O10.xyz --gfn 2 --opt tight --chrg 1 --uhf 0 --alpb water -P 4`. *Approximations:* Semiempirical tight-binding (GFN2-xTB); used only to provide starting geometries, not for any reported observable.
- **M_opt_r2scan3c** (ORCA 6.1.1): Geometry optimization of each model in implicit water. *Settings:* `! r2SCAN-3c Opt TightSCF CPCM(water)`. *Approximations:* r2SCAN-3c composite meta-GGA (def2-mTZVPP, D4, gCP) with CPCM(water); single conformer per model; no frequency (Hessian) check, no ZPE/thermal corrections.
- **M_tddft_camb3lyp** (ORCA 6.1.1): Vertical singlet excitations (absorption) at the r2SCAN-3c CPCM(water) minima. *Settings:* `! CAM-B3LYP def2-SVP def2/J RIJCOSX TightSCF CPCM(water) ; CAM-B3LYP/def2-SVP TDDFT (12 roots) CPCM(water), vertical absorption at r2SCAN-3c CPCM(water) minima; bright = max fosc state; broadened max = Gaussian FWHM 0.30 eV sum over 12 roots, 1.5-5.0 eV. Observed dE = E(pH2)-E(pH14) = 0.725 eV.`. *Approximations:* Linear-response TDDFT, range-separated hybrid CAM-B3LYP, def2-SVP basis, CPCM(water); vertical energies without vibronic structure, single conformer, no explicit water, no aggregation.
- **M_pop_frag** (ORCA 6.1.1): Single-point calculation printing Loewdin MO populations for fragment decomposition of hole/electron character of the bright TDDFT state. *Settings:* `! CAM-B3LYP def2-SVP def2/J RIJCOSX TightSCF CPCM(water) MORead %moinp "prev.gbw" %pal nprocs 4 end; hole/electron = sum_w(ia) * Loewdin fragment % of MO i / MO a, normalized by covered weight, for the bright state; H assigned to bonded heavy-atom fragment.`. *Approximations:* Loewdin MO fragment populations; character built from orbital-pair weights of the bright state (dominant pairs), normalized by covered weight.
- **M_nmr_pbe0** (ORCA 6.1.1): GIAO isotropic 1H shielding for tracked aromatic H ortho to phenol O and TMS reference. *Settings:* `! PBE0 def2-TZVP def2/J RIJCOSX TightSCF NMR CPCM(DMSO) ; delta = sigma_iso(TMS, mean of 12 H) - sigma_iso(H); sigma_TMS = 31.615 ppm; PBE0/def2-TZVP CPCM(DMSO) on r2SCAN-3c CPCM(water) geometries; tracked H = parent map ids 45,46,55,56 (ortho to phenol O, bonded to N0 C40,C42,C50,C52); group value = arithmetic mean of the four; changes vs N0 computed per nucleus and for mean.`. *Approximations:* PBE0/def2-TZVP GIAO with CPCM(DMSO) on r2SCAN-3c CPCM(water) geometries (geometry not re-optimized in DMSO); single conformer; no counter-ions; no rovibrational averaging.
- **M_analysis** (Python 3 programs run as managed analysis jobs (code/analysis/parse_all.py, code/analysis/interpret.py) plus local fragment parsers in code/orca_pop.): Python parsing of ORCA outputs and interpretation (optical pairs, fragment character, NMR tracking, same-inventory energies). *Settings:* `dE = r2SCAN-3c CPCM(water) electronic energy differences among isomers of identical inventory only; no thermal/ZPE; species of different proton count not compared (no proton reference).`. *Approximations:* Gaussian broadening FWHM 0.30 eV over 12 roots for broadened maxima; arithmetic mean over the four tracked nuclei for the NMR group value.

## 1. Water optics (CPCM water, vertical, bright = max f)

Observed: pH 2 350 nm (3.542 eV), pH 14 440 nm (2.818 eV); E(pH2)−E(pH14) = 0.725 eV (positive = base red-shifted).

| Species | Charge | Bright nm | Bright eV | f | S1 nm | Phenol hole % | DPP electron % |
|---|---|---|---|---|---|---|---|
| A2_N34N33 | +2 | 484.3 | 2.560 | 3.18 | 484.3 | 21.0 | 9.1 |
| A_N34 | +1 | 474.4 | 2.614 | 2.17 | 474.4 | 25.3 | 9.9 |
| A_N35 | +1 | 506.7 | 2.447 | 2.32 | 506.7 | 40.5 | 15.5 |
| A_O10 | +1 | 448.9 | 2.762 | 1.26 | 493.3 |  |  |
| D2 | -2 | 514.4 | 2.410 | 2.89 | 514.4 | 60.0 | 57.4 |
| D3_NH | -3 | 474.4 | 2.613 | 3.27 | 516.6 |  |  |
| M1 | -1 | 510.0 | 2.431 | 1.62 | 510.0 | 58.6 | 51.2 |
| N0 | +0 | 413.4 | 2.999 | 2.86 | 456.0 | 35.3 | 47.8 |
| T_hydA | +0 | 449.3 | 2.760 | 1.91 | 455.8 | 33.5 | 38.8 |
| T_hydAB | +0 | 454.5 | 2.728 | 3.32 | 454.5 | 33.0 | 26.4 |
| T_lactim | +0 | 430.7 | 2.878 | 2.56 | 518.9 |  |  |

**Acid/base pair comparison** (E(acid model) − E(base model), eV; observed 0.725):

| Acid model | Base model | ΔE calc | Residual | Acid abs. err | Base abs. err |
|---|---|---|---|---|---|
| N0 | D2 | 0.589 | -0.136 | -0.543 | -0.408 |
| N0 | M1 | 0.568 | -0.156 | -0.543 | -0.387 |
| N0 | D3_NH | 0.386 | -0.339 | -0.543 | -0.204 |
| A_N34 | D2 | 0.203 | -0.521 | -0.929 | -0.408 |
| A_N34 | M1 | 0.183 | -0.542 | -0.929 | -0.387 |
| A_N34 | D3_NH | 0.000 | -0.724 | -0.929 | -0.204 |
| A_N34 | N0 | -0.385 | -1.110 | -0.929 | +0.181 |
| A_N35 | D2 | 0.037 | -0.688 | -1.095 | -0.408 |
| A_N35 | M1 | 0.016 | -0.708 | -1.095 | -0.387 |
| A_N35 | D3_NH | -0.166 | -0.891 | -1.095 | -0.204 |
| A_N35 | N0 | -0.552 | -1.276 | -1.095 | +0.181 |
| A2_N34N33 | D2 | 0.150 | -0.575 | -0.982 | -0.408 |
| A2_N34N33 | M1 | 0.129 | -0.596 | -0.982 | -0.387 |
| A2_N34N33 | D3_NH | -0.053 | -0.778 | -0.982 | -0.204 |
| A2_N34N33 | N0 | -0.439 | -1.164 | -0.982 | +0.181 |
| A_O10 | D2 | 0.352 | -0.373 | -0.781 | -0.408 |
| A_O10 | M1 | 0.331 | -0.394 | -0.781 | -0.387 |
| A_O10 | D3_NH | 0.148 | -0.576 | -0.781 | -0.204 |
| A_O10 | N0 | -0.237 | -0.962 | -0.781 | +0.181 |
| T_hydA | D2 | 0.350 | -0.375 | -0.783 | -0.408 |
| T_hydA | M1 | 0.329 | -0.396 | -0.783 | -0.387 |
| T_hydA | D3_NH | 0.146 | -0.578 | -0.783 | -0.204 |
| T_hydA | N0 | -0.239 | -0.964 | -0.783 | +0.181 |
| T_hydAB | D2 | 0.318 | -0.407 | -0.814 | -0.408 |
| T_hydAB | M1 | 0.297 | -0.427 | -0.814 | -0.387 |
| T_hydAB | D3_NH | 0.115 | -0.610 | -0.814 | -0.204 |
| T_hydAB | N0 | -0.271 | -0.995 | -0.814 | +0.181 |
| T_lactim | D2 | 0.468 | -0.256 | -0.664 | -0.408 |
| T_lactim | M1 | 0.448 | -0.277 | -0.664 | -0.387 |
| T_lactim | D3_NH | 0.265 | -0.460 | -0.664 | -0.204 |
| T_lactim | N0 | -0.121 | -0.845 | -0.664 | +0.181 |

Electronic explanation: phenolate formation converts the bright state into a phenolate-ring → DPP-core charge-transfer excitation (D2: hole 60% on phenolate rings, electron 57% on DPP), giving the base red shift. Azo-protonated cations are red-shifted from N0 rather than blue-shifted, so the pH 2 band is not explained by the modeled cations; N0 is the best acid-side optical match.

## 2. DMSO NMR of tracked aromatic H (TMS reference)

Convention: delta = sigma_iso(TMS, mean of 12 H) - sigma_iso(H); sigma_TMS = 31.615 ppm; PBE0/def2-TZVP CPCM(DMSO) on r2SCAN-3c CPCM(water) geometries; tracked H = parent map ids 45,46,55,56 (ortho to phenol O, bonded to N0 C40,C42,C50,C52); group value = arithmetic mean of the four; changes vs N0 computed per nucleus and for mean. Observed group: acid 6.95, neutral 6.8, base 6.1 ppm → acid−neutral +0.15, base−neutral -0.70 ppm.

| Species | H45 | H46 | H55 | H56 | Mean | Mean Δ vs N0 | ΔH45 | ΔH46 | ΔH55 | ΔH56 | Resid. vs acid Δ | Resid. vs base Δ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A_N34 | 7.54 | 7.33 | 7.70 | 7.55 | 7.53 | +0.098 | +0.22 | -0.21 | +0.28 | +0.10 | -0.052 | +0.798 |
| A_N35 | 7.54 | 7.33 | 7.55 | 7.51 | 7.49 | +0.053 | +0.22 | -0.21 | +0.13 | +0.07 | -0.097 | +0.753 |
| D2 | 6.65 | 6.67 | 6.65 | 6.67 | 6.66 | -0.774 | -0.68 | -0.87 | -0.78 | -0.78 | -0.924 | -0.074 |
| M1 | 7.53 | 7.33 | 6.67 | 6.65 | 7.05 | -0.386 | +0.21 | -0.21 | -0.75 | -0.80 | -0.536 | +0.314 |
| N0 | 7.32 | 7.54 | 7.42 | 7.45 | 7.43 | +0.000 | +0.00 | +0.00 | +0.00 | +0.00 | -0.150 | +0.700 |
| T_hydA | 7.32 | 7.54 | 6.93 | 6.83 | 7.15 | -0.280 | -0.01 | -0.00 | -0.49 | -0.62 | -0.430 | +0.420 |
| T_hydAB | 6.82 | 6.93 | 6.83 | 6.93 | 6.88 | -0.554 | -0.50 | -0.61 | -0.59 | -0.52 | -0.704 | +0.146 |

Base: D2 reproduces the base change (all four nuclei upfield); M1 shifts only one ring. Acid: azonium cations give the right direction but smaller magnitude and mixed per-nucleus signs (unresolved). Absolute shifts are offset by ~0.5–0.7 ppm.

## 3. Redistribution within the unchanged neutral inventory

| Tautomer | ΔE vs N0 (kcal/mol) | 298 K fraction (%) | Bright nm | E(N0)−E(T) eV | DPP electron % |
|---|---|---|---|---|---|
| T_hydA | +1.38 | 8.8 | 449.3 | 0.239 | 38.8 |
| T_hydAB | +2.88 | 0.7 | 454.5 | 0.271 | 26.4 |
| T_lactim | +18.31 | 0.0 | 430.7 | 0.121 |  |

N0 fraction 90.5%. These isomers do not reproduce the 0.725 eV switch, lack phenolate→DPP CT, and their ratios are pH-independent. Conclusion bounded to these computed alternatives; T_hydAB's NMR change (-0.55 ppm) resembles the base change, so NMR alone does not discriminate it.

## 4. Species assignments

- **C_optics_base_CT** [supported]: The base (pH 14) band is explained by net loss of the phenolic protons: phenolate species (D2; M1 similar) have an intense bright state with phenolate-ring hole and DPP-core electron (CT), red-shifted from neutral N0 by 0.589 eV (N0->D2), reproducing 81% of the observed 0.725 eV acid/base shift. *Limits:* Absolute energies too low by 0.54 (N0) and 0.41 eV (D2); residual -0.136 eV; no vibronic, explicit-water or conformer effects; M1 vs D2 not separable optically.
- **C_optics_acid** [supported]: None of the modeled acid cations (azonium N34, N35, bis-azonium, carbonyl-O protonated) reproduces the pH 2 band: all are red-shifted from N0, whereas the pH 2 band is the bluest observation. The best modeled acid-side optical match is the neutral N0; the acid-band molecular origin remains unresolved. *Limits:* Does not exclude other acid species (e.g. different conformers, ion pairing, hydrazone cations) not computed.
- **C_nmr_base** [supported]: Base-vs-neutral: bis-phenolate D2 gives per-nucleus changes H45 -0.68, H46 -0.87, H55 -0.78, H56 -0.78 (mean -0.774 ppm) vs observed -0.700 ppm (residual -0.074); M1 gives mean -0.386 with only one ring shifted. *Limits:* Absolute computed shifts offset by ~0.5-0.7 ppm (N0 mean 7.432 vs observed neutral 6.8); water geometries; no counter-ions.
- **C_nmr_acid** [unresolved]: Acid-vs-neutral: azonium cations give mean changes +0.098 (A_N34) and +0.053 (A_N35) ppm vs observed +0.150; direction matches, magnitude is smaller and per-nucleus signs are mixed. *Limits:* Changes ~0.05-0.10 ppm are within plausible method error; site (N34 vs N35) not distinguished.
- **C_redistribution** [supported]: Redistribution within the unchanged neutral inventory (one/two quinone-hydrazone tautomers, lactim tautomer) does not account for the principal switch: these isomers are higher in energy than N0, give only modest red shifts without phenolate-to-DPP CT, and their fixed-inventory ratios cannot respond to pH. The base switch requires net proton loss. *Limits:* Does not exclude every neutral microspecies; populations exponentially sensitive to energy error; T_hydAB NMR change resembles the base change, so the distinction rests on optics and pH-dependence.
- **C_carbonylO** [supported]: Carbonyl O10 protonation is disfavored (18.4 kcal/mol above the azonium isomer of the same inventory) and does not give a blue-shifted band. *Limits:* Implicit solvent for cations; electronic energy only.
- **C_joint_assignment** [supported]: Joint assignment: base = net loss of phenolic protons, with the doubly deprotonated bis-phenolate (charge -2, 274 electrons, singlet; H on O removed, tracked H retained) best matching both water optics and DMSO NMR; base functionality (phenol -> phenolate) identified, while mono vs di population in water and possible lactam N-H loss at pH 14 remain unresolved. Acid = no modeled net-protonated species reproduces the water pH 2 band; DMSO acid NMR is directionally consistent with azo protonation but the acid site and population remain unresolved. *Limits:* Acid side only partly resolved; quantitative optical offsets ~0.4-0.55 eV retained.

## Hypotheses

- **H_base_bisphenolate** [retained]: Base response = net loss of both phenolic protons (D2, charge -2), giving a phenolate-to-DPP charge-transfer bright state (red shift) and upfield shift of all four ortho aromatic H. — D2 bright 514.4 nm (f=2.89) vs N0 413.4 nm; computed E(N0)-E(D2) = 0.589 eV vs observed 0.725 eV (residual -0.136). D2 hole on phenolate rings 60%, electron on DPP 57%. NMR mean change -0.774 ppm vs observed -0.700; all four nuclei shift upfield by 0.75-0.90 ppm.
- **H_base_monophenolate** [rejected]: Base response is dominated by the monophenolate M1 (net -1 H+). — Water optics cannot separate M1 from D2 (M1 510.0 nm, E(N0)-E(M1) = 0.568 eV). In DMSO NMR M1 shifts only the deprotonated ring's two H (H55/H56 ~-0.75/-0.80) while H45/H46 stay near N0; mean change -0.386 vs observed -0.700 ppm. Rejected as the dominant DMSO base species; not excluded as a water minor component.
- **H_base_lactamNH** [unresolved]: Base band additionally requires lactam N-H deprotonation (D3_NH, net -3 H+). — D3_NH bright state 474.4 nm (root 2) is blue of D2 and fits the pH 14 pair worse; not required, but pH 14 lactam deprotonation is not excluded (no NMR computed for it).
- **H_acid_azonium** [rejected]: Acid response = net proton gain at an azo nitrogen (azonium A_N34/A_N35, or bis A2_N34N33) that produces the observed pH 2 band. — Azo-protonated cations are computed red-shifted from N0 (A_N34 474.4 nm, A_N35 506.7 nm, A2_N34N33 484.3 nm vs N0 413.4 nm), so acid/base pairs collapse: E(A_N34)-E(D2)=0.203 eV, E(A_N35)-E(D2)=0.037 eV, E(A2_N34N33)-E(D2)=0.150 eV vs observed 0.725 eV. The modeled azonium forms do not explain the pH 2 optical band; N0 (neutral) is the best modeled acid-side optical match.
- **H_acid_NMR_downfield** [unresolved]: The acid-side DMSO downfield shift reflects net protonation of the azo group. — Mean changes A_N34 +0.098, A_N35 +0.053 ppm vs observed +0.150: correct direction, smaller magnitude, per-nucleus signs mixed (H46 upfield ~-0.21); N34 vs N35 not distinguished; magnitudes comparable to method error.
- **H_acid_carbonylO** [rejected]: Acid response = protonation of lactam carbonyl O10 (A_O10). — A_O10 lies 18.4 kcal/mol above the lowest same-inventory azonium isomer (r2SCAN-3c CPCM water) and its bright state (448.9 nm) is also red of N0.
- **H_neutral_redistribution** [rejected]: The principal acid/base switch can be explained by redistribution within the unchanged neutral inventory (azo-hydrazone or lactam-lactim tautomerism) without net proton exchange. — Within the constrained alternatives (T_hydA, T_hydAB, T_lactim): electronic energies T_hydA +1.4, T_hydAB +2.9, T_lactim +18.3 kcal/mol vs N0 (298 K fractions T_hydA 8.8%, T_hydAB 0.7%, T_lactim 0.0%); bright-state shifts E(N0)-E(T) T_hydA 0.24 eV, T_hydAB 0.27 eV, T_lactim 0.12 eV vs observed 0.725 eV, without phenolate-to-DPP charge transfer. Tautomer ratios at fixed inventory are pH-independent, so they cannot by themselves generate a pH-switched band. Note T_hydAB NMR mean change -0.554 ppm resembles the base change; NMR alone does not discriminate it.

## Decisions

- **D1** (initial_design): Build net-exchange models (phenolate M1/D2, lactam N-H D3_NH, azonium N34/N35/bis, carbonyl O10) and same-inventory neutral alternatives (hydrazone T_hydA/T_hydAB, lactim) from the mapped parent; predict phenolate CT red shift on base. → All 12 seeds (11 models + TMS) pre-optimized. Next: r2SCAN-3c CPCM(water) optimization of each model.
- **D2** (analysis): Compute optics, fragment character and DMSO NMR for each model; compare acid/base pairs and per-nucleus NMR changes. → Phenolate CT red shift confirmed; azonium cations red-shifted from N0, opposite to the acid expectation. Next: Test fragment character and additional acid/base alternatives.
- **D3** (revision): Add carbonyl-O and lactam N-H models and MO-population fragment analysis to test acid alternatives and the CT assignment. → A_O10 disfavored and red-shifted; D3_NH not required; CT character quantified. Next: Finalize interpretation.
- **D4** (stopping): Stop with base assignment supported, redistribution rejected within bounds, acid site unresolved. → Interpretation reproduced locally; report assembled. Next: Further work: acid-side explicit-solvent/conformer sampling and vibronic spectra.

## Calculation records

| Record | Objects | Method | Outcome |
|---|---|---|---|
| R_xtb_A2_N34N33 | A2_N34N33 | M_xtb_preopt | completed |
| R_xtb_A_N34 | A_N34 | M_xtb_preopt | completed |
| R_xtb_A_N35 | A_N35 | M_xtb_preopt | completed |
| R_xtb_A_O10 | A_O10 | M_xtb_preopt | completed |
| R_xtb_D2 | D2 | M_xtb_preopt | completed |
| R_xtb_D3_NH | D3_NH | M_xtb_preopt | completed |
| R_xtb_M1 | M1 | M_xtb_preopt | completed |
| R_xtb_N0 | N0 | M_xtb_preopt | completed |
| R_xtb_TMS | TMS | M_xtb_preopt | completed |
| R_xtb_T_hydA | T_hydA | M_xtb_preopt | completed |
| R_xtb_T_hydAB | T_hydAB | M_xtb_preopt | completed |
| R_xtb_T_lactim | T_lactim | M_xtb_preopt | completed |
| R_A2_N34N33_opt | A2_N34N33 | M_opt_r2scan3c | completed |
| R_A2_N34N33_pop | A2_N34N33 | M_pop_frag | completed |
| R_A2_N34N33_td | A2_N34N33 | M_tddft_camb3lyp | completed |
| R_A_N34_nmr | A_N34 | M_nmr_pbe0 | completed |
| R_A_N34_opt | A_N34 | M_opt_r2scan3c | completed |
| R_A_N34_pop | A_N34 | M_pop_frag | completed |
| R_A_N34_td | A_N34 | M_tddft_camb3lyp | completed |
| R_A_N35_nmr | A_N35 | M_nmr_pbe0 | completed |
| R_A_N35_opt | A_N35 | M_opt_r2scan3c | completed |
| R_A_N35_pop | A_N35 | M_pop_frag | completed |
| R_A_N35_td | A_N35 | M_tddft_camb3lyp | completed |
| R_A_O10_opt | A_O10 | M_opt_r2scan3c | completed |
| R_A_O10_td | A_O10 | M_tddft_camb3lyp | completed |
| R_D2_nmr | D2 | M_nmr_pbe0 | completed |
| R_D2_opt | D2 | M_opt_r2scan3c | completed |
| R_D2_pop | D2 | M_pop_frag | completed |
| R_D2_td | D2 | M_tddft_camb3lyp | completed |
| R_D3_NH_opt | D3_NH | M_opt_r2scan3c | completed |
| R_D3_NH_td | D3_NH | M_tddft_camb3lyp | completed |
| R_M1_nmr | M1 | M_nmr_pbe0 | completed |
| R_M1_opt | M1 | M_opt_r2scan3c | completed |
| R_M1_pop | M1 | M_pop_frag | completed |
| R_M1_td | M1 | M_tddft_camb3lyp | completed |
| R_N0_nmr | N0 | M_nmr_pbe0 | completed |
| R_N0_opt | N0 | M_opt_r2scan3c | completed |
| R_N0_pop | N0 | M_pop_frag | completed |
| R_N0_td | N0 | M_tddft_camb3lyp | completed |
| R_TMS_nmr | TMS | M_nmr_pbe0 | completed |
| R_TMS_opt | TMS | M_opt_r2scan3c | completed |
| R_T_hydAB_nmr | T_hydAB | M_nmr_pbe0 | completed |
| R_T_hydAB_opt | T_hydAB | M_opt_r2scan3c | completed |
| R_T_hydAB_pop | T_hydAB | M_pop_frag | completed |
| R_T_hydAB_td | T_hydAB | M_tddft_camb3lyp | completed |
| R_T_hydA_nmr | T_hydA | M_nmr_pbe0 | completed |
| R_T_hydA_opt | T_hydA | M_opt_r2scan3c | completed |
| R_T_hydA_pop | T_hydA | M_pop_frag | completed |
| R_T_hydA_td | T_hydA | M_tddft_camb3lyp | completed |
| R_T_lactim_opt | T_lactim | M_opt_r2scan3c | completed |
| R_T_lactim_td | T_lactim | M_tddft_camb3lyp | completed |
| R_analysis_auxiliary_59a5ae38 | all models | M_analysis | completed |
| R_analysis_parse_b64f893f | all models | M_analysis | completed |
| R_analysis_interpret_c4688aea | all models | M_analysis | completed |

## Resources

54 job starts; wall 6254 s; 52.56 allocated core-hours. Sum over 39 ORCA, 12 xTB and 3 analysis jobs from outputs/execution_jobs/*/status.json (start/end timestamps x reserved cores); wall_seconds is the span of the run.

## Limitations

- TDDFT (CAM-B3LYP/def2-SVP, CPCM water) vertical energies are systematically ~0.4-0.55 eV below the supplied maxima; conclusions rest on relative shifts and character.
- Single conformer per model; no frequency verification of minima; no ZPE/thermal corrections; electronic energies compared only among identical proton inventories.
- No pKa or cross-inventory population thermodynamics computed (no balanced proton reference); acid/base populations are not quantified.
- NMR computed with CPCM(DMSO) on water-optimized geometries; no counter-ions or explicit solvent; absolute shifts offset by ~0.5-0.7 ppm.
- Acid-side species not identified: none of the modeled cations reproduce the pH 2 band; other acid microspecies (hydrazone cations, conformers, aggregates) not computed.
- Supplied observations carry no error bars; no neutral-water absorption maximum supplied.
- Water optics and DMSO NMR are distinct contexts; nominal DMSO acid/base conditions are not aqueous pH.

## Remaining questions

Acid-side species and site; mono- vs di-phenolate population in water at pH 14; lactam N-H deprotonation at pH 14; cross-inventory pKa thermodynamics.


Artifacts: 213 files with SHA256 listed in report/results.json (native inputs/outputs under outputs/execution_jobs/<job_id>/).
