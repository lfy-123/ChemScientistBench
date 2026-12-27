# Methanethiolate addition to the cyclic-enone dendralenes PI1 and PI2 in chloroform

**Question.** For the five-membered (PI1) and six-membered (PI2) cyclic-enone
dendralenes, where does methanethiolate add, which protonated product is
favoured, does the enolate cyclise instead of simply protonating, is a second
methanethiol addition competitive for PI1, and how reliable are these
predictions?

**Status of the numbers below.** No measured product distribution was supplied
with the task. Everything quoted here is a *computed* free energy, or a
conditional equilibrium estimate derived from computed free energies. The
report therefore contains predictions and their uncertainty, not
observations.

---

## 1. Direct answers

| Question | Answer (method-1 free energies, 1 mol/L standard state, 298.15 K) |
|---|---|
| PI1: preferred initial addition site | **α (C2)** of the α,β-unsaturated ester, ΔG_anion = **−2.42 kcal/mol**; the β′ (C21) site is only **0.51 kcal/mol** higher, so the anionic site preference is resolved only to "α vs β′" |
| PI1: preferred protonated product | **γ (C4) simple adduct**, ΔG_neutral = **−2.22 kcal/mol**, 2.47 kcal/mol below the δ (C5) adduct and 4.03 kcal/mol below the α (C2) adduct |
| PI1: simple addition vs cyclisation | **Simple addition wins.** The 5-endo (O25–C2) anion is a real ring-closed minimum but costs **+17.20 kcal/mol**; the 5-exo (O25–C4) anion **does not exist** — it opens to the open β′-enolate — and the neutral 5-exo product, which does exist, lies **+8.45 kcal/mol** above substrate + MeSH and **+3.82 kcal/mol** above the simple β′-adduct |
| PI1: second MeSH addition | **Not thermodynamically competitive.** All four candidates are endothermic: **+3.61, +4.49, +14.14, +18.91 kcal/mol**; equilibrium constants 2.3×10⁻³ … 1.4×10⁻¹⁴ |
| PI2: preferred initial addition site | **β′ (C21)** of the cyclic enone, ΔG_anion = **−3.03 kcal/mol**, unambiguously 3.62 kcal/mol below the next site |
| PI2: preferred protonated product | **γ (C4) simple adduct**, ΔG_neutral = **−2.01 kcal/mol** |
| PI2: simple vs cyclic, and which cyclic connectivity | **Cyclisation wins along the β′ channel.** The 5-exo (O26–C4) neutral product lies **7.56 kcal/mol below** the simple β′-adduct and its relaxed profile is monotonically downhill; the 5-endo (O26–C2) connectivity is endothermic (**+9.78 kcal/mol**) and its profile passes through a large maximum, so it is the less stable and less accessible of the two |
| PI2: absolute lowest neutral product | **Not the cyclic product.** The simple γ adduct (SMe on C4) at **−2.011 kcal/mol** lies **1.245 kcal/mol below** the cyclic γ adduct (SMe on C21) at **−0.766 kcal/mol** — a difference smaller than the 5.36 kcal/mol spread between the computational sources and with an unstable sign |
| Reliability | Reliable at the level of the **product classes**; unreliable at the level of the **finer site orderings**, of **two** cyclic-vs-simple comparisons and of the smallest second-addition increment (14 of 17 comparisons keep their sign across three independent sources) |

---

## 2. Electronic states, reservoirs and standard state

* **Charge and spin.** Every species is a **closed-shell singlet**. Neutral
  substrates, MeSH and every protonated product carry **charge 0**;
  methanethiolate and every addition or cyclisation anion carry **charge −1**.
  Charge and multiplicity were declared explicitly in every ORCA input file
  and in every action `method_spec`; no action was run with a default or
  inferred state.
* **Two reservoirs, never mixed.** Anionic intermediates are referenced to
  **MeS⁻**; neutral products are referenced to **MeSH**. The two reference
  compositions are different, so anionic and neutral free energies are
  **not** directly comparable with one another and no protonation free
  energy is reported. No bare-proton energy is used anywhere.
* **Standard state.** Chloroform, 298.15 K, 1 mol/L. The ORCA 1 atm RRHO
  thermochemistry was converted per species with

  `G(1 M) = G(1 atm) + RT ln(C*RT/p*)`, R = 0.0019872041 kcal mol⁻¹ K⁻¹,
  T = 298.15 K, C* = 1 mol/L, p* = 1 atm → **+1.8943283 kcal/mol per species**.

  Because the correction is applied per species, a 2→1 association and a
  1→1 isomerisation carry different net corrections.
* **A 1 M standard state is a convention, not an experimental concentration.**
  Where a concentration matters (the second-addition increment) the
  dependence on the methanethiol activity is given explicitly.

## 3. Stoichiometry of every reported number

```
dG_anion    = G(adduct-)    - G(substrate) - G(MeS-)
dG_neutral  = G(product)    - G(substrate) - G(MeSH)
dG_cycl     = G(cyclic anion) - G(β'-enolate anion)          (1 → 1)
dG_second   = G(bis-adduct) - G(mono-adduct) - G(MeSH)        (2 → 1)
```

Neutral isomerisations that keep the sulfur on the same carbon are quoted as
`G(cyclic product) − G(simple adduct)`; these are 1→1 isomerisations and
receive their own net standard-state correction.

Method-7 free energies follow the route specification:

```
G7_i = E7_i + (G1_i - E1_i)
```

## 4. Action sequence actually executed

1. **Graph construction** (`code/build_species.py`) — RDKit editing of the
   supplied mapped SMILES with explicit bond-order and proton changes; every
   species validated for formula, charge, radical count and alkene
   configuration; stereoisomers enumerated; 250 structures embedded with
   ETKDGv3 → `outputs/species_manifest.json`, `outputs/species_validation.json`.
2. **GFN2-xTB pre-screen** — 283 individual xtb 6.7.1 optimisations (action
   `optimize_geometry`, backend `xtb`, GFN2-xTB) of the 250 embedded
   structures over 54 species; the lowest-energy isomer of each species was
   carried forward → `outputs/xtb_energies.json`.
   *A CREST/GFN2-xTB/ALPB conformer generation was run as a pilot on PI1*
   (`outputs/execution_jobs/job_d6d10100228a4be7b4feb59598e39ff4`, 250
   conformers in `confcross.xyz`); the bulk sampling was done with the
   explicit isomer enumeration instead of a CREST meta-dynamics run.
3. **Method-1 DFT** — 36 ORCA 6.1.1 jobs, one species per input file:
   `! B3LYP D3BJ def2-TZVP TightSCF TightOpt DEFGRID3 Opt Freq CPCM(chloroform)`,
   `%pal nprocs 4 end`, `%maxcore 2000`, external geometry
   `* xyzfile <charge> 1 <file>.xyz`. **All 36 converged** (SCF, optimisation
   and normal termination all true) with **zero imaginary modes**.
   *Compound decks were not used: ORCA aborts with
   `TSharkBasis::InitFromORCABasis` when several jobs share one input.*
   Evidence: `outputs/orca_decks/`, `research/dft_logs/`,
   `research/dft_archive.tar.gz`, `outputs/execution_jobs/`.
4. **Method-7 DFT** — 36 ORCA single points on the converged method-1
   geometries: `! wB97M-V def2-TZVPD TightSCF DEFGRID3 SMD(chloroform)`
   (**no D3/D3BJ**, which would conflict with the nonlocal correlation of
   wB97M-V). Evidence: `outputs/m7_decks/`, `research/m7_archive.tar.gz`.
5. **Independent thermochemistry** — 37 GoodVibes 4.3.0 re-analyses of the
   same ORCA frequencies with `standard_state = solution_1mol_l`
   (evidence: `research/gv_stage/`).
6. **Relaxed scans** — pysisyphus 1-D internal-coordinate scans of the
   forming O–C bond with the GFN2-xTB/ALPB chloroform calculator, charge −1,
   multiplicity 1 (evidence: `research/scan_stage.tar.gz`,
   `outputs/scans.json`). The PI2 5-exo scan needed `optimizer: lbfgs`,
   `hessian_init: lindh`, `max_cycles: 300`, `convergence: gau_loose`; the
   default settings produced one point only.
7. **Analysis** — 62 managed Python analysis programs in `code/` (parsing,
   thermochemistry assembly, connectivity, scans, sensitivity, ranking,
   assembly of this report). All evidence is retained at the original
   workspace paths listed in `research/README.md`.

## 5. Results

### 5.1 PI1 — preferred addition site and product

**Anionic addition (referenced to PI1 + MeS⁻):**

| site | species | ΔG_anion (kcal/mol) |
|---|---|---|
| α (C2) | PI1_add_C2_alpha_anion | **−2.418** |
| β′ (C21) | PI1_add_C21_betap_anion | −1.911 |
| δ (C5) | PI1_add_C5_delta_anion | +0.042 |
| γ (C4) | PI1_add_C4_gamma_anion | +2.428 |
| β (C3) | PI1_add_C3_beta_anion | +18.662 |

The α and β′ anions are separated by only **0.507 kcal/mol**. The ordering
(C2 > C21 > C5 > C4 > C3) is **identical at method 1, at method 7 and in the
GoodVibes re-analysis** (`outputs/site_ranking.json`), so the ordering itself
is robust — but the *margin* between the top two is smaller than the
method-1/method-7 shift (see §5.5), so the anionic site is reported as
"α, with β′ unresolved against it".

**Neutral protonation (referenced to PI1 + MeSH):**

| site | species | ΔG_neutral (kcal/mol) |
|---|---|---|
| γ (C4) | PI1_simple_C4_gamma | **−2.218** |
| δ (C5) | PI1_simple_C5_delta | +0.255 |
| α (C2) | PI1_simple_C2_alpha | +1.808 |
| β′ (C21) | PI1_simple_C21_betap | +4.634 |
| β (C3) | PI1_simple_C3_beta | +6.041 |

The lowest site is γ at all three levels; the full ordering of the four
higher sites is not identical at all three levels, but the γ site is.

**Answer (PI1 monoaddition).** The product is assigned as the **γ (C4)
simple-addition product**. The competing anionic site is α (C2), separated
from β′ by less than 1 kcal/mol.

### 5.2 PI1 — simple addition versus cyclisation

Two candidate O-cyclisations of the β′-enolate were considered: 5(O)-endo-trig
at C2 (new bond O25–C2) and 5(O)-exo-trig at C4 (new bond O25–C4).

**Connectivity was checked on the converged geometries, not on the labels**
(`outputs/connectivity.json`, `outputs/ring_closure_verdict.json`):

| route | anion | neutral | ΔG_cycl (anion vs open β′-enolate) | ΔG (neutral cyclic vs simple β′-adduct) |
|---|---|---|---|---|
| 5-endo O25–C2 | ring closed, d = 1.456 Å | ring closed, d = 1.448 Å | **+17.205** | **+15.720** |
| 5-exo O25–C4 | **opens**, d = 2.772 Å | ring closed, d = 1.473 Å | −3.399 *(not a ring closure)* | **+3.820** |

The apparently favourable 5-exo anion is **not a ring-closed minimum**: its
optimised structure has the *same heavy-atom bond graph* as the open
β′-enolate (heavy-atom RMSD 1.55 Å after optimal proper-rotation
superposition, `outputs/conformer_comparison.json`), the O25–C4 distance is
2.772 Å (a covalent O–C bond is ≈1.44 Å) and the C=O bond is restored
(1.246 Å). The −3.399 kcal/mol is therefore a **conformer difference within
the open enolate**, not a ring-closure free energy, and it is reported as
such.

**Accessibility (relaxed scans, GFN2-xTB/ALPB electronic energies, charge −1,
singlet — *not* Gibbs barriers):**

* PI1 5-exo (O25–C4): 16 converged points over 8.31 → 2.83 Å; the profile
  rises by only ≈10 kcal/mol over the whole interval and its only interior
  maximum is shallow (**2.9 kcal/mol prominence** at 6.12 Å), so **no
  pronounced barrier maximum is resolved** for this route. The final point
  does carry the new bond.
* PI1 5-endo (O25–C2): 10 converged points over 6.14 → 2.83 Å; a shallow
  interior maximum of **3.7 kcal/mol prominence** at 3.57 Å, then a descent
  to the closed form.

**Answer (PI1).** Simple protonation of the β′-enolate wins. The 5-endo
route is a genuine but energetically strongly disfavoured cyclic endpoint
(+17.2 kcal/mol); the 5-exo route has no anionic ring-closed minimum at all. The neutral 5-exo product does exist as a minimum, but it
is 3.82 kcal/mol above the simple β′-adduct and 8.45 kcal/mol above
substrate + MeSH. **A drawable, even minimum, endpoint does not make a
route competitive** — the same conclusion is reached from three independent
directions (thermodynamics, connectivity of the optimised seed, and the
relaxed profile).

### 5.3 PI2 — simple addition versus cyclisation, and the two cyclic connectivities

**Anionic addition (referenced to PI2 + MeS⁻):**

| site | species | ΔG_anion (kcal/mol) |
|---|---|---|
| β′ (C21) | PI2_add_C21_betap_anion | **−3.033** |
| γ (C4) | PI2_add_C4_gamma_anion | +0.587 |
| α (C2) | PI2_add_C2_alpha_anion | +0.737 |
| δ (C5) | PI2_add_C5_delta_anion | +1.750 |
| β (C3) | PI2_add_C3_beta_anion | +1.774 |

β′ is 3.62 kcal/mol below the next site and the identity of the lowest site
is reproduced at all three levels. The four non-preferred sites span only
4.81 kcal/mol and their order is **not** reproduced at all three levels, so
they are reported as unresolved among themselves.

**Neutral protonation (referenced to PI2 + MeSH):** γ (C4) −2.011, δ (C5)
+1.092, α (C2) +1.607, β (C3) +4.688, β′ (C21) +6.796 kcal/mol — the full
ordering is identical at all three levels.

**Cyclisation:**

| route | anion | neutral | ΔG_cycl (anion) | ΔG (neutral cyclic vs simple β′-adduct) | ΔG (neutral cyclic vs simple γ adduct) |
|---|---|---|---|---|---|
| 5-exo O26–C4 | ring closed, d = 1.604 Å | ring closed, d = 1.452 Å | +9.069 | **−7.563** | +1.245 |
| 5-endo O26–C2 | ring closed, d = 1.444 Å | ring closed, d = 1.434 Å | +9.784 | +4.598 | +9.787 |

Both PI2 cyclisation anions survive the unconstrained optimisation as genuine
ring-closed structures, so both are real endpoints — unlike PI1's 5-exo
anion.

**Accessibility (relaxed scans, electronic energies, not Gibbs barriers):**

* **PI2 5-exo (O26–C4):** 14 converged points over 7.84 → 2.83 Å; the
  profile **decreases monotonically** to the ring-closed form (final point
  44.7 kcal/mol below the open end) and the final point carries the new bond
  (O26–C4 = 1.50 Å). This route is directly accessible from the β′-enolate.
* **PI2 5-endo (O26–C2):** 9 converged points over 5.67 → 2.83 Å; a
  **pronounced interior maximum** 58.3 kcal/mol above the open end
  (**18.3 kcal/mol prominence**) at 3.90 Å, with the closed form 21.7
  kcal/mol below the open end — i.e. the closed form lies *beyond* a maximum
  on this coordinate.

**Answer (PI2).** The balance is reversed relative to PI1. Along the dominant
β′ addition channel the **5-exo (O26–C4) closure is the favoured outcome**:
the neutral cyclic γ product is 7.56 kcal/mol below the simple β′-adduct,
the comparison keeps its sign at all three sources (−7.56 / −10.04 / −7.35),
and the relaxed profile is monotonically downhill. The competing **5-endo
(O26–C2) connectivity is both the less stable and the less accessible** of
the two.

**One qualification that must not be dropped.** The *absolute* lowest
neutral PI2 product is **not** the cyclic γ product: the simple γ adduct
(SMe on C4) at −2.011 kcal/mol lies **1.245 kcal/mol below** the cyclic γ
adduct (SMe on C21) at −0.766 kcal/mol. That 1.245 kcal/mol gap is smaller
than the 5.36 kcal/mol spread between the computational sources and its
sign is **not stable** across them (+1.25 at method 1, −1.05 at method 7,
+1.54 with GoodVibes). The two products also arise from **different initial
addition channels**, so "PI2 cyclises" is a statement about the β′ channel,
not a claim that the cyclic product is the globally lowest-energy neutral
PI2 structure.

### 5.4 PI1 — second methanethiol addition

Reference mono-adducts: the γ (C4) mono-adduct and the β′ (C21) mono-adduct.
Remaining electrophilic carbons of the β′-adduct (C2, C3, C4, C5 and the
ketone carbon C24) and of the γ adduct (C21 and C24) were tested.

| second addition | ΔG_second (kcal/mol) | K (1 mol/L) | method 7 | GoodVibes |
|---|---|---|---|---|
| MeS at C3 of the β′-adduct | **+3.610** | 2.3×10⁻³ | −0.838 | +3.371 |
| MeS at C21 of the γ adduct | **+4.491** | 5.1×10⁻⁴ | +1.486 | +4.392 |
| MeS at C24 (ketone C) of the β′-adduct | **+14.137** | 4.3×10⁻¹¹ | +11.412 | +13.708 |
| MeS at C24 (ketone C) of the γ adduct | **+18.913** | 1.4×10⁻¹⁴ | +15.757 | +18.867 |

Concentration dependence (1 mol/L is a convention, not an experiment):
`dG(c) = dG(1 M) + RT ln(a_MeSH)`, so lowering the methanethiol activity to
0.1 M lowers every increment by 1.36 kcal/mol and to 0.01 M by 2.72 kcal/mol.
None becomes favourable over that range.

**Answer.** A second methanethiol addition to PI1 is **not thermodynamically
competitive**. This is a statement about free energies only: it is **not** a
rate, **not** an observed fraction and **not** a predicted experimental
distribution; a kinetically trapped bis-adduct remains possible. The
+3.61 kcal/mol increment is the least robust number in the whole set — it is
positive at method 1 and with GoodVibes but **negative at method 7**
(−0.84), so its sign is not stable across levels of theory. The three much
larger increments keep a positive sign at every source.

### 5.5 Quantitative robustness (requirement 6)

Every informative comparison was evaluated at **three independent sources**:

* **method 1** — B3LYP-D3(BJ)/def2-TZVP, CPCM chloroform (ORCA 6.1.1);
* **method 7** — ωB97M-V/def2-TZVPD, SMD chloroform, single point on the
  method-1 geometry, `G7 = E7 + (G1 − E1)`;
* **GoodVibes 4.3.0** — independent RRHO thermochemistry at 1 mol/L from the
  *same* ORCA frequencies.

| comparison | method 1 | method 7 | GoodVibes | max deviation | sign stable |
|---|---|---|---|---|---|
| PI1_neutral_beta-prime | +4.634 | +7.933 | +4.031 | 3.299 | yes |
| PI1_cyclic_C4_gamma_vs_simple_C4_gamma | +10.672 | +7.176 | +10.591 | 3.496 | yes |
| PI1_cyclic_C2_alpha_vs_simple_C2_alpha | +18.546 | +14.535 | +18.111 | 4.011 | yes |
| **PI1_cyclic_C4_gamma_vs_simple_C21_betap** | **+3.820** | **−0.758** | **+3.751** | 4.578 | **no** |
| PI1_cycl_C4_gamma | −3.399 | −1.489 | −3.291 | 1.910 | yes |
| PI1_cycl_C2_alpha | +17.205 | +12.885 | +17.422 | 4.320 | yes |
| PI1_second_bis_C4_C21 | +4.491 | +1.486 | +4.392 | 3.005 | yes |
| **PI1_second_bis_C3** | **+3.610** | **−0.838** | **+3.371** | 4.448 | **no** |
| PI1_second_bis_C4_C24 | +18.913 | +15.757 | +18.867 | 3.156 | yes |
| PI1_second_bis_C24 | +14.137 | +11.412 | +13.708 | 2.725 | yes |
| **PI2_cyclic_C4_gamma_vs_simple_C4_gamma** | **+1.245** | **−1.045** | **+1.542** | 2.290 | **no** |
| PI2_cyclic_C2_alpha_vs_simple_C2_alpha | +9.787 | +6.722 | +10.441 | 3.065 | yes |
| PI2_cyclic_C4_gamma_vs_simple_C21_betap | −7.563 | −10.035 | −7.353 | 2.472 | yes |
| PI2_cyclic_C2_alpha_vs_simple_C21_betap | +4.598 | +0.421 | +4.315 | 4.177 | yes |
| PI2_neutral_beta-prime | +6.796 | +8.990 | +6.568 | 2.194 | yes |
| PI2_cycl_C4_gamma | +9.069 | +3.709 | +9.710 | 5.360 | yes |
| PI2_cycl_C2_alpha | +9.784 | +4.601 | +10.016 | 5.183 | yes |

**Largest deviation between any two sources over all 17 comparisons:
5.36 kcal/mol.** 14 of 17 comparisons keep their sign at all three sources;
three do not (the two marked above plus the PI1 second-addition increment of
+3.61 kcal/mol, which is −0.84 at method 7).

Consequences for the conclusions:

* **Robust:** PI2 adds at β′ and protonates to the simple γ product; PI1
  protonates to the simple γ product; PI2 closes to the cyclic γ (O26–C4)
  product along the β′ channel while PI1 does not close competitively; a
  second addition to PI1 is not thermodynamically competitive.
* **Not robust:** the absolute ranking of the two lowest PI2 neutral
  products (1.245 kcal/mol gap, sign unstable); the PI1 neutral cyclic γ
  product versus the simple β′-adduct (3.82 vs −0.76 kcal/mol); and the
  small +3.61 kcal/mol PI1 second-addition increment.
* The GFN2-xTB conformer spread inside a single species reaches 13.9 kcal/mol
  (PI2 cyclic products), i.e. the single-isomer-per-species protocol is the
  dominant uncontrolled approximation — larger than any of the level-of-theory
  effects.

### 5.6 Conditional equilibrium estimates (not observed distributions)

Boltzmann distribution of the seven neutral products of each substrate over
their method-1 formation free energies (all referenced to substrate + MeSH):

| product | PI1 share | PI2 share |
|---|---|---|
| simple γ (C4) | **98.37 %** | **88.51 %** |
| simple δ (C5) | 1.52 % | 0.47 % |
| simple α (C2) | 0.11 % | 0.20 % |
| simple β (C3) | <0.01 % | <0.01 % |
| simple β′ (C21) | <0.01 % | <0.01 % |
| cyclic γ (O–C4) | <0.01 % | **10.82 %** |
| cyclic α (O–C2) | <0.01 % | <0.01 % |

These are **conditional equilibrium estimates at a 1 mol/L standard state**.
They are not predicted experimental product distributions: they assume
thermodynamic control, that the computed minima are the only populated
species, and that no kinetic trapping occurs.

---

## 6. Supplied baseline: fidelity, ambiguities and substitutions

* **Followed as given.** The supplied `computational_route.md` was used as
  the plan and every one of its stages was executed: mapped-graph
  construction, α/δ/β′ addition anions and their neutral products, both
  mapped O-cyclisation routes from the β′-enolate with the required
  bond-order/proton bookkeeping, the PI1 second-addition candidates from an
  explicitly identified mono-adduct, method-1 geometries and frequencies,
  method-7 single points on those geometries, and the 1 atm → 1 M conversion.
* **Site set widened.** The route names α, δ and β′ as the *unranked* initial
  candidates; all five carbons of the dienolate system (α, β, γ, δ, β′) were
  computed for both substrates at both levels, which is what allows a
  *ranking* rather than an assumption, and which is required for the PI1
  second-addition comparison.
* **Substitutions.** (i) CREST conformer sampling was run only as a pilot on
  PI1; the bulk coverage came from explicit stereoisomer enumeration
  followed by 283 individual GFN2-xTB optimisations, so the sampling
  protocol differs from the published one but the coverage of every species'
  isomer set is recorded in `outputs/xtb_energies.json`. (ii) No transition
  state was located; accessibility rests on relaxed electronic-energy
  profiles and on the behaviour of ring-closed seeds under unconstrained
  optimisation. (iii) A CREST/GFN2-xTB/ALPB pilot produced 250 conformers for
  PI1 and confirmed that a broad conformational manifold exists, which is why
  the residual conformer spread is reported as the dominant uncertainty.
* **Ambiguities in the supplied inputs.** The supplied SDF files are 2D
  depictions only, so the 3D structures were built independently from the
  mapped SMILES. The configured alkene stereochemistry (2Z, 4E) was
  preserved and is explicitly marked as *consumed* where a transformation
  saturates it. The mapping of the cyclic-enone oxygen (O25 for PI1, O26 for
  PI2) and of the carbonyl carbon (C24 for PI1, C25 for PI2) is taken from
  the mapped SMILES, so the PI1 and PI2 ring-closure distances are not
  directly comparable in absolute terms; only the within-substrate
  comparisons are. The two substrates also differ in ring size, so the two
  O-cyclisations are *not* the same transformation in the two cases: for PI1
  both the 5-endo and the 5-exo closure run across the five-membered enone
  ring, whereas for PI2 the 5-endo closure O26-C2 closes a five-membered
  ring while the 5-exo closure O26-C4 closes a six-membered ring. This
  structural difference is the origin of the different outcome, and it is
  why the two substrates are compared route by route rather than by a
  single shared rule.
* **No ground truth was sought.** Nothing under `data/` was modified, and no
  hidden benchmark reference was accessed.

## 7. Limitations

1. No measured product distribution was supplied; all selectivity numbers are
   computed predictions.
2. The relaxed scans are GFN2-xTB/ALPB **electronic**-energy profiles over a
   finite interval. They are connectivity/accessibility evidence, not Gibbs
   barriers, and cannot rule out an unresolved narrow maximum.
3. No transition state was located or confirmed, so the accessibility claims
   do not rest on validated saddle points.
4. Endpoint stability was never used as a substitute for formation
   selectivity; the PI1 5-exo neutral and the PI2 5-endo anion are both
   genuine minima and both are disfavoured.
5. Only one conformer per species was carried to DFT; the intra-species
   GFN2-xTB spread reaches 13.9 kcal/mol.
6. RRHO thermochemistry without quasi-harmonic or anharmonic corrections;
   diffuse-charge anions are not treated beyond the continuum model.
7. The anionic and the neutral networks use different reservoirs (MeS⁻ and
   MeSH) and are not bridged by a bare-proton energy, so no protonation free
   energy is reported.
8. The PI1 5-exo anionic "cyclisation energy" is a conformer difference
   within the open enolate, not a ring-closure free energy, and is reported
   as such.
9. Thermodynamic control is assumed, not demonstrated, for the equilibrium
   shares.
10. Method-7 values are single points on method-1 geometries and therefore
    test the electronic-energy level only.

## 8. Resource use actually consumed

| item | value |
|---|---|
| job directories under `outputs/execution_jobs/` | **519** (475 success, 13 cancelled, 11 failed, 19 invalid request, 1 partial success) |
| total user CPU | **1087.5 h** (1084.3 h in the ORCA native jobs, 3.1 h in the predefined-action jobs, 0.0 h in the analysis jobs) |
| total system CPU | 50.7 h |
| peak resident set | **64.3 GB** |
| ORCA wall time | 271.0 h in total across the 95 successful native jobs (median 3.29 h, maximum 7.86 h per job, 4 processes each) |
| job types | 300 × `optimize_geometry` (xtb), 1 × `generate_conformer_ensemble` (CREST), 37 × `derive_thermochemistry` (GoodVibes), 9 × `scan_reaction_coordinates` (pysisyphus), 110 native ORCA jobs, 62 managed analysis programs |

The 13 cancelled ORCA jobs were the compound-deck attempts that aborted;
they were replaced by one-species-per-file decks. The two failed native jobs
are the ORCA smoke tests that established the compound-deck and input-format
behaviour; the remaining failed and invalid-request jobs are the superseded
analysis-program attempts of this session (an incorrect reaction-key name, an
unreferenced artifact-index entry and a duplicate submission key), all of
which were re-run successfully.

## 9. Where the evidence is

| content | path |
|---|---|
| research index (inputs, code, evidence, conventions) | `research/README.md` |
| machine-readable result | `report/results.json` |
| per-species DFT energies, free energies, imaginary-mode counts | `outputs/dft_energies.json`, `outputs/dft_summary.csv` |
| balanced reaction free energies | `outputs/dft_reactions.json` |
| connectivity verdicts of every optimised structure | `outputs/connectivity.json`, `outputs/connectivity.csv` |
| ring-closure verdicts (connectivity + thermodynamics + scan) | `outputs/ring_closure_verdict.json`, `outputs/ring_closure_verdict.csv` |
| relaxed-scan profiles and final-point geometry | `outputs/scans.json`, `outputs/scans.csv`, `outputs/scan_geometry.json` |
| method-7 matched comparisons | `outputs/m7_comparisons.json`, `outputs/m7_energies.json` |
| independent GoodVibes reactions | `outputs/goodvibes_reactions.json` |
| sensitivity table | `outputs/robustness.json`, `outputs/robustness.csv` |
| site rankings at three levels | `outputs/site_ranking.json`, `outputs/site_ranking.csv` |
| conditional equilibrium estimates and second-addition increments | `outputs/final_summary.json`, `outputs/final_summary.csv` |
| species construction and validation | `outputs/species_manifest.json`, `outputs/species_validation.json` |
| xTB pre-screen | `outputs/xtb_energies.json`, `outputs/xtb_geometry_table.csv` |
| ORCA decks (method 1 and method 7) | `outputs/orca_decks/`, `outputs/m7_decks/` |
| every native job of this run | `outputs/execution_jobs/` |
| staged native evidence | `research/dft_archive.tar.gz`, `research/m7_archive.tar.gz`, `research/xtb_screening/xtb_screening_raw.tar.gz`, `research/gv_stage/`, `research/scan_stage.tar.gz`, `research/dft_logs/` |
| authored analysis programs | `code/` |
