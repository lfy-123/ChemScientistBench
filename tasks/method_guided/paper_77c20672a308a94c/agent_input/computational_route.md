# Computational route

## 1. System and scope

Use the defined BDT-F, BDD and 3T-CN units and the two public four-unit sequences. Apply the same methyl-side-chain and hydrogen-end-cap conventions. The terminal junction between the third and fourth units is the matched substitution comparison.

### Two-dimensional identity checks

The following atom-mapped SMILES encode the molecular identities already specified in the task for construction and connectivity checks. Atom map numbers are local to each identity; preserve their correspondence when generating coordinates. These encodings supply connectivity and the stated construction conventions, without a preferred three-dimensional geometry or calculated result.

```json
{
  "schema": "molecular_identity_smiles_v1",
  "atom_id_scope": "Each identity has its own 1-based atom IDs; hydrogen_count specifies attached hydrogens. Aromatic bond order is 1.5. No three-dimensional coordinates or preferred conformations are supplied.",
  "model_convention": "Each long alkyl substituent is replaced by methyl in the units and both four-unit chains, as specified in the public task. Unused terminal backbone valences are H-capped. In the substituted chain, the third BDT-F attaches to the double-primed C5 end of 3T-CN; its unprimed C5 is H-capped.",
  "sequences": [
    {
      "id": "reference_chain",
      "components": [
        {
          "identity": "BDT_F",
          "atom_id_offset": 0
        },
        {
          "identity": "BDD",
          "atom_id_offset": 26
        },
        {
          "identity": "BDT_F",
          "atom_id_offset": 52
        },
        {
          "identity": "BDD",
          "atom_id_offset": 78
        }
      ],
      "sequence": [
        "BDT_F",
        "BDD",
        "BDT_F",
        "BDD"
      ],
      "comparison_junction_components": [
        3,
        4
      ]
    },
    {
      "id": "substituted_chain",
      "components": [
        {
          "identity": "BDT_F",
          "atom_id_offset": 0
        },
        {
          "identity": "BDD",
          "atom_id_offset": 26
        },
        {
          "identity": "BDT_F",
          "atom_id_offset": 52
        },
        {
          "identity": "3T_CN",
          "atom_id_offset": 78
        }
      ],
      "sequence": [
        "BDT_F",
        "BDD",
        "BDT_F",
        "3T_CN"
      ],
      "comparison_junction_components": [
        3,
        4
      ]
    }
  ],
  "identities": [
    {
      "id": "BDT_F",
      "formula": "C20H12F2S4",
      "charge": 0,
      "mapped_smiles": "[F:1][c:2]1[cH:3][c:4](-[c:8]2[c:9]3[c:10]([s:11][cH:12][cH:13]3)[c:14](-[c:20]3[s:21][c:22]([CH3:26])[c:23]([F:25])[cH:24]3)[c:15]3[c:16]2[s:17][cH:18][cH:19]3)[s:5][c:6]1[CH3:7]",
      "roles": {
        "backbone_ports": [
          12,
          18
        ]
      }
    },
    {
      "id": "BDD",
      "formula": "C20H12O2S4",
      "charge": 0,
      "mapped_smiles": "[c:1]12[c:2]([c:8]([CH3:16])[s:9][c:7]1[CH3:15])[C:3](=[O:13])[c:4]1[c:5]([c:10](-[c:17]3[cH:18][cH:19][cH:20][s:21]3)[s:12][c:11]1-[c:22]1[cH:23][cH:24][cH:25][s:26]1)[C:6]2=[O:14]",
      "roles": {
        "backbone_ports": [
          20,
          25
        ]
      }
    },
    {
      "id": "3T_CN",
      "formula": "C15H11NS3",
      "charge": 0,
      "mapped_smiles": "[s:1]1[c:2](-[c:7]2[s:6][c:10](-[c:12]3[s:11][cH:15][c:14]([CH3:17])[cH:13]3)[cH:9][c:8]2[C:18]#[N:19])[cH:3][c:4]([CH3:16])[cH:5]1",
      "roles": {
        "backbone_ports": [
          5,
          15
        ],
        "unprimed_C5": [
          5
        ],
        "doubleprime_C5": [
          15
        ],
        "central_C3_CN": [
          8
        ]
      }
    },
    {
      "id": "reference_chain",
      "formula": "C80H42F4O4S16",
      "charge": 0,
      "mapped_smiles": "[F:1][c:2]1[cH:3][c:4](-[c:8]2[c:9]3[c:10]([s:11][cH:12][cH:13]3)[c:14](-[c:20]3[s:21][c:22]([CH3:26])[c:23]([F:25])[cH:24]3)[c:15]3[c:16]2[s:17][c:18](-[c:46]2[cH:45][cH:44][c:43](-[c:36]4[c:31]5[c:30]([c:37](-[c:48]6[cH:49][cH:50][c:51](-[c:64]7[s:63][c:62]8[c:61]([c:60](-[c:56]9[cH:55][c:54]([F:53])[c:58]([CH3:59])[s:57]9)[c:68]9[c:67]([c:66]8-[c:72]8[s:73][c:74]([CH3:78])[c:75]([F:77])[cH:76]8)[cH:71][c:70](-[c:98]8[cH:97][cH:96][c:95](-[c:88]%10[c:83]%11[c:82]([c:89](-[c:100]%12[cH:101][cH:102][cH:103][s:104]%12)[s:90]%10)[C:81](=[O:91])[c:80]%10[c:79]([c:85]([CH3:93])[s:87][c:86]%10[CH3:94])[C:84]%11=[O:92])[s:99]8)[s:69]9)[cH:65]7)[s:52]6)[s:38]4)[C:29](=[O:39])[c:28]4[c:27]([c:33]([CH3:41])[s:35][c:34]4[CH3:42])[C:32]5=[O:40])[s:47]2)[cH:19]3)[s:5][c:6]1[CH3:7]",
      "roles": {
        "matched_terminal_junction": [
          70,
          98
        ],
        "H_capped_terminal_ports": [
          12,
          103
        ]
      }
    },
    {
      "id": "substituted_chain",
      "formula": "C75H41F4NO2S15",
      "charge": 0,
      "mapped_smiles": "[F:1][c:2]1[cH:3][c:4](-[c:8]2[c:9]3[c:10]([s:11][cH:12][cH:13]3)[c:14](-[c:20]3[s:21][c:22]([CH3:26])[c:23]([F:25])[cH:24]3)[c:15]3[c:16]2[s:17][c:18](-[c:46]2[cH:45][cH:44][c:43](-[c:36]4[c:31]5[c:30]([c:37](-[c:48]6[cH:49][cH:50][c:51](-[c:64]7[s:63][c:62]8[c:61]([c:60](-[c:56]9[cH:55][c:54]([F:53])[c:58]([CH3:59])[s:57]9)[c:68]9[c:67]([c:66]8-[c:72]8[s:73][c:74]([CH3:78])[c:75]([F:77])[cH:76]8)[cH:71][c:70](-[c:93]8[s:89][c:90](-[c:88]%10[s:84][c:85](-[c:80]%11[s:79][cH:83][c:82]([CH3:94])[cH:81]%11)[c:86]([C:96]#[N:97])[cH:87]%10)[cH:91][c:92]8[CH3:95])[s:69]9)[cH:65]7)[s:52]6)[s:38]4)[C:29](=[O:39])[c:28]4[c:27]([c:33]([CH3:41])[s:35][c:34]4[CH3:42])[C:32]5=[O:40])[s:47]2)[cH:19]3)[s:5][c:6]1[CH3:7]",
      "roles": {
        "matched_terminal_junction": [
          70,
          93
        ],
        "H_capped_terminal_ports": [
          12,
          83
        ]
      }
    }
  ]
}
```

## 2. Candidate routes and hypotheses

Test which electronic differences belong to the constituent units and which survive incorporation in the backbone. Relate polarity and local conformation jointly to the proposed aggregation account.

## 3. Scientific methods

The author uses building-block electronic/polarity comparisons and representative finite backbone structures. Compare ground-state frontier quantities and geometrical relationships under matched model conventions.

## 4. Calculation stages and dependencies

1. Construct the comparable constituent-unit models.
2. Examine their electronic distributions, polarity and frontier relationships.
3. Construct the two equally capped finite chains with the specified sequences.
4. Compare the matched terminal junction and backbone electronic levels.
5. Relate the constituent and backbone results to the molecular aggregation interpretation.

## 5. Validation and troubleshooting

Preserve the residue graph, coupling sites and fluorine substituents. Do not confuse synthetic brominated precursors with incorporated residues or replace the target terminal junction with another bond. Keep model length and capping matched.

Construct the units and chains from the residue encodings and connection-site mapping in Section 1. Use that same mapping for the specified terminal junction. If vector changes are interpreted, compare them in an explicitly aligned common molecular frame and distinguish local junction distortion from overall chain bending.

## 6. Analysis

Address unit polarity/frontiers, backbone electronic change and local shape, then their joint qualified implication. The route does not calculate bulk aggregation thermodynamics, polymer entropy, morphology or device performance.
