## Scientific question

What ground-state electronic and bonding model is supported for the supplied nickel complex, and what oxidation-state interpretation follows from that model?

## Input files

- `data/complex4_identity.json`: all 165 atom identities and adjacency for neutral C87H72Cl2N2NiO, including the two axial chlorides. Adjacency defines identity, not bond order or electron distribution.
- `data/problem_context.json`: the scientific boundary and input limitations.

## Scope

Retain the full composition, charge and connectivity, including both axial chlorides. Construct and justify three-dimensional models from the supplied identity. Investigate the isolated molecule's electronic state and bonding under a clearly stated model. Compare alternatives using consistent geometry/state and electronic-energy references; label any thermal or medium extension separately.

The task supplies identity and adjacency, not Cartesian coordinates, a ground-state assignment or an oxidation-state answer. Bond orders and electronic distributions remain to be investigated. Choose computational methods and representations independently; no particular geometry template, electronic starting guess or convergence outcome is prescribed. Water-reactivity pathways, aromaticity, complete spectroscopy and rates are outside scope.

## Required results

The order of the scientific results below does not prescribe the investigation or calculation sequence.

1. Determine the ground-state spin/electronic description and explain how quantitative state evidence distinguishes it from credible competing descriptions. State the energy definitions, references and finite scope of the conclusion.
2. Identify and explain the principal coordination environments relevant to metal bonding and valence, covering the axial chloride and equatorial macrocycle environments. Choose the electronic representation and organization of the analysis. Establish their physical bonding character and participation with actual evidence; bond indices or atomic populations alone are not those interpretations. No exhaustive decomposition of every inequivalent bond or orbital channel is required.
3. Give a self-consistent formal valence account and relate it to the calculated electronic structure. Distinguish formal charge bookkeeping from fractional orbital populations.
4. Determine how far the electronic evidence identifies a physical nickel oxidation state, and explain the supported limitations in relation to the formal account and metal–ligand electronic structure.

Choose the hypotheses, computational methods and analyses needed to answer these questions. Support the final account with actual native evidence, consistent physical definitions and explicit limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission

Submit `report/results.json`, `report/report.md` and the referenced native calculation and analysis artifacts following `submission_schema.json` and `submission_guide.md`. The report and structured results must state the same final conclusions; distinguish withdrawn exploratory hypotheses from final assertions.
