# Computational Investigation of Carbonyl-Function and Substitution Effects on TEMPO Alkoxyamine Benzoate Capture

## 1. Introduction

This report investigates the molecular factors responsible for contrasting benzoate-substitution outcomes and electrochemical behavior of seven alpha-carbonyl TEMPO-derived alkoxyamines under electrolysis conditions. The substrates share a TEMPO (2,2,6,6-tetramethylpiperidin-1-yl)oxy framework connected through an N-O bond to the alpha-carbon of a carbonyl compound, varying in carbonyl functionality (ketone, ester, Weinreb amide, aldehyde, carboxylic acid), alpha-carbon substitution (primary vs secondary), and Weinreb amide side-chain length (methyl vs butyl).

## 2. Methods

### 2.1 Computational protocol

All quantum-chemical calculations used the GFN2-xTB semi-empirical tight-binding method as implemented in the xTB program. The workflow consisted of:

1. **3D structure generation**: SMILES strings were converted to 3D coordinates using RDKit (2025.9.5) with random seed 42.
2. **Neutral geometry optimization**: GFN2-xTB optimization (optimization_level=normal, charge=0, multiplicity=1) with 4 CPU cores.
3. **Radical-anion geometry optimization**: GFN2-xTB optimization (optimization_level=normal, charge=-1, multiplicity=2) with 4 CPU cores.
4. **Data analysis**: Adiabatic electron affinity computed as EA = E(neutral, optimized) − E(anion, optimized), analyzed with a managed Python program in the core runtime.

Calculations were performed without implicit solvation. The reported energies are gas-phase electronic energies at 0 K.

### 2.2 Substrate identities

| ID | Description | SMILES |
|----|-------------|--------|
| PI1 | 1-Phenyl-2-((TEMPO)oxy)propan-1-one (secondary ketone) | CC(ON1C(C)(C)CCCC1(C)C)C(=O)c1ccccc1 |
| PI2 | Methyl 2-((TEMPO)oxy)propanoate (secondary ester) | COC(=O)C(C)ON1C(C)(C)CCCC1(C)C |
| PI3 | N-methoxy-N-methyl-2-((TEMPO)oxy)propanamide (secondary Me-Weinreb) | CON(C)C(=O)C(C)ON1C(C)(C)CCCC1(C)C |
| PI4 | N-methoxy-N-methyl-2-((TEMPO)oxy)hexanamide (secondary Bu-Weinreb) | CCCCC(ON1C(C)(C)CCCC1(C)C)C(=O)N(C)OC |
| PI5 | 2-((TEMPO)oxy)propanal (secondary aldehyde) | CC(ON1C(C)(C)CCCC1(C)C)C=O |
| PI6 | 2-((TEMPO)oxy)propanoic acid (secondary carboxylic acid) | CC(ON1C(C)(C)CCCC1(C)C)C(=O)O |
| PI7 | 1-Phenyl-2-((TEMPO)oxy)ethan-1-one (primary ketone) | O=C(ON1C(C)(C)CCCC1(C)C)c1ccccc1 |

## 3. Results

### 3.1 Computed electron affinities

**Table 1.** GFN2-xTB adiabatic electron affinities and experimental data for all seven substrates.

| Substrate | E_neutral (Eh) | E_anion (Eh) | EA (Eh) | EA (eV) | EA (kcal/mol) | Yield (%) | Voltammetry | E (V vs Fc/Fc+) |
|-----------|---------------|--------------|---------|---------|---------------|-----------|-------------|------------------|
| PI1 (2° ketone) | −63.3301 | −63.5216 | 0.1915 | 5.21 | 120.2 | 82 (isolated) | quasi-reversible | 0.86 (E1/2) |
| PI2 (2° ester) | −55.7049 | −55.8328 | 0.1278 | 3.48 | 80.2 | 70 (crude NMR) | reversible | 0.90 (E1/2) |
| PI3 (2° Me-Weinreb) | −62.2503 | −62.3925 | 0.1421 | 3.87 | 89.2 | 44 (benzoate) | largely reversible | 0.87 (E1/2) |
| PI4 (2° Bu-Weinreb) | −71.7547 | −71.9238 | 0.1691 | 4.60 | 106.1 | 0 | irreversible | 0.86 (Ep/2) |
| PI5 (2° aldehyde) | −48.4367 | −48.6279 | 0.1912 | 5.20 | 120.0 | 0 | irreversible + reverse peak | 1.0 (Ep/2) |
| PI6 (2° acid) | −52.5436 | −52.6717 | 0.1281 | 3.49 | 80.4 | 0 | irreversible + reverse peak | 1.1 (Ep/2) |
| PI7 (1° ketone) | −57.0300 | −57.2128 | 0.1828 | 4.98 | 114.7 | 12 (crude NMR) | reversible | 0.95 (E1/2) |

### 3.2 Carbonyl-function dependence (Q1)

The productive secondary substrates show the ranking: PI1 (ketone, 82%) > PI2 (ester, 70%) > PI3 (Me-Weinreb, 44%). The aldehyde PI5 and acid PI6 gave no detected benzoate product.

The computed electron affinities reveal a striking finding: **PI1 (ketone, EA = 5.21 eV) and PI5 (aldehyde, EA = 5.20 eV) have nearly identical electron affinities (ΔEA = 0.008 eV, ~0.2 kcal/mol)**. Despite this near-identity in reduction thermodynamics, they produce opposite synthetic outcomes (82% vs 0% yield).

The distinguishing factor is voltammetric reversibility:
- PI1, PI2, PI3 all exhibit reversible or quasi-reversible CV and all give productive yield
- PI5 and PI6 exhibit irreversible CV with additional reverse-scan peaks and give zero yield
- The Ep/2 values of PI5 (1.0 V) and PI6 (1.1 V) are substantially more positive than the E1/2 values of the productive substrates (0.86–0.90 V)

This pattern indicates that the aldehyde and acid radical anions undergo rapid chemical follow-up reactions — most plausibly proton-coupled electron transfer at the alpha-position or direct carbonyl reduction — that consume the intermediate before productive N-O bond mesolysis can occur.

### 3.3 Methyl/butyl Weinreb amide difference (Q2)

The butyl Weinreb amide PI4 gives zero product while the methyl analog PI3 gives 44% yield. Computationally, **PI4 has a higher electron affinity (4.60 eV) than PI3 (3.87 eV)**, meaning reduction is thermodynamically more favorable for PI4. Their reported redox potentials are similar (PI3 E1/2 = 0.87 V; PI4 Ep/2 = 0.86 V — noting these are different potential types), confirming both are similarly accessible electrochemically.

The decisive difference is voltammetric reversibility: PI3 shows a largely reversible response while PI4 is irreversible. No additional reverse-scan feature was reported for PI4 (unlike PI5/PI6), suggesting the decomposition pathway is different from the aldehyde/acid case.

The butyl side chain is the sole structural difference between PI4 and PI3. The additional three methylene units introduce conformational flexibility that can enable intramolecular reactivity. A plausible mechanism is gamma-hydrogen abstraction from the butyl chain to the radical-anion N-O center, which would irreversibly consume the radical anion and prevent mesolytic cleavage. The methyl analog PI3 lacks this extended alkyl chain and cannot undergo analogous intramolecular H-atom transfer, allowing the radical anion to persist and undergo productive N-O bond cleavage.

### 3.4 Primary/secondary ketone comparison (Q3)

PI7 (primary acetophenone-derived) gives only 12% benzoate yield (crude NMR) compared to 82% (isolated) for PI1 (secondary propiophenone-derived). Computationally, **PI7 has a lower electron affinity (4.98 eV) than PI1 (5.21 eV)**, consistent with its higher experimental E1/2 (0.95 V vs 0.86 V) indicating less facile reduction.

Both PI7 and PI1 show reversible/quasi-reversible voltammetry, confirming that the radical anion forms and persists on the CV timescale in both cases. The lower yield of PI7 thus cannot be attributed to radical-anion instability alone.

Two distinct factors contribute:
1. **Radical stability after N-O cleavage**: The primary alpha-carbonyl radical from PI7 (R-CH•-C(=O)Ph) has one alkyl substituent providing hyperconjugative stabilization, while the secondary radical from PI1 (R-C(CH3)•-C(=O)Ph) has two. The reduced radical stability of the primary species may slow mesolysis or promote recombination.
2. **Unmatched reaction conditions**: PI7 was screened in DCM at 0.2 M with 1 equivalent of base and 6 F/mol charge, whereas PI1 was electrolyzed in MeCN with 2 equivalents of base and 13 F/mol. The lower charge passed and lower base stoichiometry for PI7 alone could account for substantially reduced yield independent of substrate reactivity.

## 4. Conclusions

1. **Carbonyl-function dependence**: Reduction thermodynamics (electron affinity) alone do not determine productive benzoate capture. The aldehyde PI5 and ketone PI1 have essentially identical computed EAs (~5.20 eV, Δ = 0.008 eV) yet give 0% vs 82% yield. The critical factor is voltammetric reversibility, which reflects the kinetic persistence of the radical anion toward competing decomposition. Aldehyde and acid substrates undergo rapid unproductive follow-up chemistry (likely proton-coupled processes) that outcompetes mesolytic N-O cleavage. Among productive substrates, the ordering (ketone > ester > Weinreb) may reflect differences in mesolytic N-O bond cleavage rates.

2. **Weinreb amide side chain**: The butyl Weinreb PI4 has higher electron affinity (more easily reduced) than methyl PI3, yet gives zero yield due to irreversible radical-anion decomposition. The butyl side chain is hypothesized to enable intramolecular H-atom transfer pathways unavailable to the methyl analog, converting the radical anion into unproductive products before N-O bond cleavage can occur.

3. **Primary vs secondary ketone**: The primary ketone PI7 is harder to reduce (lower EA by 0.24 eV, higher E1/2 by 0.09 V) than secondary PI1. While both show reversible electrochemistry indicating radical-anion persistence, the lower yield of PI7 (12% vs 82%) likely reflects both the lower stability of the primary radical formed after mesolysis and the different screening conditions (DCM vs MeCN, lower charge and base equivalents).

## 5. Limitations

- GFN2-xTB is a semi-empirical method; electron affinities carry systematic errors of approximately 0.5–1.0 eV.
- Solvation effects (MeCN or DCM) were not included in the gas-phase calculations.
- Conformational sampling was limited to single RDKit-generated geometries; more extensive conformational searching would improve the reliability of energetic comparisons, particularly for the flexible butyl chain in PI4.
- No transition states or explicit reaction paths were computed; mechanistic inferences about H-atom transfer and mesolytic cleavage are based on voltammetric signatures and structural reasoning.
- The acid PI6 may exist as a deprotonated carboxylate under basic electrolysis conditions, altering its redox behavior.
- The PI7 yield was obtained under different conditions (DCM, 6 F/mol, 1 equiv base) than the baseline substrates (MeCN, 13 F/mol, 2 equiv base), making direct comparison unreliable.
- Explicit computation of the full reaction network is outside scope.

## 6. Data Availability

All computational inputs, outputs, and analysis scripts are preserved in the workspace:

- Structure generation artifacts: `outputs/execution_jobs/job_17b41c0ade314793ad5d09cc37d18e38/` (PI1), `outputs/execution_jobs/job_6ba6a349d05e4c2f92c87cbd44a7efe3/` (PI2), `outputs/execution_jobs/job_ecd7d7f72a8b4926bdb0050de509372f/` (PI3), `outputs/execution_jobs/job_40be0aa1f21f4c32bbd7d0e05498bbdd/` (PI4), `outputs/execution_jobs/job_d537b603dafc4098b0915e7e4bd55788/` (PI5), `outputs/execution_jobs/job_55d9b1c1114d42f695df8e9c7b2873c9/` (PI6), `outputs/execution_jobs/job_502ae8442a6548028c6677d6536e8fbc/` (PI7)
- Neutral optimization batch: `outputs/execution_jobs/job_16aa114839cf471ea14c8ddbaa1a5788/` through `job_c471d44bb8ff4a778ee3838549b46f0b/`
- Radical-anion optimization batch: `outputs/execution_jobs/job_d606b201a13344279739085acef0e293/` through `job_fccf9309cd04424e975c843a6c94133c/`
- Analysis outputs: `outputs/execution_jobs/job_7a1d125d5d21461a9347aaacaa83dda6/outputs/analysis_results.json`
- Analysis script: `code/analysis_comprehensive.py`
- SMILES input files: `code/PI1.smi` through `code/PI7.smi`