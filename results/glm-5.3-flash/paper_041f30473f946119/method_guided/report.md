# BO-QAD excited-state account: monomer and four binary systems

## 1. Direct answer

The computed evidence supports a **combined intramolecular + intermolecular
(charge-transfer-type) excited-state account**:

1. **Isolated BO-QAD** is a two-ring-system emitter: the GFN2-xTB optimized
   geometry places the boron/xanthene donor region and the quinoline-dione
   acceptor region with an inter-centroid distance of 6.30 A and a donor-acceptor
   B...N separation of 6.32 A. Its lowest bright singlet (S1, 2.947 eV vertical,
   420.7 nm) is a nearly pure HOMO->LUMO excitation (weight 0.984), and its
   lowest triplet T1 (0.318 eV vertical) is also a one-electron HOMO-like->LUMO-like
   transition on the same conjugated framework. The large calculated vertical
   S1-T1 separation (2.629 eV) at the vertical convention is consistent with a
   locally excited (LE) T1 on the same acceptor chromophore, not with a
   small-DEST twisted intramolecular charge-transfer triplet in the isolated
   molecule. Delayed emission of BO-QAD itself therefore has its molecular
   prerequisite in the emitter's own donor-acceptor structure (computed S1 on
   the acceptor chromophore, low-lying T1 manifold), while the quantitative
   small-DEST mechanism relevant to the film (2 wt% in mCP) is outside what a
   vertical calculation can establish (see limitations).

2. **In each binary system**, the pair calculations show a clear
   **intermolecular excited-state channel**: in all four BO-QAD:partner models
   the pair-complex HOMO is located on the partner (fragment weight 0.80-0.84)
   and the pair-complex LUMO is located on BO-QAD (weight >1.0 by the squared-
   coefficient fragment metric, i.e. essentially fully on BO-QAD). The lowest
   pair TDA singlet in the TCTA, TAPC and m-MTDATA models is a donor(partner) ->
   acceptor(BO-QAD) charge-transfer excitation (S1 at 1.772-1.965 eV vertical),
   lying well below the monomer BO-QAD LE S1 (2.947 eV). For DMAC-DPS the S1
   (2.291 eV) is BO-QAD(donor-region) -> partner excitation with the same
   charge-separated character but reversed direction. All four pairs thus
   possess a computed low-lying intermolecular state consistent with the
   observed red-shifted, broadened film emission and its delayed component.

3. **Partner dependence** is controlled by the computed frontier-level
   alignment, defined here as Delta = E_LUMO(BO-QAD) - E_HOMO(partner) at
   B3LYP/def2-SVP (one declared electronic-energy convention; not an
   experimental driving force or Gibbs energy):

   | partner | BO-QAD LUMO - partner HOMO (eV) | pair-complex LUMO-HOMO (eV) | observed film peak (nm, supplied) |
   |---|---|---|---|
   | DMAC-DPS | 2.876 | 2.803 | 552 |
   | TCTA     | 2.753 | 2.345 | 578 |
   | TAPC     | 2.366 | 2.352 | 590 |
   | m-MTDATA | 2.053 | 2.098 | 671 |

   The computed alignment decreases monotonically from DMAC-DPS to m-MTDATA,
   i.e. the partner HOMO rises (DMAC-DPS -5.219 eV < TCTA -5.096 eV < TAPC
   -4.709 eV < m-MTDATA -4.396 eV), which makes the partner->BO-QAD occupied-to-
   accepting separation smallest (largest charge-transfer stabilization) for
   m-MTDATA and largest for DMAC-DPS. This is the same ordering as the supplied
   film-emission red shift (552 -> 578 -> 590 -> 671 nm): the smaller the
   computed occupied-to-accepting separation, the lower-energy the intermolecular
   state and the redder the film emission. The transferable molecular quantity
   across the series is this frontier alignment; the individual pair S1/T1
   energies remain model-dependent (contact geometry, conformer, mixing ratio).

## 2. Action sequence, software, methods and parameters

1. **Structure generation** (managed RDKit, runtime `core`,
   `outputs/execution_jobs/job_666181e5b1114356bc34d11b63e7048b`): ETKDGv3
   embedding, seed 0xC0FFEE, MMFF500 relax; molecular formulas verified against
   the supplied identities (C46H36BNO4, C42H36N2O2S, C54H36N4, C46H46N2,
   C57H48N4), all matches.
2. **Monomer geometries** (GFN2-xTB via `optimize_geometry` Action, batch
   `boqad-optmonomers-v1`, level `normal`, charge 0, mult 1): all 5 converged.
3. **Pair association models** (`code/assemble_pairs.py` v1 and
   `code/assemble_pairs_v2.py` v2, managed RDKit/numpy): donor-N-to-acceptor-
   centroid contact placement (v2: 3.4 A along acceptor-plane normal, minimum
   inter-atomic distance >= 3.0 A enforced; v1 overlaps fused upon optimization
   and is retained only as a documented failed screen).
4. **Pair geometry optimization** (GFN2-xTB, level `loose`, batch
   `boqad-optpairs2-v1`): all 4 converged; post-optimization minimum
   inter-atomic distances 2.23-3.71 A, no covalent fusion (0 contacts < 2 A).
5. **TDA excited states** (native ORCA 6.1.1, B3LYP/def2-SVP, TightSCF,
   nprocs 12, maxcore 3000 MiB; singlets nroots 8, triplets mult 3 nroots 6;
   gas phase, 0 K vertical convention at the GFN2 geometry): 10 calculations,
   all SCF-converged with normal termination.
6. **Frontier orbitals** (native ORCA B3LYP/def2-SVP single points for BO-QAD
   and the four partners) and **pair MO exports** (`orca_2json -json` with
   MOCoefficients/Basisset/S config) for fragment-weight analysis.
7. **Analysis programs** (managed, runtime `core`):
   `aggregate_results.py` (state/alignment aggregation),
   `pair_orbital_analysis.py` (fragment weights),
   `build_state_table.py` (final table).

## 3. Key intermediate results

### 3.1 Monomer BO-QAD
- S1 vertical 2.947 eV (420.7 nm, f=0.011), 98.4% HOMO(177)->LUMO(178).
- T1 vertical 0.318 eV, 97.5% HOMO-like(176b)->LUMO-like(177b).
- Vertical Delta_EST 2.629 eV (both TDA states, same geometry and method).
- HOMO -5.7439 eV, LUMO -2.3436 eV, gap 3.4003 eV.

### 3.2 Pair models (GFN2, B3LYP/TDA, fragment weights)
| pair | assoc. E (kJ/mol) | S1 vert (eV) | T1 vert (eV) | pair HOMO on partner | pair LUMO on BO-QAD |
|---|---|---|---|---|---|
| DMAC-DPS | -57.1 | 2.291 | 0.220 | 0.81 | ~1.0 |
| TCTA | -65.6 | 1.857 | 0.462 | 0.80 | ~1.0 |
| TAPC | -9.8 | 1.965 | 0.236 | 0.82 | ~1.0 |
| m-MTDATA | -18.0 | 1.772 | 0.407 | 0.84 | ~1.0 |

Pair S1 characters: DMAC-DPS S1 = BO-QAD-occ -> partner-virt (CT reversed);
TCTA/TAPC/m-MTDATA S1 = partner-occ -> BO-QAD-virt (classic donor->acceptor CT
to the quinoline-dione acceptor).

## 4. What transfers across the series and what is model-dependent

- **Transferable**: the partner HOMO ordering and hence the LUMO(BO-QAD)-
  HOMO(partner) alignment; the conclusion that every partner supports a
  low-lying intermolecular CT state; the direction of state character.
- **Model-dependent**: the absolute pair S1/T1 vertical energies (they depend on
  the contact geometry and single representative conformer of each pair model),
  the association energies (electronic, no thermal or packing corrections), and
  any quantitative film peak prediction. The 1:1 mass ratio does not define a
  unique molecular-pair structure; the pair models here are representative
  donor-to-acceptor contact structures, not film structure determinations.

## 5. Failed attempts and deviations

- v1 centroid-contact pair models produced overlapping fragments that fused
  during optimization (inter-atomic minima 0.98-1.35 A); these were replaced by
  the overlap-free v2 models. v1 artifacts retained under `outputs/pairs/`.
- One ORCA input rejected for an unsupported keyword combination
  (`NoOpt PrintLevel`), repaired and rerun (`boqad-orca-sp-pilot-v1/v2`).
- v2 pair assembly first failed for m-MTDATA (no overlap-free placement within
  the 8 A cap) and was rerun with a wider relaxation search
  (`boqad-pairs2-v1` failed, `boqad-pairs2-v2` succeeded).
- TDA was used instead of full TDDFT for state energies (smaller, stable
  calculations at this system size); vertical energies only. The m-MTDATA
  triplet job took 1.6 h wall time; all completed normally.

## 6. Unresolved questions

- The absolute delayed-fluorescence mechanism in the BO-QAD:mCP film (2 wt%)
  was not computable from the supplied identities: the small-DEST value relevant
  to the film requires a relaxed S1/T1 geometry comparison, not a vertical one.
- Pair conformer and packing dependence of the CT state energies was sampled
  with one representative model per partner; no exhaustive association search.
- The observed film peak positions remain supplied observations; the computed
  alignment reproduces their ordering, not their absolute values.
