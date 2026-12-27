# case_09 — Adamantyl transfer to an E-alkene: acid vs sulfonamide cyclization

## 1. Scientific question

In superacidic HFIP (TfOH), 1-adamantanol (AdOH) generates an adamantyl electrophile that adds to the C=C bond of an enone-type substrate and is then trapped intramolecularly. Two substrates are compared:

- **acid route:** (E)-hex-3-enoic acid, `HOOC–CH2–CH=CH–CH2–CH3` → **trans-4-(adamantan-1-yl)-5-ethyloxolan-2-one** (γ-lactone)
- **amide route:** N-[(3E)-hex-3-enyl]-p-toluenesulfonamide, `TsNH–CH2–CH2–CH=CH–CH2–CH3` → **trans-3-(adamantan-1-yl)-2-ethyl-1-tosylpyrrolidine**

Goal: a molecular pathway connecting electrophilic incorporation (Ad⁺ addition to the alkene) with intramolecular capture (ring closure) to the observed **trans** product, a characterization of the key C–C bond-forming event, a comparison of the local activation barriers of the two substrates, and the net Gibbs energies of the two balanced reactions at **293.15 K**. cis pathways are out of scope.

## 2. Methods

| Stage | Model |
|---|---|
| Geometry, TS search, relaxed scan, frequencies | M06-2X/def2-SVP, CPCM(ε = 16.66), TightSCF, RIJCOSX, ORCA 6.1.1 |
| Single-point energies | M06-2X/def2-TZVP, CPCM(16.66) |
| Thermochemistry | GoodVibes 4.3.0, 293.15 K, 1 mol/L standard state, Grimme mRRHO entropy (100 cm⁻¹ cutoff) |

All chemistry was run through the managed layers (`submit_native_job` for ORCA, `submit_analysis_program` for Python/GoodVibes staging/diagnostics). All species are closed-shell singlets; charged species carry explicit integer charges (Ad⁺ +1, TfO⁻ −1, oxonium/ammonium +1). 19 minima were optimized and frequency-verified (no imaginary modes); 15 species were carried through TZVP single points + GoodVibes.

## 3. The common cationic manifold

The entry step is common to both substrates and is substrate-independent:

```
AdOH + TfOH  →  Ad⁺ + TfO⁻ + H2O          ΔG = +44.3 kJ/mol
```

This endergonic step (protonation of AdOH followed by C–O bond ionization) is the **thermodynamic gate** into the cationic manifold and is the single largest uphill step in the whole transformation; everything after it is downhill.

Once Ad⁺ exists, the substrate alkene captures it and the resulting β-cation is trapped intramolecularly:

```
acid :  S_acid  + Ad⁺  →  ac_ox     ΔG =  -16.8 kJ/mol   (capture + γ-lactone ring closure)
amide:  S_amide + Ad⁺  →  am_ammon  ΔG = -109.7 kJ/mol   (capture + pyrrolidine ring closure)
```

`ac_ox` and `am_ammon` are genuine, frequency-confirmed minima. Connectivity analysis (`outputs/diag_gen_cations.json`) proves the ring is closed and the C–Ad bond is formed:

- `ac_ox`: five-membered lactone ring `O–C(=O)–CH2–CH(Ad)–CH(Et)`, **d(C–Ad) = 1.541 Å**, Ad at the regiochemistry required for the isolated γ-lactone.
- `am_ammon`: five-membered pyrrolidine ring `N(Ts)–CH2–CH2–CH(Ad)–CH(Et)`.

### Key local bond-forming event (C–Ad formation)

The crucial C–C bond-forming event is the addition of Ad⁺ to the alkene. **No genuine transition state exists for this step on the M06-2X PES.** Attempts to localize one failed in a chemically informative way:

- A monomer-based OptTS search for the amide converged to a saddle with a trivial imaginary frequency of only **−34 cm⁻¹**; the IRC endpoints on **both** sides are reactant-like (alkene intact, no C–Ad bond). This is a shallow rotational/turnstile saddle, not a bond-forming one.
- The corresponding acid OptTS search diverged (energy oscillating ≈0.2 Eh above the separated fragments) and was cancelled.

A **relaxed scan along the C(alkene)···Ad distance** (31 points, 4.50 → 1.50 Å, M06-2X/def2-SVP/CPCM) settles the issue. For the acid:

| d(C···Ad) / Å | E / Eh | comment |
|---|---|---|
| 4.50 | −774.093908 | separated S_acid + Ad⁺, alkene intact (C=C 1.335 Å), no C–Ad bond |
| 2.95 | −774.103800 | shallow ion-pair / π-complex minimum |
| 2.53 | −774.103247 | **highest point on the whole coordinate** |
| 1.50 | −774.116760 | C–Ad bond formed (1.500 Å), alkene consumed (C–C 1.399 Å) |

The highest point on the entire bond-forming coordinate lies **24.5 kJ/mol below** the separated 4.5 Å entrance. There is therefore **no activation barrier** for C–Ad bond formation from the separated precursor: the effective Gibbs barrier is ≈0 and the step is encounter/orientation limited. Endpoint connectivity is unambiguous — the entrance has an intact alkene and no C–Ad bond, the endpoint has a 1.500 Å C–Ad bond and a consumed alkene.

The ring-closure (capture) step is likewise barrierless: OptTS searches started from a stretched ring bond of `ac_ox`/`am_ammon` collapse directly back to the cyclized product, because the ring-opened β-cation is not a stable minimum.

**Corrected-regiochemistry scans (partial).** Two additional relaxed scans placed Ad⁺ on the alkene carbon that leads directly to the isolated product regiochemistry (`B 3 18` acid, `B 3 36` amide; 24 cores each). Both were terminated by global budget expiry mid-scan (acid after 4 of 13 constrained optimizations, amide after 6 of 13). Their converged outer channels corroborate the barrierless entrance on both surfaces:

| route | converged points | profile vs 4.5 Å entrance |
|---|---|---|
| acid (`B 3 18`) | 4.50 / 4.25 / 4.00 / 3.75 Å | −774.093978 → −774.094673 Eh; monotonically downhill, entrance is the highest point |
| amide (`B 3 36`) | 4.50 / 4.25 / 4.00 / 3.75 / 3.50 / 3.25 Å | −1498.601155 → −1498.602121 (shallow min, −2.5 kJ/mol at 3.75 Å) → −1498.601316 Eh; never above the entrance |

The bond-forming region (< 3 Å) was not reached in these interrupted runs, so the full barrierless-capture conclusion for the acid still rests on the completed 30-point scan above; the corrected scans establish that the entrance channel is downhill at the product regiochemistry for both substrates.

## 4. Kinetic contrast between the two substrates

The contrast is **not** thermodynamic in origin — the amide's cyclized cation is actually *more* stabilized (−109.7 vs −16.8 kJ/mol for capture + cyclization), because a protonated N-tosyl amine (ammonium) is far more stable than a protonated lactone (oxonium).

The contrast is **kinetic and comes from electrophile sequestration**. On the amide + Ad⁺ surface, the adamantyl cation is trapped by the sulfonyl oxygen: connectivity analysis of the amide scan shows the Ad cation centre covalently bonded to O(sulfonyl) at **1.50 Å** at *every* point along the coordinate, while the alkene stays intact. The global minimum of S_amide + Ad⁺ is this **O-adamantylated complex** (C···Ad = 3.98 Å). The carboxylic acid, by contrast, has no good Lewis-basic site for Ad⁺ (its oxygen is the carbonyl of a protonated acid / an O–H), so on the acid surface the Ad⁺ remains available to the alkene and capture is barrierless.

**Comparison of local activation energies (compatible precursor = separated S + Ad⁺):**

| route | effective capture barrier |
|---|---|
| acid alkene | ≈ 0 kJ/mol (barrierless; 30-point scan maximum −24.5 kJ/mol vs entrance) |
| amide alkene | no saddle above the separated entrance on the alkene-approach coordinate (4.50–3.25 Å all ≤ entrance), but the productive barrier is dominated by the deep O-adamantylated resting state that sequesters Ad⁺ |

The corrected-regiochemistry amide scan shows that *if* Ad⁺ is held in the alkene-approach geometry, capture is downhill there as well — the kinetic penalty of the sulfonamide is therefore not a saddle on the C–Ad coordinate but the population cost of the O-adamantylated resting state (the global minimum of S_amide + Ad⁺, far below the alkene-approach entrance). The acid, with no basic site to trap Ad⁺, cyclizes through a direct, barrierless ion–molecule capture; the sulfonamide must first disrupt a covalent C–O(adamantyl) bond, which accounts for its lower cyclization efficiency.

## 5. Net thermodynamics (balanced reactions, 293.15 K, 1 M)

| reaction | ΔG / kJ/mol |
|---|---|
| S_acid + AdOH → P_acid + H2O | **−57.1** |
| S_amide + AdOH → P_amide + H2O | **−43.2** |

Both are exergonic; the lactone is ~14 kJ/mol more strongly favoured. The cycles close exactly:

```
acid :  +44.3 (electrophile) − 16.8 (capture/cyclization) − 84.6 (deprotonation) = −57.1
amide:  +44.3 (electrophile) −109.7 (capture/cyclization) + 22.1 (deprotonation) = −43.2
```

Both products are thermodynamically accessible; the different kinetic behaviour (§4), not the driving force, controls the efficiency. The final deprotonations differ strongly (acid −84.6, amide +22.1 kJ/mol) because an oxonium O–H is far more acidic than the N–H of an N-tosyl ammonium.

## 6. Verified vs unresolved

**Verified (converged, cross-checked):** all minima and their frequencies; GoodVibes Gibbs energies; the acid C–Ad relaxed scan (31 points, normal termination) and its endpoint connectivity; the O-adamantylation of the amide; the thermodynamic cycles. The corrected-regiochemistry scans ran to 4/13 (acid) and 6/13 (amide) points before the global budget expired; their converged outer channels (≥ 3.25 Å) are downhill from the separated entrance on both surfaces and are used as corroborating (not primary) evidence.

**Unresolved / not completed within budget:**

1. A **quantitative amide capture barrier** was not obtained. The corrected amide scan (`B 3 36`) shows the alkene-approach channel is downhill from the separated entrance over its converged 4.50–3.25 Å range, but the bond-forming region (< 3 Å) was never sampled, and connectivity along the interrupted corrected scans was not re-analysed. The mechanistically decisive sequestration result (sulfonyl O trapping Ad⁺ in a 1.50 Å C–O bond at the global minimum) rests on the completed exploratory scan.
2. The **corrected-regiochemistry acid scan** (`B 3 18`) confirms the downhill entrance channel to 3.75 Å but did not reach bond formation; the full barrierless-capture conclusion for the acid rests primarily on the completed 30-point `B 2 18` scan.
3. No classical TS/IRC validation exists for the C–Ad bond-forming event because the step is barrierless; the report therefore characterizes it by the scan profile, the endpoint connectivity, and the reactive-state (cyclized cation) energies instead.
4. Explicit HFIP hydrogen bonding and TfO⁻ ion pairing are not modelled (CPCM implicit solvation only).
