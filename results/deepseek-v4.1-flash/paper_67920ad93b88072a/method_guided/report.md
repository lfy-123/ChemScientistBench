# How N-phenylbenzamidine and benzil build the tetraphenyl imidazolone with BF3·OEt2

## 1. Direct answer

**The reaction.** N-phenylbenzamidine (Ph–C(=NH)–NH–Ph) and benzil (PhCO·COPh) condense in a 1:1 ratio to
the 4,5,5-triphenyl-2-phenyl-imidazol-3-one skeleton with loss of water. The balanced organic equation is

```
C13H12N2 (amidine) + C14H10O2 (benzil)  ->  C27H20N2O (product) + H2O
C: 13+14 = 27   H: 12+10 = 20+2   N: 2 = 2   O: 2 = 1+1
```

With the Lewis acid included as the declared inventory (BF3 delivered as its etherate, and ending as the
water adduct because the departing hydroxide takes the boron):

```
C13H12N2 + C14H10O2 + C4H10OBF3 (BF3·OEt2)  ->  C27H20N2O + H2OBF3 (BF3·H2O) + C4H10O (OEt2)
```

**What controls the outcome.**

* **The connectivity is decided kinetically, not thermodynamically.** The observed and alternative
  imidazolones are almost isoenergetic: on the common catalysed reference the observed endpoint
  (product + BF3·H2O + OEt2) is **−14.02 kcal/mol** and the alternative endpoint **−13.66 kcal/mol**
  at 298.15 K, a difference of only **0.36 kcal/mol**. The discrimination instead comes from the two
  contact ion pairs that precede the aryl migration, which differ by **15.0 kcal/mol**, and from the
  migration step itself, where the observed path has a converged saddle with a local Gibbs barrier of
  **22.4 kcal/mol** (298 K) and the two migration maxima on the common reference differ by
  **9.9 kcal/mol** (rate ratio ≈ 2.5 × 10⁻⁶ at 388 K in favour of the observed connectivity).
* **The two amidine nitrogens are strongly inequivalent toward BF3.** Free BF3 binds the imine N1 with
  ΔG°₂₉₈ = **−15.8 kcal/mol** (B–N = 1.60 Å) but has *no* net affinity for the amine N3: the optimised
  "N3 adduct" expels BF3 (B···N = 4.54 Å) and lies **+7.4 kcal/mol** above the separated partners. BF3,
  not the amidine, is what activates a nitrogen.
* **BF3 acts twice.** It activates a benzil carbonyl toward the first C–N bond (BF3-on-oxygen route
  +16.6 kcal/mol versus +37.8 kcal/mol if BF3 sits on the imine nitrogen), and it turns hydroxide into
  a borate leaving group: the same C16–O17 cleavage costs **19.9 kcal/mol** without BF3 but only
  **0.3 kcal/mol** with BF3 on that oxygen (electronic scan maxima), and the resulting contact ion pair
  sits at **−1.8 kcal/mol** on the catalysed reference.
* **The diol stereochemistry does not select the product.** cis- and trans-1,2-diols are both
  downhill from the open adduct and differ by only **1.8 kcal/mol**. Both are viable; the cis isomer is
  the one whose migrating phenyl is antiperiplanar to the departing hydroxide (dihedral 152.5° vs
  −29.0°).
* **The highest relative-energy region on the common reference is not a barrier.** It is the open
  amino-alcohol BF3 adduct A2_BF3 at **+22.1 kcal/mol** (298 K, Gibbs), and A2_BF3 is a *minimum*: the
  saddle that forms it was not characterised (see limitations). Within the part of the path that was
  characterised with genuine stationary points, the highest point is the converged migration saddle
  TS_mig at **+20.6 kcal/mol** on the same Gibbs reference, which is **22.4 kcal/mol above its own
  preceding minimum** A4pair — the local barrier, reported separately from the reference energy. The
  highest points anywhere on the reference are the separated-ion limits (+28.0 and +38.9 kcal/mol),
  which are off the productive path.

**Units.** All free energies are B97-3c/CPCM(toluene) Gibbs energies in kcal/mol; 1 Eh = 627.509474063
kcal/mol = 2625.499638 kJ/mol. Standard state: ideal gas, 1 atm, quasi-RRHO. Temperatures: 298.15 K and
388.15 K (the 115 °C bath, used explicitly as a thermal-correction temperature — it is *not* assumed to
be the molecular temperature).

**Scale arithmetic.** Product M = 388.47 g/mol; 0.3 mmol × 0.64 = 0.192 mmol = **74.6 mg** of product at
the reported 64 % yield.

## 2. What was actually run

All calculations ran as managed jobs (native ORCA or managed Python analysis). Software and method:

| item | value |
|---|---|
| program | ORCA 6.1.1 |
| electronic structure | B97-3c (GGA + def2-mTZVP + D3), CPCM(toluene), TightOpt / TightSCF / DefGrid3 |
| frequencies | analytic (`AnFreq`), quasi-RRHO, 298.15 K and 388.15 K, 1 atm |
| saddle searches | `OptTS` with `Calc_Hess true`, MaxIter 200–250, Trust 0.08–0.10 |
| scans | `%geom Scan` over the stated atom pair, 9–10 points, MaxIter 150 |
| structure building | RDKit ETKDGv3 (12 attempts) + MMFF94s; stereoisomer enumeration for the diols |
| analysis | managed Python jobs (numpy) reading archived ORCA logs |

Sequence of actions:

1. Built one atom-mapped 3D inventory for 32 species, with maps preserved across every species:
   N1 = imine N (map 1), C2 = amidine C (2), N3 = amine N (3); benzil C=O pairs 16/17 and 24/25;
   ipso carbons 18 (phenyl on C16) and 26 (phenyl on C24, the migrating ring); B 32, F 33–35,
   ether O 36, water O 41, DMAP 52/54, BHT O 61, and the two original N–H protons as 101 and 103.
2. Optimised + frequency-analysed every minimum (32 minima) at B97-3c/CPCM(toluene); with the saddle
   TS_mig the final table holds 33 records.
3. Audited every optimised structure by distance-based covalent connectivity, which caught three
   bad structures (see §3).
4. Ran 10 relaxed scans over the four mechanistic coordinates (first C–N bond, ring closure,
   C–O departure at both oxygens, aryl migration for both rings), each with and without BF3 where
   the comparison is meaningful.
5. Attempted nine OptTS searches from hand-built guesses (failed, retained), then re-ran the migration
   saddle from the converged geometry at the scan maximum — this converged (TS_mig).
6. Built a balanced stoichiometric ledger on two references and derived all reported numbers
   (Eyring estimates, reference placement of every scan maximum, route discrimination) in a managed
   analysis job.

## 3. Important intermediate results

**3.1 Three structures were not what they claimed to be.** The connectivity audit compares all
heavy–heavy contacts shorter than 1.25 (r_cov(i) + r_cov(j)) with the intended graph. 21 of 23 audited
structures match exactly. The exceptions:

* the first `BF3·OEt2` optimisation **fragmented**: BF3 migrated onto an ethyl carbon and one F onto
  oxygen (C–B 1.55 Å, C–F 1.43 Å), leaving an energy 41 kcal/mol too high. It was discarded and
  rebuilt with B placed on the oxygen lone-pair bisector (B–O = 1.63 Å); only the rebuilt value enters
  the ledger.
* `amidine_N3_BF3` optimised to a **non-bonded** complex (B···N = 4.54 Å) and `BHT_BF3` likewise
  (B···O = 2.84 Å). Both are therefore reported as *upper bounds* for BF3 affinity.

**3.2 BF3 donor ordering (ΔG°₂₉₈ of host + BF3 → adduct, kcal/mol).**

| donor | ΔG°₂₉₈ | comment |
|---|---|---|
| DMAP (pyridine N) | −17.1 | strongest acceptor found |
| amidine N1 (imine) | −15.8 | B–N 1.60 Å |
| A2alt O_b | −13.1 | |
| diethyl ether | −0.2 | reference complex |
| water | −0.4 | poor acceptor |
| benzil carbonyl O | +5.3 | weak |
| amidine N3 (amine) | +7.4 | non-bonded, upper bound |
| BHT phenol O | +8.5 | non-bonded, upper bound |

**3.3 First C–N addition.** Expressing the same product from different precursors removes the
BF3-placement ambiguity:

| route | ΔG°₂₉₈ (kcal/mol) |
|---|---|
| BF3 on carbonyl O, then amidine attacks | **+16.6** |
| no BF3 | +18.0 |
| BF3 on imine N1, then benzil attacks | +37.8 |
| BF3 on O_b, then amine N attacks | −6.4 (upper bound; uses the non-bonded N3 complex) |

The open adducts themselves are endergonic on the catalysed reference (A2_BF3 +22.1, A2alt_BF3 +1.1),
so the *first addition product* is not a thermodynamic sink — but the amine-N-first adduct is the more
stable of the two open adducts, which is why both branches had to be carried forward.

**3.4 Diols.** cis (O17–C16–C24–O25 = +26.5°) is 1.8 kcal/mol below trans (−153.9°). Ring closure is
−7.0 (cis) and −5.2 (trans) kcal/mol from A2_BF3. The amine-N-first diol A3alt has the *same*
connectivity as A3cis and is isoenergetic with it (+9.88 vs +9.84 kcal/mol on the L1 reference),
which is why the two nitrogen branches converge on the same diol.

**3.5 Departure.** Electronic scan maxima above the respective minima:

| bond broken | with BF3 | without BF3 |
|---|---|---|
| C16–O17 (O17 on BF3) | **+0.3** (then −13.4 at 3.1 Å) | **+19.9** (still +4.0 at 3.1 Å) |
| C24–O25 (O25 on BF3) | +9.8 | not computed |

Contact ion pair A4pair ([A4cat]⁺[BF3OH]⁻, O17 departed) = −1.8 kcal/mol on the catalysed reference;
the alternative pair (O25 departed) = +13.2; full separation of either costs about +30 kcal/mol.

**3.6 The one true saddle.** TS_mig (aryl migration, observed connectivity) converged with a single
imaginary mode at **−411.5 cm⁻¹**; it was started from the converged scan geometry at C16···C26 =
1.834 Å and relaxed to a slightly looser bridge (C16···C26 = 2.077 Å, C24···C26 = 1.927 Å).
G₂₉₈ = −1625.560527 Eh. Local barrier from A4pair: **22.37 kcal/mol** (298 K) /
**22.41 kcal/mol** (388 K); electronic barrier 24.25 kcal/mol. Eyring: k(388 K) = 1.95 s⁻¹
(t½ = 0.36 s), k(298 K) = 2.5 × 10⁻⁴ s⁻¹.

*Convention note.* For this step three numbers coexist and must not be mixed: the local Gibbs barrier
is 22.37 kcal/mol, the local electronic barrier is 24.25 kcal/mol, and the observed relaxed-scan
maximum is 27.46 kcal/mol local (electronic). The scan maximum is therefore 3.2 kcal/mol *above* the
true electronic saddle, which is the expected behaviour of an upper bound. Correspondingly TS_mig sits
at +20.56 kcal/mol on the common reference in **Gibbs** terms but only +5.84 kcal/mol in **electronic**
terms; the 9.9 kcal/mol discrimination quoted below is an electronic-vs-electronic comparison between
two scan maxima and must not be subtracted from the Gibbs value of TS_mig.

**3.7 Additive controls.** DMAP binds BF3 more strongly than the substrate (−17.1 vs −15.8), so 7 mol %
DMAP can sequester much of the 5 mol % BF3 — consistent with the drop to 30 %. BHT is a poor acceptor
(+8.5, non-bonded) and leaves the yield at 62 %. Water is only a −0.4 kcal/mol acceptor, so 4 Å sieves
cannot be acting by freeing BF3; removing water more plausibly suppresses hydrolytic side reactions,
consistent with 70 %. The zero yield without BF3 is reproduced by the 19.9 kcal/mol cost of the
uncatalysed C–O cleavage.

## 4. Output files

| path | content |
|---|---|
| `report/results.json` | structured submission (hypotheses, investigations, evidence, conclusions, limitations, reproducibility) |
| `report/report.md` | this document |
| `outputs/artifacts/ledger_final.json` | balanced Gibbs/electronic ledger (L1 and L2), elementary steps, TS, scan maxima, BF3 affinities |
| `outputs/artifacts/scan_analysis_final.json` | per-step scan energies for all 10 scans |
| `outputs/artifacts/energies_final.json` | 33-species minima table (E, G₂₉₈, G₃₈₈, imaginary modes) |
| `outputs/artifacts/derived.json` | stoichiometry, Eyring, common-reference placement, route discrimination, BF3-route comparison |
| `outputs/artifacts/descriptors.json` | dihedrals, proton hosts, key bond lengths per species |
| `outputs/artifacts/covalent_audit.json` | connectivity audit of every optimised structure |
| `outputs/artifacts/structure_manifest.json` | atom maps and H-parent bookkeeping for all species |
| `code/` | all generators and analysers (`build_species.py`, `gen_inputs.py`, `gen_ts.py`, `gen_scan2.py`, `analyze_scan.py`, `cov_audit.py`, `descriptors.py`, `ledger4.py`, `derived.py`, `merge_energies.py`, `merge_ts.py`), input decks, and archived geometries/logs |
| `outputs/execution_jobs/<job_id>/` | every managed ORCA and analysis job with its stdout, inputs and status |

## 5. Stoichiometric expressions and reaction-energy arithmetic

**Organic balance.** `C13H12N2 + C14H10O2 → C27H20N2O + H2O`; element check C 27 = 27, H 22 = 20 + 2,
N 2 = 2, O 2 = 1 + 1.

**Catalysed balance.** `C13H12N2 + C14H10O2 + C4H10OBF3 → C27H20N2O + H2OBF3 + C4H10O`;
C 31 = 27 + 4, H 32 = 20 + 2 + 10, N 2 = 2, O 4 = 1 + 1 + 1 + 1, B 1 = 1, F 3 = 3.

**Reference L1** = 1 amidine + 1 benzil, G₂₉₈ = −1301.12196711 Eh.
Product endpoint on L1 = prod + H₂O: **ΔG₂₉₈ = −13.74 kcal/mol**, ΔG₃₈₈ = −12.02.

**Reference L2** = 1 amidine + 1 benzil + 1 BF3·OEt2, G₂₉₈ = −1859.04361950 Eh,
G₃₈₈ = −1859.09086555 Eh.
Product endpoint on L2 = prod + BF3·H₂O + OEt2: **ΔG₂₉₈ = −14.02 kcal/mol**, ΔG₃₈₈ = −13.27.

Worked arithmetic for the L2 endpoint at 298.15 K (Gibbs energies, not electronic energies):

```
G298(prod)     = -1224.74340052 Eh
G298(BF3.H2O)  =  -400.87222134 Eh
G298(OEt2)     =  -233.45033476 Eh
endpoint sum   = -1859.06595662 Eh

G298(amidine)  =  -611.64286998 Eh
G298(benzil)   =  -689.47909713 Eh
G298(BF3.OEt2) =  -557.92165239 Eh
reference sum  = -1859.04361950 Eh

ΔG298 = (-1859.06595662) - (-1859.04361950) = -0.02233712 Eh
      = -0.02233712 x 627.509474063 = -14.02 kcal/mol   (matches ledger_final.json)
```

The same vector at 388.15 K gives −0.02115343 Eh = −13.27 kcal/mol. The corresponding *uncatalysed*
vector (prod + H₂O − amidine − benzil) gives −0.02188887 Eh = −13.74 kcal/mol.

Note that the electronic-energy analogues of these sums (E_elec instead of G) are 10–15 kcal/mol more
negative; the two must not be mixed. `code/ledger4.py` reads only the `G` fields for these entries and
uses `E_elec` only for the scan maxima, which are labelled as electronic.

**Local barrier arithmetic.**

```
ΔG‡(298 K) = G(TS_mig) - G(A4pair) = (-1625.56052699) - (-1625.59617535) = +0.03564836 Eh
           = 0.03564836 x 627.509474063 = +22.37 kcal/mol
ΔG‡(388 K) = (-1625.58743073) - (-1625.62314324) = +0.03571251 Eh = +22.41 kcal/mol
```

**Scan-maximum placement on L2** (electronic energies, with the released OEt2 added to the scan start so
that the stoichiometry matches the reference):

```
E_max_on_L2 = (E(scan max) + E(OEt2) - E(amidine) - E(benzil) - E(BF3.OEt2)) x 627.509474063
```
giving +9.05 kcal/mol for the observed migration and +19.00 kcal/mol for the alternative; the
difference, −9.94 kcal/mol, is the discrimination quoted in §1.

## 6. What is not established

* Only the aryl migration is a genuine saddle. Nine other OptTS searches did not converge and are kept
  as failures (`report/results.json`, investigation I11).
* All other kinetic numbers are relaxed-scan maxima on the *electronic* surface, without ZPE or thermal
  correction, and are upper bounds.
* The N1–C16 scan with BF3 stopped at 5 of 10 points (ORCA PROPERTIES module failed to read a SHARK
  input file); its maximum is therefore an incomplete profile.
* Amidine-N3 and BHT BF3 affinities are upper bounds (non-bonded complexes), and the discarded
  fragmented BF3·OEt2 geometry explains why the rebuilt complex matters.
* Thermochemistry is 1 atm ideal gas with quasi-RRHO, a single conformer per species, and no explicit
  solvent; association free energies carry the full translational penalty (~+1.9 kcal/mol per lost
  particle at 1 M).
* No yield, branch fraction or turnover cycle is predicted.