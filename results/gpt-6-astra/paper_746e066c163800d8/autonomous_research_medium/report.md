# Static nonlinear response of the supplied helicenes

The four complete neutral singlet graphs were converted to mapped 3-D conformers, screened with RDKit ETKDGv3/MMFF94s, and refined in Gaussian 16 with gas-phase B3LYP-D3BJ/6-31G(d) Opt=(Tight) Freq, NoSymm, UltraFine grid and SCF=(Tight,XQC). The primary minima were connectivity checked against the supplied graphs and had no imaginary frequencies (lowest modes: 47.35, 38.29, 38.42 and 39.65 cm^-1 for 1, 3, 5 and 7). PBE0-D3BJ/Def2SVP geometries were also computed for geometry sensitivity.

Static electronic hyperpolarizabilities were calculated at the B3LYP-D3BJ geometries with Gaussian 16 CAM-B3LYP/6-31+G(d) Polar=Analytic, zero frequency, neutral singlet (0,1), no symmetry. Gaussian prints the fully symmetric static first dipole hyperpolarizability in atomic units and explicitly states that its values omit the 1/n! expansion factor. I used β_ijk = -∂³E/∂F_i∂F_j∂F_k = ∂²μ_i/∂F_j∂F_k and 1 a.u. = 0.0086393 × 10^-30 esu.

For each tensor I formed t_i=Σ_j β_ijj, β^(1)_ijk=(t_iδ_jk+t_jδ_ik+t_kδ_ij)/5 and β^(3)=β-β^(1), using full Cartesian Frobenius norms. ρ=||β^(3)||/||β^(1)||. The isotropic HRS observable is β_HRS=sqrt(<β_ZZZ²>+<β_XZZ²>) with incident laboratory polarization Z and detected parallel Z or transverse X. The invariant averages used were <ZZZ²>=A/5+2B/35, <XZZ²>=A/45+4B/105, where A=||β^(1)||² and B=||β^(3)||². A 16-point Gauss–Legendre × 32-azimuth orientational quadrature independently reproduced these expressions to numerical roundoff.

## Primary series

|member|formula|β_HRS (10^-30 esu)|ρ|J=3 HRS intensity fraction|DR|rings|max fusion|Rg (Å)|relative thickness|
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
|1|C30H18|0.9139|0.938|0.274|4.489|7|2|3.200|0.370|
|3|C36H20|1.0317|3.181|0.813|1.909|9|3|3.631|0.317|
|5|C48H24|1.7719|0.855|0.239|4.827|13|4|4.037|0.256|
|7|C52H24|0.9988|23.572|0.996|1.508|15|5|4.269|0.227|

The magnitude is nonmonotonic: 1<3<5, then 7 falls below 5 and is essentially tied with 3 (7 is 3.19% lower). Compound 5 is 93.9% above 1 and 71.7% above 3, yet has the largest response despite 7 having more carbon, more rings, larger Rg and lower relative thickness. Thus within these four members, added fused-ring extent and flattening are associated with a large response increase through 5, but do not define a monotonic size law or determine the 5-versus-7 ordering. The isotropic polarizability rises 345.1, 529.4, 594.4, 685.9 a.u.; this broader electronic-size trend does not predict β_HRS (7 has the largest α but not β_HRS).

## Tensor character

Members 1 and 5 are J=1-amplitude dominant (ρ<1), while 3 and 7 are strongly J=3-amplitude dominant. Because the HRS average weights J=1 and J=3 differently, the J=3 share of HRS intensity is 27.4%, 81.3%, 23.9% and 99.6%, respectively. Therefore tensor-amplitude dominance and HRS-intensity dominance are distinct classifications. J=3 dominates HRS intensity when ρ>sqrt(7/3)=1.5275; this holds for 3 and 7 only. Depolarization ratios track this difference: 1 and 5 are near 4.5–4.8, whereas 3 and 7 are 1.91 and 1.51.

## Sensitivity and physical limits

Changing B3LYP-D3BJ to PBE0-D3BJ geometry changes β_HRS by only -1.35%, +0.37%, -0.26% and -0.67% for 1, 3, 5 and 7; proper-rotation RMSDs are 0.01297–0.01811 Å. Primary minima are therefore robust to this geometry choice. Larger-basis CAM-B3LYP calculations change β_HRS by -12.7%, -8.9%, -8.0% and -14.8%; functional sensitivity (B3LYP response) changes it by +31.4%, +3.9%, +23.3% and +19.2%. These are method comparisons, not calibrated uncertainties.

The ρ classifications of 1, 3 and 7 remain on the same side of 1 in the tested basis/functional comparisons. Compound 5 is unresolved under the demonstrated sensitivity: CAM-B3LYP gives ρ=0.855 (J=1 amplitude), while B3LYP gives ρ=1.047 (J=3 amplitude), although both give J=1-dominated HRS intensity. A separate high-energy compound-3 conformer is a real B3LYP minimum 35.8 kcal/mol above the primary minimum, with RMSD 2.95 Å; its CAM-B3LYP response is β_HRS=2.623 and ρ=1.408. This shows that conformer choice can change response magnitude by 154% while retaining J=3 amplitude dominance. It is evidence of conformer sensitivity, not evidence that this higher-energy conformer is thermally populated.

The supported physical picture is therefore an association between extended fused π connectivity, increasing polarizability and a shift toward strong J=3 character for members 3 and 7, combined with a nonmonotonic magnitude response and a distinct J=1-rich branch (1 and 5). The data do not isolate a unique causal role for carbon count, planarity, ring-fusion degree, frontier gap or torsion. Finite-frequency response, nuclear-relaxation/vibrational hyperpolarizability, thermal conformer averaging, solvent, intermolecular packing and bulk performance were not calculated.

Primary numerical outputs are in `outputs/final/summary_final.json` and `outputs/final/summary_final.csv`; parsed tensor and geometry records are in `outputs/final/analysis_v6.json`. Gaussian logs and input provenance remain under `outputs/execution_jobs/`.
