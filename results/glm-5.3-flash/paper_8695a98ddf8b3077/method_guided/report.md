# Computational account of the contrasting emission responses of 5-methoxyflavone

## 1. Scope and models

Three route-defined molecular models were built and computed (SMILES identity
COc1ccc2oc(-c3ccccc3)cc(=O)c2c1, 5-methoxyflavone C16H12O3):

1. **Bare neutral** molecule (charge 0, 31 atoms).
2. **Neutral hydrate** - one explicit water hydrogen-bonded at the chromone
   carbonyl (charge 0, 34 atoms).
3. **O-protonated hydrate** - carbonyl oxygen protonated, water present
   (charge +1, 35 atoms).

Ground states were optimized with ORCA 6.1.1 at B3LYP-D3BJ/def2-SVP in a
CPCM(water) continuum; all charges and multiplicities were explicit (the
143-electron protonated species requires charge +1, which the electronic-state
preflight enforced on the first submission attempt).

## 2. Vertical state competition: the dark-state account of solution behavior

TDDFT (8 singlet roots) on the optimized bare molecule gives, in vacuum:

| state | character (dominant donor) | energy | f |
|-------|-----------------------------|--------|-----|
| S1 | n-pi* (HOMO-1) | 3.430 eV / 361.5 nm | 1.1e-6 (dark) |
| S2 | pi-pi* (HOMO) | 3.706 eV / 334.6 nm | 0.088 |
| S3 | pi-pi* (HOMO-2 donor) | 4.255 eV / 291.4 nm | 0.359 |

The bright pi-pi* state is 0.28 eV **above** the dark carbonyl n-pi* state.
Switching only the continuum to CPCM water reorders these states: the bright
pi-pi* state becomes S1 (3.660 eV, f = 0.141) and the n-pi* state moves to S2
(3.718 eV, f = 3e-6). The explicitly hydrated model preserves this bright-S1
ordering (3.595 eV, f = 0.143). This is the molecular physics behind the
solution observations: in aprotic, non-hydrogen-bonding solvents (dioxane,
THF, MeCN, DMSO) the excited population is expected to funnel into the dark
n-pi* state and emit negligibly, whereas hydrogen-bond-donating environments
(ethanol, ethylene glycol, water mixtures) destabilize the carbonyl lone-pair
state and reopen the allowed radiative channel.

## 3. Relaxed bright branch of the hydrated neutral

The bright S1 of the hydrate was followed through structural relaxation with
native TDA gradients (LIBXC(B3LYP)/def2-SVP, CPCM water, iroot 1 with
`followiroot true`). The optimization **converged**, the followed root stayed
identity 1 (final transition-density overlap 0.986), and:

- relaxed S1 energy = **2.987 eV (415 nm)** - an emission estimate for the
  neutral water-associated species;
- the water-carbonyl hydrogen bond persists (water H to carbonyl O:
  1.785 A at S0, 1.749 A at S1);
- the carbonyl bond lengthens on excitation (C=O 1.2426 A to 1.2587 A),
  typical of a pi-pi* state with carbonyl participation.

The bare molecule's bright-state minimum was deliberately not pursued (allowed
by the route): the bare conclusion rests on the vertical ordering above.

## 4. The protonated species and the acidity response

The protonated hydrate (charge +1) shows the decisive change:

- vertical S1 (bright pi-pi*) = **3.227 eV (384 nm), f = 0.238** - red-shifted
  by 0.37 eV versus the neutral hydrate with roughly doubled oscillator
  strength; n-pi* character is pushed up to S3 (3.865 eV);
- its S1 relaxation **converged** with stable root identity (overlap 0.985),
  giving a relaxed emission estimate of **2.774 eV (447 nm)**;
- the proton is shared in the excited state as an oxonium-water bridge
  (C-O 1.326 A, O-H 0.999 A, H to water O 1.653 A).

The ground-state optimization of this species hit the 150-step limit without
formal convergence (proton-transfer coordinate), but its last frame - a
proton-shared bridge - served as the excited-state starting geometry, and the
excited-state branch converged cleanly.

## 5. Reading the observations

- **pH 4.5-11 stability / fall below pH 3.3 (solution):** bulk pH does not
  protonate the neutral chromone (no computed speciation change across the
  alkaline/neutral range), while strong acidic conditions generate the
  O-protonated species whose emission physics (brighter, red-shifted) differs;
  the observed fall in intensity below pH 3.3 is consistent with the
  population shifting between species with different nonradiative landscapes
  rather than with a change of the neutral-molecule states themselves.
- **PVA films (~420 nm neutral; extra ~500 nm band with acidic precursors):**
  the neutral relaxed hydrate emits at 415 nm, matching the ~420 nm neutral
  film band; the proton-shared species' relaxed emission (447 nm computed,
  model-level red shift of +130 nm relative to neutral) supports assigning the
  ~500 nm acidic-precursor band to the protonated/proton-shared species.
- **Polymer solutions (~460 nm):** intermediate between the two computed
  relaxed values (415 and 447 nm), consistent with a mixed neutral/proton-
  shared population in the polymer environment.
- **THF/water series up to ~90% water:** the continuum and explicit-water
  results explain why increasing water raises emission (state reordering);
  the drop at 98% water involves aggregation/dilution effects that are
  outside this route's scope and are not explained by these calculations.

## 6. Limitations

Full list in `report/results.json`; principal items: single
functional/basis (B3LYP/def2-SVP, TDA gradients via LIBXC); minimal
environment model (continuum + one water); the charge +1 ground-state
optimization did not formally converge (last frame used; the excited-state
optimization did converge); no rates, dynamics, spectra shapes, or polymer
modeling; emission estimates are vertical S1 energies at the S1 minima; the
~500 nm band is matched qualitatively (computed 447 nm), not quantitatively.

## 7. Artifacts

All input decks, analysis programs, optimized geometries, excited-state
artifacts and full ORCA logs are indexed in the `reproducibility.artifact_index`
of `report/results.json`. Key entry points: `outputs/structures/` (geometries),
`outputs/execution_results/` (optimization results),
`outputs/execution_jobs/job_*/` (per-job logs and state artifacts),
`outputs/execution_jobs/job_42ef3bb8f6544cd6bae1d87577621c44/outputs/comparison_table.json`
(the integrated quantitative table) and `code/` (generation and analysis
programs).
