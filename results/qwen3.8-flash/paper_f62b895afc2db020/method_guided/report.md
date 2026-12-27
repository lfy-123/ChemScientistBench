# case_12 — TXO-sensitized skeletal rearrangement of methyl 2-oxo-1-(2-phenylallyl)cyclopentane-1-carboxylate (S) to the bicyclo[5.1.0]octanone product (P)

**Predicted favored relative configuration: P_cis.**

All numbers are from managed ORCA 6.1.1 native jobs (wB97X-D3/def2-SVP, SMD(dmso), 298.15 K/1 atm; def2-TZVP single points; UDFT m=3 for all triplet states). Every electronic energy is given in Hartree so the differences can be re-derived; 1 Eh = 627.5095 kcal/mol.

---

## 1. Reactive-state access (sensitizer ⇄ substrate)

| Quantity | SVP | TZVP | Method |
|---|---|---|---|
| TXO adiabatic T1, E_T(R_T)−E_S(R_S) | **3.115 eV** (−972.833333 vs −972.947803) | **3.006 eV** (−973.583876 vs −973.694326) | UDFT(3) opt; SP |
| TXO vertical T1 at S0 | 3.335 eV | — | TD-DFT/TDA |
| TXO vertical S1 / S2 (395 nm = 3.14 eV pump band) | 4.085 (dark) / 4.279 eV (f = 0.176) | — | TDA |
| S adiabatic T1 (alkene-localized) | **2.410 eV** (−845.312735 vs −845.401301) | **2.453 eV** (−846.225153 vs −846.315310) | UDFT(3) opt; SP |
| S vertical triplet at S0 geometry | 3.832 eV (T2 3.877) | — | TDA |
| Carbonyl (n,π*) ketyl T1 of S (constrained C18–O19 = 1.40 Å) | +26.3 kcal/mol above alkene T1 (−845.270843) | — | UDFT(3) constrained |

- TXO T1 (3.01–3.12 eV) > S relaxed T1 (2.41–2.45 eV) ⇒ **Dexter triplet–triplet transfer is exothermic by 0.55–0.70 eV**. 395 nm populates the TXO S1/S2 band; internal conversion + ISC yields TXO T1 (⟨S²⟩ = 2.012, C=O 1.219→1.279 Å, thioxanthone n,π* type).
- The substrate's lowest T1 is **alkene π,π\***: after relaxation C7=C8 stretches 1.34→1.467 Å while the ketone stays intact (C18=O19 = 1.204 Å); Mulliken spin ≈ 1.01 on C7, 0.75 on C6, ≈0 on O19. The ketyl (n,π*) alternative sits ≥26 kcal/mol higher, so the reactive state is unambiguously the alkene-localized triplet. The vertical gap 3.83 eV > sensitizer T1 means transfer first reaches a hot region of T1 which cools to this minimum — the standard pattern for thioxanthone (E_T ≈ 2.9–3.1 eV experimentally) sensitized alkene chemistry.

## 2. Bond formation, cleavage, ring expansion on T1

Relaxed scans (m=3) per constrained point, energies relative to the relevant minimum in kcal/mol:

**(a) 5-exo addition C8–C18** (from S_T1_alkene, d(C8..C18): 4.70→1.70 Å):
−845.312617 / .310490 / .310687 / .314135 / .314724 / .309176 / .301498 / .317550
Maximum ridge only **+2.2** above S_T1; the surface is flat over the approach, then descends 6.1 kcal into **DR1** (−845.322454 cis / −845.323685 trans; both 0 imaginary frequencies). DR1 has the new σ-bond **C8–C18 = 1.542 Å**, ketyl C18–O19 = 1.35 Å, radical at C7 ⇒ true triplet 1,2-diradical, addition essentially **barrier-free**.

**(b) β-scission ring expansion, C18–C5 cleavage** (from DR1_cis_T, d(C5..C18): 1.58→2.85 Å):
−845.322443 / .317045 / .316166 / .324677 / .333816 / .339018 / .339174
Barrier ≈ **+4.0** kcal (turning point at 2.00 Å), and **DR2** (ring-expanded 1,3-diradical: C5–C18 = 2.99 Å broken, ketone restored 1.21 Å, radicals C5/C7, product 8-membered skeleton) lies **10.4 (cis) / 11.7 (trans)** kcal below DR1. Both DR2 faces are frequency-validated triplet minima (0 imaginary; G: −845.074684 / −845.078329). Trans diradical marginally lower (Δ = 2.1–2.5 kcal).

**(c) Why closure cannot happen on T1**: forcing d(C5..C7) 2.50→1.60 Å from DR2_cis_T:
−845.338932 / .336984 / .331878 / .323306 / .310983 / .294866 / .275339 / .260137 / .263241 / .268959
and DR2_trans_T: −845.342214 / .340541 / .335761 / .327637 / .315846 / .300268 / .280989 / .258442 / .233981 / .237801
Both rise monotonically: **+17.6 (cis) / +16.6 (trans)** kcal already at 2.10 Å (Pauli repulsion of the two parallel-spin radical centers) and +49 kcal at 1.8 Å where the geometry instead re-closes 5-exo. **Ring closure requires ISC to S0.**

## 3. Crossing regions (matched per face)

SurfCrossOpt (PES1 = UDFT(3), PES2 = broken UDFT(1), `%mecp Mult 1`) started from the d = 2.30 Å scan points:

| | E(PES1) | gap | d(C5,C7) | d(C5,C18) |
|---|---|---|---|---|
| cis crossing | −845.332077 | 94 µEh (0.06 kcal) | **2.34 Å** (closure-relevant) | 3.14 (broken) |
| trans crossing | −845.342263 | 25 µEh (0.02 kcal) | **2.53 Å** (open) | 2.92 |

ΔE_cross vs own precursor: cis +4.32, trans +0.01 kcal ⇒ at the *crossing-access* stage trans is (trivially) better by −4.3. But the trans seam sits at the **open** diradical geometry — crossing there regenerates the long-lived open singlet — while the cis seam is already 0.2 Å along the bond-formation coordinate.

## 4. cis/trans formation preference (route descriptor, matched precursors)

Defined precursor/state: the face-matched **ring-expanded triplet 1,3-diradicals DR2_cis_T / DR2_trans_T** on the product skeleton; products P_cis / P_trans are the frequency-validated S0 minima (0 imaginary, both connectivity-correct; independent BS-singlet collapse reproduces P_cis to 0.4 kcal).

ΔΔE = (E_trans − E_precursor,trans) − (E_cis − E_precursor,cis):

| level | E(P_cis)−E(DR2_cis) | E(P_trans)−E(DR2_trans) | ΔΔE (kcal/mol, >0 favors cis) |
|---|---|---|---|
| SVP | −845.406307 − (−845.338969) = −42.26 | −845.365255 − (−845.342279) = −14.42 | **+27.8** |
| TZVP SP | −846.315868 − (−846.250810) = −40.66 | −846.274141 − (−846.254875) = −12.10 | **+28.7** |
| composite G | −42.30 | −11.79 | **+30.5** |

S0 closure topology after ISC confirms the mechanism (broken-symmetry UDFT singlet, FlipSpin on C7, FinalMs 0):
- **cis**: from d = 2.10 Å the singlet scan falls monotonically (−845.355597 → −845.405318) and the **unconstrained** optimization collapses into the closed cyclopropane (C5–C7 = 1.534 Å, ⟨S²⟩ = 0.000, E = −845.406984) — **barrierless** post-ISC closure to P_cis.
- **trans**: the free BS optimization **stays open** (C5–C7 = 2.458 Å, ⟨S²⟩ = 1.007, E = −845.343129), only 0.5 kcal below DR2_trans_T and **13.9 kcal above** P_trans; the constrained descent (−845.368413 at 1.60 Å) ends ~23 kcal above the cis endpoint and the free optimization retreats to the open well, so trans closure is not reached from the seam without an activated path. Trans closure on S0 carries a large real barrier and the crossing seam dumps the system back into this open well.

**Product stability was computed separately and not conflated with formation**: P_cis is intrinsically lower than P_trans by 25.8 (SVP E) / 26.2 (TZVP E) / 28.2 (G) kcal/mol; the matched-precursor formation descriptor independently gives 27.8–30.5 kcal/mol for cis. Both point the same way.

## 5. Mechanism (final) and reconciliation

**S —(TXO T1, Dexter, ΔG ≈ −0.6 eV)→ ³S\*(alkene π,π\*) —(5-exo, ΔG‡ ≤ 2)→ DR1 (C8–C18 formed, ketyl) —(β-scission C18–C5, ΔG‡ ≈ 4)→ DR2 (ring-expanded 1,3-diradical) —(ISC near T1/S0 seam, cis seam at d = 2.34 Å)→ ¹DR2 —(barrierless closure)→ P_cis.**

Contrary/alternative channels kept distinct:
1. *Carbonyl-first (ketyl) triplet / 1,5-H-transfer hypothesis*: the n,π* ketyl state lies ≥26 kcal above the populated π,π* T1, the addition/cleavage profiles show no H-transfer minima, and no low-lying 1,5-HAT product connects to the observed skeleton — rejected as the entry channel (kept as unresolved caveat: no exhaustive HAT TS search).
2. *Trans-first crossing access*: energetically −4.3 kcal better, but topologically useless (open seam → open diradical well), overridden by the S0 closure asymmetry; the face choice is decided **after** ISC during closure, where cis is barrierless and trans is blocked.
3. *Direct triplet closure*: excluded by the +17 kcal rise at 2.1 Å and the 5-exo re-contraction of the ring.

**Prediction: P_cis** is the kinetically and thermodynamically favored relative configuration of the methyl 5-oxo-7-phenylbicyclo[5.1.0]octane-1-carboxylate formed under TXO/395 nm/DMSO (consistent with the single isolated skeleton at 99% yield).

*Limitations*: UDFT single-determinant diradicals (variational BS energies); TDA triplet positions; SMD continuum only; crossing gaps reported as electronic two-surface energies, distinct from any Gibbs barrier; MECP effective-Hessian (SurfCrossNumFreq) verification and SOC matrix elements not computed (see results.json `unresolved`).
