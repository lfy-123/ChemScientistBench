# Computational route

## 1. System and scope

Use the full neutral DTBP identity and the original light/dark/temperature observations in `data/system.json`. Preserve 28 atoms and an initial singlet state. The problem concerns a molecular account of long-wavelength initiation, not substrate-specific yields, an absolute photolysis rate or a complete solution mechanism.

## 2. Candidate routes and hypotheses

Test vibration/displacement-mediated electronic access as a candidate explanation: compare equilibrium DTBP with non-equilibrium configurations along O-O displacement and examine how ground-state energy and excitation change together. This proposal does not establish visible absorption, a populated high-energy conformer or a successful pathway.

Generate the starting geometry from the public molecular graph. Define the displacement relative to this run's optimized O-O distance, not a source coordinate or target bond length. Keep other candidate distortions available if actual state/geometry evidence warrants them; no specific displacement is declared sufficient in advance.

## 3. Methods and conventions

| Stage | Primary method and conditions | Basis |
|---|---|---|
| Ground-state geometry/frequencies | Gaussian M06/6-311+G(d,p), isolated neutral singlet; NoSymm, adequate integration grid and tight SCF | Published method; gas phase explicitly resolves an unspecified environment |
| Vertical excitations | Linear-response TD-M06/6-311+G(d,p); begin with three singlet roots and extend for state tracking | Published method family; initial root coverage is a benchmark choice |
| Displacement construction | Move the two tert-butoxy fragments oppositely along their O-O axis while preserving each fragment's internal geometry | Explicit benchmark rigid-displacement convention where source constraints are unspecified |
| Initial sampling | Start with ±0.30 Å around the newly optimized O-O distance at 0.05 Å spacing, subject to physical validity; extend/refine if the inference remains limited by the domain | Benchmark initial domain; not a supplied crossing or stopping target |
| Energy comparison | Ground-state electronic energy cost and same-geometry vertical excitation/strength | Benchmark primary definition for nonstationary configurations |

Do not assign harmonic Gibbs energies or minimum labels to arbitrary displaced configurations. Equilibrium frequencies can characterize the reference; any ZPE analysis at nonstationary points must be kept separate with its limits. If stretched-bond electronic instability requires an unrestricted or other state treatment, identify the changed physical approximation and recompute the relevant comparisons consistently rather than splicing incompatible surfaces.

## 4. Calculation stages and dependencies

| Stage | Input | Calculation and purpose | Output used next |
|---|---|---|---|
| Reference molecule | Public DTBP graph | Build, optimize and characterize an equilibrium candidate | This run's reference geometry and energy |
| Equilibrium response | Reference geometry | Compute low singlet excitation energies, strengths and character | Comparison with the supplied photon energies |
| Candidate distortions | Reference geometry and declared displacement construction | Generate finite configurations without using source coordinates | Explicit sampled molecular domain |
| Coupled energy/response | Every valid sampled configuration | Calculate ground-state cost and vertical response consistently | Energy-versus-excitation relationship |
| Physical interpretation | Computed relationship and original observations | Assess finite molecular feasibility and temperature-related implications | Original bounded explanation |

## 5. Validation and troubleshooting

Check atom inventory, SCF convergence and reference vibrational character. Keep electronic-state correspondence across distorted configurations, inspecting transition amplitudes or NTOs and neighboring roots. Extend state coverage when the relevant character changes. A normal termination alone does not make a strongly stretched closed-shell solution physically adequate.

Record constraints and all unsuccessful/unresolved points. A sampled extremum is not a transition state, and a geometrically accessible configuration is not an equilibrium conformer. If the initial domain does not resolve the optical question, identify whether additional sampling or a different physical model is needed; do not report a negative conclusion solely from an arbitrary cutoff.

## 6. Analysis and reporting

Calculate `ΔE0(R)=E_S0(R)-E_S0(R_eq)` and the same-geometry excitation energy and oscillator strength. Compare excitations with `E_photon=hc/λ` for the supplied illumination, and report state character and any unresolved mismatch without forcing exact wavelength equality.

For an explicitly limited thermal-energy diagnostic, evaluate `exp[-ΔE0/(kB T)]` at stated temperatures drawn from the public observations, with matching units. This is not a normalized vibrational population or an absorption probability; entropy, phase-space measure and dynamical coupling are not supplied by a single displaced geometry. Relate any supported energy/response connection to the light/dark evidence while retaining the distinction between molecular feasibility, unique solution mechanism and quantitative rate. Submit this run's native evidence under the unchanged contract.
