# Computational route

## 1. System and scope

Use the full amidine, benzil, observed imidazolone and BF3·OEt2 identities and conditions in `data/system.json`. The observed product is a fact to explain. Preserve the tetraphenyl inventory; a complete catalytic turnover model and quantitative yields are outside the shared task.

## 2. Candidate routes and hypotheses

Define the amidine imine N as its initially =NH nitrogen and the amine N as the initially NH-phenyl nitrogen. Test carbonyl attack by each nitrogen with and without BF3 coordination. A candidate sequence consists of initial N-C addition, proton transfer to a carbonyl oxygen, intramolecular second N-C formation to a diol ring, hydroxyl departure and phenyl migration. Examine cis/trans diol alternatives, hydroxyl departure at either carbonyl-derived carbon and the corresponding migration alternatives.

Map the carbonyl-derived ring carbon adjacent to N-phenyl separately from the one adjacent to the other N; use these graph relationships for consistent mapping. Track the migrating phenyl and both oxygen atoms.

Use neutral singlet reactant/whole-assembly candidates. The balanced net organic reaction is `amidine + benzil -> imidazolone + H2O`. For assisted profiles, use `amidine + benzil + BF3·OEt2` as the declared inventory; states modeled with BF3 bound to substrate must also retain separated OEt2 in the energy ledger. A charge-separated hydroxyl-loss description contains a cationic organic fragment and an anionic BF3-bound hydroxyl fragment, totaling zero charge; distinguish this representation from a neutral contact assembly. Do not subtract the isolated cation from a neutral reactant alone.

## 3. Scientific methods

Determine DFT minima, transition structures, frequency/connection evidence and solution free energies for nitrogen addition, proton transfer, ring formation, hydroxyl departure and rearrangement. Compare nitrogen-attack, diol, departure and migration alternatives. Include BF3, ether, protons and water consistently when comparing assemblies and the neutral product-containing endpoint.

## 4. Calculation stages and dependencies

1. Distinguish the amidine imine nitrogen (=NH) from its amine nitrogen (NH–phenyl), and distinguish the two benzil carbonyl carbons/oxygens by their eventual ring neighbors. Compare the alternative initial nitrogen attacks with and without BF3 assistance. For the unassisted imine-N attack, include the concerted N–C formation/N–H transfer to carbonyl oxygen candidate; do not impose the stepwise assisted sequence on every alternative.
2. In the imine-attack branch, follow N–C addition and transfer of the iminium H to the coordinated oxygen. Then examine attack of the remaining nitrogen on the other carbonyl to form the five-membered diol framework, retaining both cis and trans arrangements. Follow both starting N–H hydrogens into the O/H inventory rather than removing them implicitly.
3. Examine BF3 coordination at the alternative hydroxyl sites and C–OH departure. Follow the candidate in which adjacent phenyl migration and carbonyl reformation are coupled to transfer of the retained hydroxyl H to [BF3···OH]−. Compare the alternative product connectivity through both [BF3···OH]−-assisted and unassisted rearrangements, distinguishing their N/O proton placements and the corresponding migrating phenyl. Keep BF3, water and ether spectator terms where needed to compare different assemblies; do not subtract unlike-composition structures as though they were the same reaction inventory. No connectivity or energetic preference is assigned in advance.
4. Connect the rearrangement to the neutral imidazolone identity. Keep all four phenyl groups; distinguish the protonated carbonyl/product-containing ion pair from the neutral endpoint. The net organic balance includes water, while assisted models also retain BF3 and any separated ether. A charge-separated intermediate must be accompanied by its complementary charged fragment.
5. Compare connected branches on a balanced inventory and assess the role of BF3 using the actual alternatives and electronic evidence. Define any additional association/proton-exchange representation explicitly in the balanced molecular profile.

## 5. Validation and troubleshooting

Confirm all atoms, H transfers, charges and spectator terms at each step. Verify the intended mode and reaction connection for a claimed saddle; an imaginary frequency unrelated to the bond changes is insufficient. If a search returns another conformer or connectivity, retain and identify it rather than relabeling it as the requested candidate. Generate missing endpoints from this run's path or independent construction.

Diagnose difficult proton transfer or ion-pair searches through constrained approaches and endpoint checks, without declaring a sampled maximum a saddle. Retain different conformational branches when they affect a comparison. No named intermediate inventory or fixed number of calculations is a scoring condition.

## 6. Analysis

Place each assembly plus spectators on one atom-balanced Gibbs reference and separately report `G(TS)-G(preceding minimum)` where a local barrier is discussed. For the product-containing endpoint include the conserved BF3/water/ether inventory. Identify the highest common-reference region without converting it directly into a macroscopic rate-determining step.

Use the actual alternative-route and bonding evidence to explain connectivity selection and the reagent's role. Do not infer branch fractions or a complete turnover cycle from a finite profile.
