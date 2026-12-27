# Electron acceptance of isolated gas-phase PAl12 with n = 0, 1, 2 B(C6F5)3 ligands

**Question.** How does attaching one or two B(C6F5)3 ligands change electron acceptance by isolated
gas-phase PAl12, and what electronic effects account for the changes across n = 0, 1 and 2?

**Method.** All energies: PBE0-D4/def2-SVP with RI (def2/J), TightSCF, ORCA 6.1.1, gas phase
(managed native jobs). Geometries were optimized from constructed starting arrangements
(icosahedral PAl12 template; B(C6F5)3 face- or vertex-capped; trans n=2), with xTB-GFN2 used only
to pre-relax starting geometries. Frequencies (analytical Hessian) confirm each reported minimum
(0 imaginary modes) and provide ZPEs. AEA = (E+ZPE)neutral - (E+ZPE)anion, each species at its own
relaxed state, free electron as common zero. Electron-count parity fixes the accessible spin spaces:
neutral 171/419/667 electrons (doublet/quartet/sextet), anion 172/420/668 (singlet/triplet/quintet).

## State determination

Spin and site rankings (PBE0-D4/def2-SVP, eV, relative to the reported ground state):

- n=0 neutral: doublet ground state; quartet +1.635 eV, sextet +3.125 eV.
- n=0 anion: triplet ground state; singlet +0.531 eV.
- n=1 anion: face-capped singlet ground state; triplet +0.795 eV; vertex-capped singlet +2.821 eV.
- n=1 neutral: doublet B-Al covalent adduct is the lowest found neutral state; quartet +8.756 eV.
  A loose (B-Al ~3.5 A) local basin exists 7.422 eV above the covalent adduct; the covalent state was
  located by re-optimizing the neutral from the anion geometry, verified by single points.
- n=2 (trans): neutral doublet and anion singlet, both with two B-Al covalent contacts
  (B_A-Al 2.178 A / B_B-Al 2.677 A in the final neutral; similar in the anion).

All six reported states are validated minima (0 imaginary frequencies).

## AEA results (ZPE-corrected, adiabatic)

| n | neutral state | anion state | E_neutral (Eh) | E_anion (Eh) | ZPE_neutral (Eh) | ZPE_anion (Eh) | AEA (eV) | VEA (eV) | VDE (eV) |
|---|---|---|---|---|---|---|---|---|---|
| 0 | doublet PAl12 | triplet PAl12^- | -3248.297903 | -3248.364710 | 0.01721811 | 0.01587505 | 1.854 | 1.684 | 2.137 |
| 1 | doublet covalent adduct | singlet face adduct | -5453.082236 | -5453.214535 | 0.17281216 | 0.17246757 | 3.609 | 3.403 | 3.780 |
| 2 | doublet trans adduct | singlet trans adduct | -7657.591228 | -7657.732644 | 0.33016564 | 0.32999631 | 3.853 | 3.279 | 4.260 |

ZPE corrections to the electronic AEA are small (n=0: +0.037 eV; n=1: +0.009 eV; n=2: +0.005 eV) because neutral and anion share near-identical ligand vibrational manifolds.

### First ligand: AEA(1) - AEA(0) = +1.755 eV (electronic +1.782 eV)

### Second ligand: AEA(2) - AEA(1) = +0.243 eV (electronic +0.248 eV)

The first ligand roughly doubles the electron affinity; the second ligand adds only ~0.24 eV.
The response is strongly saturating.

## Electronic interpretation

**Binding of neutral fragments (redistribution without an extra electron).** Mulliken populations
show charge-separated (zwitterionic) adducts even in the neutral complexes: n=1 neutral has
core +2.13 / ligand -2.13; n=2 neutral has
core +2.49 split as ligA -0.40 and ligB -2.09.
This is electron donation from the electron-rich (superatom HOMO-derived) PAl12 cage into the empty
B(C6F5)3 acceptor orbital, forming the covalent B-Al bond (neutral binding energies:
-8.60 eV for the first ligand, incremental -1.11 eV for the second).
The unpaired spin stays cage-centred (core spin ~0.87-1.03) with small B population.

**Response to adding an electron.** The extra electron does not fill the cage SOMO/HOMO. Instead the
anions remain ligand-centred charge-separated structures: n=1 anion core +1.50 /
ligand -2.50; n=2 anion core +1.90 (ligA -0.58, ligB -2.32),
i.e. adding one electron changes the total ligand charge by about one electron relative to the free
ligand and the anion binding increases (-10.39 eV -> -11.75 eV total; incremental second ligand -1.36 eV).

**Why AEA rises with n.** Ligand attachment removes the low-lying cage-centred acceptor character of
bare PAl12 (n=0 anion alpha-HOMO -1.00 eV is a near-zero-binding cage state) and replaces the
acceptor manifold with ligand-centred states: the n=1 anion HOMO (-2.78 eV) and n=2 anion HOMO
(-3.35 eV) are deep, ligand-centred, and each additional bound acceptor deepens it further. The
neutral-complex LUMOs (n=1 alpha-LUMO -3.35 eV; n=2 -3.62 eV)
similarly lie on the ligands, far below the bare-cage LUMO (-2.75 eV). This is consistent with the
measured AEAs being total-energy differences: the affinity gain tracks the strengthening of the
anionic (charge-separated) binding relative to neutral binding, not just eigenvalue shifts.

**Saturation of the second-ligand effect.** The first ligand already converts the cage into a
zwitterionic adduct whose anion is ligand-centred; the second ligand mostly duplicates this motif on
the opposite face. Its incremental contribution (0.24 eV) reflects an additional acceptor unit
and modest core-potential stabilization, but no further qualitative change in where the added
electron goes.

**Superatomic character.** The evidence supports partial retention of superatomic character in the
ligated cage: the PAl12 core keeps its icosahedral framework (Al-Al and P-Al distances within a few
percent of the bare core), spin remains cage-delocalized in the neutral adducts, and the n=0 anion's
near-zero-binding cage acceptor state is the classic delocalized superatom orbital. However, the
dominant accepting orbital in the ligated species is ligand-centred, so the *electron-accepting*
superatom function is strongly quenched by ligation. A complete shell configuration (e.g. spherical
jellium counting) cannot be inferred from the present data; that would require systematic orbital
angular-momentum analysis at higher level with the full ligand field.

## Scope and limitations

- Single DFT level (PBE0-D4/def2-SVP, geometry and frequencies); no post-HF or basis-set
  extrapolation. Absolute AEAs carry the usual hybrid-functional uncertainty (~0.1-0.3 eV);
  the ligand-count differences are more robust to error cancellation.
- Site sampling covered face/vertex n=1 and trans n=2 (cis n=2 optimized at xTB only, not carried to
  DFT); other arrangements could lie lower but the face adduct motif is strongly preferred
  (vertex anion +2.82 eV).
- Spin spaces sampled: neutral doublet/quartet(/sextet for n=0), anion singlet/triplet.
