# Computational route

## 1. System and scope

Use `data/molecular_inventory.json`, `data/iron_peroxo.xyz` and `data/dma.xyz` to construct encounters of the complete 47-atom Fe-peroxo complex and 20-atom DMA. The combined inventory has charge +1. Preserve 12-TMC and the experimental starting sextet oxidant. The target is initial oxidation before final fragment release under the stated TFE/MeOH, 213 K context.

## 2. Candidate routes and hypotheses

Compare direct abstraction of a DMA N-methyl C–H hydrogen by the intact peroxo unit with O–O activation/cleavage followed by H abstraction. For the latter candidate, investigate whether O–O activation changes Fe/O spin localization and bonding in a way that accounts for reactivity. An oxo/oxyl or dioxyl description is a hypothesis to test from the wavefunction, not an assumed species assignment.

Follow the resulting oxidized substrate and oxygen-bearing complex sufficiently to test local oxygen rebound/C–O formation and identify the initial oxygenated-substrate outcome. Preserve all atoms and transferred hydrogen. The calculated outcome is to be distinguished from separated N-methylaniline and formaldehyde; their eventual observation does not establish this local connection.

## 3. Scientific methods

Compare unrestricted DFT reaction paths and wavefunction character for direct hydrogen abstraction and O–O activation followed by abstraction. Assemble the primary profile from continuum-corrected electronic energies; label any thermal Gibbs quantities separately. Analyze Fe/O/substrate spin and bonding changes across the connected sequence.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Encounter preparation | Separate public molecules | Generate mapped encounter orientations and optimize a common reference | Validated reference structures and spin diagnostics |
| Competing initiation | Reference and candidate C–H/O–O coordinates | Locate direct H-transfer and O–O activation saddles, then the post-cleavage H-transfer step | Stationary points and connected local intermediates |
| Initial outcome | Computed oxidized-substrate intermediate | Investigate C–O rebound with a path search/relaxed scan and endpoint optimization | Evidence for the local oxygenated product and its actual connection |
| Energetics | Each validated geometry | Calculate matching high-level single points | Compatible electronic profile and local increments |
| Molecular interpretation | Wavefunctions and structures | Analyze O–O/Fe–O/C–H/C–O changes, spin density and relevant bonding character | Mechanistic and reactivity explanation bounded by tested states |

## 5. Validation and troubleshooting

Verify 67 atoms, total charge and spin throughout. Check SCF convergence, spin contamination and Fe/O/substrate spin localization; changes in electronic solutions must be distinguished from geometry changes. Minima require suitable frequency/force evidence; saddles require one chemically relevant imaginary mode. Confirm decisive connections with IRC or justified displaced-mode endpoints.

A scan maximum is not automatically a stationary saddle or a zero-barrier result. If a path reaches a different conformer, optimize it and compute its own high-level energy; do not splice another conformer's energy into that connection. If a search finds an unrelated mode or state, revise the geometry/electronic guess and revalidate. Retain failures and restrict connectivity claims to the actual calculated path.

## 6. Analysis

For the common encounter RC, report `ΔE_i = E_i − E_RC` and `ΔE‡_local = E_TS − E_preceding minimum` in kcal mol−1. Compare alternative initiation routes on the same balanced reference; report the post-cleavage H-transfer local increment separately from its height above RC. Define the oxygenated-outcome energy relative to its computed precursor and to RC where useful.

Select the supported initial mechanism from calculated accessibility and connections, then explain its electronic origin from the actual structures and wavefunctions. Identify the initial substrate oxidation state/bond changes without declaring final fragment release established. Separate electronic energetics from activation free energies or experimental rate laws, and state the solvent, spin-surface and conformational limits of the conclusion.
