# Computational investigation of the thermal competition between bicyclic and imine products

## Scope and answer

This study starts from the supplied E-configured N-phenyl-N-cinnamyl gem-difluoroenamine,
`FC(F)=C(c1ccccc1)N(c2ccccc2)C/C=C/c3ccccc3`, and compares the supplied bicyclic connectivity
`FC1(F)C2CN(c3ccccc3)C1(c1ccccc1)C2c1ccccc1` with the supplied imine connectivity
`C=CC(c1ccccc1)C(F)(F)C(=Nc1ccccc1)c1ccccc1`. All three are C23H19F2N, 45 atoms with explicit H,
charge 0 and singlet multiplicity 1. The experimental context is thermal reaction in toluene at
80 °C under N2. Numerical free-energy comparisons use 298.15 K, not 353.15 K.

**The present calculations do not establish which product family is kinetically favored.** No
complete, DFT-connected route from the common supplied enamine to either net product was validated.
Consequently, neither overall family barrier nor a product rate ratio is assigned a number. This is
an unresolved mechanistic result, not a claim that the barriers are infinite or that the reaction
cannot occur. Endpoint reaction free energies, intermediate minima and candidate saddle heights are
reported separately below. Fine-step DFT IRCs did establish the local homoallylic-imine↔final-imine
connection and connected the first C2–C19-closure saddle to a newly identified ring-open reactant
state; neither result resolves the complete family route.

## Chemical mapping and connectivity hypotheses

Product atom-map numbers in the task are local namespaces, not a supplied atom-to-atom reaction map.
`code/14_prepare_reaction_inputs.py` constructed and audited independent maps (managed job
`job_48a7ebc615d44581b9b5ac8b137d40c0`). In substrate numbering, the bicyclic net transformation
forms C2–C19 and C4–C20, while C2=C4 and C19=C20 become single bonds. The imine net transformation
changes C2=C4 to C2–C4 and N11–C4 to C4=N11, breaks N11–C18 and C20–C21, forms C2–C18 and C18–C21,
and relocates one hydrogen from C18 to C20. These are net graph edits, not assertions about timing or
concertedness.

## Methods and conventions

* CREST/GFN2-xTB with GBSA(toluene) was used for conformer generation. pysisyphus 1.0.0 Cartesian
  IDPP-NEB, RSIRFO saddle searches, EulerPC IRC and numerical Hessians used GFN2-xTB, charge 0 and
  multiplicity 1. Cartesian paths avoided the earlier internal-coordinate primitive mismatch when
  bonding changed.
* Final molecular electronic structure and thermochemistry used ORCA 6.1.1, r2SCAN-3c, TightSCF,
  SMD(toluene), Opt/TightOpt/Freq or OptTS/Freq. Every electronic-state calculation specified charge
  0 and multiplicity 1. The DFT saddle searches used calculated/recalculated Hessians.
* Reported `G` values are ORCA harmonic thermochemistry at 298.15 K. ORCA's vibrational entropy uses
  its QRRHO treatment with the printed 100 cm−1 reference frequency; translational free energy is
  printed at 1 atm. For these unimolecular, one-molecule-to-one-molecule comparisons, the common
  1 atm-to-1 M correction (about +1.89 kcal mol−1 per species at 298.15 K) cancels. It does **not**
  account for explicit solvent reorganization. Thus `ΔG` below is a model-solution harmonic free
  energy difference, not a full 1 M solution ensemble free energy.
* `ΔG(state) = G(state) − G(supplied enamine)`; conversion 627.5094740631 kcal mol−1 Eh−1. An
  overall family barrier would be the highest necessary supported state on a complete route from
  this same zero. An isolated saddle's `ΔG` is only a candidate height until both neighboring minima
  and connectivity are established.
* Managed RDKit graph perception, bond-distance audits and ORCA population analysis were used as
  structural/electronic descriptors. Automatic bond perception can fail or produce formal
  charge-separated representations at unusual stationary geometries; such SMILES are diagnostics,
  not new ionic mechanisms.

## Established endpoint thermochemistry

The common reference is substrate `E = −1142.083121756954 Eh`, `G = −1141.77625788 Eh`.

| State | E / Eh | G / Eh | ΔE / kcal mol−1 | ΔG / kcal mol−1 | Curvature/identity qualification |
|---|---:|---:|---:|---:|---|
| Supplied enamine | −1142.083121756954 | −1141.77625788 | 0 | 0 | Converged; no negative modes; lowest nonzero 10.56, 16.97 cm−1 |
| Supplied bicyclic connectivity | −1142.095899436930 | −1141.78154835 | −8.0181 | −3.3198 | Converged, but one small −13.86 cm−1 mode; not a strict verified minimum |
| Supplied final imine | −1142.101865222266 | −1141.79578228 | −11.7617 | −12.2517 | Converged; no negative modes; lowest nonzero 9.99 cm−1 |
| Homoallylic imine intermediate | −1142.104139283704 | −1141.79887762 | — | −14.1941 | Converged; no negative modes; lowest nonzero 5.16 cm−1 |
| Cyclopropane imine intermediate | −1142.100183776620 | −1141.79184094 | — | −9.7785 | Converged; no negative modes |
| Ring-open first-closure reactant state | −1142.121786454408 | −1141.81214417 | −24.2625 | −22.5190 | Converged backward-IRC branch minimum; no negative modes; C2=C19 fluorinated alkene, C4–C20 open |
| Forward-branch final-imine conformer | −1142.101144363997 | −1141.79479332 | −11.3094 | −11.6312 | Converged forward-IRC branch minimum; no negative modes; supplied final-imine connectivity |

The final imine is 8.9319 kcal mol−1 below the bicyclic candidate at this protocol. This is a
**thermodynamic** ordering, not evidence for kinetic selectivity. The homoallylic intermediate,
perceived as `FC(F)(/C=C/Cc1ccccc1)/C(=N/c1ccccc1)c1ccccc1`, is about 1.9424 kcal mol−1 below the
supplied final imine. The distinct cyclopropane intermediate is
`FC(F)(/C(=N/c1ccccc1)c1ccccc1)[C@@H]1C[C@H]1c1ccccc1` (perceived stereochemical representation;
not a claim that the task prescribes that stereoisomer).

An additional stationary minimum was obtained by optimizing the backward DFT IRC branch from the
first C2–C19 closure (`job_6d0624230ae04dfab8fbb714ab6955be`). Its perceived connectivity is
`FC1=C(Cc2ccccc2)CN(c2ccccc2)[C@]1(F)c1ccccc1`: it is a ring-open fluorinated-alkene state,
not the supplied bicyclic product and not the supplied starting enamine. Its ΔG is −22.5190
kcal mol−1 from the common substrate. This establishes that the first-closure saddle is a local
elementary saddle between that ring-open state and the qualified open precursor candidate. It does
not establish how the supplied enamine reaches the ring-open state, and second C4–C20 closure is
still missing.

The homoallylic→final-imine saddle is now locally connected at DFT level. Both fine-IRC branches
were reoptimized with converged final frequencies and no imaginary modes. The forward branch has
supplied final-imine connectivity (ΔG = −11.6312 kcal mol−1), while the backward branch is a
homoallylic-imine conformer at ΔG = −14.0267 kcal mol−1. Thus the last rearrangement is supported,
but the substrate→homoallylic formation step remains unresolved and no overall imine barrier can
be inferred.
retained the −13.86 cm−1 mode. The reoptimized geometry still has bicyclic graph identity, but its
atom order is product-local: naive use of substrate-numbered distance pairs for that file is invalid.
The small imaginary mode and soft modes elsewhere limit precise entropy and barrier interpretation.

An additional stationary minimum was obtained by optimizing the backward DFT IRC branch from the
## Candidate stationary points and what they do—and do not—show

| Candidate saddle | ΔG from substrate / kcal mol−1 | Imaginary modes / cm−1 | Structural interpretation and status |
|---|---:|---|---|
| Enamine allylic H transfer (`job_d00d6804cfa64f2fbe91352afb222505`) | 63.8109 | −1579.51 | C2=C4 remains 1.340 Å and C2–C18 is 2.957 Å. It is an enamine-framework H-shift saddle, not the required C2–C18-forming/N–C18-cleaving imine-formation step. |
| First bicyclic C2–C19 closure (`job_c0de8ac1c780484588baaefceffdb5d4`) | 70.1650 | −198.91 | C2–C19 = 1.485 Å, C4–C20 = 3.618 Å. Only the first closure; it is not a complete bicyclic-product saddle. |
| Homoallylic/cyclopropane ring closure (`job_f34df78120bf42a3bcfccc0be665c975`) | 58.6591 | −990.39 | C2–C18 = 1.524 Å, C18–C19 = 2.420 Å and C4=N11 = 1.275 Å. A ring-interconversion candidate, not direct enamine-to-product conversion. |
| Homoallylic-to-final-imine H transfer (`job_1684d408bab449648b04779b4217499e`) | 71.0996 | −307.67 | C2–C18 = 1.460 Å, C20–C21 = 2.348 Å; a candidate for the last rearrangement only. |
| Alternative ring-opening saddle (`job_abcef8f3f1b64674a32087742a109495`) | 77.8396 | −382.39 | Converged first-order saddle; C18–C19 = 1.517 Å and C20–C21 = 2.461 Å. DFT IRC connectivity was not completed. |

These are stationary-point free energies relative to the substrate, **not overall family barriers**.
The 70.1650 value is now a locally connected elementary saddle height for the first C2–C19 closure,
but cannot define the bicyclic overall barrier while second C4–C20 closure and formation of its
ring-open reactant from the supplied enamine are missing. The 71.0996 value is a locally connected
last-step saddle height, but cannot define the imine overall barrier while formation of its
homoallylic precursor from the supplied enamine is missing.

The independently optimized first-closure precursor (`job_6382d5142086453caaa98f5e7662308d`) has
`E = −1141.986721808034 Eh`, `G = −1141.69344855 Eh`, hence ΔG = +51.9636 kcal mol−1. It has no
negative frequencies (lowest nonzero 17.98 cm−1), C2–C19 = 1.504 Å and C4–C20 = 3.597 Å. Automatic
RDKit perception produced an H2-separated, charge-separated representation and an anomalous 4423 cm−1
Hessian mode; therefore this state is retained as a qualified stationary precursor candidate, not as
an unqualified chemically clean intermediate. A different optimization from the DFT saddle vicinity
(`job_7adddaf7ba014ef6afbf09f020805d68`) retained a −199.15 cm−1 mode and is not a minimum.

## Path-search outcomes and connectivity

The original DFT NEB (`job_fa0bad8a88124fd8aecaedb48113063e`) was cancelled after 26913 s and supplies
no barrier. Early GFN2 NEBs reached cycle limits and were used only as guess generators. A dense,
26-image substrate-to-homoallylic GFN2 NEB (`job_9851315094d74afe803cc2e0dec34c1e`) stopped because
images 15 and 16 became too similar; it did not converge as a NEB and its splined HEI was not treated
as a TS.

RSIRFO refinement from that HEI (`job_6de553da14a44d6db9101678a8b62890`) converged at GFN2 energy
−71.14113025 Eh but had imaginary frequencies −3399.81 and −8.91 cm−1. It therefore fails the clean
first-order-saddle criterion. Its IRC (`job_4d8d8bb270d7456c9a8003da73f9af26`) descended on both
branches, but the endpoint distance audit (`job_9545d6a8e1c143fcba203d3bbfedce0c`) found both ends
already in homoallylic-like connectivity: C2–C18 about 1.50 Å, C18=C19 about 1.326 Å, N11–C18 about
2.94/3.21 Å. Neither branch returned to the supplied enamine. This search does not solve the missing
substrate-to-homoallylic step. DFT refinement from this unsuitable guess was stopped after repeated
Hessians retained multiple imaginary modes; it supplies no DFT barrier.

For the homoallylic↔cyclopropane branch, GFN2 saddle `job_9ba5017c7d604dbebf6c4ac97172fd3c` had one
−947.44 cm−1 mode. IRC `job_41bc136006904a099b2d0cd1b65fe23d` gave both ends below the saddle, and
distance audit `job_94e132594c904e0fb909ee8cbb6e1802` supports cyclopropane-like first and
homoallylic-like last branches (C18–C19 1.511 versus 1.325 Å). These endpoints were not fully DFT
optimized. Similar support exists from `job_3c3eedb2f1b143eaa4d48ba5c8d2f524` and its IRC/audit.
For homoallylic→final-imine, GFN2 saddle `job_819a97dbdf2d4d37bf8ebdfee49c9974` had one −231.06 cm−1
mode; IRC/audit `job_04b189a20a354f47afa8db228c6d6ff5` and
`job_6c06d8a6138e4efc9bcd49e8a39dafb6` support homoallylic and final-imine structural branches.
These semiempirical connections do not validate the DFT candidate energies as DFT elementary barriers.

Fine-step r2SCAN-3c/SMD(toluene) IRC calculations (`code/90_dft_irc_fine.inp`) then completed for
both the first C2–C19 closure and homoallylic→final-imine saddles. Their endpoints were audited with
`code/93_validate_dft_irc_endpoints.py`, and all four IRC branches were independently optimized with
Opt/TightOpt/Freq (`code/91_dft_branch_optfreq.inp`). The homoallylic/final IRC ended in final-imine
and homoallylic-imine connectivities; reoptimized endpoints were minima with no imaginary modes.
The first-closure IRC forward endpoint was the qualified C2–C19-closed/C4–C20-open precursor
candidate; the backward endpoint optimized to the new ring-open fluorinated-alkene minimum described
above. The initial forward displacement of the first-closure IRC rose above the saddle by 4.7187
kcal mol−1 before descending, so that numerical initial-displacement anomaly is explicitly retained;
the final descending trajectories and optimized endpoint identities, rather than the initial step,
support the local connection. The backward IRC ended below the saddle at −1142.083840867143 Eh and
subsequently optimized to −1142.121786454408 Eh. These results validate the two local elementary
connections only; they do not supply either complete product-family route.

The second bicyclic C4–C20 closure was not validated. An early xTB attempt failed in SCF/postprocessing;
a later GFN2 stationary point had only a small −15.4 cm−1 mode and a short/problematic IRC. DFT OptTS
`job_c0da9fc6e0c940f694ae40793a1a9947` reached its 70-cycle limit before frequencies. Restart
`job_4dcfca955dbc4b5cab3f85c70a55bc3a` repeatedly retained only low imaginary modes (about −21 cm−1),
not a clear closure mode, and was stopped without a converged saddle.

## Molecular/electronic evidence relevant to the competition

The endpoint Mayer bond orders directly document the required bonding reorganization. For substrate →
bicyclic: C2=C4 1.7666 → C2–C4 1.0960, C19=C20 1.8748 → C19–C20 1.1007, with new C2–C19 1.0960 and
C4–C20 0.9962. For substrate → final imine: C4–N11 0.9420 → C4=N11 1.7260, N11–C18 0.9506 → 0.1321,
C2=C4 1.7666 → C2–C4 0.9686 and new C2–C18 0.9274. These values confirm that both products require
substantial multi-bond rearrangement; neither net reaction is adequately described by a single
isolated H transfer.

Kohn–Sham HOMO–LUMO gaps are 3.1899 eV (substrate), 3.4475 eV (bicyclic) and 3.2593 eV (imine).
Together with the structural results, they show that the reaction creates different closed-shell
bonding patterns rather than simply stabilizing an unchanged chromophore. They are descriptors only:
a larger or smaller KS gap is not an activation barrier and does not prove a pericyclic, polar or
diradical mechanism. The calculations do not establish whether C–C bond formation is concerted or
stepwise, and no spin-surface crossing or multireference treatment was performed.

## Limits on extrapolation to experiment

The model covers one substrate, selected conformers and selected candidate paths in implicit toluene.
It omits a full DFT conformer/path ensemble, explicit solvent dynamics, tunneling and non-equilibrium
solvent reorganization. Large computed candidate heights cannot be converted into an experimental
80 °C yield or selectivity, especially because both required route sequences are incomplete. Even a
complete transition-state model would predict product ratios only under stated kinetic assumptions;
thermodynamic product stability is not sufficient. No supplied experimental preference or yield was
used to choose a mechanism.

## Execution and reproducibility

All scientific calculations and numerical analyses were managed MCP jobs. The resource ceiling was
48 logical CPUs, 204800 MiB RAM and no GPU. Endpoint jobs generally used 8 CPU ORCA decks with PAL8
and `%maxcore 1800`; GFN2 searches used one CPU. Late connectivity work temporarily filled all 48
CPUs. Several non-progressing or demonstrably unsuitable late jobs were cancelled after preserving
their logs and geometries; cancellation was not treated as scientific evidence. The native input
decks, native stdout/Hessian/XYZ outputs, mapping/analysis code and final audit files are linked by
path, SHA-256 and locator in `results.json`. Notable infrastructure failures included undeclared
JobContext outputs, an incorrect runtime name, unsupported pysisyphus CLI flags, ORCA CPU/PAL mismatch,
and an initial imine map/hydrogen-transfer error; corrected managed jobs, not failed requests, supply
the reported values.

## Bottom line

At 298.15 K in the chosen implicit-solvent harmonic model, the supplied imine is more stable than the
bicyclic product by 8.9319 kcal mol−1, and a distinct homoallylic imine intermediate is lower still.
The calculations identify meaningful C–C closure, ring-interconversion and H-transfer stationary
points. Fine-step DFT IRC and endpoint optimization establish the local homoallylic→final-imine
H-transfer connection and the local first-C2–C19-closure connection; the latter led to a new
ring-open minimum at −22.5190 kcal mol−1 relative to substrate. No complete supported path from the
common starting enamine to either supplied product was found. Therefore the kinetic winner, both
overall free-energy barriers and any experimental product ratio remain unresolved. Reporting a
preferred family from the reaction energies alone would be unjustified.
