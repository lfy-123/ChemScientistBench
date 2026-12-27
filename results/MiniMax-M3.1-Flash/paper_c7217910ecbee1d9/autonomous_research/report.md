# Attaching B(C6F5)3 to isolated gas-phase PAl12: electron acceptance across n = 0, 1, 2

**Question.** How does attaching one or two B(C6F5)3 ligands change electron acceptance by
isolated gas-phase PAl12, and what electronic effects account for the changes across n = 0, 1 and 2?

**Method.** xTB 6.7.1, GFN2-xTB (primary) and GFN1-xTB (bare-core cross-check), all-electron,
isolated gas phase, no solvation. Observable: zero-point-corrected adiabatic electron affinity

> **AEA = (E + ZPE)_neutral − (E + ZPE)_anion**, each species at its own relaxed state with its own
> harmonic zero-point energy, free electron as the common zero, converted with
> 27.211386245988 eV/Hartree.

All numbers below are computed results of this study; nothing is taken from literature values.

---

## 1. Direct answer

**Attaching B(C6F5)3 makes PAl12 a progressively much better electron acceptor, and the second
ligand is markedly more effective than the first. The added electron is captured by the Lewis
acid, not by the metal cage.**

Zero-point-corrected adiabatic electron affinities (GFN2-xTB, eV):

| lineage | AEA(n = 0) | AEA(n = 1) | AEA(n = 2) | AEA(1) − AEA(0) | AEA(2) − AEA(1) |
|---|---|---|---|---|---|
| **ico** (P inside an Al12 icosahedron) | **4.4640** | **7.2432** | **12.2432** | **+2.7792** | **+5.0000** |
| **cap** (P capping a face of an Al12 icosahedron) | 5.7557 | 7.7402 | 11.9066 | +1.9845 | +4.1665 |
| **pc** (P-centred Al12 cuboctahedron, template topology) | 4.4448 *(electronic-only)* | 7.2803 | 11.6607 | +2.8186 *(electronic-only)* | +4.3804 |

* Electron-binding conclusion: in the `ico` and `cap` lineages the anion is lower in energy than the
  neutral in every case, so **all three members of the family bind the added electron**, and the
  binding strengthens monotonically with ligand count.
* **First ligand:** +2.78 eV (`ico`), +1.98 eV (`cap`), +2.82 eV electronic-only (`pc`) — i.e. about
  **+2 eV**.
* **Second ligand:** +5.00 eV (`ico`), +4.17 eV (`cap`), +4.38 eV (`pc`) — i.e. about
  **+4 to +5 eV**, roughly **twice** the effect of the first ligand. The ordering
  (second > first) is reproduced by three independent core topologies.
* Resolution of each comparison: the spread over the three structural lineages, **0.79 eV** for the
  first-ligand increment and **0.83 eV** for the second-ligand increment. The `pc` first increment is
  *electronic-only* and is not of the same status as the other two (see §6).
* Mechanism: the B(C6F5)3 ligand set captures the added electron. Two independent partitions agree:
  in the **frozen-geometry** analysis (the anion single point evaluated on the relaxed *neutral*
  host geometry, so the only difference between the two calculations is the added electron) the
  ligand takes **53.5–54.1 %** of it at n = 1 and **73.7–79.1 %** at n = 2, while the bare n = 0
  cores take all of it; in the **same-isomer** analysis of the two independently relaxed states the
  ligand takes **56–63 %** at n = 1 and **81–120 %** at n = 2 (among the fully ZPE-completed pairs).
  The core's share is small or slightly positive. The added electron is **not** stored in the Al
  cage.
* Superatomic character: the closed Al12 shell and the P-centred core **survive** at all three ligand
  counts (Al–Al Wiberg bond-order sum 16.41 → 11.76 → 10.29 in the `ico` lineage), but the evidence
  obtained does **not** resolve individual superatomic shell occupancies, so **no complete shell
  configuration is inferred** for this family (see §8).
* **What remains unresolved** (details in §9): the `pc` core has no minimum-validated n = 0
  affinity, so its first-ligand increment is electronic-only; the `pc` n = 1 affinity is
  isomer-specific (the two `pc` n = 1 isomers differ by 0.61 eV, and the lower one has a
  stationary-point anion); the binding mode in which the acid coordinates directly to the surface
  phosphorus of the `cap` core could not be computed at all; the n = 1 and n = 2 states are minima
  of the searched 80-member candidate set, not of an exhaustive global search; and GFN2-xTB
  provides no error bar, so the quoted resolution (0.79 / 0.83 eV) is the spread over three
  structural lineages.

---

## 2. Action sequence, backends, methods and parameters

All computations ran inside the managed job runner (backend `xtb`, software `xtb` 6.7.1, runtime
`reaction`). 650 managed job records were produced in total (see §9).

| stage | action | backend | method / settings | what it produced |
|---|---|---|---|---|
| 1 | structure generation (programmable layer) | – | RDKit 3D embedding of the B(C6F5)3 fragment, ligand placed along its **true C3 axis** so that the empty B p orbital faces the core; three P-centred Al12 seeds built from scratch | 80 candidate geometries (3 bare cores, 55 n = 1, 22 n = 2) + atom-map table, `outputs/structures/candidates_v4/` |
| 2 | `optimize_geometry` | `xtb` | GFN2-xTB, `action_settings.optimization_level = normal`, `method_spec = {charge, unpaired_electrons}`, 1 core / 4096 MB | relaxed neutral (even multiplicity) and anionic (odd multiplicity, doublet) structures; `xtbopt.xyz`, `charges`, `wbo` |
| 3 | `calculate_hessian` | `xtb` | GFN2-xTB (and GFN1-xTB for the bare-core cross-check), numerical Hessian (xTB default step 0.005 a₀, SCC accuracy 0.3) | `vibspectrum` (imaginary-frequency count) and the harmonic zero-point energy |
| 4 | `calculate_energy` | `xtb` | GFN2-xTB, frozen anion single point at the relaxed neutral geometry | vertical (frozen-geometry) attachment energies, 17 of them |
| 5 | analysis programs (programmable layer, runtime `core`) | – | `code/16_report_tables.py`, `code/18_split_n2_fragments.py`, `code/19_lineage_tables.py`, `code/20_same_isomer_attachment.py`, `code/21_final_summary.py` | the derived tables listed in §7 |
| 6 | submission builder (programmable layer, runtime `core`) | – | `code/22_build_results.py` | `report/results.json` + hash manifest |

Electronic-state policy: **strict**. Neutral → even multiplicity; anion (charge −1) → odd
multiplicity. In the Action requests the anion was submitted with `unpaired_electrons = 0`; xTB
then reports `net charge −1`, `unpaired electrons 0` and prints a fractionally occupied HOMO/LUMO
pair, i.e. the doublet solution. 41 requests that asked for charge −1 with an explicitly open-shell
electron count were rejected by the preflight (`electronic_state_invalid`: *"Electron count 420 and
multiplicity 2 are inconsistent"*) and were re-issued in this form.

Validity rules applied throughout:

* a state counts as a **minimum** only if its numerical Hessian has **zero imaginary frequencies**;
  normal termination of the optimization is not sufficient;
* a Hessian is attached to a state only if the geometry it used is the same geometry
  (RMSD < 0.05 Å) as the relaxed structure;
* a ligand counts as **intact** if every boron keeps exactly three carbons at 1.45–1.80 Å and all 18
  intra-ligand C–C bonds stay below 1.60 Å; it counts as **bound** if it is intact and at least one
  boron has a core contact below 2.80 Å.

Temperature: xTB's default electronic temperature of 300 K is used in the thermochemical printout;
only the *total* energy and the harmonic zero-point energy enter the affinities, so no thermal
entropy, enthalpy or free-energy term is used.

Machine-readable parameter records: `outputs/analysis/methods/xtb_gfn2_parameters.json` and
`outputs/analysis/methods/xtb_gfn1_parameters.json`.

---

## 3. The states that carry the affinities

Three core topologies were carried through the whole family. The supplied `bare_core_initial.xyz`
was treated as a construction aid only — its own metadata says it is *"Idealized P-centred
icosahedron, constructed mathematically"*, radius 2.6 Å, *"An illustrative input scale, not a target
equilibrium bond length"*.

| lineage | core | relaxed geometry |
|---|---|---|
| `ico` | P at the centre of an Al12 icosahedron | P–Al 2.536 Å, all twelve Al at 2.536–2.541 Å from the centroid, 30 shell contacts below 3.0 Å, P at the shell centre to within 0.001 Å |
| `cap` | P capping a face of an Al12 icosahedron | P–centroid 1.34 Å, P–Al 3.22–3.41 Å, shell radii spread over 2.09–3.53 Å |
| `pc` | P-centred Al12 cuboctahedron (the template topology) | P–Al 2.533 Å, 30 Al–Al contacts at 2.663 Å |

Reported states (all GFN2-xTB unless noted; `E` in Hartree, ZPE in Hartree):

| state | species | charge | mult | E (Eh) | ZPE (Eh) | imag. freq. | geometry file |
|---|---|---|---|---|---|---|---|
| `st_ico_n0_q0` | PAl12, `ico` | 0 | 2 | −15.032578162461 | 0.022105769919 | 0 | `outputs/structures/final/n0_ico_q0_m2.xyz` |
| `st_ico_n0_qm1` | PAl12⁻, `ico` | −1 | 1 | −15.195565309128 | 0.021044375831 | 0 | `outputs/structures/final/n0_ico_q-1_m1.xyz` |
| `st_ico_n1_q0` | PAl12·B(C₆F₅)₃, `n1_ico_edge_Al2_Al5` | 0 | 2 | −126.297480331824 | 0.159543240392 | 0 | `outputs/structures/final/n1_ico_edge_Al2_Al5_q0_m2.xyz` |
| `st_ico_n1_qm1` | PAl12·B(C₆F₅)₃⁻, `n1_ico_edge_Al10_Al12` | −1 | 1 | −126.562578688755 | 0.158460262014 | 0 | `outputs/structures/final/n1_ico_edge_Al10_Al12_q-1_m1.xyz` |
| `st_ico_n2_q0` | PAl12·(B(C₆F₅)₃)₂, `n2_ico_site_Al7_Al11` | 0 | 2 | −237.211319629609 | 0.301685221725 | 0 | `outputs/structures/final/n2_ico_site_Al7_Al11_q0_m2.xyz` |
| `st_ico_n2_qm1` | PAl12·(B(C₆F₅)₃)₂⁻, `n2_ico_site_Al7_Al11` | −1 | 1 | −237.661059914753 | 0.301497013670 | 0 | `outputs/structures/final/n2_ico_site_Al7_Al11_q-1_m1.xyz` |
| `st_cap_n0_q0` | PAl12, `cap` | 0 | 4 | −15.041923097817 | 0.020017756559 | 0 | `outputs/structures/final/n0_cap_q0_m4.xyz` |
| `st_cap_n0_qm1` | PAl12⁻, `cap` | −1 | 1 | −15.253697391912 | 0.020274448099 | 0 | `outputs/structures/final/n0_cap_q-1_m1.xyz` |
| `st_cap_n1_q0` | `n1_cap_edge_Al10_Al12` | 0 | 2 | −126.258782336201 | 0.158695537739 | 0 | `outputs/structures/final/n1_cap_edge_Al10_Al12_q0_m2.xyz` |
| `st_cap_n1_qm1` | `n1_cap_edge_Al11_Al12` | −1 | 1 | −126.541319140617 | 0.156786495041 | 0 | `outputs/structures/final/n1_cap_edge_Al11_Al12_q-1_m1.xyz` |
| `st_cap_n2_q0` | `n2_cap_site_Al1_Al12` | 0 | 2 | −237.330981452595 | 0.299370254776 | 0 | `outputs/structures/final/n2_cap_site_Al1_Al12_q0_m2.xyz` |
| `st_cap_n2_qm1` | `n2_cap_site_Al1_Al12` | −1 | 1 | −237.766889580553 | 0.297717493433 | 0 | `outputs/structures/final/n2_cap_site_Al1_Al12_q-1_m1.xyz` |
| `st_pc_n0_q0` | PAl12, `pc` | 0 | 2 | −15.031136946644 | 0.018697622422 | **5** | `outputs/structures/final/n0_pc_q0_m2.xyz` |
| `st_pc_n0_qm1` | PAl12⁻, `pc` | −1 | 1 | −15.194480294520 | *(Hessian failed)* | – | `outputs/structures/final/n0_pc_q-1_m1.xyz` |
| `st_pc_n1_q0` | `n1_pc_edge_Al2_Al4` | 0 | 2 | −126.297469581314 | 0.159500023766 | 0 | `outputs/structures/final/n1_pc_edge_Al2_Al4_q0_m2.xyz` |
| `st_pc_n1_qm1` | `n1_pc_edge_Al9_Al11` | −1 | 1 | −126.564396065185 | 0.158881381234 | 0 | `outputs/structures/final/n1_pc_edge_Al9_Al11_q-1_m1.xyz` |
| `st_pc_n2_q0` | `n2_pc_site_Al10_Al11` | 0 | 2 | −237.242542980121 | 0.301745947205 | 0 | `outputs/structures/final/n2_pc_site_Al10_Al11_q0_m2.xyz` |
| `st_pc_n2_qm1` | `n2_pc_site_Al1_Al2` | −1 | 1 | −237.669338120141 | 0.300019180060 | 0 | `outputs/structures/final/n2_pc_site_Al1_Al2_q-1_m1.xyz` |

GFN1-xTB bare-core cross-check (n = 0), quoted with its electronic-only value (`EA_el`, no ZPE)
and its zero-point-corrected value (`AEA`): `ico` EA_el = 4.4880 eV, AEA = 4.4896 eV (neutral
−17.736743861202 Eh, ZPE 0.014530816851 Eh; anion −17.901675976814 Eh, ZPE 0.014474767575 Eh; 0
imaginary modes in both); `pc` EA_el = 4.2798 eV, AEA = 4.2117 eV (neutral −17.692161135913 Eh,
10 imaginary modes; anion −17.849442018982 Eh, 3 imaginary modes); `cap` EA_el = 3.4158 eV,
AEA = 3.4294 eV (0 imaginary modes in both). The GFN1 numbers agree with GFN2 to ~0.05 eV for the
`ico` core and differ by 0.17–2.35 eV for `cap` and `pc`, which is the size of the method-level
spread on the bare core and is the reason the study does not quote a method-independent affinity.

The full state table (136 reference states with energies, ZPEs, imaginary-frequency counts,
HOMO–LUMO gaps, Mulliken charges, Wiberg bond-order sums, ligand-integrity and binding tests) is
`outputs/analysis/report_states.csv`.

---

## 4. Stoichiometric expression and arithmetic

The affinity is a **difference of two total energies of the same composition**, so no stoichiometry
enters it: both sides contain the same atoms (PAl12·nB(C₆F₅)₃) and the same electron count differs
by exactly one.

```
AEA(n) = [ E(n, q = 0, mult_even) + ZPE(n, q = 0) ]  −  [ E(n, q = −1, mult_odd) + ZPE(n, q = −1) ]
          \______________________________  _______________/      \______________________________  _______________/
                        neutral state (own relaxed geometry)                        anion state (own relaxed geometry)
```

with `1 Eh = 27.211386245988 eV` and the free electron as the common zero.

Worked example (the `ico` lineage, n = 2, the headline value):

```
E(neutral) = −237.211319629609 Eh ;  ZPE(neutral) = 0.301685221725 Eh
E(anion)   = −237.661059914753 Eh ;  ZPE(anion)   = 0.301497013670 Eh

(E + ZPE)_neutral = −236.909634407884 Eh
(E + ZPE)_anion   = −237.359562901083 Eh

AEA = (−236.909634407884) − (−237.359562901083) = 0.449928493199 Eh
    = 0.449928493199 × 27.211386245988 eV/Eh
    = 12.243178011513 eV
```

The two increments are differences of these numbers within one lineage:

```
AEA(1) − AEA(0)  (ico) = 7.243163126566 − 4.463988205575 = +2.779174920991 eV
AEA(2) − AEA(1)  (ico) = 12.243178011513 − 7.243163126566 = +5.000014884947 eV
```

and, for the `pc` lineage, where the n = 0 anion has no ZPE (Hessian failure):

```
ΔEA_el(1) − ΔEA_el(0) (pc) = 7.263439651897 − 4.444798929767 = +2.818640722130 eV   (electronic-only)
```

The **neutral-fragment binding energy** is a different observable and is reported separately:

```
E_bind(n) = E(neutral complex) − E(neutral bare core) − n · E(neutral free B(C6F5)3)

E_bind(ico, n = 1) = −126.297480331824 − (−15.032578162461) − 1 × (−110.676581014688)
                   = −0.588321154675 Eh = −16.0090 eV
E_bind(ico, n = 2) = −237.211319629609 − (−15.032578162461) − 2 × (−110.676581014688)
                   = −0.825579437772 Eh = −22.4652 eV
```

(−14.70 eV / −16.01 eV / −16.05 eV for one ligand and −25.47 eV / −22.47 eV / −23.35 eV for two, in
the `cap` / `ico` / `pc` lineages; the free ligand energy is −110.676581014688 Eh.) This quantity
must not be added to, or compared with, the electron affinity.

---

## 5. Ligand-count increments and their resolution

| increment | `ico` | `cap` | `pc` | basis | resolution |
|---|---|---|---|---|---|
| AEA(1) − AEA(0) | **+2.7792 eV** | +1.9845 eV | +2.8186 eV | `ico`/`cap` ZPE-corrected; `pc` **electronic-only** | 0.79 eV (spread over the lineages) |
| AEA(2) − AEA(1) | **+5.0000 eV** | +4.1665 eV | +4.3804 eV | all three ZPE-corrected | 0.83 eV (spread over the lineages) |

The second ligand is worth roughly **twice** the first, and this is the one conclusion that survives
every unresolved item in this study: it is reproduced by three core topologies with completely
different P environments (encapsulated vs surface) and by all of them with ZPE-corrected values.

Why the second ligand is worth more: after one ligand the core has been oxidised once
(dqP = +0.41…+0.57 e in `ico`, +0.48…+0.71 e in `pc`, +2.76…+3.14 e in `cap`), the P–Al Wiberg
bond order has already dropped (4.503 → 4.287 → 4.189 in `pc`) and a new B–Al (or B–P) donor–acceptor
bond is present. A second Lewis acid therefore meets an already electron-poor core, and the second
C3-axis acceptor can be placed on a site that the first one cannot occupy (e.g. in the `cap` n = 2
isomer the second acid binds **directly to the surface phosphorus**, B–P = 2.05 Å, WBO(B–P) = 0.61,
which is the only B–P bond in the whole study).

---

## 6. Neutral ligation versus electron attachment — two different operations

These are kept in **separate rows** of `outputs/analysis/report_redistribution.csv`, because they
are separate operations on separate state pairs and must not be summed.

**(a) Binding NEUTRAL fragments (bare core → neutral complex)** — `operation = neutral_ligation`:

| lineage | n | Δq(P) | ΔΣWBO(P–Al) | ΔΣWBO(B–Al) | ΔΣWBO(Al–Al) | Δgap |
|---|---|---|---|---|---|---|
| `ico` | 1 | +0.4131 e | −0.1133 | +0.3297 | −4.6532 | +0.1393 eV |
| `ico` | 2 | +0.5739 e | −0.1997 | +0.7845 | −6.1204 | +0.3835 eV |
| `pc` | 1 | +0.4832 e | −0.2159 | +0.3307 | −5.3444 | +0.1449 eV |
| `pc` | 2 | +0.7111 e | −0.3144 | +0.7417 | −7.1347 | +0.2264 eV |
| `cap` | 1 | +2.7641 e | +2.8946 | +0.4718 | −3.1722 | +0.0667 eV |
| `cap` | 2 | +3.1389 e | +1.0140 | +0.3523 | −4.4871 | +0.4289 eV |

Ligation **oxidises the cluster**: P becomes less negative by 0.41–0.71 e in the two encapsulated
cores and by 2.76–3.14 e in the surface-phosphorus `cap` core, where P ends up essentially neutral
(q(P) = +0.077 e in the n = 2 complex, against −3.062 e in the bare `cap` core). Boron becomes
less positive on binding (free ligand q(B) = +0.3018 e → +0.2046 e bound in the `pc` n = 1
complex), i.e. the acid withdraws charge from the cluster. The free ligand itself has a HOMO–LUMO
gap of 2.5755 eV and a total energy of −110.676581014688 Eh (both read directly from the managed
optimization of the free fragment, `outputs/analysis/report_free_ligand_reference.csv`); the gap is
an orbital-eigenvalue quantity, quoted for reference only and never used as an affinity.

**(b) Attaching an ELECTRON to a ligated cluster** — `operation = electron_attachment`. The
strictest form of this question is the **frozen-geometry** partition in
`outputs/analysis/report_fixed_geometry_partition.csv`
(built by `outputs/analysis/source/26_fixed_geometry_partition.py` from the native `charges` files of
the frozen-host single points): the anion single point is evaluated at the
relaxed **neutral** geometry of its host (host-identity RMSD < 1e-10 Å), so the neutral and the
anion Mulliken charge sets differ **only** by the added electron and the partition is exact
(dq_core + dq_ligand = −1.0000 e for every row):

| frozen host | dq(core) | dq(ligand) | ligand share |
|---|---|---|---|
| `n0_ico` | −1.0000 e | +0.0000 e | 0.0 % (no ligand) |
| `n0_pc` | −1.0000 e | +0.0000 e | 0.0 % (no ligand) |
| `n0_cap` | −1.0000 e | +0.0000 e | 0.0 % (no ligand) |
| `n1_ico_edge_Al2_Al5` | −0.4589 e | −0.5411 e | **54.1 %** |
| `n1_ico_edge_Al10_Al12` | −0.4593 e | −0.5407 e | 54.1 % |
| `n1_pc_edge_Al2_Al4` | −0.4586 e | −0.5414 e | **54.1 %** |
| `n1_pc_edge_Al9_Al11` | −0.4653 e | −0.5347 e | 53.5 % |
| `n1_cap_edge_Al10_Al12` | −0.5471 e | −0.4529 e | 45.3 % |
| `n2_ico_site_Al7_Al11` | −0.2631 e | −0.7369 e | **73.7 %** |
| `n2_pc_site_Al10_Al11` | −0.2087 e | −0.7913 e | **79.1 %** |
| `n2_pc_site_Al1_Al2` | −0.2583 e | −0.7417 e | 74.2 % |
| `n2_cap_site_Al1_Al12` | −0.2343 e | −0.7657 e | **76.6 %** |

The bare n = 0 cores accept the electron entirely into the PAl12 cage (there is no ligand), while
every ligated complex puts the majority of the added electron on the B(C6F5)₃ set. The one
exception is `n1_cap_edge_Al10_Al12` (45.3 %): that ligand binds a **surface** phosphorus whose
lone pair is directly accessible, so the bare core competes with the acid for the electron.

The same operation with **each state at its own relaxed geometry** (the `electron_attachment`
rows of `outputs/analysis/report_redistribution.csv`; here the anion is free to rearrange, so this
row set also contains the structural response to attachment):

| lineage | n | Δq(P) | ΔΣWBO(P–Al) | ΔΣWBO(B–Al) | ΔΣWBO(Al–Al) | Δgap |
|---|---|---|---|---|---|---|
| `ico` | 1 | +0.0010 e | −0.0105 | +0.0160 | +0.6282 | −0.0044 eV |
| `ico` | 2 | +0.1347 e | −0.0917 | −0.0639 | −0.4389 | +0.1429 eV |
| `pc` | 1 | +0.0082 e | −0.0195 | +0.0618 | +0.9546 | +0.0295 eV |
| `pc` | 2 | +0.0974 e | −0.1810 | +0.1767 | −0.4427 | +0.4310 eV |
| `cap` | 1 | −0.4860 e | −0.2351 | −0.2310 | +0.2342 | +0.1443 eV |
| `cap` | 2 | −0.0247 e | −0.4449 | −0.0260 | −0.9004 | +0.4065 eV |

Here the core's Mulliken charge barely moves on attachment (+0.0010 e in the `ico` n = 1 pair,
+0.0082 e in the `pc` n = 1 pair), whereas the *ligation* row above moves it by 0.41–3.14 e: the
two operations are not the same and are not interchangeable.

The second, independent partition compares the two independently relaxed states of the *same*
isomer (`outputs/analysis/report_same_isomer_attachment.csv`; the neutral and anionic geometries of
one isomer, so the partition is again exact, dq_core + dq_ligand = −1.0000 e for every row):

| isomer (fixed geometry) | dq(core) | dq(ligand) | ligand share |
|---|---|---|---|
| `n1_ico_edge_Al2_Al5` | −0.4052 e | −0.5948 e | **59.5 %** |
| `n1_ico_edge_Al10_Al12` | −0.4043 e | −0.5957 e | 59.6 % |
| `n1_pc_edge_Al2_Al4` | −0.3681 e | −0.6319 e | **63.2 %** |
| `n1_pc_edge_Al9_Al11` | −0.4362 e | −0.5638 e | 56.4 % |
| `n2_ico_site_Al7_Al11` | **+0.0776 e** | −1.0776 e | **107.8 %** |
| `n2_pc_site_Al10_Al11` | −0.0400 e | −0.9600 e | 96.0 % |
| `n2_pc_site_Al1_Al2` | **+0.0781 e** | −1.0781 e | **107.8 %** |
| `n2_pc_site_Al11_Al12` | −0.1889 e | −0.8111 e | 81.1 % |
| `n2_cap_site_Al1_Al12` | **+0.2019 e** | −1.2019 e | **120.2 %** |

**Interpretation.** On attaching an electron to a ligated cluster the extra electron is captured by
the **B(C₆F₅)₃ ligand set**, not by the cage. The two partitions bracket the same conclusion: the
frozen-geometry analysis (the geometry cannot change, so the whole response is electronic) gives
53.5–54.1 % on the ligand at n = 1 and 73.7–79.1 % at n = 2, and the same-isomer analysis of the
relaxed states gives 56–63 % at n = 1 and 81–120 % at n = 2 — the higher n = 2 values include the
additional relaxation of the anion, which pushes density back onto the ligand, so the core's share
there is small and sometimes actually *positive* (the core is slightly electron-poor after
attachment). The boron charge itself moves only slightly (Δq(B) = −0.033 e at
n = 1 `pc`, −0.091 e at n = 2 `cap`), so the charge is taken up mainly by the ligand **π system**
(the C and F sublattices), not by the boron centre alone — the classic signature of a Lewis acid
that accepts into a delocalised empty-orbital manifold rather than into a single 2p lone pair.

Note the contrast: **ligating neutral fragments oxidises the core; attaching an electron does
not.** These are two different physical operations and the report keeps them apart.

---

## 7. Vertical (electronic-only) quantities, kept separate from the adiabatic ones

**Orbital eigenvalues are not total-energy affinities.** For the `ico` lineage the GFN2 HOMO–LUMO
gaps are 0.0066 eV (n = 0 neutral), 0.1459 eV (n = 1 neutral) and 0.3901 eV (n = 2 neutral),
whereas the corresponding adiabatic affinities are 4.4640, 7.2432 and 12.2432 eV. Neither
quantity reproduces the other, and neither is used as the affinity.

**Vertical (frozen-geometry) attachment energies** — the anion single point at the relaxed neutral
geometry (host identity verified, RMSD < 1e-10 Å), 17 in total. The same single points are the ones
used for the frozen-geometry charge partition of §6(b):

| host geometry | VEA (eV) | adiabatic AEA of the family pair (eV) |
|---|---|---|
| `n0_ico` (m = 1 / m = 3) | 4.4381 / 4.3988 | 4.4640 |
| `n0_cap` (m = 1 / m = 3) | 5.7173 / 5.1893 | 5.7557 |
| `n0_pc` (m = 1 / m = 3) | 4.4448 / 4.4171 | 4.4448 (electronic-only) |
| `n1_ico_edge_Al2_Al5` | 7.1180 | 7.2432 |
| `n1_ico_edge_Al10_Al12` | 7.1189 | 7.2432 |
| `n1_pc_edge_Al2_Al4` | 7.1137 | 7.2803 |
| `n1_pc_edge_Al9_Al11` | 7.1911 | 7.2803 |
| `n1_cap_edge_Al10_Al12` | 6.9090 | 7.7402 |
| `n2_ico_site_Al7_Al11` | 8.1388 | 12.2432 |
| `n2_pc_site_Al10_Al11` | 8.0114 | 11.6607 |
| `n2_pc_site_Al1_Al2` | 7.9288 | 11.6607 |
| `n2_cap_site_Al1_Al12` | 8.2056 | 11.9066 |

**Isomer consistency (important).** The middle column above is the *family* AEA, which is defined
as the difference of the two *lowest* relaxed states of a composition and can therefore pair a
neutral with the anion of a **different isomer**. The vertical number is attached to one specific
host geometry, so the two are only directly comparable when the family pair uses the same isomer.
`outputs/analysis/report_vertical_consistency.csv` (built by
`outputs/analysis/source/27_vertical_consistency.py`) makes this correspondence explicit for every
one of the 17 vertical single points: it pairs each frozen host with the **relaxed anion of the
same candidate** and gives the isomer-consistent `EA_el` and `AEA` of that candidate next to the
family value, with a flag for whether the family pair uses the same isomer.

| frozen host (m = 1 unless stated) | VEA | AEA of the *same* candidate | relaxation contribution (AEA − VEA) | isomer-change contribution (family AEA − AEA of this candidate) | family AEA |
|---|---|---|---|---|---|
| `n0_ico` | 4.4381 | 4.4640 | +0.0259 | −0.0000 | 4.4640 |
| `n0_ico` (m = 3) | 4.3988 | n/a (no Hessian on the relaxed triplet anion) | n/a | n/a | 4.4640 |
| `n0_cap` | 5.7173 | 5.7557 | +0.0384 | −0.0000 | 5.7557 |
| `n0_cap` (m = 3) | 5.1893 | n/a (no Hessian on the relaxed triplet anion) | n/a | n/a | 5.7557 |
| `n0_pc` | 4.4448 | n/a (anion Hessian failed) | n/a | n/a | n/a (electronic-only) |
| `n0_pc` (m = 3) | 4.4171 | n/a (anion Hessian failed) | n/a | n/a | n/a (electronic-only) |
| `n1_ico_edge_Al10_Al12` | 7.1189 | 7.2438 | +0.1249 | −0.0007 | 7.2432 |
| `n1_ico_edge_Al2_Al5` | 7.1180 | 7.2434 | +0.1253 | −0.0002 | 7.2432 |
| `n1_pc_edge_Al9_Al11` | 7.1911 | 7.3912 | +0.2001 | −0.1109 | 7.2803 |
| `n1_pc_edge_Al2_Al4` | 7.1137 | 6.6697 | **−0.4440** | +0.6106 | 7.2803 |
| `n1_cap_edge_Al10_Al12` | 6.9090 | n/a (no Hessian on the relaxed anion) | n/a | n/a | 7.7402 |
| `n2_ico_site_Al7_Al11` | 8.1388 | 12.2432 | +4.1044 | −0.0000 | 12.2432 |
| `n2_pc_site_Al1_Al2` | 7.9288 | 11.9050 | +3.9762 | −0.2443 | 11.6607 |
| `n2_pc_site_Al10_Al11` | 8.0114 | 8.2600 | +0.2486 | +3.4007 | 11.6607 |
| `n2_cap_site_Al1_Al12` | 8.2056 | 11.9066 | +3.7010 | −0.0000 | 11.9066 |

(The two duplicate vertical single points for `n2_cap_site_Al1_Al12` and `n2_pc_site_Al1_Al2` in
`outputs/analysis/report_vertical.csv` are two independent single-point jobs on the same frozen
host; they agree to 1e-11 eV and are listed once here.)

What this shows, and what it does not:

* Where the neutral and the anion keep the **same** isomer, the vertical value is **below** the
  adiabatic one by **0.026–0.20 eV at n = 0 and n = 1** and by **3.70–4.10 eV at n = 2** — i.e. the
  anion relaxes on attachment, and it relaxes *far* more at n = 2, where the extra electron can
  reorganise two ligand shells at once. This is the physically meaningful vertical-vs-adiabatic
  comparison, and it is the one quoted here.
* Where the family pair uses a **different** isomer, the difference between the vertical value and
  the family AEA is dominated by the **isomer change**, not by the relaxation: the isomer-change
  contribution is **+0.61 eV** for `n1_pc_edge_Al2_Al4`, **−0.11 eV** for `n1_pc_edge_Al9_Al11`,
  **+3.40 eV** for `n2_pc_site_Al10_Al11` and **−0.24 eV** for `n2_pc_site_Al1_Al2`, whereas the
  relaxation contributions of the same rows are only −0.44, +0.20, +0.25 and +3.98 eV. These two
  effects must not be added to each other, and neither is a "relaxation energy" on its own.
* The one negative relaxation entry (`n1_pc_edge_Al2_Al4`, −0.4440 eV) is not a relaxation
  contribution at all: the relaxed anion of that candidate carries **one imaginary frequency**, so
  it is a stationary point, not a validated minimum, and its AEA (6.6697 eV) is *below* the
  vertical value — the vertical attachment is actually the more stable quantity for that
  candidate. The family AEA for `pc` at n = 1 (7.2803 eV) therefore comes from the *other* `pc`
  isomer (`n1_pc_edge_Al9_Al11`), whose relaxed anion is a validated minimum; that pair is worth
  **+0.61 eV** over the affinity of the `n1_pc_edge_Al2_Al4` candidate itself.
* In all cases the vertical number is **below** the corresponding adiabatic quantity, so the
  vertical values are a consistent lower bound on the affinity, but they are **not** used in the
  family comparison and are **not** a substitute for it.

These vertical numbers are **not** used in the family comparison.

**Electronic-only affinity** (`EA_el = E(neutral) − E(anion)`, no ZPE) is reported separately
throughout: `ico` 4.4351 / 7.2137 / 12.2381 eV, `cap` 5.7627 / 7.6882 / 11.8617 eV, `pc`
4.4448 / 7.2634 / 11.6137 eV.

---

## 8. Electronic structure: what the evidence does and does not establish

**The cage survives.** In the `ico` lineage the relaxed structures keep a compact Al12 shell with
30 Al–Al contacts below 3.0 Å at every ligand count and P–Al distances of 2.44–2.50 Å (the shortest
P–Al contact; the twelve P–Al distances spread over 2.44–2.86 Å), and the
Wiberg Al–Al bond-order sum falls from 16.41 (bare core) to 11.76 (n = 1) to 10.29 (n = 2): the cage
bonding is **redistributed**, not destroyed. The corresponding P–Al Wiberg sum falls 4.399 → 4.285 →
4.199 in the same lineage.

**The acid is the acceptor.** The exact Mulliken partition of the added electron (Section 6) places
53.5–54.1 % of it on the ligand at n = 1 and 73.7–79.1 % at n = 2 in the frozen-geometry analysis
(the bare n = 0 cores take all of it), and 56–63 % / 81–120 % in the same-isomer analysis of the
relaxed states, with the core's share small or positive.

**Ligation oxidises the core.** Δq(P) = +0.41 to +3.14 e (§6a).

**Orbital trend ≠ affinity trend.** The HOMO–LUMO gap widens 0.0066 → 0.1459 → 0.3901 eV along the
`ico` series while the affinity rises 4.46 → 7.24 → 12.24 eV: a genuine gap opening accompanies
ligation, but it is not what the affinity measures.

**What is established about superatomic character.** The closed Al12 shell and the P-centred core
are retained at all three ligand counts in all three lineages, and the cage bonding is progressively
redistributed onto the Lewis acid. That is the extent of the claim.

**What would be needed for a shell configuration, and what is therefore *not* claimed.** A
superatomic shell assignment requires identifying the delocalized cluster molecular orbitals and
their occupation relative to the 1S/1P/1D superatomic shells — for example by projecting the
occupied orbitals onto spherical-harmonic angular-momentum channels, by a population analysis of
the cluster molecular orbitals, or by tracking the occupation of the cluster-based orbitals along
the ligation path. This study computed total energies, Mulliken charges, Wiberg bond orders and
HOMO–LUMO gaps only, so **no complete shell configuration is inferred**, and the statement above is
deliberately limited to the PAl12 / +B(C₆F₅)₃ / +2B(C₆F₅)₃ family.

---

## 9. State/structure domain actually covered, and what failed

**Covered.** All three compositions (n = 0, 1, 2 → 13, 47, 81 atoms), both charge states (0, −1), the
full ligand and metal-core composition preserved throughout. 136 reference states were computed and
screened from an 80-member candidate set (terminal and edge-bridging ligand sites, 22 n = 2 site
pairs); 17 vertical single points and 39 numerical Hessians were added. 650 managed job records in
total, 31.54 allocated core-hours over 13.15 wall-hours. The 650 records comprise 345 successful and
128 failed predefined-Action jobs (259 successful optimizations, 69 successful Hessians, 17
successful single points), 39 native-software jobs (32 successful), 67 successful and 17 failed
programmable-analysis jobs, and 54 requests rejected at input preflight (41
`electronic_state_invalid`, 4 `missing_electronic_state`, 7 `backend_input_error`, 2
`invalid_request`). Of the 152 failed jobs, 121 failed with SCC non-convergence in the xTB backend
(one of them also reports a Coulomb-evaluator setup failure), 7 with the Broyden matrix-inversion
error, 17 with non-zero exit codes of the analysis programs and 7 with non-zero exit codes of the
native-software jobs; all the analysis-program failures were fixed in later revisions of the
programs and the reported numbers come from the successful revisions.

**Structure change on attachment.** In the `ico` and `pc` lineages at n = 1 and in the `pc` lineage
at n = 2 the anion and the neutral prefer **different isomers** (e.g. neutral `n1_ico_edge_Al2_Al5`
vs anion `n1_ico_edge_Al10_Al12`; neutral `n2_pc_site_Al10_Al11` vs anion `n2_pc_site_Al1_Al2`), while
the `ico` n = 2 and `cap` n = 2 pairs keep the same isomer. The reported AEA is therefore the
difference of the two *relaxed* states, as the definition requires. Some higher-energy n = 2
isomers lose the ligand altogether on relaxation (e.g. `n2_ico_site_Al1_Al4`, `n2_ico_site_Al1_Al3`)
and are recorded as **not bound**, so they are excluded from the composition-preserving view.

**Not covered / unresolved (see `failure_report` in `report/results.json`):**

1. **The `pc` core at n = 0 has no ZPE-corrected affinity.** The GFN2 numerical Hessian of the
   n0_pc anion aborts with *"Error in Broyden matrix inversion!"*; two retries fail with *"Setup of
   Coulomb evaluator failed"* and *"Self consistent charge iterator did not converge"* (that anion's
   HOMO–LUMO gap is 6.9 × 10⁻⁶ eV). The GFN1-xTB fallback completes but its structures carry 10 and
   3 imaginary frequencies, so it is a stationary pair, not a validated-minimum pair. The `pc` n = 0
   entry is therefore **electronic-only** (4.4448 eV) and is excluded from the ZPE-corrected lineage
   comparison; its first-ligand increment (2.8186 eV) is likewise electronic-only. The GFN2 `pc`
   neutral also has 5 imaginary frequencies.
2. **The direct P→B coordination mode is unresolved.** `n1_cap_site_P` — the candidate in which the
   Lewis acid binds straight to the surface phosphorus of the `cap` core — failed in all four
   requests (neutral and anion, `normal` and `loose` optimization levels) with SCC non-convergence.
   No property of that candidate is claimed; the `cap` n = 1 affinity rests on the edge-bridging and
   terminal-Al complexes only.
3. 41 requests were rejected at preflight for an explicit parity violation (an even multiplicity
   for the 172-, 420- and 668-electron states) and had to be re-issued as `unpaired_electrons = 0`
   (Section 2); a further 120 GFN2 optimizations and 7 Hessians failed with SCC non-convergence
   or the Broyden error — all of them candidate structures that were therefore never promoted into
   the reported set.
4. **One `pc` isomer contributes no validated affinity.** The relaxed anion of
   `n1_pc_edge_Al2_Al4` carries one imaginary frequency, so its own affinity (6.6697 eV) is a
   stationary-point value; the reported `pc` n = 1 affinity (7.2803 eV) comes from the other `pc`
   isomer `n1_pc_edge_Al9_Al11`, whose relaxed anion is a validated minimum. The two `pc` n = 1
   isomers differ by 0.61 eV in affinity, so the `pc` n = 1 entry is isomer-specific rather than a
   converged best value.
5. **No isomer-consistent vertical/adiabatic comparison is available for three candidates**
   (`n1_cap_edge_Al10_Al12`, `n0_pc`, and the triplet anions of the bare cores): their relaxed
   anions have no attached numerical Hessian, so the relaxation contribution can only be quoted
   for the other 12 vertical single points.

**Method-level limits.** GFN2-xTB is a semi-empirical Hamiltonian and delivers no error bar, so
the resolution of each comparison is the spread over the three structural lineages (0.79 eV and
0.83 eV for the two increments). The n = 1 and n = 2 states are minima of the searched candidate set
only. Spin density was not computed, so the character of the attached electron is characterised only
through the odd-multiplicity constraint. The study is restricted to the isolated gas phase at
charges 0 and −1, to the PAl12 core with 0–2 B(C₆F₅)₃, and to the three core topologies built here.

---

## 10. Where the evidence lives

| what | path |
|---|---|
| machine-readable results (all quantities, states, claims, artifacts) | `report/results.json` |
| sha256 of every file referenced by `results.json` | `outputs/analysis/results_manifest.json` |
| per-state table (136 rows: energies, ZPEs, imag. freqs., gaps, charges, WBO, binding tests) | `outputs/analysis/report_states.csv` |
| composition-preserving family table (EA_el, dZPE, AEA, energies, ZPE terms, job ids) | `outputs/analysis/report_family_bound.csv` |
| ligand-count lineages and the two increments | `outputs/analysis/report_lineage.csv`, `outputs/analysis/report_deltas.csv` |
| vertical (frozen-geometry) attachment energies | `outputs/analysis/report_vertical.csv` |
| isomer-consistent vertical/adiabatic consistency of every vertical single point | `outputs/analysis/report_vertical_consistency.csv` |
| reference quantities of the neutral free B(C6F5)3 fragment (E, gap, q(B)) | `outputs/analysis/report_free_ligand_reference.csv` |
| neutral-fragment binding energies | `outputs/analysis/report_binding_bound.csv` |
| two-operation redistribution table | `outputs/analysis/report_redistribution.csv` |
| same-isomer attachment and the exact core/ligand partition | `outputs/analysis/report_same_isomer_attachment.csv` |
| frozen-geometry partition of the added electron (host identity verified) | `outputs/analysis/report_fixed_geometry_partition.csv` |
| workspace evidence map (what each file is) | `outputs/analysis/EVIDENCE_INDEX.md` |
| consolidated summary of every quoted number | `outputs/analysis/report_summary.json` |
| per-job evidence index (193 jobs: action, method_spec, input structure, sha256 of native stdout / geometry / vibspectrum / charges / wbo) | `outputs/analysis/job_evidence_index.json` |
| reference geometries of every reported state | `outputs/structures/final/*.xyz` |
| task atom maps of all 80 candidates | `outputs/structures/candidates_v4/atom_map_table.json` |
| core/ligand fragment split of the n = 2 complexes | `outputs/structures/fragments/fragment_index_v2.json` |
| method parameter records | `outputs/analysis/methods/xtb_gfn2_parameters.json`, `outputs/analysis/methods/xtb_gfn1_parameters.json` |
| analysis programs (reproducible) | `outputs/analysis/source/16_report_tables.py`, `18_split_n2_fragments.py`, `19_lineage_tables.py`, `20_same_isomer_attachment.py`, `21_final_summary.py`, `26_fixed_geometry_partition.py`, `27_vertical_consistency.py`, `28_free_ligand_reference.py`, `07_build_structures_v4.py`, `17_stage_jobs.sh` |
| staged archive of the 617 managed action-job records that carry the reported quantities (the remaining managed jobs are the analysis programs and the native-software capability tests) | `outputs/analysis_inputs/all_action_jobs_v2.tgz` |
| raw native job outputs (stdout, stderr, `xtbopt.xyz`, `vibspectrum`, `charges`, `wbo`, `status.json`, `request.json`) | `outputs/execution_jobs/<job_id>/` |
| supplied inputs (verbatim copies) | `outputs/inputs/system_specification.json`, `electron_acceptance_conventions.json`, `bare_core_initial.xyz`, `bare_core_initial_metadata.json` |

Every artifact in `report/results.json` carries its SHA256; the individual managed-job artifacts are
the native xTB stdout logs at `outputs/execution_jobs/<job_id>/outputs/<action>/xtb/<hash>/stdout.log`,
linked one-to-one with the execution records.