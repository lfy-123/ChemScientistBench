# Photosensitized skeletal rearrangement of methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate (S) to the bicyclo[5.1.0]octane skeleton — mechanism, electronic states and cis/trans prediction

Case: `case_12`. All quantities below are computed in this run (ORCA 6.1.1 managed jobs; no external
energies used). Hartree → kcal/mol with 627.5095, Hartree → eV with 27.2114.

## 1. Systems, numbering and mapping

Atom ids follow `data/molecules.json`. Substrate S: C1(=O2Me ring spiro carbon) = id 5, ketone
C = 18, ketone O = 19, allyl CH2 = 6, allyl C(Ph) = 7, =CH2 = 8, phenyl ipso = 9.
Product P: cyclopropane ring {5, 12, 19}, ketone C9=O10, phenyl on C12.

A bond-edit-minimal bijection S → P (managed analysis job `job_d07718044ba3468e847faf097b050345`,
`outputs/analyses/bond_mapping.json`) gives 19 shared bonds and the exact skeletal bookkeeping:

* **broken**: (5, 18) — the cyclopentanone acyl–quaternary C–C σ bond;
* **formed**: (5, 12) — the cyclopropane bond, and (9, 11) — the ring-expanding acyl-to-CH2 bond
  (C18 of S maps onto C9 of P).

One cleavage + two formations ⇒ a two-stage diradical cascade, not a concerted pericyclic process.

Structures: RDKit/ETKDG embedded conformers (12 per species), optimized at
wB97X-D3/def2-SVP + SMD(DMSO); cis/trans identity of every product frame assigned **geometrically**
(side of the cyclopropane-plane normal carrying C3 (CO2Me) vs C13 (ipso), `code/build_systems.py`).
Global S0 minima used throughout: `S_gsmin.xyz`, `P_cis_gsmin.xyz`, `P_trans_gsmin.xyz`, `TXO_gs.xyz`.

## 2. Photophysics — how the reactive state is reached (required result 1)

All vertical energies: TD-DFT wB97X-D3/def2-SVP, full response (`tda false`), SMD(DMSO), at the
optimized S0 geometries. Adiabatic energies: differences of own-minimum optimizations.

| state | definition | value (eV) | character (NTO / dominant configurations) |
|---|---|---|---|
| TXO S2 | vertical | 4.150 | 54a→55a (92 %), ππ\*, f = 0.148, λ = 298.7 nm |
| TXO S1 | vertical | 4.058 | 51a→55a (90 %), n(S)π\* |
| TXO T4 | vertical | 3.591 | 51a→55a (88 %) — same configuration as S1 ⇒ El-Sayed partner |
| TXO T1 | vertical | 3.134 | 54a→55a (50 %) + 52a→55a (24 %), ππ\* |
| TXO T1 | **adiabatic** | **3.114** | (−972.947814 → −972.833363 Eh; 0.114451 Eh) |
| S T1 | vertical | 3.398 | 68a→69a/70a, allyl ππ\* |
| S T2 / T3 | vertical | 3.773 / 4.016 | 67a→70a ππ\* / mixed |
| S S1 | vertical | 4.319 | f = 0.0010 (dark) ⇒ no direct substrate excitation at 395 nm |
| S T1 | **adiabatic** | **2.400** | `S_T1.xyz`: spin density 0.74/1.02 on C7/C8; ketone C=O intact (1.204 Å) |

Mechanism of state access:

1. The 395 nm LED (3.14 eV) is absorbed **only by TXO** through the vibronic wing/red edge of its
   bright S2 ← S0 band (298.7 nm, f = 0.148) — the substrate has no allowed state below 4.3 eV.
2. TXO S2 (ππ\*) internally converts to S1 (nπ\*, 51a→55a); S1 and T4 are the *same* orbital pair
   (4.058 vs 3.591 eV, Δ ≈ 0.47 eV) so El-Sayed-allowed S1(nπ\*) → T(nπ\*/ππ\*) intersystem
   crossing feeds T1 (ππ\*), which relaxes to 3.114 eV.
3. Dexter transfer to S: ΔE = 3.114 − 2.400 = **+0.714 eV exothermic** against the relaxed
   substrate T1; even against the vertical T1 (3.398 eV) transfer is thermally feasible
   (−0.28 eV, repaid by relaxation), whereas T2/T3 (3.77/4.02 eV) are 0.6–0.9 eV uphill and are not
   the accepting states.
4. Electron transfer is excluded: vertical vIP(S) = 6.502 eV, vEA(TXO) = 2.08 eV ⇒ TXO\* + S →
   TXO•−/S•+ costs ≈ 4.42 eV ≫ 3.11 eV available; the reverse pair costs 5.33 eV.
   (vIP(TXO) = 6.209, vEA(S) = 0.877 eV.)

Functional check (M6): B3LYP/def2-SVP adiabatic gaps are 2.719 eV (TXO) and 2.264 eV (S) — both
lower than wB97X-D3 but preserving a 0.455 eV exothermic driving force; the conclusion is
functional-robust.

**Reactive state = sensitized triplet of S.** The initially populated state is the alkene-centered
T1 (ππ\*; vertical 3.398 eV, adiabatic local-minimum 2.400 eV above S0, ketone C=O intact at
1.204 Å); the *global* T1 minimum of S is the distonic α-cleavage/ring-expansion 1,5-diradical
(1.785 eV above S0, §3.2), so the T1 population slides downhill into the reactive diradical once
reached — energetically open to TXO(T1) by 1.33 eV and to the vertical substrate triplet manifold
by ≥0.28 eV.

## 3. Skeletal changes: α-cleavage, ring expansion, cyclopropanation (required result 2)

### 3.1 Why the ground state cannot react
Constrained relaxed BS-singlet scan of d(C5–C18) from 1.551 Å to 2.700 Å (17 converged frames,
`job_d937f25c…`, `outputs/analyses/matched_profiles.json` → `cleave_*`): monotone
0 → +62.18 kcal/mol, no barrier feature, no diradical well on S0 — thermal α-cleavage is impossible
and the diradical is not thermally accessible. Triplet relaxed scan (`job_c06a3107…`, 16 frames,
canceled while still monotone): +59.6 kcal/mol at 2.628 Å **on that frozen-cleavage coordinate** —
constrained stretching on either surface is misleadingly steep, which is why the *unconstrained*
minima define the real energetics (next paragraph): once all other coordinates relax the triplet
manifold actually **falls below** the initially populated ππ\* T1 (the ππ\* state pre-activates the
allyl unit and the ketone α-bond, classical type-II photochemistry).

### 3.2 Computed triplet diradical states (reference = S_T1(ππ\* local minimum), −845.316413 Eh)
| state | E (Eh) | Δ vs S_T1(ππ\*), kcal/mol | geometry signatures |
|---|---|---|---|
| DR1_T | −845.292427 | **+15.05** (intermediate above) | α-cleaved acyl/allyl 1,3-diradical: d(C5–C18) = 2.97 Å, C18=O stretched 1.184 Å, **terminal C7=C8 re-opened to 1.34 Å** (vinyl radical character) |
| MIG_cis_T | −845.339039 | **−14.20** (global T1 minimum) | ring-expanded 1,5-diradical, cis folding: d(C5–C9_acyl) = 2.974 Å, incipient cyclopropane d(C5–C12) = 2.519 Å |
| MIG_trans_T | −845.342188 | **−16.17** (global T1 minimum) | same family, trans folding: 2.873 Å / 2.510 Å |

DR1_T is the first intermediate on the cleavage coordinate, accessed from the Franck–Condon-
relaxed ππ\* T1 with +15.05 kcal/mol of exciton-derived energy (0.65 eV, a small fraction of the
2.4 eV triplet energy); ring expansion then releases 29.3 kcal/mol into the distonic
1,5-diradicals MIG_cis_T/MIG_trans_T, which are the **adiabatic global T1 minima of S**
(1.785/1.763 eV above S0 versus 2.400 eV for the ππ\* state). The *matched acyl-coordinate*
triplet profiles (`E_cl2_t`, 7 frames each, identical d grids, run from the product-side valley)
show why the folding matters downstream: the cis set gains 28.8 kcal/mol along 2.75 → 3.2 Å while
the trans set gains only 2.1 kcal/mol; the two relaxed triplet diradical endpoints themselves
differ by only ~2.0 kcal/mol (trans lower), so T1 does not lock the configuration — but it does
deliver the open-chain diradical that carries both radical centers (C5 and C12) to the closure step.

### 3.3 Closure of the cyclopropane requires the singlet
Matched closure profiles at 7 identical d(C5–C12) values, 2.90 → 1.53 Å (`E_cl_t`, `E_cl_cis_bs`):

* **T1 surface**: both foldings fall to open-diradical plateaus (cis −131.6 at d = 1.99 Å, trans
  −142.7 at d = 1.98 Å) and then *rise again* toward 1.53 Å (cis −119.7): a triplet cannot close a
  cyclopropane without paying the price of pairing the second electron — a closed-frame triplet
  point at d = 1.53 Å lies ≈ 110 kcal/mol above the S0 product minimum.
* **BS singlet surface**: monotone descent to the products — cis 240.0 kcal/mol release to
  −845.407063 Eh (exactly P_cis), trans 262.2 kcal/mol release to −845.361547 Eh (P_trans).
  The triplet→singlet splitting at the cis diradical geometry is 42.7 kcal/mol; at the relaxed trans
  diradical it is only 0.55 kcal/mol, i.e. **ISC is efficient right at the branching geometry**.

Activation requirements: none on the cis singlet path (see §4); on T1 no stationary point connects
to a closed cyclopropane at all; the only computed barriers are (a) T1-diradical formation
(+14–16 kcal/mol above S(T1), well below the 3.1 eV sensitizer exciton) and (b) the trans
singlet trap (§4).

## 4. cis vs trans formation preference (required result 3)

Defined local precursor for the matched comparison: **the C5···C12 open 1,5-diradical at
d(C5–C12) = 2.90 Å on the singlet (post-ISC) surface**, cis vs trans folding (identical
coordinate grid; the only difference is which face of the cyclopropane plane carries CO2Me vs Ph).

| quantity | cis | trans | difference |
|---|---|---|---|
| matched diradical energy at d = 2.90 Å (BS) | −845.024615 | −844.943656 | trans frames 50.8 kcal higher on the interpolated path (T1: 48.2) |
| profile topology from that precursor | monotone to product, **no stationary point** (barrierless) | descent only to its own well; **relaxation does not close** | — |
| relaxed outcome from d = 2.90 Å (BS) | closes spontaneously to P_cis (−845.407066) | **trapped open** cyclopropylcarbinyl diradical, d = 2.46 Å, −845.343066, ⟨S²⟩ = 1.007 | open trans is 11.6 kcal/mol **above** its own product well and 40.2 above P_cis |
| relaxed triplet from same geometries | open minimum 2.519 Å | open minimum 2.510 Å | triplet well exists for both — only the singlet cis surface is product-forming |
| product well (S0, def2-SVP) | −845.407062 | −845.361545 | cis deeper by 28.6 kcal/mol (def2-TZVP: 28.3) |
| S → product, ΔG(298.15 K, 1 atm, SMD DMSO, QRRHO) | +0.41 kcal/mol (isoergic; ΔE_el = −1.53) | +28.97 kcal/mol | — |

Two independent, matched discriminators therefore favor **cis formation**:

1. **Kinetic**: from the explicitly defined diradical precursor, the cis folding closes
   barrierlessly (monotone 240 kcal/mol profile, spontaneous closure in relaxation) whereas the
   trans folding's singlet surface hosts a genuine open-diradical minimum 2.46 Å short of the
   product — closure from it needs a C–C bond-forming step out of that trap (the 11.6 kcal/mol
   above the P_trans well shows no barrierless funnel; the exact path barrier was not variationally
   located, see §6).
2. **Thermodynamic**: even when the trans closure is completed along the matched coordinate, its
   product lies 28.6 kcal/mol above P_cis (same 28.3 at TZVP), because in P_trans the
   CO2Me/phenyl substituents are forced to opposite faces of the highly strained
   bicyclo[5.1.0]octane framework.

Since the two criteria agree, the predicted relative configuration of the formed skeleton is
**cis** (P_cis). Note the deliberate distinction required by the task: the *formation* argument is
the topological one (barrierless vs gated closure from the matched diradical); the *stability*
argument (28.6 kcal/mol) is reported separately and is not needed to predict the product
configuration — it only guarantees that any trans formed reversibly would not survive.

## 5. Pathway integration and reconciliation (required result 4)

```
TXO --hν(S2 ππ*, 4.15 eV)--> S1(nπ*)/T4(nπ*) --ISC--> T1(ππ*, 3.11 eV adiab.)
  --Dexter (+0.71 eV vs the 2.40 eV alkene ππ* T1 local min)--> T1(S) ππ* at C7=C8
  --α-cleavage C5–C18--> DR1_T (+15.1 above ππ* T1; 0.65 eV of the exciton)
  --acyl shift / ring expansion--> 1,5-diradical MIG_cis_T / MIG_trans_T (−14.2 / −16.2 vs ππ* T1;
        adiabatic GLOBAL triplet, 1.785 eV above S0 — EnT now exothermic by 1.33 eV)
  --ISC (T/S0 gap 42.7 → 0.55 kcal/mol)--> singlet diradical
  ├─ cis folding  : barrierless closure (−240 profile) ──────────────> P_cis  (global well)
  └─ trans folding: trapped open DR (d=2.46 Å); closure gated; P_trans +28.6 above P_cis
```

Contrary computed pathways, retained and reconciled: (i) concerted mechanism — excluded by the
1-broken/2-formed bond inventory; (ii) triplet-surface closure — excluded by both matched triplet
profiles and by the +110 kcal/mol closed-triplet frames; (iii) an apparent "trans-favorable"
matched-frame ordering — the triplet diradical endpoints are within 2 kcal/mol and the
interpolation-based 50.8 kcal cis preference at frozen 2.90 Å is partly coordinate artifact; the
relaxation-verified facts (cis closes, trans is trapped, cis well deeper) carry the conclusion.
All computed diradical endpoints share the exact product connectivity (verified per-frame with
heavy-atom distance perception), so the pathway is connectivity-continuous end to end.

## 6. Definitions, validation, and limits

* **Energy definitions.** E_el = raw electronic energy at the named level (T undefined).
  H(298.15 K), G(298.15 K) from ORCA frequencies: ideal-gas translation at p° = 1 atm within the
  SMD(DMSO) continuum, Grimme quasi-RRHO low-frequency treatment, unscaled wB97X-D3/SVP
  frequencies; identical conventions in all three minima, so differences cancel systematics.
  Profile energies (M3) are E_el at fixed interpolated geometries; scan energies (M4) are E_el at
  constrained-relaxed points. Stoichiometry: S → P is isomeric (same 37-atom inventory), and
  TXO is catalytic — no component terms enter the differences.
* **Validation.** All closed-shell minima (S, P_cis, P_trans, TXO) have 0 imaginary frequencies.
  Open-shell species are stationary-point optimizations (converged), with ⟨S²⟩-diagnostics for the
  BS states (1.007 for the trans trap). Profiles: 7 matched frames per (coordinate, spin,
  folding); endpoints of the closure profiles reproduce the independent product minima to
  <0.01 kcal/mol (−845.407063 vs −845.407062), confirming coordinate consistency.
* **Failed/superseded attempts retained**: four constrained closure scans (two spin × two folding,
  jobs canceled after 3–5 h/step wall time) were replaced by matched-interpolation profiles; a
  triplet cleavage scan was canceled at 2.628 Å (superseded by unconstrained DR1/MIG minima); an
  initial NTO deck failed on an unknown keyword (`DoNTOs` → `DoNTO`) and was rerun.
* **Limits.** BS-UKS is an approximate singlet (no projection correction); interpolated frames are
  not MEPs; ISC rates and conformer equilibration on T1 are out of scope; the trans closure path
  barrier is demonstrated by a trapped relaxed minimum, not located; absolute configuration and
  quantitative dr are not addressed. The supported inference is: triplet-sensitized
  α-cleavage/ring-expansion/cyclopropanation cascade with **cis** as the favored relative
  configuration of the formed bicyclo[5.1.0]octane skeleton.

## 7. Provenance index

Every metric/claim in `report/results.json` cites evidence ids that point to concrete
`outputs/execution_jobs/<job_id>/…` inputs and logs, staged geometries in `outputs/structures/`,
and consolidated analyses (`outputs/analyses/{matched_profiles,thermochemistry,bond_mapping,triplet_cleavage_relaxed_scan}.json`).
Key jobs: frequency set `job_41fa09cf…/94036b99…/3a5578103…`; state tables `job_5b3703f8…`,
`job_8bb444ad…`, `job_a88fe0aa…`, `job_e254d191…`; diradicals `job_b659b79c…`, `job_bdd9e5b0…`,
`job_53f6e886…`; matched profiles `job_{c53bb188,4e2eb941,10b310d0,bec846f7}…` (closure T/BS) and
`job_{7e4d47cd,b420f460,08145762,1cb281ba}…` (cleavage T/BS); redox `job_{1f2a56c0,149a1dde,5457aa52,f68fcb6d}…`;
TZVP `job_{79edbd86,8cca45a8,2d81c296,fd0a872c}…`; B3LYP check `job_{de7fbe04,029cc496,9630c2de,46f8b0a1}…`.
