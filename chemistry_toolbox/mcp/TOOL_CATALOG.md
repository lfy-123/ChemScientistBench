# ResearchChem Atomic Tool Catalog

Catalog hash: `9af9e896645d66457da67d2fbff1ff3b41bd73a00697759321ca8f2f0c2dc271`

81 predefined Actions and 53 software/tool families. The backend table lists execution providers, not software families.

These predefined Actions are the validated common-operation layer. They are exposed to every task but are not mandatory; the MCP server also exposes native-software and programmable-analysis layers. Provider selection follows each Action's policy.

| Action | Category | Primary output | Selection policy | Providers | Required inputs | Description |
|---|---|---|---|---|---|---|
| normalize_qcschema_molecule | scientific_data_interchange | QCSchemaMolecule | internal_deterministic | qcelemental | structure | Validate and normalize one supplied molecular structure into a QCSchema Molecule record without launching a calculation. |
| validate_qcschema_record | scientific_data_interchange | QCSchemaValidationResult | internal_deterministic | qcelemental | record | Validate one explicit QCSchema/QCArchive record type and return a normalized record or structured validation errors without executing it. |
| parse_quantum_chemistry_output | scientific_data_interchange | ParsedQuantumChemistryResult | internal_deterministic | cclib | output_file | Parse explicitly selected properties from one existing quantum-chemistry output file without rerunning the calculation. |
| standardize_structure | structure_and_system | AtomicStructure | agent_backend_required | rdkit | structure | Standardize one molecular representation without generating 3D coordinates or optimizing geometry. |
| generate_3d_structure | structure_and_system | AtomicStructure | agent_backend_required | rdkit, openbabel | molecule | Generate one explicit three-dimensional structure from a two-dimensional molecular representation. |
| generate_conformer_ensemble | structure_and_system | ConformerEnsemble | agent_backend_required | rdkit_etkdg, crest | molecule | Generate a conformer ensemble; it does not perform the later quantum refinement or final ranking workflow. |
| cluster_conformers | structure_and_system | ConformerClusterResult | agent_backend_required | rdkit | ensemble | Cluster an already supplied conformer ensemble by an explicit heavy/all-atom RMSD cutoff without generating or ranking conformers. |
| align_molecular_structures | structure_and_system | StructureAlignmentResult | agent_backend_required | rdkit | reference, probe, atom_map | Rigidly align one supplied 3D probe structure to a reference using an explicit atom-to-atom map. |
| rank_conformers_from_results | structure_and_system | ConformerEnsemble | internal_deterministic | internal_statistics | ensemble, scores | Rank and weight conformers only from aligned energies or free energies already supplied by the agent. |
| enumerate_coordination_isomers | structure_and_system | CoordinationIsomerAssignments | internal_deterministic | internal_reaction_analysis | structure, coordination_center_index, ligand_anchor_indices | Enumerate symmetry-distinct ligand-to-site assignments for an explicitly selected coordination geometry without inventing coordinates or ranking their energies. |
| select_structure_subset | structure_and_system | AtomicStructure | internal_deterministic | pdb_tools | structure | Select explicit chains and/or models from one PDB structure, with an explicit choice about retaining heteroatom records. |
| renumber_biomolecular_structure | structure_and_system | AtomicStructure | internal_deterministic | pdb_tools | structure | Renumber PDB atom serials and residue identifiers from explicit starting values without changing coordinates or chemistry. |
| normalize_pdb_records | structure_and_system | AtomicStructure | internal_deterministic | pdb_tools | structure | Sort and format one PDB record stream under explicit ordering, chain-break, and hybrid-36 choices. |
| assign_protonation_states | structure_and_system | AtomicStructure | agent_backend_required | rdkit, pdbfixer | structure | Assign explicit protonation states using the agent-selected backend and pH/rule settings. |
| assign_partial_charges | structure_and_system | ChargedStructure | agent_backend_required | rdkit_gasteiger, openff_am1bcc | structure | Assign named force-field or docking partial charges without parameterizing or solvating the system. |
| assign_force_field_parameters | structure_and_system | ParameterizedSystem | agent_backend_required | openff, openmm_builder | structure | Assign an explicitly selected force field to an already prepared molecular system. |
| generate_small_molecule_topology | structure_and_system | ParameterizedSystem | agent_backend_required | acpype | structure_file | Generate GAFF-family AMBER and requested downstream topology files for one already prepared small-molecule structure without choosing charge, spin, atom typing, or charge method. |
| convert_amber_topology_to_gromacs | structure_and_system | ParameterizedSystem | agent_backend_required | acpype | amber_topology, amber_coordinates | Convert an existing matching AMBER prmtop/inpcrd pair to GROMACS topology and coordinates without regenerating charges or force-field parameters. |
| solvate_molecular_system | structure_and_system | ParameterizedSystem | agent_backend_required | openmm_builder, packmol | system | Build the explicitly requested solvent/ion environment without minimizing or propagating dynamics. |
| calculate_molecular_descriptors | cheminformatics | MolecularDescriptorResult | agent_backend_required | rdkit | molecule | Calculate an explicitly selected set of graph-based molecular descriptors without generating coordinates or running electronic structure. |
| calculate_molecular_fingerprint | cheminformatics | MolecularFingerprint | agent_backend_required | rdkit | molecule | Calculate one explicitly selected molecular fingerprint representation. |
| calculate_molecular_similarity | cheminformatics | MolecularSimilarityResult | agent_backend_required | rdkit | molecule_a, molecule_b | Calculate one similarity value between two molecules using an explicit fingerprint and metric. |
| search_local_substructures | cheminformatics | SubstructureMatchResult | agent_backend_required | rdkit | molecule, query | Find atom-index matches for an explicit SMARTS or SMILES query in one supplied molecule. |
| enumerate_tautomers | cheminformatics | MoleculeCollection | agent_backend_required | rdkit | molecule | Enumerate bounded tautomeric forms without selecting a preferred tautomer for the agent. |
| enumerate_stereoisomers | cheminformatics | MoleculeCollection | agent_backend_required | rdkit | molecule | Enumerate bounded stereoisomers under explicit uniqueness and assignment rules. |
| calculate_energy | molecular_electronic | EnergyResult | agent_backend_required | xtb, pyscf, psi4, tblite, gpaw, nwchem, openmolcas, orca, gaussian, ase_emt | structure | Calculate one molecular or non-periodic scalar energy with the exact software and method selected by the agent. |
| calculate_forces | molecular_electronic | ForceResult | agent_backend_required | xtb, pyscf, tblite, gpaw, nwchem, orca, ase_emt | structure | Calculate atomic forces for one non-periodic structure or an aligned batch. |
| calculate_hessian | molecular_electronic | Hessian | agent_backend_required | xtb, pyscf, psi4, tblite, nwchem, orca, gaussian, ase_emt | structure | Calculate one molecular Hessian without deriving modes, spectra, or thermochemistry. |
| optimize_geometry | molecular_electronic | AtomicStructure | agent_backend_required | xtb, tblite, gpaw, orca, gaussian, ase_emt, geometric, sella | structure | Optimize one non-periodic geometry and return the optimized structure only as the primary result. |
| calculate_dipole_moment | molecular_electronic | DipoleResult | agent_backend_required | xtb, tblite, pyscf, psi4, nwchem, openmolcas, orca, gaussian | structure | Calculate one molecular dipole moment with an explicitly chosen electronic method. |
| calculate_atomic_charges | molecular_electronic | AtomicChargeResult | agent_backend_required | xtb, pyscf, psi4, nwchem, openmolcas, multiwfn, orca | structure | Calculate electronic-structure population-analysis charges without attaching force-field parameters. |
| calculate_orbitals | molecular_electronic | OrbitalResult | agent_backend_required | pyscf, psi4, openmolcas, orca | structure | Calculate orbital energies, occupations, and optional coefficient artifacts. |
| calculate_correlated_electron_density | molecular_electronic | ElectronDensityResult | agent_backend_required | orca | structure | Calculate and retain one explicitly selected molecular electron density, including SCF/DFT, relaxed MP2 or double-hybrid, and unrelaxed CCSD density sources, without silently substituting an unavailable density model. |
| export_electron_density_grid | molecular_electronic | ElectronDensityExportResult | agent_backend_required | orca | electron_density | Export a previously calculated ORCA electron density to an explicitly selected WFN, WFX, or cube representation while preserving the named density source in provenance. |
| calculate_electron_isodensity_surface | molecular_electronic | ElectronIsodensitySurfaceResult | agent_backend_required | multiwfn | density_file | Calculate molecular electron-isodensity surface area and enclosed volume for an explicit list of density cutoffs using one supplied wavefunction or electron-density grid. |
| calculate_bond_orders | molecular_electronic | BondOrderResult | agent_backend_required | xtb, multiwfn, orca | structure | Calculate atom-pair electronic bond-order indices using one explicitly selected population-analysis backend. |
| calculate_excited_states | molecular_electronic | ExcitedStateResult | agent_backend_required | pyscf, orca, gaussian | structure | Calculate a bounded set of vertical electronic excited states without constructing a broadened spectrum or propagating dynamics. |
| calculate_multireference_state_energies | molecular_electronic | MultireferenceStateEnergyResult | agent_backend_required | bagel | structure | Calculate explicitly state-averaged CASSCF electronic-state energies for one molecule with an explicit active space and state manifold. |
| calculate_multireference_nuclear_gradient | molecular_electronic | MultireferenceGradientResult | agent_backend_required | bagel | structure | Calculate one analytical SA-CASSCF or XMS-CASPT2 nuclear energy gradient for an explicitly selected electronic state. |
| calculate_nonadiabatic_coupling_vector | molecular_electronic | NonadiabaticCouplingResult | agent_backend_required | bagel | structure | Calculate one explicitly defined SA-CASSCF or XMS-CASPT2 nonadiabatic coupling vector between two selected electronic states. |
| analyze_electron_density_topology | molecular_electronic | ElectronDensityTopologyResult | agent_backend_required | critic2 | density_file | Locate and characterize critical points in one supplied molecular or periodic electron-density field without generating that field or integrating atomic basins. |
| calculate_atomic_basin_properties | molecular_electronic | AtomicBasinPropertyResult | agent_backend_required | critic2 | density_file | Integrate population, Laplacian, and available volume properties over atomic or attractor basins in one supplied scalar-field grid using an explicitly selected partition algorithm. |
| calculate_bader_charges | molecular_electronic | AtomicChargeResult | agent_backend_required | critic2 | density_file | Calculate atomic Bader charges from one supplied electron-density grid using an explicitly selected Yu-Trinkle or Henkelman grid partition. |
| derive_vibrational_modes | molecular_electronic | FrequencyResult | internal_deterministic | internal_vibrations | hessian, structure | Derive frequencies and normal modes from an existing Hessian and structure. |
| derive_ir_spectrum | molecular_electronic | SpectrumResult | internal_deterministic | internal_spectroscopy | vibrations | Construct an IR spectrum from vibration results that already contain intensities. |
| derive_uv_vis_spectrum | molecular_electronic | SpectrumResult | internal_deterministic | internal_spectroscopy | excited_states | Construct a deterministic broadened UV/visible spectrum from supplied transition energies and oscillator strengths. |
| derive_thermochemistry | molecular_electronic | ThermochemistryResult | agent_backend_required | goodvibes | backend-specific: goodvibes(output_file) | Derive thermochemical quantities from supplied electronic energy and frequencies; no optimization or Hessian is hidden. |
| scan_thermochemistry_temperature | molecular_electronic | ThermochemistryTemperatureSeries | agent_backend_required | goodvibes | output_files, temperatures_kelvin | Evaluate thermochemical quantities for supplied quantum outputs at each explicitly listed temperature without rerunning electronic-structure calculations. |
| analyze_thermochemical_ensemble | molecular_electronic | ThermochemicalEnsembleResult | agent_backend_required | goodvibes | output_files | Calculate per-structure thermochemistry and Boltzmann populations for an explicitly supplied conformer or structure ensemble. |
| validate_thermochemistry_inputs | molecular_electronic | ThermochemistryValidationReport | agent_backend_required | goodvibes | output_files | Check supplied quantum outputs for thermochemistry compatibility, calculation consistency, frequency issues, and possible duplicate structures. |
| explore_reaction_network | reaction_and_kinetics | ReactionNetworkExplorationResult | agent_backend_required | kinbot | input_file | Run an explicit KinBot full-PES input and return the discovered wells, reaction summaries, and native network artifacts without choosing reaction families or electronic-structure settings. |
| locate_transition_state | reaction_and_kinetics | AtomicStructure | agent_backend_required | pysisyphus, sella | initial_guess | Locate one candidate transition-state structure without automatically running frequencies or IRC. |
| search_reaction_path | reaction_and_kinetics | ReactionPath | agent_backend_required | pysisyphus | reactant, product | Run an explicitly selected double-ended chain-of-states search between supplied reactant and product structures without asserting that the highest image is a validated transition state. |
| scan_reaction_coordinates | reaction_and_kinetics | ReactionCoordinateScan | agent_backend_required | pysisyphus | structure | Run one relaxed one-dimensional internal-coordinate scan from a supplied structure using explicit coordinate, range, optimizer, and calculator settings. |
| validate_reaction_path | reaction_and_kinetics | ReactionPathValidationResult | internal_deterministic | internal_reaction_analysis | path, reactant, product | Check atom/state consistency, endpoint agreement, image continuity, and optional bond-change progress for an already calculated reaction path. |
| analyze_reaction_coordinate | reaction_and_kinetics | ReactionCoordinateAnalysisResult | internal_deterministic | internal_reaction_analysis | path, energies | Convert supplied path images and aligned electronic energies into a normalized reaction-coordinate profile with relative energies and highest-image candidates. |
| trace_intrinsic_reaction_coordinate | reaction_and_kinetics | ReactionPath | agent_backend_required | pysisyphus | transition_state | Trace an IRC from an already supplied transition-state structure. |
| calculate_chemical_equilibrium | reaction_and_kinetics | EquilibriumResult | agent_backend_required | cantera | composition | Calculate an equilibrium composition/state for an explicitly supplied mechanism and thermodynamic condition. |
| integrate_reaction_network | reaction_and_kinetics | KineticsTrajectory | agent_backend_required | scipy, cantera | network, initial_state | Integrate one explicitly specified reaction network over time. |
| analyze_thermochemical_selectivity | reaction_and_kinetics | ThermochemicalSelectivityResult | agent_backend_required | goodvibes | output_files, label_groups | Calculate N-way thermodynamic selectivity from explicitly labeled structure ensembles, including two-label excess and delta-delta-G when applicable. |
| analyze_reaction_free_energy_profile | reaction_and_kinetics | ReactionFreeEnergyProfileResult | agent_backend_required | goodvibes | output_files, profile_definition_file | Calculate relative electronic and thermochemical energies along explicitly defined reaction pathways, including stoichiometric sums and conformer ensembles. |
| analyze_activation_strain_profile | reaction_and_kinetics | ActivationStrainProfileResult | agent_backend_required | pyfrag | reaction_path_file | Calculate an ORCA activation-strain profile along an explicitly supplied reaction path with explicit fragment partitions, reference energies, electronic-structure keywords, and reaction coordinate. |
| summarize_activation_strain_profile | reaction_and_kinetics | ActivationStrainProfileSummary | agent_backend_required | pyfrag | profile_file | Parse a bounded PyFrag activation-strain table and report extrema and decomposition-closure diagnostics without rerunning electronic-structure calculations. |
| validate_activation_strain_profile | reaction_and_kinetics | ActivationStrainProfileValidationResult | agent_backend_required | pyfrag | profile_file | Validate record count, finite values, sequential point identifiers, and total-energy decomposition closure in an existing PyFrag activation-strain table. |
| minimize_system_energy | molecular_dynamics | ParameterizedSystem | agent_backend_required | openmm, gromacs | system | Minimize an already parameterized system without automatically equilibrating or propagating dynamics. |
| calculate_force_field_energy | molecular_dynamics | ForceFieldEnergyResult | agent_backend_required | openmm | system | Evaluate the total potential energy of an already parameterized system at explicitly selected stored coordinates/state without minimizing or propagating it. |
| calculate_force_field_forces | molecular_dynamics | ForceResult | agent_backend_required | openmm | system | Evaluate atomic force-field forces for an already parameterized system at explicitly selected stored coordinates/state. |
| propagate_dynamics | molecular_dynamics | Trajectory | agent_backend_required | openmm, gromacs | system | Propagate exactly one agent-defined dynamics segment and return its trajectory and final state. |
| calculate_trajectory_rmsd | molecular_dynamics | TimeSeries | agent_backend_required | mdanalysis, mdtraj | trajectory, topology | Calculate an RMSD time series for an explicitly selected trajectory atom group and reference. |
| calculate_contacts | molecular_dynamics | ContactTimeSeries | agent_backend_required | mdtraj | trajectory, topology, residue_pairs | Calculate inter-residue contact distances for an explicitly supplied residue-pair set and contact definition. |
| calculate_dihedral_distribution | molecular_dynamics | DihedralTimeSeries | agent_backend_required | mdtraj, mdanalysis | trajectory, topology, atom_quartets | Calculate dihedral-angle time series for explicitly supplied atom-index quartets. |
| calculate_hydrogen_bonds | molecular_dynamics | HydrogenBondResult | agent_backend_required | mdanalysis | trajectory, topology | Identify hydrogen-bond events in an existing trajectory using explicit donor, hydrogen, acceptor, distance, and angle definitions. |
| cluster_trajectory | molecular_dynamics | TrajectoryClusterResult | agent_backend_required | mdtraj | trajectory, topology | Cluster explicitly selected trajectory frames by RMSD using a deterministic cutoff-based leader assignment. |
| evaluate_collective_variables | molecular_dynamics | TimeSeries | agent_backend_required | plumed | trajectory, topology, collective_variables | Evaluate explicitly defined collective variables on an existing trajectory. |
| search_compounds | data_sources | CompoundRecords | fixed_source | pubchem | query | Search PubChem compound records by an explicit identifier and namespace. |
| resolve_chemical_identity | data_sources | ChemicalIdentity | fixed_source | pubchem | query | Resolve one explicit compound identifier to a bounded ChemicalIdentity record through PubChem. |
| retrieve_compound_properties | data_sources | CompoundPropertyRecords | fixed_source | pubchem | query | Retrieve an explicitly selected bounded property set for matching PubChem compounds. |
| retrieve_compound_structure | data_sources | StructureCollection | fixed_source | pubchem | query | Retrieve bounded PubChem 2D or 3D coordinate records while leaving coordinate dimensionality and explicit-hydrogen handling to the agent. |
| search_similar_compounds | data_sources | CompoundRecords | fixed_source | pubchem | query | Run one bounded PubChem 2D similarity search from an explicit structure identifier. |
| search_substructures | data_sources | CompoundRecords | fixed_source | pubchem | query | Run one bounded PubChem substructure search from an explicit SMILES, SMARTS, InChI, or CID query. |
| retrieve_crystal_structure | data_sources | CrystalStructureRecord | fixed_source | ccdc | query | Parse the full deposited crystal from a local CIF export, preserving the deposited hydrogens. |

## Software and tool families

`acpype`, `ase_emt`, `automekin`, `bagel`, `cantera`, `ccdc`, `cclib`, `censo`, `crest`, `critic2`, `gaussian`, `geometric`, `goodvibes`, `gpaw`, `gromacs`, `internal_reaction_analysis`, `internal_spectroscopy`, `internal_statistics`, `internal_vibrations`, `kinbot`, `mdanalysis`, `mdtraj`, `multiwfn`, `nwchem`, `openbabel`, `openff`, `openff_am1bcc`, `openmm`, `openmm_builder`, `openmolcas`, `orca`, `packmol`, `pdb_tools`, `pdbfixer`, `plumed`, `psi4`, `pubchem`, `pyfrag`, `pymatgen`, `pyscf`, `pysisyphus`, `qcelemental`, `qcengine`, `rdkit`, `rdkit_etkdg`, `rdkit_gasteiger`, `scipy`, `sella`, `tblite`, `theodore`, `vasp`, `vmd`, `xtb`

## Registered scientific resources

| Resource | Kind | Backends | Version | Format | Status | Explicit selection syntax | Coverage |
|---|---|---|---|---|---|---|---|
| orca_6_1_1_linux_x86_64_shared_openmpi418_avx2 | backend_executable | orca | 6.1.1 | Linux x86-64 AVX2 executable bundle | not_probed | runtime-managed | runtime-managed executable |
| openmpi_4_1_8_orca_runtime | backend_executable | orca | 4.1.8 | Linux x86-64 shared MPI runtime | not_probed | runtime-managed | runtime-managed executable |
| vasp_uspp_lda_legacy | variant_file_collection | vasp | potpaw54 archive label; exact upstream revision unverified | VASP POTCAR / ultrasoft pseudopotential | not_probed | resource://vasp_uspp_lda_legacy/<Variant> | 102 exact variants/66 elements |
| vasp_uspp_gga_legacy | variant_file_collection | vasp | potpaw54 archive label; exact upstream revision unverified | VASP POTCAR / ultrasoft pseudopotential | not_probed | resource://vasp_uspp_gga_legacy/<Variant> | 8 exact variants/8 elements |
| vasp_paw_lda_54 | variant_file_collection | vasp | potpaw54 archive label; exact upstream revision unverified | VASP POTCAR / PAW | not_probed | resource://vasp_paw_lda_54/<Variant> | 316 exact variants/81 elements |
| vasp_paw_pw91_54 | variant_file_collection | vasp | potpaw54 archive label; exact upstream revision unverified | VASP POTCAR / PAW | not_probed | resource://vasp_paw_pw91_54/<Variant> | 5 exact variants/5 elements |
| vasp_paw_pbe_54 | variant_file_collection | vasp | potpaw54 archive label; exact upstream revision unverified | VASP POTCAR / PAW | not_probed | resource://vasp_paw_pbe_54/<Variant> | 304 exact variants/96 elements |
| vasp_6_3_2_testsuite_si_potcar | single_file_resource | vasp | VASP 6.3.2 testsuite | VASP POTCAR | not_probed | resource://vasp_6_3_2_testsuite_si_potcar | one exact registered file |

## Backend installation and health

| Backend | Runtime | Status | Conda packages | Pip packages | Executables | External scientific data | License |
|---|---|---|---|---|---|---|---|
| qcelemental | workflows | not_probed | qcelemental=0.50.4 |  |  |  | open_source |
| cclib | workflows | not_probed | cclib=1.8.1 |  |  |  | open_source |
| rdkit | core | not_probed | rdkit |  |  |  | open_source |
| openbabel | quantum | not_probed | openbabel |  | obabel |  | open_source |
| acpype | acpype | not_probed | acpype=2023.10.27, openbabel=3.1.1, ambertools=24.8 |  | acpype |  | open_source |
| rdkit_etkdg | core | not_probed | rdkit |  |  |  | open_source |
| crest | reaction | not_probed | crest, xtb |  | crest |  | open_source |
| internal_statistics | core | not_probed |  |  |  |  | open_source |
| internal_reaction_analysis | core | not_probed |  |  |  |  | open_source |
| pdbfixer | md | not_probed | pdbfixer, openmm |  |  |  | open_source |
| pdb_tools | core | not_probed |  | pdb-tools==2.7.0 | pdb_selchain, pdb_reres, pdb_tidy |  | open_source |
| rdkit_gasteiger | core | not_probed | rdkit |  |  |  | open_source |
| openff_am1bcc | openff | not_probed | openff-toolkit, ambertools |  | antechamber, sqm |  | open_source |
| openff | openff | not_probed | openff-toolkit, openff-interchange |  |  |  | open_source |
| openmm_builder | md | not_probed | openmm |  |  |  | open_source |
| packmol | md | not_probed | packmol |  | packmol |  | open_source |
| pymatgen | workflows | not_probed | pymatgen, numpy |  |  |  | open_source |
| xtb | reaction | not_probed | xtb |  | xtb |  | open_source |
| pyscf | quantum | not_probed |  | pyscf |  |  | open_source |
| gpaw | gpaw | not_probed | gpaw=25.7.0, ase, numpy |  | gpaw | GPAW PAW setup datasets under .cache/software/shared/scientific-data/gpaw-setups | open_source |
| nwchem | nwchem | not_probed | nwchem=7.3.1, qcengine=0.50.0, qcelemental=0.50.4, cclib |  | nwchem | NWChem basis libraries under .cache/envs/general-modern-openmpi5/share/nwchem/libraries | open_source |
| openmolcas | openmolcas | not_probed |  |  | pymolcas | OpenMolcas v25.10 basis_library managed under .cache/software/installations/openmolcas/25.10 | open_source |
| multiwfn | multiwfn | not_probed |  |  | Multiwfn_noGUI | Agent-supplied fch/fchk/wfn/wfx/mwfn/Molden/47 wavefunction file; both required Multiwfn citations are returned in provenance | custom_open_source_citation_required |
| critic2 | critic2 | not_probed |  |  | critic2 | Agent-supplied electron-density grid or compatible wavefunction file; an explicit separate structure file is required when the density file does not contain geometry | open_source |
| psi4 | psi4 | not_probed | psi4 |  | psi4 |  | open_source |
| tblite | quantum | not_probed |  | tblite==0.4.0 |  |  | open_source |
| orca | quantum | not_probed |  |  | orca, orca_2json |  | manual_license |
| gaussian | gaussian | not_probed |  |  | g16, formchk |  | commercial_license |
| ase_emt | core | not_probed |  | ase |  |  | open_source |
| internal_vibrations | core | not_probed |  | ase, numpy |  |  | open_source |
| internal_spectroscopy | core | not_probed |  | numpy |  |  | open_source |
| goodvibes | goodvibes | not_probed |  | goodvibes[full]==4.3.0 | goodvibes |  | open_source |
| geometric | nwchem | not_probed |  | geometric==1.1.1 |  |  | open_source |
| sella | sella | not_probed |  | sella==2.5.0 |  |  | open_source |
| pysisyphus | reaction | not_probed |  | pysisyphus==1.0.0 | pysis |  | open_source |
| cantera | reaction | not_probed | cantera |  |  |  | open_source |
| scipy | reaction | not_probed |  | scipy |  |  | open_source |
| pyfrag | reaction | not_probed |  |  | pyfrag-orca |  | open_source |
| bagel | bagel | not_probed |  |  | BAGEL |  | open_source |
| openmm | md | not_probed | openmm |  |  |  | open_source |
| gromacs | md | not_probed | gromacs |  | gmx |  | open_source |
| mdanalysis | md | not_probed |  | MDAnalysis |  |  | open_source |
| mdtraj | workflows | not_probed | mdtraj, numpy |  |  |  | open_source |
| plumed | md | not_probed | plumed |  | plumed |  | open_source |
| kinbot | kinbot | not_probed |  | kinbot=2.2.2, sella=2.5.0 | pes |  | open_source |
| vasp | vasp | not_probed |  |  | vasp_std | One explicit POTCAR ResourceRef or workspace ArtifactRef per element; five operator-supplied production families expose exact directory-name variants and no family or variant is selected automatically | commercial_license |
| pubchem | services | not_probed |  | pubchempy==1.0.5 |  |  | open_source |
| ccdc | workflows | not_probed |  |  |  | Local CIF export | commercial_license |
