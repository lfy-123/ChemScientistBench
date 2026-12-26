# Computational route

## 1. System and scope
Construct the intact cis C_P and C_T cations with the public P/T/F graphs, two Pd nodes and four bridging ligands. Retain the +4 composition and acetonitrile molecular boundary. The public experimental and optical inputs carry their own solvent and ligand-model limitations.

### Two-dimensional identity checks

The following atom-mapped SMILES encode the molecular identities already specified in the task for construction and connectivity checks. Atom map numbers are local to each identity; preserve their correspondence when generating coordinates. These encodings supply connectivity and the stated construction conventions, without a preferred three-dimensional geometry or calculated result.

```json
{
  "schema": "molecular_identity_smiles_v1",
  "atom_id_scope": "Each identity has its own 1-based atom IDs; hydrogen_count specifies attached hydrogens. Aromatic bond order is 1.5. No three-dimensional coordinates or preferred conformations are supplied.",
  "cage_definitions": [
    {
      "id": "C_P",
      "nodes": {
        "Pd_II": 2
      },
      "ligands": {
        "P": 2,
        "F": 2
      },
      "total_charge": 4,
      "connectivity": "Each neutral ligand bridges both Pd nodes via its two pyridyl N atoms. Each node is four-coordinate PdN4; the two P ligands occupy adjacent sites and the two F ligands occupy adjacent sites."
    },
    {
      "id": "C_T",
      "nodes": {
        "Pd_II": 2
      },
      "ligands": {
        "T": 2,
        "F": 2
      },
      "total_charge": 4,
      "connectivity": "Each neutral ligand bridges both Pd nodes via its two pyridyl N atoms. Each node is four-coordinate PdN4; the two T ligands occupy adjacent sites and the two F ligands occupy adjacent sites."
    }
  ],
  "identities": [
    {
      "id": "P",
      "formula": "C27H17N3S",
      "charge": 0,
      "mapped_smiles": "[c:1]12[cH:2][cH:3][c:4]([C:16]#[C:17][c:20]3[cH:19][n:18][cH:23][cH:22][cH:21]3)[cH:5][c:6]1[S:14][c:7]1[cH:8][c:9]([C:24]#[C:25][c:28]3[cH:27][n:26][cH:31][cH:30][cH:29]3)[cH:10][cH:11][c:12]1[N:13]2[CH3:15]",
      "roles": {
        "phenothiazine_C3_C7": [
          4,
          9
        ],
        "pyridyl_binding_N": [
          18,
          26
        ],
        "phenothiazine_N10": [
          13
        ]
      }
    },
    {
      "id": "T",
      "formula": "C47H39N3O",
      "charge": 0,
      "mapped_smiles": "[c:1]12[cH:2][c:3]([N:43]([c:24]3[cH:23][c:22]4[c:27]([cH:26][cH:25]3)-[c:28]3[cH:29][cH:30][c:31](-[c:39]5[cH:38][n:37][cH:42][cH:41][cH:40]5)[cH:32][c:33]3[C:34]4([CH3:35])[CH3:36])[c:44]3[cH:45][cH:46][c:47]([O:48][CH3:49])[cH:50][cH:51]3)[cH:4][cH:5][c:6]1-[c:7]1[cH:8][cH:9][c:10](-[c:18]3[cH:17][n:16][cH:21][cH:20][cH:19]3)[cH:11][c:12]1[C:13]2([CH3:14])[CH3:15]",
      "roles": {
        "fluorene_C2": [
          3,
          24
        ],
        "fluorene_C7": [
          10,
          31
        ],
        "pyridyl_binding_N": [
          16,
          37
        ],
        "central_amine_N": [
          43
        ]
      }
    },
    {
      "id": "F",
      "formula": "C23H14N2O",
      "charge": 0,
      "mapped_smiles": "[c:1]12[cH:2][c:3](-[c:17]3[cH:16][n:15][cH:20][cH:19][cH:18]3)[cH:4][cH:5][c:6]1-[c:7]1[cH:8][cH:9][c:10](-[c:23]3[cH:22][n:21][cH:26][cH:25][cH:24]3)[cH:11][c:12]1[C:13]2=[O:14]",
      "roles": {
        "fluorenone_C2_C7": [
          3,
          10
        ],
        "pyridyl_binding_N": [
          15,
          21
        ],
        "carbonyl_C": [
          13
        ],
        "carbonyl_O": [
          14
        ]
      }
    }
  ]
}
```

## 2. Candidate routes and hypotheses
Test ligand donation and ligand/metal acceptance using actual cage electronic evidence. Compare all four specified photoinduced transfer destinations, using P excitation for C_P and T excitation for C_T. Ground-state donation/acceptance and conditional transfer feasibility are hypotheses to assess.

## 3. Scientific methods

Construct and refine the intact cis cages, then evaluate orbital levels and spatial character with an acetonitrile continuum for energy analysis. Combine the computed Pd-associated accepting level with independent electrochemical/optical inputs for the four PET comparisons. Keep ligand and metal channels, input sensitivities and reference definitions distinct.

## 4. Calculation stages and dependencies

1. Establish each intact cis cage from two Pd nodes and the two donor/two acceptor bridging ligands. Evaluate the heteroleptic cage topology and ligand accommodation on intact structures.
2. Examine how the ligand binding vectors, curvature and relative Pd coordination planes accommodate that topology. Compare corresponding descriptors between the two cages.
3. Determine the occupied donor and unoccupied accepting character across the ligand and Pd regions. Identify the Pd-associated accepting level by its spatial/electronic contribution rather than assuming it is the first unoccupied orbital.
4. Combine that computed level with the independent inputs for all four specified PET balances. The effective conversion is `E_red_eff [V vs Fc/Fc+] = -epsilon_Pd [eV] - 4.8`; this is a reference-model conversion, not a measured Pd reduction potential. Use the matching excited donor’s optical input and the shared Coulomb convention for each channel.
5. Propagate the supplied input sensitivities and interpret the four balances together with the cage electronic evidence. Keep the free-ligand/cage, solvent and truncation limitations explicit.

## 5. Validation and troubleshooting
Check ligand identities, connectivity, charge and coordination at both Pd nodes. Verify complete, nonoverlapping ligand and metal orbital partitions. Match signs, units and electrochemical references. Do not obtain an optical input by solving backwards from an expected driving force. The supplied optical ranges concern extraction/normalization sensitivity and are not total uncertainty bounds.

Construct P, T and F from the two-dimensional identity and binding-site mapping in Section 1, and verify those identities in each intact cage before interpreting its electronic partitions or PET balances.

## 6. Analysis
Present cage structure, donation/acceptance roles and all four conditional balances together. Separate input sensitivity from unresolved solvent, free-ligand/cage, alkyl truncation and redox-model errors. Keep any nominal ordering conditional on those assumptions. Same-medium charge-separated-state calculations, new spectra, couplings and transfer/recombination kinetics are not added to the shared task.
