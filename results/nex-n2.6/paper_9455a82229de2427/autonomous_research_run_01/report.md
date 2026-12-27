# Formation of the C5H7NSi silicon–nitrogen ring from SiN + isoprene

## Answer (bottom line)

**Yes.** The target six-membered silicon–nitrogen ring (C5H7NSi, neutral singlet) is reachable from
SiN + isoprene through the observed atomic-H-loss channel. The supporting mechanism is a connected
four-stage route:

1. **Entrance (barrierless).** The Si end of the SiN radical adds to the isoprene C1 π bond → adduct **im1a**.
2. **Ring closure.** N–C5 bond formation through **ts_cyclization** → six-membered ring **im2**.
3. **Internal H transfer.** A C5 hydrogen migrates to nitrogen through **ts_hat** → **im3x** (N–H formed).
4. **H loss (exit).** C1–H bond homolysis through **ts_exit_x** → **target ring + H·**.

The 0 K reaction energy of this channel is **−154.0 kJ/mol at DLPNO-CCSD(T)/def2-TZVP+AutoAux**
(on PBE0-D3BJ/def2-TZVP geometries with PBE0-D3BJ harmonic ZPE), which lies inside the observed
**−162 ± 27 kJ/mol** window. The PBE0-D3BJ value alone is −210.4 kJ/mol (overbound, as expected for a
hybrid-GGA + D3 description of a radical association). On the common separated-reactant E0 reference the
highest saddle is **ts_cyclization at +12.7 kJ/mol**, so at the supplied **25 kJ/mol** collision energy the
whole path is energetically accessible.

---

## Scientific question

Can the specified silicon–nitrogen ring target be formed from SiN and isoprene through the observed
atomic-H-loss channel, and what molecular mechanism supports that formation under the supplied collision
conditions?

## Models and methods

| Model | Formula | Mult. | Role |
|---|---|---|---|
| `m_sin` | NSi | 2 | SiN radical reactant (Si-end / N-end diatomic) |
| `m_isoprene` | C5H8 | 1 | isoprene reactant (C1=C2–C3(Me)–C4=C5) |
| `m_h` | H | 2 | departing atomic hydrogen of the H-loss channel |
| `m_target` | C5H7NSi | 1 | target six-membered ring (singlet) |
| `m_im1a`, `m_im1b` | C5H8NSi | 2 | entrance π-adducts (Si–C1, and competing regiochemistry) |
| `m_im2` | C5H8NSi | 2 | ring-closed intermediate after N–C5 closure |
| `m_im3x` | C5H8NSi | 2 | N–H intermediate (productive precursor to H loss) |
| `m_im3y` | C5H8NSi | 2 | competing N–H isomer (N–H from C1) |
| `m_ts_cyclization`, `m_ts_hat`, `m_ts_exit_x` | C5H8NSi | 2 | the three transition states |

Atom mapping onto the task labels for the target: N1←N, Si2←Si, C3←isoprene C1, C4←isoprene C2,
C5←isoprene C4, C6←isoprene C5, C7←isoprene C3 (methyl). All optimized geometries are in
`outputs/geometries/geom_*.xyz`.

**Levels of theory.** Geometries, harmonic ZPE, the entrance relaxed scan and all IRCs:
`UKS PBE0-D3BJ/def2-TZVP RIJCOSX def2/J TightSCF` (ORCA 6.1.1), with `OptTS` + `InHess XTB2` for
transition states. Final energetics: `DLPNO-CCSD(T)/def2-TZVP` single points with the **AutoAux**
auxiliary basis and `TightSCF`, on the PBE0-D3BJ geometries. E0 = electronic energy + **unscaled**
harmonic ZPE.

*Method note.* The first two auxiliary-basis choices for the correlated step were rejected by ORCA 6.1.1
(`def2/C` is not a recognized simple keyword; `def2/J` is not valid for correlated methods). All eleven
DLPNO-CCSD(T) single points were rerun with **AutoAux** and converged normally; the rejected attempts are
retained as failed starts in the execution record.

**Reference.** Every energy below is an E0 value on the **common separated-reactant zero**:
E0 = 0 for optimized SiN (doublet) + optimized isoprene (singlet). Reference magnitudes:
E0(ref) = −538.981379858 Eh (PBE0-D3BJ) and −538.400258892 Eh (DLPNO-CCSD(T) electronics + PBE0 ZPE).
For channel quantities the departing H is added explicitly as a free fragment
(E = −0.501037716 Eh at PBE0/def2-TZVP; exactly −0.5 Eh at CCSD(T) for a one-electron system).

## Energetic profile (0 K E0, kJ/mol relative to separated SiN + isoprene)

| Species | PBE0-D3BJ | DLPNO-CCSD(T) | imaginary modes |
|---|---|---|---|
| im1a (Si–C1 adduct) | −56.1 | **−9.8** | 0 |
| im1b (competing adduct) | −53.1 | −12.0 | 0 |
| im2 (ring closed) | −230.9 | **−167.1** | 0 |
| im3y (N–H from C1) | −331.2 | −265.4 | 0 |
| im3x (N–H, productive) | −359.9 | **−285.9** | 0 |
| ts_cyclization | −46.8 | **+12.7** | 1 (−524.09 cm⁻¹) |
| ts_hat | −111.9 | **−35.2** | 1 (−1645.77 cm⁻¹) |
| ts_exit_x | −275.7 | **−192.1** | 1 (−975.68 cm⁻¹) |

All eight intermediates are true minima (zero imaginary modes); all three transition states are genuine
first-order saddle points (exactly one imaginary mode each). Spin contamination is small:
⟨S²⟩ = 0.764–0.847 for the doublets against the ideal 0.75 (largest for ts_cyclization, 0.847).

**Local saddle heights** (DLPNO, above the preceding minimum):

| Step | Barrier |
|---|---|
| N–C5 ring closure (im1a → ts_cyclization) | **+22.5 kJ/mol** |
| C5→N H transfer (im2 → ts_hat) | **+131.9 kJ/mol** |
| C1–H homolysis (im3x → ts_exit_x) | **+93.8 kJ/mol** |

These local heights are large, but on the **common separated-reactant reference** every saddle sits at or
below **+12.7 kJ/mol** because the preceding intermediates are already very deep. The ring-closure step is
the only one whose saddle lies above the reactant asymptote, and it is therefore the rate-controlling saddle.

## Mechanism and native path evidence

**Entrance — barrierless Si–C1 association.** A relaxed scan of the Si–C1 distance (1.90 → 4.20 Å, 12
points) is monotonically attractive with no maximum above the separated reactants; its minimum lies at
**2.109 Å**. The fully relaxed adduct im1a (Si–C1 bonded, N distal) is −9.8 kJ/mol at DLPNO-CCSD(T).
A competing adduct im1b is essentially degenerate (−12.0 kJ/mol).

**Ring closure.** The IRC from ts_cyclization was integrated in both directions. Forward, the N–C5
distance contracts 2.069 → **1.410 Å** (six-membered ring im2 formed, Si–C1 retained at ≈1.96 Å).
Backward, N–C5 lengthens 2.257 → **3.163 Å**, recovering the open Si–C1 adduct. Connectivity:
**im1a ⇌ ts_cyclization ⇌ im2**.

**C5→N hydrogen transfer.** At ts_hat the transferring hydrogen sits between the two centres —
**1.225 Å from C5 and 1.366 Å from N** — the signature of a hydrogen-transfer saddle. The forward IRC
branch ends with the H on C5 (C5–H 1.105 Å, N–H 2.036 Å) = im2; the backward branch ends with the H on
nitrogen (**N–H 1.009 Å**, C5–H 2.004 Å) = im3x. Connectivity: **im2 ⇌ ts_hat ⇌ im3x**.

**H loss (exit).** At ts_exit_x the N–H bond is already formed (1.007 Å) and the departing C1 hydrogen is
elongated (1.449–1.758 Å). The backward IRC branch returns to C1–H = **1.108 Å** (im3x); the forward
branch detaches it to **2.739 Å**, i.e. a free H atom plus the target ring. Connectivity:
**im3x ⇌ ts_exit_x ⇌ target + H·**.

### Hydrogen bookkeeping (every H accounted for)

Isoprene carries 8 H; the target carries 7, and one H leaves as the observed free atom.

| Hydrogen | Fate |
|---|---|
| one H of isoprene **C5** (the CH2 that bonds to N) | transferred internally to N → the **product N–H** |
| one H of isoprene **C1** (the CH2 that bonds to Si) | departs through ts_exit_x as the **free H·** |
| methyl C3 (3 H), remaining C1–H, C4–H, C5–H | retained in the ring |

Total: 6 retained on carbons + 1 on nitrogen = 7 H in the target, + 1 free H = 8. ✔
This correspondence was verified geometrically with a dedicated per-hydrogen diagnostic at every IRC
endpoint (`art_h_bookkeeping`), which is also what corrected the atom-index assignment used in the first
pass of the analysis (the transferring hydrogen is index 10 in the ts_hat geometry, not index 7).

## Comparison with the observed channel energy

The observed quantity (−162 ± 27 kJ/mol) is defined as collision energy minus maximum product
translational energy.

| Level | E0(target + H) − E0(SiN + isoprene) |
|---|---|
| PBE0-D3BJ/def2-TZVP (electronic + ZPE) | −210.4 kJ/mol |
| **DLPNO-CCSD(T)/def2-TZVP+AutoAux** (electronics + PBE0 ZPE) | **−154.0 kJ/mol** |
| Observed | −162 ± 27 kJ/mol |

Arithmetic for the reported value (DLPNO): E0(target) = −538.070924209 + 0.11201026 = −537.958913949 Eh;
adding the free H (−0.5 Eh) and subtracting the reference (−538.400258892 Eh) gives −0.058655057 Eh, i.e.
**−154.0 kJ/mol** — inside the observed 1σ window (−189 to −135 kJ/mol). The PBE0-D3BJ value
(−210.4 kJ/mol) overshoots by ≈48 kJ/mol, so the coupled-cluster result is the appropriate comparison and
supports the assigned H-loss channel.

## Accessibility at the supplied collision energy (25 kJ/mol)

On the common separated-reactant E0 reference no transition state rises above **+12.7 kJ/mol**
(ts_cyclization); ts_hat (−35.2) and ts_exit_x (−192.1) are below the reactant asymptote. The 25 kJ/mol
collision energy therefore covers the only saddle that sits above the reactants. This is an energetic
statement: it assumes the collision energy can be channelled into the reaction coordinate, which a full
dynamics/kinetic treatment would have to confirm.

## Validation summary

- **Stationary-point character.** 0 imaginary modes for all minima, exactly 1 for each of the three TSs.
- **Connectivity.** Two-direction IRCs from all three TSs reach the intended minima; per-hydrogen
  diagnostics confirm the atom correspondence at every endpoint.
- **Common reference.** All heights share the separated SiN + isoprene zero, with the departing H explicit.
- **Spin.** ⟨S²⟩ = 0.764–0.847 for doublets (ideal 0.75); no serious contamination.

## Limitations

- No formal error bars were computed; the DLPNO-CCSD(T)/TZVP level is typically good to ~10–20 kJ/mol for
  reaction energies of this size, and ts_cyclization sits only +12.7 kJ/mol above the reactants, so its
  exact height is the least robust number in the profile.
- ZPEs are unscaled harmonic PBE0-D3BJ values; scaling or anharmonicity would shift the channel energy by
  a few kJ/mol.
- The entrance relaxed scan is a one-dimensional constrained path from a built adduct geometry and gives a
  much shallower well than the fully relaxed im1a; the entrance minimum-energy path was not re-optimized
  point by point at the coupled-cluster level.
- Competing channels (from im1b and im3y) and the reverse-dissociation side were characterized but not
  followed to their own exit channels; the reported route is the lowest-energy connected path found, not an
  exhaustive survey.
- No RRKM/master-equation or dynamics treatment was performed, so branching ratios and the translational
  energy-release distribution are not predicted.
- Isolated gas phase, 0 K, single-reference model throughout; condensed-phase, finite-temperature and
  non-adiabatic effects are outside this study.

## Key files

| Content | Path |
|---|---|
| Primary result document | `report/results.json` |
| Final energetics / IRC / scan summary | `outputs/execution_jobs/job_942d46dd1bf54afbac1fd0611c776afe/outputs/analysis_summary.json` |
| E0 table (CSV) | `outputs/execution_jobs/job_942d46dd1bf54afbac1fd0611c776afe/outputs/analysis/e0_profile.csv` |
| Per-hydrogen IRC diagnostic | `outputs/execution_jobs/job_8762f49839a2481db29ef860ece46781/outputs/h_bookkeeping.json` |
| Optimized geometries | `outputs/geometries/geom_*.xyz`, `outputs/geometries/h_atom.xyz` |
| ORCA decks (opt/freq, IRC, H) | `outputs/execution_jobs/job_f9e2486690b6485ba13a10ecaf7c0832/outputs/orca_decks/` |
| ORCA decks (DLPNO single points, IRC) | `outputs/execution_jobs/job_a992960cb2644d81a22d260d84f8875f/outputs/orca_decks2/` |
| Native job logs | `outputs/execution_jobs/<job_id>/stdout.log` |

All computation was executed through the managed chemistry layers (`submit_native_job` for ORCA 6.1.1 and
GFN2-xTB 6.7.1, `submit_analysis_program` for the parsing/energetics/H-bookkeeping programs); the input
files in `data/` were read only.
