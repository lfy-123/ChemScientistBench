# Computational route

## 1. System and scope
Use the four complete neutral singlet identities in the shared data. The calculation is a gas-phase, zero-frequency molecular response comparison. Retain the defined isotropic beta_HRS observable and units; no additional derivatives or finite-frequency calculation is needed.

## 2. Candidate routes and hypotheses
Test whether framework extension predicts the response across the full series. Analyze the rank-1 and rank-3 contributions of the first hyperpolarizability tensor as a candidate explanation of its molecular character.

## 3. Scientific methods

Obtain ground-state geometries and zero-frequency first-hyperpolarizability tensors, then perform orientational averaging and dipolar/octupolar decomposition. Construct HRS from the specified rotational averages rather than substituting a scalar total hyperpolarizability. Keep tensor conventions, units and the decomposition consistent across all four molecules.

## 4. Calculation stages and dependencies

1. Establish the ground-state molecular geometries for all four public identities. Use characterized geometries for the response comparison.
2. Calculate the zero-frequency first-hyperpolarizability tensor for each geometry.
3. Follow the orientational-average definition: `beta_HRS = sqrt(<beta_ZZZ²> + <beta_XZZ²>)`. Decompose the response into dipolar (`J=1`) and octupolar (`J=3`) contributions. With `B1²=|beta_(J=1)|²` and `B3²=|beta_(J=3)|²`, the relations are `<beta_ZZZ²>=(9/45)B1²+(6/105)B3²` and `<beta_XZZ²>=(1/45)B1²+(4/105)B3²`.
4. Use the two contributions, their ratio and, where useful, the depolarization ratio to characterize the response. Keep amplitude ratios distinct from squared-norm fractions. The implementation of tensor extraction/decomposition, permutation conventions and unit conversion is left to the agent, but must describe the same static observable.
5. Compare the full molecular series using the resulting HRS response and tensor character. Assess whether framework extension alone explains it.

## 5. Validation and troubleshooting
Check identity, charge/spin, convergence and frequency character. Verify that the response is static and that the tensor convention is consistent with the rotational formulas. Where symmetry or numerical cancellation affects a component, inspect the underlying tensor instead of substituting a printed total hyperpolarizability. Resolve numerical precision sufficiently for the comparisons actually claimed; a fixed control grid or a functional survey is not required.

For a fully symmetric static tensor, verify its squared norm by explicit Cartesian-index summation: the xxx/yyy/zzz components occur once, each component with two equal indices occurs three times, and xyz occurs six times. This check must agree with the norm used in the J=1/J=3 decomposition.

## 6. Analysis
Present the full-series responses, signed differences, resolved ordering and any comparable-magnitude cases found in this run. Relate these to the calculated tensor character and molecular geometry. Distinguish a supported structure–response relationship from unique causal attribution, and retain any limitations on fine ordering. Density-difference or other additional descriptors are not required endpoints.
