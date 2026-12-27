# Carbonyl function, side chain and substitution pattern in the anodic benzoate capture of α-carbonyl TEMPO alkoxyamines

## Short answer

Seven α-carbonyl TEMPO-derived alkoxyamines (PI1–PI7) are compared as neutral closed-shell
molecules and as +1 doublet radical cations at B3LYP-D3BJ/def2-SVP with SMD acetonitrile
(ORCA 6.1.1). Three results come out of the numbers:

1. **Carbonyl function (PI1 ketone, PI2 ester, PI3 methyl-Weinreb).** The *ground-state* C–O
   bond strength orders exactly as the isolated yields (82 % > 66 % > 44 %): BDE₀ = 33.06 /
   37.26 / 39.04 kcal mol⁻¹. The cation→R•+TEMPO⁺ asymptote puts PI3 highest (32.61 kcal mol⁻¹)
   but separates PI1 and PI2 by only 0.33 kcal mol⁻¹ (28.09 / 27.76). The *carbocation-forming* channel, which is
   what benzoate capture needs, is essentially degenerate across the three (54.43 / 55.91 /
   57.11 kcal mol⁻¹, a 2.7 kcal mol⁻¹ spread) and is in fact lowest for the worst-yielding of
   the three. All three are activated to the same extent on oxidation (C_α–O Mayer bond order
   0.95–0.97 → 0.81–0.82), and their vertical ionisation energies span only 0.10 eV, matching
   the 0.04 V span of their reported E₁/₂ values (quasi-reversible for PI1). So the yield difference is **not** set by
   how easily the molecule is oxidised, nor by how easily the cation releases a carbocation;
   the quantities that do track it are the strength of the C–O bond in the neutral and the
   stability of the acyl fragment left behind.

2. **Methyl vs butyl Weinreb amide (PI3 vs PI4).** The two are electronically and
   conformationally nearly indistinguishable: vertical IE differs by 0.001 eV, every mapped
   Hirshfeld charge by ≤ 0.006 e, the aminoxyl spin by 0.003 e, the C_α–O bond order by 0.003,
   the heterolysis energy by 0.22 kcal mol⁻¹, and both are >99 % in the N–O/C=O "five-membered
   organisation" (ΔG(organised−distal) = −4.44 and −3.20 kcal mol⁻¹, p_org = 0.9994 and 0.9955).
   The only structural differences are chain length and C–H inventory: the butyl compound has
   six *secondary* side-chain C–H bonds versus none, and in 53 of 1448 sampled conformers
   (Boltzmann weight 0.040) a side-chain C–H comes within 3.0 Å of the alkoxy oxygen with a
   C–H···O angle ≥ 120°, whereas none of the 178 methyl-compound conformers does. Together with
   the irreversible voltammogram of PI4 at the *same* potential as PI3, this points to a
   chain-length-dependent side reaction of the cation, not to a difference in the cation's own
   electronic structure — but this work computes no HAT barrier and does not identify that fate.

3. **Primary vs secondary ketone (PI7 vs PI1).** The primary system is harder to oxidise by
   0.081 eV vertically, which reproduces the measured +0.09 V shift almost exactly, and its C–O
   bond is markedly stronger: BDE₀ 38.89 vs 33.06 kcal mol⁻¹ (+5.83) and R•+TEMPO⁺ 32.93 vs
   28.09 (+4.85). Its α-carbon is also less electrophilic in the cation (Hirshfeld +0.078 vs
   +0.098 e) and its C_α–O bond order higher (0.871 vs 0.815). PI7 is nevertheless
   *electrochemically persistent* (reversible E₁/₂ at 0.95 V) while giving only 12 % yield
   (crude quantitative ¹H NMR, 10 % recovered starting material) under **unmatched** DCM
   screening conditions. Reversibility on the CV timescale and productive trapping over hours of
   bulk electrolysis are different questions; the 12 % cannot be read as cation instability.

---

## 1. What was calculated, and how it was checked

### 1.1 Molecular identity and site mapping

Structures were built from the full names and SMILES in `data/system.json` with RDKit ETKDGv3
(seed 20261205, 60–80 embeddings) and MMFF, then written to ORCA with heavy atoms first in SMILES
order. Every downstream analysis refers to the *same* index map
(`outputs/execution_jobs/job_b2390a641b0a44788a9d85a88732547b/outputs/atom_map.json`):
C_α, O_alkoxy, N_aminoxyl, C_carbonyl, O_carbonyl, plus the number of α-hydrogens, the
side-chain carbon list and the heavy-atom count. For PI4 the side chain is the butyl of
hexanamide (C_α + C3–C6); an earlier set of PI4 fragment decks had been built from a propyl
SMILES and was superseded by `code/fix_pi4_fragments.py` (job_c15eec56c37b4538a2c9cd58cd1f0204)
before any number in this report was computed.

### 1.2 Electronic structure protocol

| item | setting |
|---|---|
| program | ORCA 6.1.1 |
| functional / dispersion | B3LYP / D3(BJ) |
| basis | def2-SVP, RIJCOSX with def2/J |
| solvent | SMD, acetonitrile (CPCM cavity) |
| SCF | TightSCF |
| states | neutrals: closed shell, charge 0, multiplicity 1 |
| | radical cations: charge +1, multiplicity 2 (doublet) |
| | R• fragments: charge 0, multiplicity 2; R⁺ fragments: charge +1, multiplicity 1 |
| | TEMPO fragments: nitroxide radical (0, 2) and oxoammonium (1, 1) |
| geometry | Opt for all structures; Opt Freq only for the four Weinreb conformers |
| populations | Mulliken, Loewdin, Hirshfeld charges and spin; Mayer bond orders (threshold 0.02) |
| temperature | 298.15 K and 1 atm for the harmonic thermochemistry |

Conformer sampling of the radical cations used CREST/GFN2-xTB (+1, uhf 1, ALPB acetonitrile,
298.15 K, `--noreweight --ewin 12`), 86–1448 conformers per substrate
(`research/job_registry.json`, key `crest_conformer_search`).

### 1.3 Quantities and their definitions

All energies below are **electronic-energy differences between distinct states**, or harmonic
free energies of conformers of the same molecule. None of them is a barrier, a rate or a yield.

| symbol | definition |
|---|---|
| IE_vert | E(cation single point at the optimised neutral geometry) − E(neutral optimised) |
| IE_ad | E(optimised cation) − E(optimised neutral), lowest cation conformer found |
| BDE₀ | E(R•) + E(TEMPO•) − E(neutral): neutral C–O homolysis |
| ΔE_hom | E(R•) + E(TEMPO⁺) − E(lowest cation): charge-conserving, produces a nitroxide radical |
| ΔE_het,vert | E(open R⁺ single point at the R• geometry) + E(TEMPO•) − E(lowest cation): charge-conserving, produces a carbocation |
| G(sol) | E(SMD) + [G(gas, harmonic) − E(gas)] |
| p_i | exp(−ΔG_i/RT) / Σ_j exp(−ΔG_j/RT), R = 1.9872042586×10⁻³ kcal mol⁻¹ K⁻¹ |

Conversions used: 1 hartree = 627.5094740631 kcal mol⁻¹ = 27.211386245988 eV.

### 1.4 A necessary methodological correction: the relaxed carbocations are not one series

The first heterolysis comparison used fully optimised R⁺ fragments. Reading those geometries back
(`outputs/fragment_diagnosis.json`) shows that they are **not the same kind of structure**:

| substrate | R⁺ after optimisation | d(C_α, O/N) / Å | Mayer BO |
|---|---|---|---|
| PI1 | three-membered C_α–O=C ring (O-protonated oxirane) | 1.614 | 0.755 |
| PI7 | same three-membered ring | 1.550 | 0.836 |
| PI3 | four-membered O–C_α–C(=O)–N ring (N-methoxy O attacks C_α) | 1.554 | 0.657 |
| PI2, PI4, PI5 | open | 2.169–2.381 | ≤ 0.032 |
| PI6 | open, partially closed | 2.169 | 0.252 |

The relaxed carbon radicals R• are open in every case (shortest C_α···O/N contact 2.32–2.37 Å,
bond order ≤ 0.08), because a radical centre does not accept a nucleophile. Therefore the
heterolysis comparison in this report uses an **open R⁺ evaluated as a single point at the R•
geometry** (no relaxation, so all seven are the same kind of species), and the quantity is
labelled ΔE_het,vert. The relaxed-R⁺ energies are retained and reported for what the
unconstrained optimisation does — i.e. as evidence about intramolecular trapping of the cation —
not as a stability scale. Their difference from the open single point ranges from −6.9 to
−29.2 kcal mol⁻¹ and is itself a result (see §5).

### 1.5 Validation performed

* Every one of the 53 ORCA logs terminated `ORCA TERMINATED NORMALLY`; every optimisation job
  reached `HURRAY` (convergence). Ten of the optimised cation structures were not frequency
  checked; the four that were (the Weinreb conformers) have **0 imaginary modes**.
* Total charge from Mulliken populations sums to 1.000 for every cation and R⁺, to 0.000 for
  every R• and neutral; total Mulliken spin sums to 1.000 for every doublet.
* ⟨S²⟩ for all radical cations is 0.7540–0.7544 (0.7500 exact for a doublet), so spin
  contamination is negligible and uniform.
* Formula, atom count and atom order of every fragment were checked against the RDKit molecule
  that generated the deck (`outputs/fragment_diagnosis.json`: all 21 fragments match).
* The four fragment decks whose geometry was in doubt (PI4 butyl) were rebuilt and re-run; both
  new jobs converged (job_fea786ca40d14e9788399c2c5af889c6, job_e17975864755432a84c8061cff356ec4).

---

## 2. Result 1 — carbonyl function: ketone, ester and methyl-Weinreb amide

### 2.1 Overview numbers

| substrate | class | IE_vert / eV | IE_ad / eV | BDE₀ / kcal mol⁻¹ | ΔE_hom / kcal mol⁻¹ | ΔE_het,vert / kcal mol⁻¹ | measured / V | CV shape | yield / % |
|---|---|---|---|---|---|---|---|---|---|
| PI1 | secondary ketone (aryl) | 5.770 | 4.959 | 33.06 | 28.09 | 55.91 | 0.86 (E₁/₂) | quasi-reversible | 82 (isolated) |
| PI2 | secondary ester | 5.851 | 5.155 | 37.26 | 27.76 | 57.11 | 0.90 (E₁/₂) | reversible | 66 (isolated; 70 by crude ¹H NMR) |
| PI3 | secondary methyl-Weinreb | 5.752 | 5.022 | 39.04 | 32.61 | 54.43 | 0.87 (E₁/₂) | largely reversible | 44 (isolated) |
| PI4 | secondary butyl-Weinreb | 5.753 | 5.018 | 39.92 | 33.58 | 54.66 | 0.86 (E_p/2) | irreversible | 0 (no product) |
| PI5 | aldehyde | 5.821 | 5.079 | 32.10 | 24.36 | 59.82 | 1.00 (E_p/2) | irreversible + reverse-scan peak | 0 (none detected) |
| PI6 | carboxylic acid | 5.874 | 5.160 | 36.56 | 26.94 | 59.60 | 1.10 (E_p/2) | irreversible + reverse-scan peak | 0 (none detected) |
| PI7 | primary ketone (aryl) | 5.852 | 5.002 | 38.89 | 32.93 | 75.58 | 0.95 (E₁/₂) | reversible | 12 (crude ¹H NMR; 10 % SM) |

### 2.2 The three productive substrates

Taking PI1 → PI2 → PI3 (82 % → 66 % → 44 %, all isolated):

```
PI2 - PI1:  BDE0  +4.20   ΔE_hom  -0.33   ΔE_het,vert  +1.20   IE_vert  +0.081 eV   ΔE_meas +0.04 V
PI3 - PI1:  BDE0  +5.98   ΔE_hom  +4.52   ΔE_het,vert  -1.48   IE_vert  -0.018 eV   ΔE_meas +0.01 V
```

Exact values: BDE₀ 33.06 / 37.26 / 39.04; ΔE_hom 28.09 / 27.76 / 32.61; ΔE_het,vert
55.91 / 57.11 / 54.43 kcal mol⁻¹.

Three observations follow directly from these numbers.

**(i) The ground state tracks the yield; the carbocation channel does not.** BDE₀ increases
monotonically in the order ketone < ester < Weinreb, exactly the order of decreasing isolated
yield. ΔE_hom does the same once PI1 and PI2 (0.33 kcal mol⁻¹ apart) are treated as equal. But
ΔE_het,vert — the channel that delivers the carbocation that benzoate must trap — is *lowest for
PI3*, the worst of the three, and its total spread is 2.7 kcal mol⁻¹, which is smaller than the
accuracy of this level of theory. On these numbers the carbonyl group changes how strong the C–O
bond is in the neutral far more than it changes how easily the oxidised molecule can expel a
carbocation.

**(ii) The activation on oxidation is the same for all three.** At the DFT minimum the C_α–O
Mayer bond order falls from 0.951–0.965 in the neutral to 0.814–0.819 in the cation (a drop of
0.14 in every case) and the bond lengthens by 0.03–0.04 Å. The cation is not a C-centred radical:
the Hirshfeld spin on N_aminoxyl + O_alkoxy is 0.69–0.73 e, with 0.04–0.10 e on the carbonyl and
0.03 e on C_α. So oxidation produces a nitroxide-like radical cation with a weakened — but
intact — C_α–O bond, the same qualitative species for ketone, ester and amide.

**(iii) The voltammetry is consistent with (ii).** The vertical ionisation energies of the three
span 0.099 eV (5.752–5.851) and their reported E₁/₂ values span 0.04 V (0.86–0.90; PI1 quasi-reversible). Both put the
ester as the hardest to oxidise, by +0.081 eV computed and +0.04 V measured, and PI1 and PI3 within
0.02 eV / 0.01 V of each other. A regression of measured potential on vertical IE over the four
substrates whose voltammetry is reported as an E₁/₂ rather than an E_p/2 (PI1, PI2, PI3, PI7) gives a slope of 0.64 V eV⁻¹ with
r² = 0.70 and a mean absolute residual of 0.018 V; the same regression on the *adiabatic* IE gives
r² = 0.03, i.e. the vertical quantity is the appropriate one, as expected for a Franck–Condon
electron transfer. The correlation is moderate because the total computed spread (0.122 eV over
all seven) is only about twice the spread in the measurements and the method's absolute error is
much larger; only differences are meaningful, and the absolute IEs (5.75–5.87 eV) are not
comparable to potentials referenced to Fc/Fc⁺.

### 2.3 The two unproductive carbonyl functions

PI5 (aldehyde) and PI6 (acid) are the two members with no detected product. Numerically they are
distinguished by

* the **highest** vertical IEs (5.821 and 5.874 eV; +0.069 and +0.122 eV relative to PI3), matched
  by the highest measured potentials (1.00 and 1.10 V, +0.14 and +0.24 V vs PI1) — and these are
  irreversible E_p/2 values, not reversible half-wave potentials, so the measured shift is not a
  pure thermodynamic quantity;
* the **highest** ΔE_het,vert (59.8 and 59.6 kcal mol⁻¹) together with the **lowest** ΔE_hom
  (24.4 and 26.9): the cation is thermodynamically far more inclined to expel TEMPO as the
  oxoammonium ion and leave an acyl radical than to expel TEMPO as the nitroxide and leave a
  carbocation (heterolysis-minus-homolysis gap 35.5 and 32.7 kcal mol⁻¹, versus 21.1–29.4 for the
  others). A carbocation is what benzoate capture requires;
* the additional reverse-scan feature in their voltammograms, which is absent for PI4.

These three facts are consistent with a different oxidation site or a fast follow-up reaction for
the aldehyde and the acid, but the calculations do not identify one, and "no detected product" is
not a measured zero.

---

## 3. Result 2 — methyl (PI3) versus butyl (PI4) Weinreb amide

### 3.1 The cations are electronically the same

| quantity | PI3 | PI4 | difference |
|---|---|---|---|
| IE_vert / eV | 5.752 | 5.753 | +0.001 |
| IE_ad / eV | 5.022 | 5.018 | −0.004 |
| BDE₀ / kcal mol⁻¹ | 39.04 | 39.92 | +0.88 |
| ΔE_hom / kcal mol⁻¹ | 32.61 | 33.58 | +0.98 |
| ΔE_het,vert / kcal mol⁻¹ | 54.43 | 54.66 | +0.23 |
| Hirshfeld q(C_α) / e | 0.096 | 0.092 | −0.003 |
| Hirshfeld q(O_alkoxy) / e | −0.059 | −0.053 | +0.006 |
| Hirshfeld q(N_aminoxyl) / e | 0.143 | 0.143 | 0.000 |
| spin (N + O_alkoxy) / e | 0.693 | 0.691 | −0.003 |
| Mayer BO(C_α–O) | 0.814 | 0.811 | −0.003 |
| d(N_aminoxyl, O_carbonyl) / Å | 2.463 | 2.468 | +0.005 |

Every difference is at or below the reproducibility of the method. **The electronic structure of
the radical cation does not distinguish the methyl from the butyl compound.** Whatever makes PI4
unproductive, it is not the cation's charge distribution, spin distribution, C–O activation or
oxidation potential.

### 3.2 The conformational preference is the same, and strong, in both

The proposed N–O/C=O "five-membered organisation" was tested directly. DFT Opt (and Opt Freq for
these four structures) of an organised and a distal conformer of each compound gives:

| substrate | conformer pair | d(N,O=C) / Å | ΔE / kcal mol⁻¹ | ΔG_sol / kcal mol⁻¹ | p_organised (298 K) |
|---|---|---|---|---|---|
| PI3 | organised f0 − distal f35 | 2.463 / 4.484 | 4.70 | 4.44 | 0.9994 |
| PI4 | organised f0 − distal f378 | 2.468 / 4.353 | 3.37 | 3.20 | 0.9955 |

Free energies use G(sol) = E(SMD) + [G(gas) − E(gas)] with zero imaginary frequencies in all four
minima. In both compounds the organised conformer is the global minimum by 3.2–4.4 kcal mol⁻¹ and
accounts for ≥ 99.5 % of a two-state Boltzmann population. The CREST/GFN2 ensembles agree:
organised population 0.964 (PI3, 178 conformers) and 0.940 (PI4, 1448 conformers).

The organisation has a real electronic signature: comparing the organised and distal minima of the
same molecule, the spin on the carbonyl unit rises from 0.006–0.008 e to 0.092 e (PI3, PI4) and
0.095 e (PI1) when N_aminoxyl sits 2.46 Å from the carbonyl oxygen, and the N+O spin falls
correspondingly from ~0.78 to ~0.69 e. So the five-membered arrangement puts about 0.09 e of the
unpaired electron on the carbonyl group through space. This is a genuine computed descriptor, but
it is **not** a barrier, and it is essentially identical for methyl and butyl, so it cannot be
what separates them.

### 3.3 What does differ: chain length and C–H inventory

| descriptor | PI3 | PI4 |
|---|---|---|
| side-chain C–H: primary / secondary | 3 / 0 | 3 / 6 |
| α-C–H | 1 | 1 |
| conformers sampled (GFN2) | 178 | 1448 |
| conformers with O_alkoxy···H(side chain) < 3.0 Å and C–H···O ≥ 120° | 0 | 53 |
| Boltzmann weight of those conformers | 0.000 | 0.040 |
| closest O_alkoxy···H(side chain) at the DFT minimum / Å | 2.541 | 2.510 |
| corresponding C–H···O angle / ° | 68.7 | 97.3 |

The butyl chain supplies six secondary C–H bonds where the methyl compound has none, and in 3.7 %
of the sampled butyl conformers one of them is geometrically placed for hydrogen transfer to the
alkoxy oxygen; no methyl conformer is. The single lowest-energy DFT structure of PI4 does not
satisfy the geometric criterion (97° < 120°), so this is a statement about the *ensemble*, not
about the minimum.

Interpretation, with its limits stated: PI3 and PI4 have the same cation, the same oxidation
potential (0.87 vs 0.86 V, reported once as a largely reversible E₁/₂ and once as an
irreversible E_p/2) and the same conformational preference, yet PI4 gives no product and its voltammogram is
irreversible with no reverse-scan feature. The only computed difference that could consume the
cation is the availability of secondary side-chain C–H bonds in a reachable geometry. That makes a
chain-length-dependent hydrogen transfer a *possible subsequent fate* of the PI4 cation. This work
computes no HAT transition state, no barrier and no rate, so it does not establish that hydrogen
transfer occurs, does not say which product forms, and does not exclude an intermolecular
explanation. What it does establish is that the difference is not electronic.

---

## 4. Result 3 — primary (PI7) versus secondary (PI1) ketone

### 4.1 The numbers

| quantity | PI1 (secondary) | PI7 (primary) | difference |
|---|---|---|---|
| IE_vert / eV | 5.770 | 5.852 | **+0.081** |
| measured E₁/₂ / V | 0.86 | 0.95 | **+0.09** |
| IE_ad / eV | 4.959 | 5.002 | +0.043 |
| BDE₀ / kcal mol⁻¹ | 33.06 | 38.89 | **+5.83** |
| ΔE_hom / kcal mol⁻¹ | 28.09 | 32.93 | **+4.85** |
| ΔE_het,vert / kcal mol⁻¹ | 55.91 | 75.58 | +19.67 |
| d(C_α–O) in the cation / Å | 1.463 | 1.437 | −0.026 |
| Mayer BO(C_α–O) in the cation | 0.815 | 0.871 | **+0.055** |
| Hirshfeld q(C_α) in the cation / e | 0.098 | 0.078 | −0.020 |
| α-hydrogens | 1 | 2 | +1 |
| organised population (GFN2) | 0.968 | 0.930 | −0.038 |
| yield | 82 % isolated | 12 % crude ¹H NMR | |

The measured potential shift (+0.09 V) and the computed vertical IE shift (+0.081 eV) agree to
better than 0.01 in the respective units, which is the strongest quantitative agreement in this
study and supports the vertical-IE model used throughout.

The primary C–O bond is stronger by ~5–6 kcal mol⁻¹ in both the neutral (BDE₀) and the cation
(ΔE_hom), and the primary cation is less activated: its C_α–O bond order is 0.055 higher, its
C_α carries 0.020 e less positive charge, and its C_α–O distance is 0.026 Å shorter. All of these
point the same way — the primary substrate is less disposed to lose TEMPO and to present an
electrophilic α-carbon for benzoate attack.

### 4.2 Why ΔE_het,vert must not be over-read here

The +19.7 kcal mol⁻¹ vertical heterolysis difference is an *upper* bound on the carbocation
difference, not a measurement of it. Both cations are evaluated at geometries that cannot relax: in
the unconstrained optimisation PI7's R⁺ gains −29.21 kcal mol⁻¹ on relaxation (the largest of all
seven) and PI1's gains −15.46, by closing a three-membered C_α–O=C ring. Neither closed structure
is a free carbocation, so the energetic advantage of a secondary over a primary carbocation is
contained in these numbers but cannot be separated from the differential relaxation. The
comparison that does not have this problem is the pair BDE₀ / ΔE_hom, which uses the same open R•
for both and differs by 4.9–5.8 kcal mol⁻¹.

### 4.3 Electrochemical persistence versus productive capture

PI7's voltammogram is **reversible** (E₁/₂ = 0.95 V) — on the CV timescale (a 250 mV s⁻¹ scan, i.e.
milliseconds around the peak) the radical cation is not consumed. Yet the bulk electrolysis gives
12 % benzoate by crude quantitative ¹H NMR with 10 % recovered starting material. Three separate
reasons why these are not contradictory, all of which the data support:

1. **Different timescales.** A reversible CV means the cation survives milliseconds; a constant-
   current electrolysis at 6 F mol⁻¹ runs for hours with a large excess of benzoic acid present.
   Persistence in the former says nothing about the rate of trapping in the latter.
2. **Different conditions, unmatched.** The PI7 entry is a DCM screening experiment at 0.2 M
   substrate with 1 equivalent of 2,4,6-trimethylpyridine, 0.1 M electrolyte, 6 F mol⁻¹ and no
   specified water addition, whereas the PI1–PI3 baseline is MeCN, 0.3 mmol substrate, 2
   equivalents of base, 50 µL water, 13 F mol⁻¹. Solvent, concentration, base stoichiometry,
   charge passed and the presence of water all differ. The 82 % versus 12 % comparison therefore
   mixes a molecular effect with a conditions effect and cannot be attributed to substitution
   pattern alone.
3. **Lower charge passed.** 6 F mol⁻¹ versus 13 F mol⁻¹ means PI7 was not driven as far; part of
   the 10 % recovered starting material is consistent with incomplete conversion rather than with
   a competing pathway.

What the calculations *do* support is that PI7 is intrinsically the more reluctant substrate:
higher oxidation potential (+0.081 eV computed, +0.09 V measured), stronger C–O bond
(+5.8 kcal mol⁻¹), and a less electrophilic α-carbon. That is a molecular contribution in the same
direction as the lower yield, and it is separable from the condition mismatch only by a matched
experiment, which was not available here.

---

## 5. An additional computed observation: the carbocations close intramolecularly

Because the relaxed R⁺ structures were examined rather than discarded, they provide one further
piece of numerical evidence about what an α-carbonyl carbocation does when a Lewis base is nearby.
The relaxation energy from the open single point to the optimised structure is

| substrate | relaxation / kcal mol⁻¹ | ring formed | d(C_α, O) / Å |
|---|---|---|---|
| PI7 | −29.21 | three-membered C_α–O=C | 1.550 |
| PI3 | −22.71 | four-membered O–C_α–C(=O)–N | 1.554 |
| PI1 | −15.46 | three-membered C_α–O=C | 1.614 |
| PI4 | −12.17 | none (open) | 2.381 |
| PI6 | −10.47 | partial | 2.169 |
| PI2 | −8.72 | none (open) | 2.323 |
| PI5 | −6.91 | none (open) | 2.357 |

Acyl-stabilised carbocations close onto their own carbonyl oxygen (PI1, PI7) or, in the Weinreb
amide, onto the N-methoxy oxygen (PI3) with a barrier-free relaxation of 15–29 kcal mol⁻¹. This is
a computed statement about intramolecular Lewis basicity; it does not establish that the same
ring closure competes with intermolecular benzoate capture in solution, where benzoate is present
at high concentration and the solvent is nucleophilic.

---

## 6. What this model supports and what it does not

**Supported by the calculations**

* The ground-state C–O bond strength orders exactly as the isolated yields of the three productive
  substrates (BDE₀ ketone 33.06 < ester 37.26 < Weinreb 39.04 kcal mol⁻¹ for 82 > 66 > 44 %), and
  the radical-forming asymptote puts the Weinreb amide highest while leaving PI1 and PI2 within
  0.33 kcal mol⁻¹ of each other.
* The carbocation-forming asymptote is essentially degenerate across those three (2.7 kcal mol⁻¹)
  and does not order with yield.
* Oxidation weakens the C_α–O bond by the same amount in every substrate and produces a
  nitroxide-centred radical cation (spin 0.65–0.73 e on N+O) with the C–O bond still present.
* Vertical ionisation energies reproduce the *differences* between measured potentials for the
  four substrates reported with an E₁/₂ (slope 0.64 V eV⁻¹, r² 0.70, mean absolute residual 0.018 V), including
  the +0.09 V primary/secondary shift (+0.081 eV computed).
* The N–O/C=O five-membered organisation is the global minimum for both Weinreb amides
  (ΔG = −4.44 and −3.20 kcal mol⁻¹, p ≥ 0.995) and carries ~0.09 e of spin onto the carbonyl.
* Methyl and butyl Weinreb amides have indistinguishable cation electronic structure; they differ
  in secondary C–H count (0 vs 6) and in the fraction of conformers with a geometrically reachable
  side-chain C–H (0/178 vs 53/1448).

**Not supported / not attempted**

* No activation barrier, rate constant, yield or selectivity was computed. Every energy quoted is a
  thermodynamic difference between two states or a conformer free-energy difference. The observed
  yield ordering is *correlated with* BDE₀ and ΔE_hom; the mechanism by which a stronger C–O bond
  lowers the yield is not established here.
* No transition state, no HAT path, no full reaction network, no product prediction beyond the
  supplied benzoate connectivity, and no stereochemical statement (no absolute configuration is
  implied anywhere).
* The aldehyde and acid entries are "no detected product"; no detection limit was supplied, so
  their yields are not zero in a metrological sense.
* The reverse-scan feature of PI5/PI6 is not assigned to a species.

---

## 7. Limitations

1. **Unmatched PI7 conditions.** PI7 was measured in DCM at 0.2 M with 1 eq base, 6 F mol⁻¹ and no
   specified water; the baseline is MeCN, 0.3 mmol, 2 eq base, 13 F mol⁻¹, 50 µL water. The
   primary/secondary comparison therefore cannot be a clean causal attribution, and §4.3 keeps the
   molecular and conditions contributions separate rather than merging them.
2. **Single level of theory, no benchmarking.** B3LYP-D3BJ/def2-SVP with SMD is used for every
   structure. No higher-level single points, no functional comparison and no experimental
   thermochemistry were used to calibrate it. Absolute energies are not meaningful across
   different molecular formulas; only differences of the same composition pair are compared.
3. **Only four frequency calculations.** The two Weinreb conformer pairs were frequency checked
   (0 imaginary modes). The remaining optimised structures are converged minima without a
   frequency check, so a hidden saddle point cannot be excluded for them.
4. **The relaxed R⁺ series is not comparable** (§1.4); the heterolysis numbers are vertical, and
   for PI7 the vertical value overstates the carbocation difference (§4.2).
5. **Incomplete conformer ensembles.** CREST/GFN2 sampling ranged from 86 to 1448 conformers and
   the Boltzmann populations are estimates over a finite sampled set, not equilibrium constants.
   Two-state populations for the Weinreb pairs use only the two DFT-optimised conformers.
6. **No explicit solvent, no counter-ion, no electric field.** SMD is an implicit model; the
   electrolysis involves a charged electrode, an applied current and tetrabutylammonium
   electrolyte, none of which is represented. The calculation models isolated species in
   dielectric continuum.
7. **Failed jobs retained.** Thirteen jobs failed during development (twelve analysis passes plus one deck-writing pass) and are listed with
   their logs in `research/job_registry.json` and in `report/results.json`
   (`investigations`); none of their outputs was used. Two ORCA fragment decks built from a propyl
   instead of a butyl SMILES for PI4 were superseded and re-run; both the superseded jobs
   (job_c5a22828b10c4ea5b470a2a12326aa94, job_909336a7799d435e84050e07cb02f8c8) and the
   replacements are retained.

---

## 8. Reproducibility

Software: ORCA 6.1.1 (DFT), CREST with GFN2-xTB (conformer search), RDKit 2025.03.5 (structure
building and graph indexing), Python 3 with numpy.

Settings: `! B3LYP def2-SVP RIJCOSX def2/J [Opt] D3BJ CPCM TightSCF`, `%cpcm smd true
SMDsolvent "ACETONITRILE"`, `%maxcore 1800`, `%pal nprocs 4`, Mayer bond-order threshold 0.02,
Mulliken/Loewdin/Hirshfeld and spin-density printing on. CREST: `crest input.xyz --gfn2 --chrg 1
--uhf 1 --alpb acetonitrile -T 6 --noreweight --ewin 12.0`.

Action sequence (all executed as managed jobs; job ids in `research/job_registry.json`):

1. RDKit structure build and site map — job_b2390a641b0a44788a9d85a88732547b
2. Seven CREST GFN2 cation searches — job_38a095326977423f994f777cd75329fb (PI1),
   job_6ede7c37ebb8461b8922953efb10e1ed (PI2), job_18cbe6f62a4f4bf4a9bb8b4489fe0bc5 (PI3),
   job_b3cec15960f6470bb4e63e3c9ae5fe10 (PI4), job_a796d9ca9abf430da2593c655ffc920d (PI5),
   job_821c808ec92b492da86c9f8312073f24 (PI6), job_9834972fe25d42db834789d1800e0f39 (PI7)
3. Conformer selection and Boltzmann statistics — job_987192ee3dd641d39288e7c80d4ea177,
   job_3961028eac7846ac90b634766ba43065
4. ORCA decks (7 neutrals, 14 cation conformers, 16 fragments) — job_960c8ca59ce8469dbfd0838e2a385e70;
   PI4 fragment rebuild — job_c15eec56c37b4538a2c9cd58cd1f0204
5. ORCA optimisations — 7 neutral, 12 cation (organized/distal), 4 Opt Freq (Weinreb), 14+2
   fragments, 2 TEMPO states
6. Vertical single points: 7 cation-at-neutral-geometry (job_401d8a43517b40b5ae421600e38f5741 wrote
   the decks) and 7 open-R⁺-at-R•-geometry (job_5a41ae21259f4997ab812204fc6ce88e wrote the decks)
7. Parsing and analysis — job_38e02b8c57fd4ccf83f4da5c2e79a95a, job_e7c27976465d4ac292a2a9f27b0bb19c,
   job_db132c9992f3431d89e3c4c8e3405116, job_ae8a54795ef9445eb499a072592077e2,
   job_eee2a09f4b184561b8185c058ad74e20, job_7257d7357a694c28baae0e3e605eb155,
   job_5ca090a77c7d4be3a056a99b96b61fdf, job_76dc84e8f1264e26ad76fc1dd475e81e,
   job_92972654e30440bca4a0b79d06fe0a69, job_ee14fd91ebee46f1b73f91d34e2ee56d

Intermediate results and the arithmetic behind every quoted energy are in
`outputs/report_arithmetic.json` (explicit Hartree sums for BDE₀, ΔE_hom and ΔE_het,vert per
substrate, the conformer ΔG expressions, and both regressions), with the formatted tables in
`outputs/report_tables.json` and all per-atom descriptors in `outputs/final_analysis.json`.

Worked example of the arithmetic (PI1):

```
BDE0      = [E(PI1_R) + E(TEMPO_rad) - E(PI1_neutral)] x 627.5095
          = [-423.039948 + (-483.112513) - (-906.205145)] x 627.5095
          = 0.052684 x 627.5095 = 33.06 kcal/mol
dE_hom    = [E(PI1_R) + E(TEMPO_cation) - E(PI1_cation_org)] x 627.5095
          = [-423.039948 + (-482.938205) - (-906.022915)] x 627.5095
          = 0.044762 x 627.5095 = 28.09 kcal/mol
dE_het,v  = [E(PI1 open R+ SP) + E(TEMPO_rad) - E(PI1_cation_org)] x 627.5095
          = [-422.821310 + (-483.112513) - (-906.022915)] x 627.5095
          = 0.089093 x 627.5095 = 55.91 kcal/mol
IE_vert   = [E(PI1 cation SP at neutral geometry) - E(PI1 neutral)] x 27.2114
          = [-905.993099 - (-906.205145)] x 27.2114 = 0.212046 x 27.2114 = 5.770 eV
```

Native evidence is retained at its original workspace paths under `outputs/execution_jobs/`, one
directory per job, each containing the ORCA input, `stdout.log` and the collection manifest. The
per-substrate logs are also mirrored in `outputs/orca_logs/` and bundled in
`outputs/orca_logs.tar.gz`. The full artifact list is in `report/results.json`
(`reproducibility.artifact_index`).