## Scientific question
For the two neutral, Z-configured donor–acceptor–borane luminophores CZ-CS-TAB and AN-CS-TAB, what is the electronic character of the lowest singlet excited state, and how does changing the donor from carbazole to anthracene alter its spatial distribution, transition energy, and environmental sensitivity so as to interpret the supplied solution emission behaviour and contrasting solvent response?

Develop an evidence-supported account for both molecules that connects their molecular electronic structure, lowest singlet transition energies and spatial excitation character to the supplied solution observations. Assess what your calculations establish and what remains an interpretation.

## Input files
- `data/system.json`: Neutral molecular identities, solution conditions and observed solvent response.

## Scope
The complete starting identities, conditions and observations are in `data/system.json`:

CZ-CS-TAB: (Z)-2-(4'-(dimesitylboraneyl)-2',3',5',6'-tetramethyl-[1,1'-biphenyl]-4-yl)-3-(9-hexyl-9H-carbazol-3-yl)acrylonitrile; neutral closed-shell molecule with Z C=C configuration.

AN-CS-TAB: (Z)-3-(anthracen-9-yl)-2-(4'-(dimesitylboraneyl)-2',3',5',6'-tetramethyl-[1,1'-biphenyl]-4-yl)acrylonitrile; neutral closed-shell molecule with Z C=C configuration.

Solution photophysics measured in dichloromethane at 10 µM with 385 nm excitation and in a solvent-polarity series: hexane, toluene, THF, dichloromethane, acetonitrile, methanol.

CZ-CS-TAB emission red-shifts from 440 nm in hexane to 475 nm in acetonitrile, whereas AN-CS-TAB emission maxima are nearly invariant across the same solvent series, with a broader band in hexane.

The names specify the full molecular graphs and alkene configurations. Treat mesityl as 2,4,6-trimethylphenyl. Preserve the neutral molecules, their substituents and their stereochemistry; disclose and justify any approximation to the full systems. Choose and document your own starting structures and physical models.

The comparison concerns the two molecular systems in solution and the stated solvent observations. A quantitative emission maximum for AN-CS-TAB is not supplied. Interpret its response at the qualitative level supported by those observations. Relate transition energies to a clearly defined physical observable and distinguish absorption from emission. Claims about aggregation, solid-state packing, mechanical response or chemical reactions are outside this question.

The calculated comparison concerns lowest-singlet vertical excitations and their qualitative relationship to the supplied solution observations; a computed absorption wavelength is not a fluorescence prediction.

## Required results
Resolve how donor replacement changes the electronic nature, spatial organization and energy of the lowest singlet excitation, and use the comparison to explain the contrasting solvent response. Give an account supported for both complete molecules that distinguishes the computed vertical optical response from the supplied emission observations and the strength of their proposed connection.

Formulate the research approach yourself and select the hypotheses, models, calculations and analyses needed to answer the question within this scope. Support the final scientific account with actual computational evidence, consistent physical definitions and comparison conditions, and explicit assumptions and limitations.

Continue the research until you reach the final conclusions; do not end prematurely by submitting an unfinished report.

## Submission
Follow `submission_schema.json` and `submission_guide.md`. Submit `report/results.json`, `report/report.md` and their referenced native calculation and analysis artifacts.
