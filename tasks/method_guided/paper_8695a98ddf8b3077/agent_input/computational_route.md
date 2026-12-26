# Computational route

## 1. System and scope

Use bare neutral 5-methoxyflavone, the neutral molecule with one water at its carbonyl region, and the carbonyl-O-protonated water-associated model considered in the author study. These are models to test against the supplied observations, not pre-established spectral assignments.

### Two-dimensional identity checks

The following atom-mapped SMILES encode the molecular identities already specified in the task for construction and connectivity checks. Atom map numbers are local to each identity; preserve their correspondence when generating coordinates. These encodings supply connectivity and the stated construction conventions, without a preferred three-dimensional geometry or calculated result.

```json
{
  "schema": "molecular_identity_smiles_v1",
  "atom_id_scope": "Each identity has its own 1-based atom IDs; hydrogen_count specifies attached hydrogens. Aromatic bond order is 1.5. No three-dimensional coordinates or preferred conformations are supplied.",
  "identities": [
    {
      "id": "5_methoxyflavone",
      "formula": "C16H12O3",
      "charge": 0,
      "mapped_smiles": "[O:1]=[c:2]1[cH:3][c:4](-[c:5]2[cH:6][cH:7][cH:8][cH:9][cH:10]2)[o:11][c:12]2[cH:13][cH:14][cH:15][c:16]([O:18][CH3:19])[c:17]12",
      "roles": {
        "C4a": [
          17
        ],
        "C5": [
          16
        ],
        "C6": [
          15
        ],
        "C7": [
          14
        ],
        "C8": [
          13
        ],
        "C8a": [
          12
        ],
        "C4": [
          2
        ],
        "methoxy_O": [
          18
        ],
        "methoxy_C": [
          19
        ],
        "carbonyl_O": [
          1
        ],
        "ring_O": [
          11
        ]
      }
    }
  ]
}
```

## 2. Candidate routes and hypotheses

Test local hydrogen bonding versus a purely bulk-medium explanation, physical electronic-state competition, and the role of acidic-species formation and environmental restriction in the different emission observations.

## 3. Scientific methods

Compare vertical excitation energies, strengths and physical nπ*/ππ* character, then follow appropriate states through structural relaxation. Compare molecular geometries and local contacts along with electronic state identity.

## 4. Calculation stages and dependencies

1. Establish neutral bare and water-associated ground-state models under a matched continuum-environment convention.
2. Compare the relevant vertical low states and identify their physical character.
3. Follow the hydrated bright and dark branches and examine the supported bare-molecule comparison.
4. Establish the protonated water-associated model and its relevant relaxed optical state.
5. Integrate the molecular spectra, geometry and local-interaction comparisons with solution and film observations.

## 5. Validation and troubleshooting

Track state identity during relaxation; a change of root or failed optimization is not a dynamical trajectory. No stable bare bright minimum or repeated optimization failure is mandatory. Check proton inventory, molecular charge and hydrogen-bond geometry without forcing a target outcome.

Use the atom/bond identity and position mapping in Section 1 to establish the 5-methoxy parent before constructing hydrated or protonated candidates. Preserve the parent carbon connectivity and methoxy attachment through those transformations.

## 6. Analysis

Explain neutral state relations, hydrated relaxation, acidic spectral assignments and the distinct solution/film roles. Restrict conclusions to static molecular evidence and observations; no transfer rate, intersection trajectory or polymer morphology is computed by this route.
