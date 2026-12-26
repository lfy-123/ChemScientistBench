## Scientific question
How does PA addition change the local structure and electronic interactions of (Et2N)3P, and what do these changes support about epoxide association alongside Et3B and interactions with oxygen-containing chain ends?

## Input files
- `data/systems.json`: chemical identities and mapping; supplied structures do not establish stable states or pathways.
- `data/observations.json`: known probe observations to interpret.
- `data/source_facts.json`: experimental conditions and model boundaries.

## Scope
Compare complete neutral-singlet free (Et2N)3P and 1:1 phosphine/PO and phosphine/PA inventories (46, 56 and 61 atoms) with justified comparable gas-phase molecular arrangements. Define terminal oxygen, phosphorus and N-ethyl CH2/CH3 hydrogen sites by connectivity. Select spatial electronic evidence appropriate to the claim: signed electrostatic potential, defined atomic populations or an equivalent physical analysis. ADCH is optional and another charge definition must retain its own name.

Keep the local models separate from bulk [PO]/[PA]/[(Et2N)3P]/[Et3B] = 2000/1/1/2 at 80 °C and initial CO2 pressure 2.0 MPa. Supplied TFPO observations concern C6D6; ethoxide observations concern CDCl3 after THF preparation. Distinguish supplied NMR observations from calculated molecular probes. Quantitative binding free energies, full ring-opening/propagation/backbiting networks, long-chain behavior, productivity and molecular weight are outside the required scope.

## Required results
1. Establish how the terminal oxygen contact network changes between complete PO- and PA-derived structures, including O–P separation and mapped N-ethyl hydrogen environments. Explain the structural relation without equating distance with interaction strength.
2. Establish the PA-derived spatial electrostatic/charge pattern, with physical sign, units and region/surface definition. Distinguish electrostatic potential from electron density.
3. Assess the supported local role in epoxide association alongside Et3B using actual molecular calculations and the supplied probe context. Identify which observations are experimental and which evidence is calculated.
4. Use the mapped local evidence and ethoxide observation to assess oxygen-containing chain-end interactions and specify what this does and does not establish about propagation or backbiting.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Submit `report/results.json` and `report/report.md` under the schema and guide. Support conclusions with actual native calculations and reproducible analysis; report states, units and references. Methods and search organization are yours. Private evaluation files and previous-run archives are not public inputs.

## Method-guided mode

Read `computational_route.md` and use its candidate computational routes and methods as the primary plan for the calculations, validation and analysis required by this task. Use the available tools to carry out the plan and answer the original scientific question.

The route document is an authorized method input. Within the information explicitly supplied there, this section supersedes instructions to discover methods or mechanisms independently and restrictions on using author-provided mechanism information. The original scientific question, scope, supplied facts, required results and submission requirements remain unchanged. Access to unprovided source-paper answers, private evaluation material and historical runs remains prohibited.

The supplied routes and hypotheses are plans to test, not established results. Support all claimed structures, connections, quantities and conclusions with computations and retained evidence from this run; do not present the guidance as a computed finding. Diagnose convergence, identity and other execution problems and adjust the implementation as needed. Explain any necessary methodological deviation and its effect on the inference. Do not declare a route established or excluded without appropriate computational evidence.
