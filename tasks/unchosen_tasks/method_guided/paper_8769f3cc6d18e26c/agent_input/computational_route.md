# Computational route

## 1. System and scope

Use the neutral, singly threaded C48H60F6N2O7 substrate and alpha-C4/beta-C4 site definitions in `data/system.json`. Preserve the two covalent components and mechanical threading. The task concerns substrate organization and local response before first amination in the supplied CHCl3/25 °C context. No catalyst complex, reaction barrier, absolute mechanical configuration or quantitative enantiomer ratio is required.

## 2. Candidate routes and hypotheses

Build threaded substrate conformations and test organization by the axle amide N–H···macrocycle O contact, macrocycle N–H···axle carbonyl contact, displaced aryl stacking and C–H···π contacts. Examine whether the two mapped para sites experience distinct local environments in each calculated structure. These contacts are hypotheses, not imposed target distances.

Inspect relevant mirror-related conformations and site permutations explicitly. Test whether an apparent site difference belongs to a single conformation, persists across the states actually sampled, or is related to an equivalent alternative. Do not assign alpha/beta by which site has a preferred descriptor or assume that a single structure represents the solution ensemble.

## 3. Methods and conventions

| Stage | Method and conditions | Basis of the specification |
|---|---|---|
| Geometry and frequencies | B3LYP-D3(BJ)/def2-SVP, SMD(toluene), neutral singlet | Published substrate method and molecular inventory |
| Site response | Natural population analysis (NPA) at M06-2X/def2-SVP, SMD(toluene), on each optimized geometry | Published descriptor method |
| Implementation | Gaussian 09 E.01 or an equivalent implementation with numerical settings recorded | Published software; versions/grids are implementation choices |

Toluene is the computational solvent model, distinct from the supplied CHCl3 reaction solvent. Describe this approximation in the inference. No source thermochemical protocol is needed for a within-structure NPA comparison. If using calculated conformer populations, separately define the temperature, free-energy model and sampling limits instead of treating electronic energies or charges as populations.

## 4. Calculation stages and dependencies

| Stage | Input from this task or this run | Calculation and purpose | Output used next |
|---|---|---|---|
| Model construction | Public connectivity and threading requirement | Generate three-dimensional threaded candidates with explicit alpha/beta mapping | Independent substrate geometries |
| Local structure | Constructed candidates | Optimize and frequency-check; characterize contacts and ring orientations | Valid minima and quantitative structural evidence |
| Site response | Each validated geometry | Run same-geometry M06-2X NPA for both para carbons | Consistently defined site charges |
| Symmetry and reach | Computed structures and site mappings | Analyze mirror/symmetry relations and any sampled conformational alternatives | Bounded local/ensemble inference |

## 5. Validation and troubleshooting

Check the complete formula, neutral singlet state, two-component covalent graph, intact macrocycle and retained threading after optimization. A detached or unthreaded structure answers a different question. Use convergence and absence of relevant imaginary frequencies to support a local-minimum claim. If optimization stalls, inspect gradients and the Hessian, revise coordinates or recompute curvature rather than accepting zero displacement alone.

Confirm that the NPA calculation uses the final validated geometry and actually reports natural populations; Mulliken charges are a different descriptor. Verify the para labels by connectivity, not spatial ordering. Inspect geometric mirror/site mappings before claiming equivalence. A geometry contact supports a structural observation; it does not by itself quantify interaction energy, a solution population or an exchange rate.

## 6. Analysis and reporting

Report both `q_NPA(alpha-C4)` and `q_NPA(beta-C4)` in units of elementary charge and define `Δq = q_alpha − q_beta`. Relate the computed difference, or supported equivalence, to the actual local organization and the proposed electrophilic-susceptibility interpretation. Do not convert the charge difference to a barrier or rate.

For each modeled state, distinguish local site response from any justified ensemble average. Use the calculated symmetry relationships to assess whether substrate-only evidence can support a net enantiomeric excess, and identify the specific catalyst, ensemble or kinetic information needed for a stronger conclusion. Do not assign the unrequested product absolute configuration. Submit the original required results with structures, native calculations and descriptor outputs linked.
