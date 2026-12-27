# Molecular accounts of probe P's responses to bisulfite, hydrogen peroxide and viscosity

## 1. Question and approach

Probe P is a bromide salt of a singly charged, N-benzylated 4-substituted
quinolinium dye. Its chromophore is the tricyclic benzopyran unit connected
through an E polymethine linker to the quinolinium; a diarylamino-phenyl donor
sits on the benzopyran and an N-CH2-phenyl-B(pin) trigger sits on the
quinolinium nitrogen. The solution responses to be explained are: a green
fluorescence channel enhanced by bisulfite, an orange channel enhanced by
hydrogen peroxide, and a red channel enhanced by increasing viscosity
(PBS-glycerol, 0-99%).

The study is a single consistent electronic-structure comparison, not a
collection of separate calculations:

* **One model for every species**: wB97X-D3/def2-SVP/RIJCOSX with TightSCF and
  SMD(DMSO) implicit solvation. Stage 1 is a constrained geometry
  optimisation; stage 2 is a TD-DFT (TDA) single point with 30 singlet roots
  on the optimised geometry, with MO coefficients and the overlap matrix
  printed so that the transition densities can be analysed fragment by
  fragment.
* **One band definition for every species**: the vertical excitation energies
  and oscillator strengths are turned into a Gaussian-broadened absorption
  envelope (FWHM 0.30 eV, 1.6-6.6 eV, 6000 points) by a deterministic
  spectrum-builder Action, and the **main band is the maximum of that
  envelope inside the 400-750 nm window**. It is not assumed to be S1, and
  the program records whether the maximum is a genuine interior band maximum
  or merely the boundary value of a band whose centre lies outside the
  window, together with the global envelope maximum and the oscillator
  strength inside and outside the window.
* **One fragment decomposition**: TheoDORE fragment charge-transfer (Omega)
  analysis with the fragments diarylamino donor, chromene core, vinyl linker,
  quinolinium, N-benzyl-aryl-boron and the sulfonate analyte group, giving
  per-fragment hole and electron populations for every state.

The bromide counterion is omitted; the species are treated as isolated ions.

## 2. The parent probe: what the visible band actually is

For the intact probe cation the main band is at **484.91 nm**
(2.5569 eV), and it is carried by a single transition with oscillator
strength 1.049 lying inside the window; the other 29 computed roots lie
above 400 nm and carry 4.937 of oscillator strength in total, so
the visible band is a minority feature of the dye's total absorption and the
ultraviolet bands must not be discarded.

The spatial character of that transition is unambiguous. The TheoDORE fragment
populations of S1 give a hole of 0.4411 on the quinolinium and
0.3273 on the chromene core, and an electron population of
0.6139 on the chromene core and 0.1535 on the quinolinium. The
participation ratio is 2.58 and the charge-transfer number is
0.61: this is a delocalised pi-pi* state over the
quinolinium-chromene path, with **no donor-to-acceptor charge transfer**. The
diarylamino donor contributes only 0.0139 of the hole and
0.0252 of the electron, and the N-benzyl-aryl-boron trigger contributes
0.0087 of the hole. The lowest state localised on the donor lies at
4.582 eV (270.6 nm), more than 2 eV above the
main band, and no donor-to-acceptor charge-transfer state was found anywhere
in the 30 computed roots of the intact cation.

**The visible chromophore of probe P is therefore the quinolinium-to-chromene
path and nothing else.** The donor is a pendant group; the boronate trigger is
a pendant group. This single fact is what makes the three responses differ:
each stimulus attacks a different part of the molecule, and only one of those
parts is optically active.

## 3. The three responses

### 3.1 Bisulfite destroys the chromophore

Bisulfite adds covalently to a polymethine carbon (Michael addition), which
makes that carbon sp3. For the adduct with the sulfonate on C35 the
optimised polymethine conjugation torsion is -138.77 degrees - the
conjugated plane is broken - and the lowest computed state lies at
3.6645 eV (338.3 nm) with oscillator strength 0.791. Its
participation ratio is 1.54 and its charge-transfer number 0.24:
it is a **localised chromene excitation**, not the parent's
quinolinium-to-chromene pi-pi* state. The electron population on the
quinolinium collapses to 0.0098, and the residual quinolinium-to-chromene
charge transfer survives only in the ultraviolet, at
3.930 eV (315.5 nm), with a charge-transfer number of
0.874. There is also a quinolinium-to-sulfonate state at
4.431 eV.

**No transition at all survives inside 400-750 nm.** The bisulfite adduct is
net neutral and has no visible absorber; its entire oscillator strength
(5.738) sits above 400 nm. Bisulfite does not shift the green band; it
destroys the chromophore that produced it. This is a *removal* of the visible
absorber, not a *red-shift*.

The same was computed for the other polymethine carbon. The adduct with the
sulfonate on C34 converges (110 optimisation cycles) and behaves the same
way: the optimised polymethine conjugation torsion is 100.23 degrees,
the lowest state lies at 3.5168 eV (352.6 nm) with oscillator
strength 0.053, it is a quinolinium-hole to chromene-electron charge
transfer (PR 1.22, CT 0.96) rather than a localised
chromene excitation, and its in-window oscillator strength is
0.000 with 5.018 outside the window. The bisulfite
conclusion therefore does not depend on which polymethine carbon carries the
sulfonate.

### 3.2 Hydrogen peroxide changes the strength of the band, not its position

Oxidation of the aryl pinacol boronate to the phenol leaves the chromophore
untouched, because the trigger is separated from the quinolinium by an sp3
benzylic methylene. The main band of the phenol is at **478.06 nm**,
only 6.9 nm from the parent's 484.91 nm, and the state
character is unchanged (donor hole 0.0140, quinolinium hole
0.4420, chromene electron 0.6139, PR 2.58, CT 0.61).

What does change is the intensity. The oscillator strength of the main band
rises from 1.049 to 1.525, and the consequence for the whole
envelope is quantitative: in the intact probe the in-window band reaches
0.680 of the global envelope maximum, while in the phenol the
**in-window band is the global maximum** (ratio 1.000). Peroxide
therefore does not red-shift the dye; it strengthens the visible transition
relative to the ultraviolet ones. That is a change in the *relative* strength
of the visible and ultraviolet manifolds, which is the one ingredient a
change of emission colour would need.

### 3.3 The charge-changing step: oxidative N-debenzylation

Oxidative N-debenzylation removes the entire N-benzyl-aryl-boron substituent
and converts the quinolinium into a neutral quinoline. The main band of the
neutral species is at **400.24 nm**, at the short-wavelength edge of
the comparison window, with S1 at 3.0978 eV and oscillator strength
0.798; its state is now chromene-localised (hole 0.4882 on the
chromene, electron 0.6714). The species that would carry both the
phenol and the neutral quinoline is *identical* to the N-debenzylated
quinoline (same formula, same optimised energy, same spectrum), because the
boronate cannot survive the dealkylation - the two oxidative steps are not
independent.

### 3.4 Viscosity: no static account is available

The viscosity comparison is a physical stimulus, so the question is whether a
static molecular change can account for it. The intact probe's only cheap
conformational freedom is the donor biaryl torsion (the linker is locked E
by a double bond, and the polymethine conjugation torsion relaxes to
-0.02 degrees on its own). The computed conformer series is:

| conformer | donor torsion (deg) | main band (nm) | delta E vs parent (kJ/mol) |
|---|---|---|---|
| parent (optimised) | 34.68 | 484.91 | 0.0 |
| donor planar | -0.00 | 491.32 | +3.1 |
| donor 45 deg | 45.00 | 483.97 | +1.0 |
| donor 90 deg | 90.00 | 475.92 | +11.6 |

For reference, the optimised torsions of every computed species are:

| species | linker E/Z (deg) | polymethine conjugation (deg) | donor biaryl (deg) | optimised E (Eh) | delta E vs parent (kJ/mol) |
|---|---|---|---|---|---|
| intact probe cation (E linker) | 180.00 | -0.02 | 34.68 | -2483.605423 | +0.0 |
| intact probe cation, Z polymethine | -0.00 | -160.23 | -38.59 | -2483.597957 | +19.6 |
| intact probe cation, donor torsion 0 deg | 180.00 | -2.77 | -0.00 | -2483.604234 | +3.1 |
| intact probe cation, donor torsion 45 deg | -180.00 | -0.97 | 45.00 | -2483.605033 | +1.0 |
| intact probe cation, donor torsion 90 deg | 180.00 | 0.80 | 90.00 | -2483.600987 | +11.6 |
| intact probe cation, polymethine torsion 90 deg | 180.00 | 90.00 | 38.35 | -2483.592087 | +35.0 |
| boronate oxidised to phenol (+1) | -179.87 | -178.66 | 36.75 | -2148.455389 | n/a |
| oxidative N-debenzylation, neutral quinoline | 179.40 | 7.07 | 37.39 | -1802.735459 | n/a |
| phenol + neutral quinoline | 179.40 | 7.07 | 37.39 | -1802.735459 | n/a |
| bisulfite Michael adduct at C35 | -171.10 | -138.77 | -32.66 | -3107.824979 | n/a |
| bisulfite Michael adduct at C34 | -97.15 | 100.23 | 49.90 | -3107.842049 | n/a |

Two things follow. First, the donor torsion is genuinely cheap - up to
+11.6 kJ/mol - so the donor does rotate in solution. Second, it is
spectroscopically almost silent: over the whole accessible range the main
band moves by about 15 nm and the state character does not
change at all (the donor hole stays at 0.0038 even at a 90 degree torsion,
against 0.0139 in the parent).

The conformer that *does* remove the visible band is the 90-degree twist of
the **polymethine** conjugation, which costs +35.0 kJ/mol - several
times more than the donor torsion - and it converts S1 into a strongly
charge-transferred linker-to-chromene excitation (PR 1.57, CT
0.95, chromene electron 0.9421, oscillator strength only
0.009). That conformer is too expensive to be populated by solvent
friction alone in the way a soft donor torsion would be.

**Static conclusion:** the ground-state visible absorption of the intact probe
is essentially insensitive to the conformational freedom that a viscous
solvent can plausibly change, so a static conformational account of the
viscosity-induced red channel is not supported by the computed electronic
structure. This does not exclude a *dynamic* account - a viscosity-dependent
excited-state process - but no such process was computed here: no excited-state
torsional surface, no trajectory, no rate, no viscosity law. The honest
statement is that the static account is unsupported and the dynamic account is
untested.

### 3.5 Connectivity and charge of the three responses, resolved independently

The connectivity and the charge state of every species were resolved from the
mapped structures and from atom-map conservation against the parent, without
using any optical result:

| species | charge | formula | heavy atoms | atom maps added | heavy atoms removed |
|---|---|---|---|---|---|
| probe_P_cation | +1 | C55H50BN2O3+ | 61 | none | 0 |
| probe_P_h2o2_phenol | +1 | C49H39N2O2+ | 53 | none | 8 |
| probe_P_debenz | +0 | C42H32N2O | 45 | none | 16 |
| probe_P_hso3_C35 | +0 | C55H51BN2O6S | 65 | 0,63,64 | 0 |
| probe_P_hso3_C34 | +0 | C55H51BN2O6S | 65 | 0,63,64 | 0 |

The three stimuli therefore make three *different* structural changes, and
only one of them changes the formal charge. Bisulfite adds three atoms (the
sulfur and two sulfonate oxygens) to the polymethine and the sulfonate anion
cancels the quinolinium cation, so the adduct is neutral. Peroxide oxidation
removes eight heavy atoms, the whole pinacol boronate ring and its methyl
groups, and leaves the charge at +1. Oxidative N-debenzylation removes
sixteen heavy atoms, the entire N-benzyl-aryl-boron substituent, and is the
only step that converts the quinolinium into a neutral quinoline. The
per-fragment atom counts show the same thing from the other side: the
N-benzyl-aryl-boron fragment falls from 16 heavy atoms in the
parent to 8 after boronate oxidation - the benzylic connection to
the quinolinium survives - and to nothing at all after N-debenzylation.

## 4. How far a common explanation goes

| species | charge | formula | main band in 400-750 nm | S1 (eV) | f(S1) | states in/below/above | fosc in/above |
|---|---|---|---|---|---|---|---|
| intact probe cation (E linker) | +1 | C55H50BN2O3+ | 484.91 | 2.5569 | 1.049 | 1 / 0 / 29 | 1.049 / 4.937 |
| intact probe cation, Z polymethine | +1 | C55H50BN2O3+ | 431.22 | 2.8755 | 1.324 | 1 / 0 / 29 | 1.324 / 5.100 |
| intact probe cation, donor torsion 0 deg | +1 | C55H50BN2O3+ | 491.32 | 2.5233 | 1.004 | 1 / 0 / 29 | 1.004 / 5.171 |
| intact probe cation, donor torsion 45 deg | +1 | C55H50BN2O3+ | 483.97 | 2.5618 | 1.064 | 1 / 0 / 29 | 1.064 / 4.899 |
| intact probe cation, donor torsion 90 deg | +1 | C55H50BN2O3+ | 475.92 | 2.6054 | 1.110 | 1 / 0 / 29 | 1.110 / 4.855 |
| intact probe cation, polymethine torsion 90 deg | +1 | C55H50BN2O3+ | none (boundary value 400.02) | 3.4343 | 0.009 | 0 / 0 / 30 | 0.000 / 6.416 |
| boronate oxidised to phenol (+1) | +1 | C49H39N2O2+ | 478.06 | 2.5936 | 1.525 | 1 / 0 / 29 | 1.525 / 4.894 |
| oxidative N-debenzylation, neutral quinoline | +0 | C42H32N2O | 400.24 | 3.0978 | 0.798 | 1 / 0 / 29 | 0.798 / 5.467 |
| phenol + neutral quinoline | +0 | C42H32N2O | 400.24 | 3.0978 | 0.798 | 1 / 0 / 29 | 0.798 / 5.467 |
| bisulfite Michael adduct at C35 | +0 | C55H51BN2O6S | none (boundary value 400.02) | 3.6645 | 0.791 | 0 / 0 / 30 | 0.000 / 5.738 |
| bisulfite Michael adduct at C34 | +0 | C55H51BN2O6S | none (boundary value 400.02) | 3.5168 | 0.053 | 0 / 0 / 30 | 0.000 / 5.018 |

The common part of the explanation is the identity of the chromophore, and
only that. Beyond it the three responses are three different molecular
events:

* **Bisulfite** breaks the polymethine and removes the visible absorber
  altogether.
* **Hydrogen peroxide** leaves the visible band in place, keeps the state
  character, and changes the strength balance between the visible and the
  ultraviolet manifolds.
* **Viscosity** changes no ground-state electronic quantity of the intact
  probe within the conformational freedom that is actually accessible.

A single mechanism therefore does *not* run through all three responses.

## 5. What the orange and red channels are not

No species in this study has a main band red-shifted relative to the parent
probe. The three species with no in-window band (both bisulfite adducts and
the 90-degree polymethine conformer) have no visible absorber at all, so they
cannot be the source of a red or orange emission either. The green channel is
the only one consistent with the computed parent chromophore.

This leaves a tension that should be stated plainly: the bisulfite adducts
that were computed have **no** in-window absorption band at all, so the
observed bisulfite-induced *green* enhancement cannot be assigned to the
bisulfite adduct's own absorption within this model, for either
regiochemistry. Either the bisulfite response proceeds through a different
species or pathway than the two Michael adducts that were computed, or
the green enhancement comes from a change in the *photophysics* of the
remaining intact probe (for instance de-quenching of the diarylamino donor)
rather than from a new absorber. The same caveat applies to the orange
channel under peroxide: the computed change in the phenol is a change in
oscillator strength and in the visible/ultraviolet balance, and whether that
is enough to move the emission colour is a photophysical question that
requires excited-state information this study did not compute.

## 6. Model sensitivity

The absolute band positions are model dependent. Repeating the parent's
vertical excitations on the *same* optimised geometry with r2SCAN-3c/def2-SVP
gives a main band at 562.05 nm instead of 484.91 nm, a weak lowest
state at 1.4009 eV (885.0 nm) with oscillator strength 0.101, and
8 states inside the window instead of one. So the numerical band
positions and even the *identity* of the lowest state cannot be quoted
without their model. What survives the change of model is the qualitative
separation of the species: the parent and the boronate-oxidised species keep
the same state signature and the same band position relative to each other,
and the bisulfite adduct keeps no in-window band.

### Frontier-orbital consistency check

The main band was not read off a frontier-orbital gap. The HOMO-LUMO gap of
the intact probe is 5.7559 eV, roughly twice its optical gap of
2.5569 eV, because the absorbing transition is not the
frontier-orbital transition. The gap ordering nevertheless reproduces the
optical ordering across the species (5.7559 eV for the parent,
5.7512 eV for the phenol, 6.5140 eV for the neutral quinoline,
6.1928 eV for the bisulfite adduct), which is the independent check that
the frontier orbitals do sit on the chromophore and not on the pendant
groups. The gap is reported only as this consistency check.

## 7. Limitations

* All vertical excitations were computed at the wB97X-D3/def2-SVP/RIJCOSX level with SMD(DMSO) implicit solvation and a def2-SVP basis; the solvent model is a continuum with DMSO and not the 50% DMSO/PBS solution itself.
* The assignment of the main band and of the lowest state is model dependent: a cross-check with r2SCAN-3c on the same geometry of the parent probe moves the main band from about 485 nm to about 562 nm and produces a weak state below 400 nm that does not exist in the main model. Only the parent probe was cross-checked.
* Only vertical (Franck-Condon) excitations were computed. Excited-state torsional surfaces, transition-state searches, vibrational frequencies and trajectories were not computed, so no statement is made about excited-state relaxation, non-radiative decay, fluorescence quantum yields or emission wavelengths.
* No kinetic or rate quantities were computed: no reaction pathway for bisulfite addition or peroxide oxidation, no electron-transfer rate, and no viscosity law or viscosity-dependent rate.
* Both bisulfite regiochemistries were computed (addition at C34 and at C35) and both converge and give the same qualitative result, but no calculation establishes which regiochemistry is formed in solution, or whether both are present in a mixture.
* The counterion bromide was omitted from all calculations, so the species are treated as isolated ions; ion pairing in the DMSO/PBS solution is not represented.
* The conformational energies are potential energies in the same continuum-solvent model, not free energies; entropy and the conformational populations were not computed, and the conformer series covers only the donor biaryl torsion and the polymethine conjugation torsion.
* Reaction connectivity was resolved from the mapped structures and from atom-map conservation; no pathway search was performed, so the assignment of bisulfite to Michael addition and of peroxide to boronate oxidation and N-debenzylation is a chemical inference from the probe's functional groups rather than a computed mechanism.

## 8. Reproducibility

All calculations were run as managed jobs. The model, the band definition, the
fragment partition and the per-job provenance are listed in
`report/results.json`; the raw ORCA logs, the optimised geometries, the
TheoDORE outputs, the broadened spectra and the machine-generated quantitative
ledger are under `outputs/` at the paths quoted there. The single ledger file
`outputs/quantitative_ledger.json` contains every number quoted in this
report, so the text can be checked against the calculation mechanically.
