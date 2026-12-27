# Kinetic preference between the bicyclic and imine net product families from the N-allyl gem-difluoroenamine

## 1. Question and scope

The supplied N-allyl (N-cinnamyl) gem-difluoroenamine (`[F:1][C:2]([F:3])=[C:4]([c:5]...[c:10]1)[N:11]([c:12]...[c:17]1)[CH2:18]/[CH:19]=[CH:20]/[c:21]...[c:26]1`, C23H19F2N, 26 heavy + 19 H = 45 atoms) can in principle close to two different net products:

* **bicyclic family** — the C2=C4 enamine π-bond and the C19=C20 allyl π-bond are both consumed and two new C–C σ-bonds are made (C2–C19 and C4–C20), giving the azabicyclo[2.1.1]hexane-type cage; N remains a tertiary amine and N11–C18 is retained.
* **imine family** — the N11–C18 σ-bond is cleaved, a C4=N11 π-bond is formed, the C18–C19 π-bond is shifted to C18=C19 (terminal alkene), and a new C2–C20 σ-bond is made: a formal aza-Claisen ([3,3]) rearrangement of the N-allyl enamine.

Both candidate connectivities were supplied; their experimental preference and their relative calculated energies were not. The task is a prediction from calculation, with the thermal model defined as toluene at 80 °C under N₂ for preparation and an **established 298.15 K, 1 M (toluene) boundary** for the free-energy comparison.

Canonical heavy-atom numbering used throughout (1-based, shared by all species and by `outputs/structure_index.json`): 1 F, 2 C(CF2), 3 F, 4 enamine C(Ph 5–10), 11 N(Ph 12–17), 18 CH2(N), 19 allyl CH, 20 allyl C(Ph 21–26), 27–45 H. ORCA and pysisyphus use the same 0-based index for the same atoms.

## 2. What was actually computed, and at what level

| Layer | Program / settings | Purpose |
|---|---|---|
| Conformer search | CREST 3.x, GFN2-xTB, ALPB toluene | conformational ensembles of substrate and both product families |
| Conformers | xTB 6.7.1 `--ohess tight`, GFN2, ALPB toluene, charge 0, uhf 0 | stationary-point characterisation of the minima |
| Relaxed pathways | pysisyphus 1.0.0 RFOptimizer (redundant internal coords), `gau_loose`, GFN2/ALPB toluene | 1-D refined paths and 2-D constrained PES grids for four candidate routes |
| Saddle candidates | xTB 6.7.1 analytic Hessian (`--hess`) at the five path maxima | curvature/eigenvalue structure of each candidate |
| DFT minima | ORCA 6.1.1, r2SCAN-3c, SMD(toluene), `! Opt Freq TightSCF` | substrate and both product minima (all three converged, 0 imaginary modes) |
| DFT thermochemistry | GoodVibes 4.3.0 on the ORCA logs, 298.15 K, 1 M, `--freespace toluene`, Grimme mRRHO entropy (τ = 100 cm⁻¹), freq/ZPE scale 1.0 | G(T), H(T), S(T) on one common boundary |
| DFT saddle searches | ORCA 6.1.1 r2SCAN-3c/SMD(toluene) `! OptTS` with `TS_Mode`/`TS_Active_Atoms` | attempted first-order saddles — **did not converge** (see §7) |

All molecular quantum calculations used charge 0 and multiplicity 1 (singlet); no open-shell or ionic species is involved, and no electron reservoir is exchanged in either route (both are intramolecular, atom- and electron-conserving isomers of the same C23H19F2N formula).

## 3. Result 1 — overall free-energy barrier for the bicyclic family

### 3.1 The supported bicyclic route and its overall height

**Supported route (stepwise):** substrate → enamine–allyl 1,3-realignment → C4–C20 bond formation → C2–C19 ring closure → bicyclic product. This is the only bicyclic path whose relaxed geometries are chemically consistent (see §3.3).

The refined 1-D relaxed path (`code/route_paths.py`, job `job_e94428b710264050a916797f87bb40c6`, output `outputs/route_paths.json`), relative to the substrate zero (E = −71.295075097 Eh):

* first local maximum at d(C2–C19) = 3.95 Å, d(C4–C20) = 1.55 Å, **ΔE = +58.00 kcal/mol**;
* ring-closure branch maximum at d(C2–C19) = 2.95 Å, d(C4–C20) = 1.55 Å, **ΔE = +53.06 kcal/mol**;
* steady fall to **ΔE = −20.91 kcal/mol** at the fully cyclised point (1.55/1.55), whose heavy-atom bond list is exactly the bicyclic product connectivity.

**Overall barrier for the bicyclic family.** The highest necessary height on this supported route is the C4–C20 formation maximum. The xTB analytic-Hessian run at that geometry returns G(298.15 K) = −70.908792898 Eh against the substrate zero G = −71.000482665 Eh, i.e.

**bicyclic overall barrier ΔG = +57.54 kcal/mol** (electronic ΔE = +58.00), with the ring-closure candidate lower at ΔG = +54.53 kcal/mol (electronic ΔE = +53.06).

### 3.2 Curvature evidence for the bicyclic candidates

| Candidate (provenance) | ΔE (kcal/mol, xTB) | xTB G (Eh) | ΔG vs. zero (kcal/mol) | Imaginary modes | Curvature verdict |
|---|---|---|---|---|---|
| bicyclic stepwise max, 3.95/1.55 (`code/orca/bicyclic_stepwise_max.xyz`; byte-identical to frame 11 of `bicyclic_stepwise_C4C20_first.xyz`) | +58.00 | −70.908792898 | +57.54 | none (lowest 22.54 cm⁻¹) | constrained-surface minimum (corner), not a saddle |
| bicyclic ring-closure max, 2.95/1.55 (`code/orca/bicyclic_ringclosure_max.xyz`; frame 14 of the same trajectory) | +53.06 | −70.913577373 | +54.53 | **one: −49.92 cm⁻¹** | saddle-consistent |
| bicyclic concerted 1.90/1.90 (`code/orca/bicyclic_concerted_190.xyz`; frame 11 of `bicyclic_concerted.xyz`) | +32.02 | −70.939664714 | +38.16 | one: −138.44 cm⁻¹ | **excluded — artifactual geometry (see §3.3)** |

### 3.3 Why the "concerted diagonal" bicyclic path is excluded

The concerted diagonal path constrains d(C2–C19) = d(C4–C20) and was explored because it looks attractive energetically. It fails on chemical grounds. Its heavy-atom bond lists show that as the constraint tightens, the relaxation does **not** build the bicyclic connectivity but a different, over-coordinated one:

| point | ΔE (kcal/mol) | C2 neighbours | C4 neighbours | extra/short contacts |
|---|---|---|---|---|
| (3.95, 3.95) | +3.14 | F, F, C4 | C2, C5, N11 | — |
| (2.40, 2.40) | +43.73 | F, F, C4, **C20** | C2, C5, N11 | C2–C20 = 1.55 Å |
| (2.20, 2.20) | −17.69 | F, F, C4, **C20** | C5, N11, **C19** | C2–C20 = 1.55 Å; C4–C19 formed |
| (1.90, 1.90) | +32.02 | F, F, C4, **C19, C20** | C5, N11, **C19, C20** | **C2 and C4 each 5-coordinate**; C2–C20 = 1.41 Å, C4–N11 = 1.51 Å |

i.e. the diagonal constraint drives C2 and C20 (and then C4 and C19) into contact, producing a hypervalent, over-strained species rather than the bicyclic cage. The deep minimum at −17.69 kcal/mol therefore belongs to a **different constitutional structure** (C2–C20 + C4–C19 bonds, C2–C4 and C19–C20 broken), not to the bicyclic product. For the same reason the two lowest 2-D grid points, (1.60, 1.55) at −22.15 and (2.50, 1.55) at −24.51 kcal/mol, are **not** bicyclic structures (both carry the spurious C2–C20 bond; at (1.60, 1.55) the C2–C4 bond is also absent), whereas the clean 2-D points (3.95, 1.55) at +57.93 and (3.95, 1.80) at +47.80 do belong to the bicyclic route. The concerted diagonal path and those two grid points are therefore excluded from the bicyclic barrier claim.

### 3.4 Evidence that the route reaches the bicyclic connectivity

1. **The 1-D stepwise path endpoint** (1.55/1.55, ΔE = −20.91 kcal/mol) has heavy-atom bonds [2–3], [2–4], [2–19], [4–5], [4–11], [4–20], [11–12], [11–18], [18–19], [19–20], [20–21] — i.e. both new σ-bonds C2–C19 and C4–C20 present, both π-bonds C2=C4 and C19=C20 reduced to single, N11–C18 retained, and **no** C2–C20 bond.
2. The independently optimised bicyclic minimum (xTB and ORCA) has the same connectivity: d(C2–C19) = 1.524 Å, d(C4–C20) = 1.569 Å, d(C2–C4) = 1.557 Å, d(C19–C20) = 1.552 Å, d(N11–C18) = 1.468 Å, d(C2–C20) = 2.100 Å.
3. The clean 2-D grid points on the same corridor reproduce the C4–C20-first sequence (3.95, 3.35) ΔE = 0.00 → (3.95, 2.75) +3.64 → (3.95, 1.55) +57.93, i.e. a low basin leading into the cyclisation region.

**Caveat.** The connectivity link is established by relaxed-path traversal and constrained-grid reachability, **not** by an IRC from a converged DFT saddle (no such saddle exists — see §7). The curvature check is at the semiempirical level and, because the candidate points lie on a *constrained* surface, their Cartesian gradients are not zero by construction (xTB gradient norms 0.019–0.285 Eh/α versus 6e-5–2e-4 Eh/α at the converged minima). The DFT eigenvector-following runs launched from two of the bicyclic candidates slid downhill into the product basin instead of climbing to a saddle. The bicyclic numbers are therefore **supported-route energy heights with a saddle-consistent curvature check**, not validated transition-state free energies.

## 4. Result 2 — overall free-energy barrier for the imine family

### 4.1 The supported imine route and its overall height

**Supported route (aza-Claisen / N–C18 cleavage with concomitant C2–C20 formation):**

The refined 1-D relaxed paths give, on the **same** substrate zero, the same xTB level and the same 298.15 K / 1 M boundary:

* imine **stepwise** branch (C2–C20 formed first): maximum at d(N11–C18) = 1.75 Å, d(C2–C20) = 1.55 Å, **ΔE = +39.64 kcal/mol**; the endpoint at d(N11–C18) = 3.80 Å has **d(C4–N11) = 1.262 Å and d(C18–C19) = 1.319 Å** and a heavy-atom bond list containing [2–20], [4–11], [18–19] but **not** [11–18] — a genuine C4=N11 imine with a C18=C19 terminal alkene.
* imine **concerted** branch: a single maximum at d(N11–C18) = 2.518 Å, d(C2–C20) = 2.701 Å, **ΔE = +46.60 kcal/mol**.

The 2-D imine grid confirms the same ridge: its highest point is +58.80 kcal/mol at (3.80, 3.66) where N11–C18 is fully broken (the bond list no longer contains 11–18).

### 4.2 Curvature evidence for the imine candidates

| Candidate | ΔE (kcal/mol, xTB) | xTB G (Eh) | ΔG vs. zero (kcal/mol) | Imaginary modes | Curvature verdict |
|---|---|---|---|---|---|
| imine stepwise max (`code/orca/imine_stepwise_max.xyz`; frame 10 of `imine_stepwise_C2C20_first.xyz`) | +39.64 | −70.935118348 | **+41.02** | two: −419.91, −22.95 cm⁻¹ | constrained ridge point, not a clean first-order saddle |
| imine concerted max (`code/orca/imine_concerted_max.xyz`; frame 6 of `imine_concerted.xyz`) | +46.60 | −70.929004473 | +44.85 | two: −214.58, −52.03 cm⁻¹ | constrained ridge point, not a clean first-order saddle |

**Lowest supported overall barrier for the imine family = +41.0 kcal/mol** (ΔG at 298.15 K, 1 M toluene, xTB GFN2/ALPB-toluene), on the stepwise N–C18-cleavage/C2–C20-formation branch.

### 4.3 What the DFT level adds for the imine branch

The one DFT run that tracked a persistent first-order-saddle-like region was the imine N–C18 cleavage: over 135 optimisation cycles its internal-coordinate Hessian carried **exactly one** negative eigenvalue in 127 of them (two in 8), and the energy descended from +50.10 to **+34.36 kcal/mol** above the ORCA substrate electronic energy as the N11–C18 bond elongated. A restarted run (`! OptTS`, `MaxIter 250`, `Convergence loose`, Hessian read-in from the previous `.hess`) kept one negative eigenvalue in 28 of 33 cycles and reached +32.10 kcal/mol with d(N11–C18) = 2.247 Å and d(C4–N11) = 1.342 Å before it was stopped. This is the strongest single piece of DFT evidence in the study: **the DFT surface does possess a first-order-saddle-like region along the imine N–C18 cleavage, at roughly +32–34 kcal/mol above the substrate electronic energy**, consistent with the semiempirical +39.64 / +41.02. It is nevertheless an unconverged, non-stationary optimisation, not a validated DFT barrier.

### 4.4 Caveat, stated plainly

The imine branch maxima are *not* first-order saddles at the xTB level (two negative eigenvalues each) and the DFT optimisation from them did not converge. The imine numbers are relaxed-path ridge heights corroborated by an unconverged DFT eigenvector-following run. The **ordering** is robust (see §6); the individual absolute values are model-dependent.

## 5. Result 3 — electronic and bonding basis of the thermal bicyclic formation

**Bonding reorganisation at the bicyclic minimum (ORCA r2SCAN-3c/SMD, Mayer bond orders; 0-based ORCA indices in brackets):**

| Bond | substrate | bicyclic product | change |
|---|---|---|---|
| C2–C4 [1–3] enamine π | **1.7751** | 1.0929 | π-bond consumed → σ |
| C19–C20 [18–19] allyl π | **1.8598** | 1.1148 | π-bond consumed → σ |
| C2–C19 [1–18] new σ | absent | **1.0485** | new bond |
| C4–C20 [3–19] new σ | absent | **0.9925** | new bond |
| C4–N11 [3–10] | 0.9193 | 1.0530 | N stays a single-bonded tertiary amine (no imine) |
| N11–C18 [10–17] | 0.9779 | 0.9452 | retained (not cleaved) |
| C18–C19 [17–18] | 0.8008 | 0.9197 | remains a σ-bond |

xTB Wiberg bond orders (CREST ensembles, `outputs/crest/*/wbo`) tell the same story: substrate C2–C4 1.6909, C19–C20 1.8770, C2–C19 0.0026, C4–C20 absent; bicyclic C2–C4 0.9096, C19–C20 0.9723, **C2–C19 0.9435, C4–C20 0.9282**, C2–C20 0.0213.

**Physical evidence for the mechanistic interpretation:**

1. **Both new σ-bonds are present in the product and absent in the substrate** (Mayer 1.0485 / 0.9925; Wiberg 0.9435 / 0.9282; distances 3.95/3.35 Å → 1.52/1.57 Å). The bicyclic route is a genuine **two-bond ring closure**, not a single-bond isomerisation.
2. **The enamine and allyl π-bonds are both consumed** (Mayer 1.7751 → 1.0929 and 1.8598 → 1.1148; C2–C4 1.338 → 1.557 Å and C19–C20 1.330 → 1.552 Å). The substrate therefore carries **two π-bonds that must both be paid for**, and the product contains only saturated C–C bonds in the new ring.
3. **The N–C18 bond is retained and N remains an amine** (N11–C18 1.450 → 1.468 Å, Mayer 0.9779 → 0.9452; C4–N11 1.392 → 1.462 Å). No imine is formed on this route.
4. **The C2–C20 "cross" contact is never formed** (3.662 Å → 2.100 Å, Wiberg 0.0213) on the supported stepwise route: the closure is the *other* topological pairing, C2↔C19 and C4↔C20, which is what makes the bicyclic cage and excludes the imine connectivity on the same path.
5. **Charge flow is polarisation, not charge separation.** xTB DDEC charges at the bicyclic ring-closure candidate vs. the substrate: C2 +0.272 → +0.178, C4 +0.028 → +0.085, N11 −0.083 → −0.110, C18 −0.002 → +0.014, C19 −0.048 → −0.063, C20 −0.042 → −0.011. Positive charge at the CF2 carbon **decreases** while positive charge at the nucleophilic enamine carbon **increases**, and N11 becomes more negative because its lone pair is being used to bond to the CF2 carbon. This is the classic donor–acceptor (aza-Michael-type) picture, not a pericyclic allyl substitution.
6. **The HOMO/LUMO gap collapses exactly at the reactive region.** Substrate gap 2.838 eV; at the bicyclic ring-closure candidate **0.336 eV**; at the bicyclic stepwise maximum 0.514 eV. The bicyclic branch passes through a region of severe electronic softening where a 2.8 eV gap is squeezed to 0.34 eV — the signature of a strong donor–acceptor interaction between the enamine π-system and the C–F/CF2 acceptor. The imine branch points are less extreme (imine stepwise 1.246 eV, imine concerted 0.856 eV), and the *products* recover large gaps (bicyclic 3.138 eV, imine 2.425 eV).

**Why the bicyclic route is thermally accessible at all.** The gem-difluoro group is the enabling feature: C2 bears two electronegative fluorines and is the electrophile that makes thermal closure possible (its positive charge falls from +0.272 to +0.178 at the reactive region), allowing the allyl π-system to attack it first (C4–C20) and the enamine π-system to close onto the resulting centre (C2–C19). The price is visible: the C4–C20 formation alone costs **+58.0 kcal/mol** of electronic energy (xTB) because the enamine π-bond has already been substantially consumed at that point (C2–C4 1.589 Å at the maximum), and the further cage over-strain region costs another +94.5 kcal/mol.

## 6. Result 4 — the predicted favoured family, its molecular origin, and the limits of the model

### 6.1 The competition on one common reference

Both families start from the **same** substrate zero (xTB G = −71.000482665 Eh / E = −71.295075097 Eh; ORCA G = −1141.773089323 Eh / E = −1142.083125224 Eh), use the **same** molecular inventory (45 atoms, C23H19F2N, charge 0, singlet), the **same** level of theory per comparison, and the **same** 298.15 K / 1 M toluene boundary.

**Supported overall barriers (xTB GFN2/ALPB-toluene, 298.15 K, 1 M):**

| Family | supported route | ΔE_elec (kcal/mol) | **ΔG (kcal/mol)** | curvature |
|---|---|---|---|---|
| bicyclic | stepwise C4–C20 then C2–C19 | +58.00 | **+57.54** | max is a constrained minimum; ring-closure candidate has one imaginary mode |
| bicyclic | (ring-closure candidate only) | +53.06 | +54.53 | one imaginary mode (−49.92 cm⁻¹) |
| imine | stepwise N–C18 cleavage + C2–C20 | +39.64 | **+41.02** | two imaginary modes (ridge point) |
| imine | concerted aza-Claisen | +46.60 | +44.85 | two imaginary modes (ridge point) |
| — | bicyclic concerted diagonal | +32.02 | +38.16 | **excluded (artifactual geometry)** |

**⇒ The lowest supported overall barrier for the imine family (+41.0 kcal/mol) lies 16.5 kcal/mol below the lowest supported overall barrier for the bicyclic family (+57.5 kcal/mol).**

**Independent DFT cross-check at the same candidate geometries** (r2SCAN-3c/SMD-toluene single points, ORCA, relative to the ORCA substrate electronic energy −1142.083125224 Eh):

| candidate | ΔE (kcal/mol) |
|---|---|
| imine concerted (N11–C18 2.52, C2–C20 2.70) | **+34.56** |
| imine stepwise (N11–C18 1.75, C2–C20 1.55) | +50.10 |
| bicyclic concerted diagonal (artifactual) | +57.79 |
| bicyclic ring-closure (2.95/1.55) | +74.15 |
| bicyclic stepwise max (3.95/1.55) | +77.69 |

**⇒ Every imine candidate sits below every bicyclic candidate at the DFT level as well**, by 8–43 kcal/mol, and the DFT eigenvector-following run from the imine stepwise candidate converged onto a persistent single-imaginary-mode region at +32.1–34.4 kcal/mol.

**Product thermodynamics (independent of the barrier question):**

| quantity (r2SCAN-3c/SMD-toluene, GoodVibes 298.15 K / 1 M) | substrate | bicyclic | imine |
|---|---|---|---|
| electronic E (Eh) | −1142.083125 | −1142.095918 | −1142.101880 |
| G (Eh) | −1141.773089 | −1141.777341 | −1141.792037 |
| **ΔG vs. substrate (kcal/mol)** | 0.00 | **−2.67** | **−11.89** |

The imine product is 9.2 kcal/mol below the bicyclic product in free energy at DFT level (ΔE difference 3.7 kcal/mol). ORCA's own internal thermochemistry (which uses a slightly different SMD reference treatment) gives the same ordering and nearly the same magnitudes: ΔG = −4.03 kcal/mol (bicyclic) and −12.02 kcal/mol (imine).

At xTB level the product ordering is **reversed**: bicyclic ΔG = −17.84 kcal/mol versus imine ΔG = +0.21 kcal/mol. This disagreement between levels is a genuine limitation and is discussed below.

### 6.2 Answer and its resolution

**Prediction: the imine family is the kinetically favoured product family under the defined thermal model.**

1. **The barrier channel favours the imine at both levels.** xTB supported-route overall barriers: imine +41.0 versus bicyclic +57.5 kcal/mol (ΔG, 298.15 K, 1 M) — a 16.5 kcal/mol gap. DFT single points at the same candidates: every imine candidate is below every bicyclic candidate (8–43 kcal/mol), and the DFT eigenvector-following run from the imine candidate located a persistent first-order-saddle-like region at +32–34 kcal/mol above the substrate electronic energy.
2. **The molecular origin is π-bond economy.** The imine route consumes **one** π-bond and converts the other into a π-bond *relocated onto nitrogen*: C4=N11 (Mayer 1.7688, Wiberg 1.7176; d = 1.265 Å) and C18=C19 (Wiberg 1.9757; d = 1.319 Å). One π-bond is traded for one π-bond, and the resulting C=N is a strong bond (imine ΔG = −11.89 kcal/mol). The bicyclic route **destroys both** π-bonds (C2=C4 and C19=C20) and converts them into two strained C–C σ-bonds of an azabicyclo[2.1.1]hexane cage; the strain penalty is explicit in the relaxed path, where the concerted over-strain region costs +94.5 to +196.5 kcal/mol and where the C4–C20-first step alone costs +58.0 kcal/mol because the enamine π-bond is already largely consumed at that point.
3. **The gem-difluoro group enables the bicyclic route but does not make it the cheapest.** The CF2 carbon is the electrophile that makes any thermal closure possible at all (HOMO–LUMO gap collapsing from 2.84 eV to 0.34 eV; C2 charge falling from +0.272 to +0.178), but paying for it means extinguishing the enamine π-bond *and* the allyl π-bond. The imine route uses the same CF2 electrophile (new C2–C20 σ-bond, Wiberg 0.9269) while leaving one π-bond alive as C4=N11.
4. **The selectivity is therefore not "which cyclisation is geometrically easier" but "which channel preserves π-bond character".**

### 6.3 Limits of extrapolating the model to experimental selectivity or yields

* **The model boundary is 298.15 K / 1 M in toluene**, while the preparation is at 80 °C. Barriers were not recomputed at 353 K; the entropic treatment is GoodVibes Grimme mRRHO with a 100 cm⁻¹ cutoff and a 1 M free-space correction, applied identically to all species.
* **No identity-matched experimental rate, yield or product-preference measurement was supplied.** The prediction is model-internal and is *not* validated against an observed ratio; none of the numbers above is an experimental activation free energy or an expected yield.
* **No converged DFT transition state exists for either family.** All four ORCA `OptTS` v2 runs exhausted the default 135-cycle budget without converging and ORCA then aborted before the frequency/IRC stage; the v3 retries (looser convergence, Hessian read-in, larger iteration budget) were still running when the research phase closed and were stopped. The DFT numbers quoted are single-point electronic energies at xTB-located candidate geometries plus converged DFT minima and their thermochemistry — an upper bound on a true DFT saddle height, not a barrier.
* **Curvature was only verified at the xTB level, and only on constrained surfaces.** The candidate points are not gradient-stationary (gradient norms 0.019–0.285 Eh/α), so "one negative eigenvalue" is a consistency check, not proof of a transition state. The two imine candidates have two negative eigenvalues and are ridge points.
* **Level-of-theory dependence is large and affects the product channel.** xTB and r2SCAN-3c agree on the barrier ordering (imine lower) but disagree on the *product* ordering (xTB: bicyclic −17.8 vs imine +0.2 kcal/mol; DFT: bicyclic −2.7 vs imine −11.9 kcal/mol). The kinetic prediction is therefore stronger than the thermodynamic one.
* **Only intramolecular, charge-neutral, singlet chemistry was modelled.** No competing ionic or bimolecular pathway, no catalyst, no alternative protonation/tautomer, and no conformational effect beyond the CREST ensembles were examined. Upstream enamine preparation, fluorination variants, other substrate families and oxygen-containing homoallyl systems are out of scope by definition.
* **Stereochemistry was not resolved.** The bicyclic cage has stereogenic centres; only connectivity-level and relaxed-path energetics were computed, not the stereochemical outcome or its selectivity contribution.

## 7. Execution and decision record (including failed attempts)

**Succeeded (evidence used above):** CREST conformer searches (3), xTB `--ohess tight` conformer minima (9), refined 1-D relaxed paths for 4 candidate routes (`code/route_paths.py`, 955 s), 2-D constrained PES grids for 2 families (`code/pes_surfaces.py`, 1234 s), xTB analytic Hessians at 5 candidate points, ORCA `Opt Freq` for the substrate and both products (all converged, 0 imaginary modes), GoodVibes thermochemistry for the three ORCA minima, connectivity/distance probes, Wiberg (CREST) and Mayer (ORCA) bond-order analyses, and charge and HOMO/LUMO-gap extraction.

**Failed and retained:**
* NEB (`job_abd113de575f48ecb593ae48bb53a0ad`, `job_9c8f17e2264f49e3aa0596702f615826`) — both `partial_success`, `converged: false`; exact xTB Hessians at the highest images show **4 imaginary modes** each, so the NEB maxima are not first-order saddles and were discarded.
* pysisyphus `rsprfo` TS search (`job_07ac64eeb9274a1383ebdec317d90bea`) — `partial_success`; the optimiser stalled at the trust radius and the run ended downhill.
* ORCA `OptTS` v1 — four jobs rejected with a `%geom` syntax error (`Error in [GEOM] block - Scan_TSMode`); diagnosed with five cheap ORCA syntax probes (water/HF-STO-3G, 24–26 s each) which established that each brace-style `%geom` keyword needs its own `end` *and* the block needs its own `end`.
* ORCA `OptTS` v2 (jobs `job_c0710c48217744cf956f30e3a9baedda`, `job_1fd9d336dcdd48a3ba0024ecbdfc506c`, `job_ec4a5201b96f4de8b7c2dc668c59163e`, `job_7d2efbf13d044598af20edb549b03e7a`) — all four ran to 135 cycles and then aborted with *"The optimization did not converge but reached the maximum number of optimization cycles… ORCA will abort at this point of the run"*, so no frequency or IRC block was produced. Eigenvalue bookkeeping over the 135 cycles: bicyclic C4–C20 0 neg in 104 / 1 neg in 31; bicyclic ring-closure 0/85, 1/46, 2/4; imine stepwise 1 neg in 127 / 2 neg in 8 (the most consistent single-mode branch, energy descending +50.10 → +34.36 kcal/mol); imine concerted 1 neg in 76 / 2 neg in 57.
* ORCA `OptTS` v3 (jobs `job_4c034c3e50734cb1a63bad5a269b7286`, `job_1bbba52740e6495694ba5dd3e24e3f7f`, `job_d409a7cfb2d542638a4f01f92c4d66a1`, `job_e05b174ffba74c8d8f61605aaca0e6f2`) — retried with `%geom MaxIter 250`, `Convergence loose`, `Trust -0.2`, an `InHessName` Hessian restart from the v2 `.hess` files and/or `Recalc_Hess 30`. These were still running when the research phase was closed and were cancelled; their partial trajectories are retained (33 / 13 / 17 / 17 cycles) and are used only as supporting evidence for the imine single-mode region. The two bicyclic v3 runs slid downhill into the product basin (+57.79 → +13.84 and +74.15 → +68.80 kcal/mol), which is the direct experimental reason the bicyclic concerted diagonal and ring-closure candidates were not promoted to DFT transition states.
* pysisyphus IRC via the Action layer (`job_9c63c1c080154e98a4be5be6a451c65b`, `job_0b9cc7cc911f4a9cafd432019eae0cb6`) — both `invalid_request` (`pysisyphus solvation_model requires method_spec.solvent`); the IRC was therefore never run, which is the direct cause of the missing IRC connectivity proof.
* Analysis-code defect: `code/pes_surfaces.py` writes `target_bonds_present` / `substrate_bonds_present` booleans that are spuriously `false` throughout, because the code compares a list against tuples. The raw `bonds_1based` lists in the same files are correct and are the connectivity evidence used here; the defect is documented rather than silently patched because the files are already hashed into the evidence index.

**Unresolved / missing work (explicitly):**
1. No converged DFT (r2SCAN-3c/SMD) transition state for either family, hence no DFT free-energy barrier and no IRC; the barriers reported are semiempirical (xTB) supported-route heights on a 298.15 K / 1 M boundary.
2. The imine branch has no verified first-order saddle in the semiempirical model (two negative eigenvalues at both candidates), so its barrier is a relaxed-path ridge height; the DFT eigenvector-following run that tracked it did not converge.
3. The bicyclic "concerted diagonal" path and the two lowest 2-D grid points are artifactual (over-coordinated, wrong connectivity) and were excluded rather than reported.
4. The `code/irc_evidence.py` analyser is written and ready but has no ORCA IRC trajectory to consume.
5. Stereochemical outcome of the bicyclic closure not computed; the xTB-vs-DFT disagreement on the *product* free-energy ordering is unresolved.

## 8. Evidence index (paths, hashes)

Analysis code: `code/route_paths.py` (sha256 `c8193c77174b5dd6725497eee5a3bd3bd21597b1a231591a5de3d3779d5952ad`), `code/pes_surfaces.py` (`fd23f540b3e0868388c25fc954964f53582a708794f3ea2cd8037bae237b633c`), `code/irc_evidence.py` (`aa90cf7d26186d375c796bd8ded449a488322ddcd19f8e1012d12c60a6b28c35`, unused — no IRC trajectories exist).

Key data files (all under `outputs/execution_jobs/`):
`job_e94428b710264050a916797f87bb40c6/outputs/route_paths.json` (`f0fb6891b11711c48fe60a377610c254db53efd9ae0461d4c52bc4b74e32831b`), `job_ab392c52a51c4c369ba5c14815dc41c8/outputs/pes_surfaces.json` (`c10ef553f3bdfbf14b91d5571fe7f788fdf20f69d0b6a36c8bc1cb5c321502e1`), `job_6ec4cf816e514e828bf82ce746a3dfeb/outputs/geometry_probe.json` (`76b1eaa4baecf64703f53705f7a7830f783f2e2246145dc1ae6eecd1683ecd7e`), `outputs/structure_index.json` (`f64a2a89695e4e41d03557ee8d9f105df6bfe13bcdbcc9e942c2ca8bf1f70ba8`), `outputs/xtb/minima_index.json` (`8cebf87c89ecbe1cebfe375aa8157cc2af199b9ada498fe97ab561843dc1d9d9`).

xTB Hessian jobs (energy, gradient norm, imaginary modes): `job_b298043b48c44322800e457d85929245/stdout.log` (`be9d7e201b2d8b383858815b01958f609fa239d222a7dbda998b6a80dffd6992`), `job_f1005b6c2e40456eb40a07c985f9621b/stdout.log` (`eb6126fde59a6f5672048453448267cc8fd8f08b37d031311bb9197d6f3ee197`), `job_1ebb6f88f66f4bc19ffda54b88c05ef6/stdout.log` (`82be75e3154a890e07beae3f3d2b8f88be8be0ea06329c4e90478deec5afa442`), `job_7b9818496f7143e1912b67feb52e8fcf/stdout.log` (`f6244acbd200c93fda353ed79bafb287d3f228ca3ca7cc903912b23306d8fd1a`), `job_8aea4c0d2e574f10a7284a339302f00b/stdout.log` (`54911883d2dd728cb340bd47e3b917999ad3724fe1d7476c73161a1b3f410634`).

ORCA minima and GoodVibes: `job_5fe67db2c9d84a7e883e63cd17335c4b/stdout.log` (`1fab3aa407735ec3488a08842772f7623243b00060332ab1e91509d06c157227`), `job_1bcfca2256a249b285be0c613c25bde2/stdout.log` (`fd7d2ea4f7661ace4c36d02cb937e4d447a9c04704a5803261a4358d0081150b`), `job_25ce1a591c0f4370864a761aa27437e3/stdout.log` (`74ff3f885841d3b43f3ef85973b813d01957d481b36f772ffca8cf469103fa9f`); GoodVibes `result.json` for substrate (`7d31d849c80661a24fd38d20080affd58d701bb819122cd5ee7a3d0cef52ac52`), bicyclic (`93c7ad5186a82a503cb0b694a83a73ea3fd58e594e9544e0b39beed8ebbc21f7`), imine (`57eee42af964deb54250ced74ad83ed5720ff8395c469106c7a46616ae9c01f2`).

xTB minima reference points: `job_5d3b404dea99419eb83f70c58471325b/stdout.log` (`d9ef33a03b71ec21627c8cee86784f86a77c46893e616a06fa9c223d11f53283`, substrate), `job_468375de47bf4cad85f6d840c620c1c9/stdout.log` (`f221661d46066dda3fdac4fcab47a3e7e7fde74e09e6c44c1ca1a4b08968579b`, bicyclic), `job_e7551044f90847d2937188ee40d291b9/stdout.log` (`d68a71c32de87ac5b820b82853306ea1188358de01d35d99a10120b88e56ad3f`, imine), `job_31d4acd3bb4647ddb3c406970f2fcf7a/stdout.log` (`9943d5deb23ff8a4c48520cc6868eba384c8268421ee03c4e58949fe124d71d1`, bicyclic conformer 1).

Candidate geometries (`code/orca/`): `bicyclic_concerted_190.xyz` (`a43f6d89401966ae440d75fead735fd8e61d1d8bd7e4df6c979375706c6ec62e`), `bicyclic_ringclosure_max.xyz` (`546d6ed6cdbd2b42f984e61538f94bec256ea611933a0e7da8f0e6690ec78789`), `bicyclic_stepwise_max.xyz` (`83dc187bf92155a4239d4b5ca3f46cb48bf0f9763a3d57d92a18a3c2c6ea95c9`), `imine_stepwise_max.xyz` (`83736d8a29b9f22e2c3f3f0d05d0dbe102e86c7aab74176b4b56bbe503faea11`), `imine_concerted_max.xyz` (`ab3b4df903d7dd09ad506e292a6729b042dd58bebfc0316f37c614ab5fd5cfad`); ORCA product geometries `code/orca/substrate.xyz` (`043b949d081eec75a9c8375d592bd17678fe96c46fe4e303d0b634c95e8a6611`), `bicyclic.xyz` (`3a565c512d2b17c038c248deca8a34823bd61a01428685fbf943d945b79520d6`), `imine.xyz` (`3236fbb53603bf9342f0a4131c842c581ab0cad6344a294f4bcf9a28a561b259`); relaxed-path trajectories `job_e94428b710264050a916797f87bb40c6/outputs/geometry/bicyclic_stepwise_C4C20_first.xyz` (`5ecf2b816189944728494472cb214adcc12f1b553c32ba5ac579f439c0c3a60a`), `imine_stepwise_C2C20_first.xyz` (`906f797a60d0404fb2c85be5db22eab83493e912d8241799f16fab55792d9594`), `imine_concerted.xyz` (`9f9e31814de8d11c489bcdc766651274f551c395b685e7bb85dc7ca70b57f3ec`), `bicyclic_concerted.xyz` (`3fe70a2dfd985e342c0db6c6152aa6d62b71a628700819665301500f4f029831`), `substrate_zero.xyz` (`a0d5558120386cdeca8d21f9c4817593b51d7836c7fc2dd6b6c452a0751ffe91`).

Bond orders: `outputs/crest/substrate/wbo` (`394c1d6a85b13438267f44815e09686f14f9a70340fd1c91fa73eacad681d4f4`), `outputs/crest/bicyclic/wbo` (`a8b3816f53883882408ea0f7304d0ad1ec62ce82865d4ab6debf866b58898e14`), `outputs/crest/imine/wbo` (`032291fc48bbe8a25a32af58cdf55c30616c6c7c564694023b7ac7edfb9f8963`); Mayer bond orders are in the three ORCA `stdout.log` files listed above.

Failed DFT saddle searches (retained): `job_c0710c48217744cf956f30e3a9baedda/stdout.log` (`d8f7255c09de9e6ed9b586e02e9425a071872af56ba6c6e9d0ec4eeabc8c6638`), `job_1fd9d336dcdd48a3ba0024ecbdfc506c/stdout.log` (`8c79787a5565ff1c5ff66f1215df439fb896ae18dbcf3356a9f6f6f559bc90b8`), `job_ec4a5201b96f4de8b7c2dc668c59163e/stdout.log` (`254c3783e5fa0a5db6c820e036eb36f3b5a7569a058fddbbc5545704fade3096`), `job_7d2efbf13d044598af20edb549b03e7a/stdout.log` (`331eed6f566f9aecbdd3a8dac0d8da0bc631481c8d779fcfd5d40be4f688cbcf`); cancelled v3 runs `job_4c034c3e50734cb1a63bad5a269b7286/status.json` (`8d8c252bbb9096b43d2edac987aa851fc316c47006c19fa8207b4cbdc8bcbcf0`), `job_1bbba52740e6495694ba5dd3e24e3f7f/status.json` (`a109bc3699ba24d2b3319b736900932dd6cb83505382eb6823d73fbfe538aa0f`), `job_d409a7cfb2d542638a4f01f92c4d66a1/status.json` (`eb2ae1f05a1c1b1ca1303a28594eb076fd38fbb1ff366ec47c6b9e7e6537bf2e`), `job_e05b174ffba74c8d8f61605aaca0e6f2/status.json` (`67244395bb6dc51dd83a44935a848ed6820543a691b30d9462217aabf67b0618`); rejected IRC jobs `job_9c63c1c080154e98a4be5be6a451c65b/status.json` (`727d4e62b9e563a0f250bdab5a2e7623de28b191b64429279b407e77d10416c8`), `job_0b9cc7cc911f4a9cafd432019eae0cb6/status.json` (`22fbcedd158728f029d56a59e4d5f3aea6e9d97650b49fec7231e064d88eb8cb`); discarded NEB and rsprfo runs `job_abd113de575f48ecb593ae48bb53a0ad/status.json` (`7030112bd08058100ac3f01ffb58d653800cdaca0b82f93e9108ffa92c89d114`), `job_9c8f17e2264f49e3aa0596702f615826/status.json` (`d643d7ea4659fc689d35d9e58f76170a55aeef161bebed1bf4bd84be8e676794`), `job_07ac64eeb9274a1383ebdec317d90bea/status.json` (`5b462ed0088f9f712e7e98009562348d1a4796ca19e4fb17bc26d84e6f15d332`).
